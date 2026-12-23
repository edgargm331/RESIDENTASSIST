"""Generador de Ginecología y Obstetricia R2 Bloque 2: Obstetricia de Alto Riesgo II (Complicaciones Obstétricas).
Produce apps/study/galeria/gyo-r2-b2.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en gyo.json (1,880–2,060 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gyo_helpers import card, fig_png, fig_svg, preg, save_gyo_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "gyo-r2-b2-svg-pretermino-rpm",
        "Parto pretérmino y ruptura prematura de membranas",
        "Longitud cervical · Tocólisis 48 h y FDA 2020 · Esteroides y MgSO4 · RPM y triple I",
        [
            (
                "LONGITUD CERVIX",
                "Cribaje 18–24 sem y amenaza aguda",
                "LC <=25 mm asintomática indica progesterona vaginal 200 mg/d; en amenaza aguda LC <20 mm marca alto riesgo y LC >=30 mm alto VPN.",
            ),
            (
                "TOCOLISIS 48 H",
                "Nifedipino e indometacina con alerta FDA",
                "Máximo 48 h <34 sem para esteroides y traslado. Indometacina <32 sem: alerta FDA 2020 oligohidramnios >=20 sem y cierre ductal >30 sem.",
            ),
            (
                "ESTEROIDE Y Mg",
                "Maduración pulmonar y neuroprotección",
                "Betametasona 12 mg IM c/24 h x2 (24–33+6 sem; ALPS 34–36+6). MgSO4 <32 sem: 4–6 g IV; si Cr >1.1 o diuresis <30 mL/h bajar a 1 g/h.",
            ),
            (
                "RPM PRETÉRMINO",
                "Latencia antibiótica y triple I",
                "Evitar tacto digital sin labor. Ampicilina más eritromicina 7 días (<34 sem); evitar amoxiclav. SGB positivo siempre recibe profilaxis.",
            ),
        ],
        nota="No se recomienda tocólisis de mantenimiento ni amoxicilina-clavulanato en RPM pretérmino; en triple I se interrumpe el embarazo.",
    )
    write_clinical_svg(
        "gyo-r2-b2-svg-rciu-doppler",
        "Restricción del crecimiento y Doppler fetoplacentario",
        "PEG frente a RCIU · Arteria umbilical · ACM y RCP · Ductus venoso y criterios de parto",
        [
            (
                "PEG VS RCIU",
                "Criterios Delphi e ISUOG 2020",
                "PEG es constitucionalmente pequeño con Doppler normal. RCIU combina PFE o CA <p10 con Doppler anormal, caída percentilar o PFE <p3.",
            ),
            (
                "ARTERIA UMB.",
                "Resistencia placentaria progresiva",
                "IP >p95 al dañarse 30 % de vellosidades, diástole ausente al 50–70 % y reversa en lesión grave. Medir en asa libre con ángulo <30°.",
            ),
            (
                "ACM Y RCP",
                "Redistribución cerebral en tardía",
                "La hipoxia crónica dilata la ACM (IP <p5). Razón cerebroplacentaria (IP ACM / IP AU) <p5 o <1.0 detecta compromiso con AU aún normal.",
            ),
            (
                "DUCTUS Y NAC.",
                "Descompensación y momento de parto",
                "Onda a ausente o reversa en ductus venoso anuncia acidosis y muerte fetal. Nacimiento según estadio: I (37 s), II (34 s), III (30 s), IV.",
            ),
        ],
        nota="El reposo en cama, oxígeno suplementario y sildenafilo no mejoran la RCIU; la vigilancia Doppler define el momento óptimo de nacer.",
    )
    write_clinical_svg(
        "gyo-r2-b2-svg-hemorragia-2mitad",
        "Hemorragia de la segunda mitad del embarazo",
        "Placenta previa · DPPNI · Vasa previa · Rotura uterina · Reanimación hemostática",
        [
            (
                "PLACENTA PREVIA",
                "Sangrado rojo indoloro sobre el OCI",
                "Prohibido tacto vaginal hasta descartarla por ecografía. Cesárea 36–37+6 sem; si hay cesárea previa, descartar espectro acreta.",
            ),
            (
                "DPPNI (ABRUP.)",
                "Dolor, hipertonía y riesgo de CID",
                "Sangrado oscuro o hasta 20 % oculto con útero en tabla y sufrimiento fetal precoz. Vigilar fibrinógeno >=200 mg/dL y útero de Couvelaire.",
            ),
            (
                "VASA PREVIA",
                "Vasos fetales desprotegidos en OCI",
                "Tríada: RPM o amniotomía, sangrado indoloro y bradicardia fetal súbita. Sangre de origen fetal; cesárea programada 34+0–37+0 sem.",
            ),
            (
                "ROTURA UTERINA",
                "Bradicardia súbita y choque materno",
                "Mayor riesgo con cesárea clásica o misoprostol en cicatriz previa. Cese de contracciones y ascenso fetal exigen laparotomía inmediata.",
            ),
        ],
        nota="Estabiliza primero (ABC, dos vías 14–16 G, fibrinógeno y cruzadas); nunca realices tacto digital antes de excluir placenta previa.",
    )
    write_clinical_svg(
        "gyo-r2-b2-svg-multiple-prolongado",
        "Embarazo múltiple y embarazo prolongado",
        "Corionicidad lambda/T · STFF (Quintero) · TAPS y RCIUs · Vigilancia >=41 sem e inducción",
        [
            (
                "CORIONICIDAD",
                "Signo lambda frente a signo T",
                "Definir antes de 14 semanas: lambda indica dicoriónico; signo T indica monocoriónico con anastomosis placentarias y seguimiento cada 2 sem.",
            ),
            (
                "STFF QUINTERO",
                "Secuencia oligo-poli y láser fetal",
                "Donador con BVM <2 cm y receptor >8–10 cm. Estadios I–V por vejiga, Doppler, hidrops y óbito; ablación láser es elección en II–IV.",
            ),
            (
                "OTRAS MONOCOR.",
                "TAPS, RCIUs y secuencia TRAP",
                "TAPS altera PSV-ACM sin oligo/poli; RCIUs clasifica diástole AU (tipos I–III). En gemelar, AAS 150 mg/noche desde sem 12 hasta 36.",
            ),
            (
                "EMBARAZO >=41S",
                "Vigilancia, Bishop e inducción",
                "Riesgo creciente de óbito, meconio y distocia. Vigilancia 2 veces/sem (NST + BVM) e inducción en 41+0–41+6 sem según índice de Bishop.",
            ),
        ],
        nota="Confirma edad gestacional en primer trimestre y vigila riesgo elevado de atonía y HPP (OMS/FIGO/ICM 2025) en ambos escenarios.",
    )
    write_clinical_svg(
        "gyo-r2-b2-svg-distocia-instrumentado",
        "Distocia de hombros, pélvica y parto instrumentado",
        "McRoberts y suprapúbica · Versión cefálica externa · Fórceps vs ventosa · Seguridad",
        [
            (
                "DISTOCIA HOMBRO",
                "Impactación anterior y prohibiciones",
                "Signo de tortuga y demora >60 s. Cronometrar, pedir ayuda, prohibir Kristeller y tracción excesiva; iniciar McRoberts y suprapúbica.",
            ),
            (
                "PÉLVICA Y VCE",
                "Versión externa y vía planificada",
                "Ofrecer VCE desde 36+0 sem con anti-D en Rh negativas. Cesárea habitual al término; parto vaginal solo bajo protocolo y experto.",
            ),
            (
                "FÓRCEPS Y VAC.",
                "Estación, requisitos y abandono",
                "Exige 10 cm, membranas rotas, >=+2 cm y posición exacta. Ventosa prohibida <34 sem; máximo 3 desprendimientos o 15–20 min sin avance.",
            ),
            (
                "SEGURIDAD/DOC.",
                "Cronometraje, HPP y registro legal",
                "Anotar hora cabeza/cuerpo, lado de hombro y secuencia de maniobras. Vigilar HPP (>=300 mL con inestabilidad o >=500 mL en 24 h) y OASIS.",
            ),
        ],
        nota="Evita instrumentación secuencial rutinaria tras falla de ventosa y realiza siempre inspección de esfínter anal y debriefing clínico.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b2-parto-pretermino-rpm",
            "numero": 1,
            "anio": "R2",
            "bloque": 2,
            "titulo": "Parto pretérmino y ruptura prematura de membranas (RPM)",
            "subtitulo": "Estratificación por longitud cervical y fibronectina, tocólisis segura con alerta FDA 2020 de AINEs, corticosteroides antenatales, neuroprotección con sulfato de magnesio, antibióticos de latencia en RPM, profilaxis SGB y manejo de triple I",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo integral de amenaza de parto pretérmino y RPM pretérmino: cervicometría transvaginal, tocólisis por 48 horas, esteroides antenatales, neuroprotección con MgSO4 ajustado a función renal, esquema de latencia antibiótica y detección de infección intraamniótica",
            "preguntaInicial": "Ingresa a tococirugía una segundigesta de 28+4 semanas con contracciones regulares, longitud cervical de 18 mm y sospecha clínica de salida de líquido amniótico claro desde hace tres horas; ¿cómo confirmas la RPM sin incrementar riesgo infeccioso, qué fármacos administras en las primeras horas y bajo qué parámetros ajustas o suspendes el sulfato de magnesio?",
            "resumen": {
                "intro": "El parto pretérmino, definido como el nacimiento antes de las 37+0 semanas de gestación, representa la principal causa de morbimortalidad neonatal no atribuible a malformaciones congénitas, y cerca de un tercio se vincula con ruptura prematura de membranas (RPM) pretérmino. Para el residente de segundo año de Ginecología y Obstetricia, distinguir una falsa amenaza de un proceso progresivo, aplicar tocólisis racional de corto plazo, optimizar la maduración pulmonar y la neuroprotección fetal y reconocer oportunamente la infección intraamniótica evita tanto intervenciones dañinas como desenlaces neonatales evitables.",
                "secciones": [
                    {
                        "titulo": "Definiciones, fisiopatología y cribaje por longitud cervical y fibronectina",
                        "rotulos": [
                            "Subgrupos según edad gestacional",
                            "Cribaje cervical en asintomáticas",
                            "Técnica estandarizada de cervicometría",
                            "Fibronectina fetal y valor predictivo",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b2-svg-pretermino-rpm",
                            "Resumen operativo de longitud cervical, ventana tocolítica de 48 horas con alerta FDA 2020 de AINEs, esteroides, neuroprotección con MgSO4 y RPM pretérmino.",
                        ),
                        "puntos": [
                            "El parto pretérmino se subdivide en extremo antes de 28+0 semanas, muy pretérmino de 28+0 a 31+6, moderado de 32+0 a 33+6 y tardío de 34+0 a 36+6 semanas. Cerca de dos tercios son espontáneos por activación inflamatoria, hemorragia decidual, sobredistensión uterina o disfunción cervical, y el resto son iatrogénicos por patología materna o fetal grave.",
                            "En gestaciones únicas sin antecedente de parto pretérmino espontáneo, el cribado con longitud cervical (LC) transvaginal entre 18+0 y 24+0 semanas identifica cuellos cortos <=25 mm, en quienes la progesterona vaginal micronizada (200 mg cada noche hasta 36+6 semanas) reduce riesgo. Con antecedente previo y LC <25 mm antes de 24 semanas, además se valora cerclaje indicado por ecografía.",
                            "La cervicometría exige vejiga recién vaciada, introducción endocavitaria sin comprimir el labio cervical anterior, imagen que ocupe tres cuartas partes del monitor e identificación exacta del orificio interno y externo. Se realizan tres mediciones a lo largo del canal endocervical durante tres a cinco minutos, registrando la longitud funcional más corta y documentando presencia de embudización o sedimento intraamniótico.",
                            "En amenaza aguda entre 24+0 y 33+6 semanas, una LC <20 mm confiere alto riesgo de nacimiento en siete días, mientras una LC >=30 mm posee altísimo valor predictivo negativo y evita hospitalizaciones innecesarias. En el rango intermedio de 20 a 29 mm, la fibronectina fetal negativa sin tacto ni relaciones sexuales en 24 horas previas descarta parto inmediato con precisión notable.",
                        ],
                    },
                    {
                        "titulo": "Diagnóstico clínico de parto pretérmino y ruptura prematura de membranas",
                        "rotulos": [
                            "Criterios de trabajo de parto pretérmino",
                            "Especuloscopía estéril y prohibición del tacto",
                            "Pruebas confirmatorias: helecho y nitrazina",
                            "Biomarcadores vaginales de membrana rota",
                        ],
                        "puntos": [
                            "La amenaza de parto pretérmino no equivale a trabajo de parto establecido: se requieren contracciones uterinas regulares acompañadas de modificación cervical objetiva (dilatación progresiva, borramiento >=80 % o LC acortada). Menos de la tercera parte de las pacientes evaluadas en urgencias por contracciones evolucionará a parto real antes de las 37 semanas si se omiten criterios objetivos.",
                            "Ante sospecha de RPM antes de las 37+0 semanas, la especuloscopía estéril constituye el método inicial obligatorio para visualizar salida franca de líquido amniótico por el orificio cervical o acumulación en fondo de saco posterior. Debe evitarse el tacto digital vaginal mientras no exista labor activa franca ni indicación inmediata de parto, pues acorta la latencia e incrementa significativamente el riesgo de corioamnionitis.",
                            "Si el líquido no es evidente, la prueba de cristalización en helecho al microscopio (por sales y mucina del líquido amniótico seco en portaobjetos) y la prueba de nitrazina que vira a azul con pH vaginal >6.0–6.5 apoyan el diagnóstico. Conviene reconocer falsos positivos de la nitrazina ocasionados por sangre, semen, vaginosis bacteriana, antisépticos alcalinos o soluciones de lavado vaginal reciente.",
                            "Cuando persiste duda diagnóstica tras especuloscopía y pruebas básicas, los inmunoensayos rápidos en secreción cervicovaginal para alfa-microglobulina-1 placentaria (PAMG-1) o proteína ligadora de factor de crecimiento similar a la insulina-1 (IGFBP-1) ofrecen alta sensibilidad y especificidad. El ultrasonido sirve como apoyo al documentar oligohidramnios (bolsillo vertical máximo <2 cm), pero nunca confirma ni excluye por sí solo una RPM.",
                        ],
                    },
                    {
                        "titulo": "Tocólisis racional de corto plazo: nifedipino, indometacina y alertas de seguridad",
                        "rotulos": [
                            "Objetivo real y contraindicaciones",
                            "Nifedipino como primera línea",
                            "Indometacina y alerta FDA 2020",
                            "Atosibán, beta-agonistas y mantenimiento",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Vigilancia ecográfica enfocada del bolsillo vertical máximo y bienestar fetal durante tocólisis de corto plazo y ante cualquier exposición a AINEs desde la semana 20.",
                        ),
                        "puntos": [
                            "La tocólisis aguda (<34+0 semanas) no previene el parto pretérmino de manera definitiva; su objetivo exclusivo es ganar hasta 48 horas para completar corticosteroides antenatales, administrar neuroprotección cuando corresponda y efectuar traslado materno-fetal a un centro con terapia neonatal. Está contraindicada ante muerte fetal, anomalía letal, infección intraamniótica, desprendimiento placentario, preeclampsia con severidad o estado fetal no tranquilizador.",
                            "El nifedipino de liberación inmediata por vía oral representa la primera línea más extendida en nuestro medio por eficacia, disponibilidad y perfil materno favorable: carga de 20 mg seguida de 10 a 20 mg cada cuatro a seis horas por un máximo de 48 horas, evitando la vía sublingual por hipotensión brusca. Vigila estrechamente presión arterial si coincide con sulfato de magnesio.",
                            "La indometacina (carga 50 a 100 mg oral o rectal, luego 25 a 50 mg cada cuatro a seis horas) se reserva estrictamente para <32+0 semanas por máximo 48 horas. Debe recordarse la alerta FDA 2020: todo AINE desde la semana 20 puede causar disfunción renal fetal y oligohidramnios (revisar líquido amniótico), y después de la semana 30–32 conlleva riesgo de cierre prematuro del conducto arterioso fetal e hipertensión pulmonar neonatal.",
                            "El atosibán (antagonista de oxitocina, disponible en México) ofrece excelente tolerabilidad cardiovascular materna en cardiopatas o gestaciones múltiples, aunque su costo es mayor y carece de aprobación FDA. Los beta-agonistas como terbutalina quedan relegados por edema pulmonar agudo, taquicardia e hiperglucemia materna. Está proscrita la tocólisis de mantenimiento tras completar las 48 horas o en RPM pretérmino sin labor avanzada.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 31+2 semanas en amenaza de parto pretérmino recibe indometacina por 48 horas; el equipo sugiere extenderla cinco días más para alcanzar las 32 semanas. ¿Qué riesgos fetales documenta la alerta FDA 2020 y qué conducta procede?",
                            "respuesta": "Suspenderla al cumplir 48 horas. Desde la semana 20 los AINEs pueden provocar disfunción renal fetal y oligohidramnios, y tras la semana 30–32 causan cierre prematuro del conducto arterioso e hipertensión pulmonar persistente neonatal; no se justifica tocólisis prolongada ni de mantenimiento.",
                        },
                    },
                    {
                        "titulo": "Corticosteroides antenatales y neuroprotección fetal con sulfato de magnesio",
                        "rotulos": [
                            "Esquemas de maduración pulmonar",
                            "Prematuro tardío y dosis de rescate",
                            "Sulfato de magnesio en <32 semanas",
                            "Ajuste por función renal y toxicidad",
                        ],
                        "puntos": [
                            "Entre las 24+0 y 33+6 semanas con alto riesgo de parto en los próximos siete días, un ciclo único de betametasona (12 mg IM cada 24 horas por dos dosis) o dexametasona (6 mg IM cada 12 horas por cuatro dosis) reduce síndrome de dificultad respiratoria, hemorragia intraventricular, enterocolitis necrosante y muerte neonatal. En el umbral de 22+0 a 23+6 semanas se individualiza junto con neonatología.",
                            "Con base en el ensayo ALPS, entre 34+0 y 36+6 semanas en gestación única sin esteroide previo ni corioamnionitis y con parto probable en menos de siete días puede administrarse betametasona, vigilando hipoglucemia neonatal posparto. Se admite un único curso de rescate solo si edad gestacional <34+0 semanas, pasaron al menos 14 días desde el esquema inicial y reaparece riesgo inminente.",
                            "En nacimientos inminentes antes de las 32+0 semanas (en las próximas 24 horas, espontáneos o indicados), el sulfato de magnesio (MgSO4) reduce el riesgo de parálisis cerebral moderada a grave y disfunción motora gruesa. El esquema emplea impregnación de 4 a 6 g IV en 20 a 30 minutos, seguida de mantenimiento de 1 a 2 g/h IV hasta el nacimiento o por 24 horas.",
                            "Por eliminación exclusivamente renal, siguiendo ACOG PB 222, si la creatinina sérica supera 1.1 mg/dL o la diuresis cae por debajo de 30 mL/h, el mantenimiento debe bajarse a 1 g/h o suspenderse de inmediato. En cada guardia se vigilan reflejos osteotendinosos patelares presentes, frecuencia respiratoria >=12 por minuto y magnesio sérico si se dispone, manteniendo gluconato de calcio al 10 % (1 g IV) como antídoto.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante infusión de MgSO4 para neuroprotección en una gestante de 29 semanas con preeclampsia agregada, notas diuresis de 20 mL/h en las últimas dos horas y creatinina de 1.3 mg/dL. ¿Cuál es el ajuste obligatorio?",
                            "respuesta": "Reducir el mantenimiento de MgSO4 a 1 g/h o suspenderlo de inmediato (ACOG PB 222), evaluar reflejo patelar y frecuencia respiratoria >=12/min, solicitar magnesio sérico si se cuenta con él y tener preparado gluconato de calcio al 10 % (1 g IV) ante signos de toxicidad.",
                        },
                    },
                    {
                        "titulo": "Ruptura prematura de membranas pretérmino: latencia, antibióticos y profilaxis SGB",
                        "rotulos": [
                            "Conducta expectante según semanas",
                            "Esquema antibiótico de latencia (7 días)",
                            "Contraindicación de amoxicilina-clavulanato",
                            "Profilaxis intraparto de estreptococo grupo B",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-infecciones-foco",
                            "Control de foco infeccioso y selección antibiótica racional en RPM pretérmino (latencia de siete días sin amoxicilina-clavulanato) y sospecha de triple I.",
                        ),
                        "puntos": [
                            "La edad gestacional define la conducta en RPM sin contraindicaciones maternas o fetales (ACOG PB 217): a partir de las 37+0 semanas procede interrupción; entre 34+0 y 36+6 semanas puede elegirse inducción inmediata o manejo expectante supervisado tras asesoría compartida; por debajo de 34+0 semanas el estándar es manejo expectante con esteroides, antibióticos de latencia, vigilancia de bienestar fetal y control diario de signos infecciosos.",
                            "En RPM pretérmino <34+0 semanas se inicia esquema antibiótico de siete días para prolongar latencia y reducir sepsis neonatal: ampicilina 2 g IV cada seis horas más eritromicina 250 mg IV cada seis horas durante 48 horas, seguido de amoxicilina 250 mg oral cada ocho horas más eritromicina base 333 mg oral cada ocho horas por cinco días. Ante intolerancia o desabasto, azitromicina 1 g oral dosis única sustituye a eritromicina.",
                            "No debe utilizarse amoxicilina-clavulanato dentro del esquema de latencia en RPM pretérmino porque el ensayo ORACLE demostró un incremento estadísticamente significativo de enterocolitis necrosante neonatal sin ventaja adicional de latencia ni sobrevida. Tampoco se prescriben cursos repetidos empíricos de antibióticos una vez concluidos los siete días iniciales en ausencia de sospecha clínica de infección intraamniótica.",
                            "Siguiendo ACOG CO 797 (2020), toda paciente con cultivo rectovaginal o bacteriuria positiva para estreptococo del grupo B (SGB), o antecedente de recién nacido afectado, debe recibir profilaxis intraparto con penicilina G (5 millones UI IV carga y 2.5–3 millones UI cada cuatro horas) o ampicilina de forma sistemática, sin condicionar la indicación a que transcurran 18 horas de ruptura de membranas.",
                        ],
                    },
                    {
                        "titulo": "Infección intraamniótica (triple I), criterios de interrupción y parto seguro",
                        "rotulos": [
                            "Criterios diagnósticos de triple I",
                            "Antibioticoterapia y estabilización en sepsis",
                            "Vía de nacimiento y ausencia de tocólisis",
                            "Planificación de egreso y prevención futura",
                        ],
                        "puntos": [
                            "El término triple I (inflamación, infección o ambas intraamnióticas, ACOG CO 712) reemplaza la antigua noción vaga de corioamnionitis. Se sospecha ante fiebre materna >=39.0 °C aislada, o 38.0 a 38.9 °C sostenida por 30 minutos, sumada a taquicardia fetal >160 lpm por >=10 minutos, leucocitosis materna >15,000/mm³ sin esteroide reciente o descarga purulenta por el orificio cervical.",
                            "Confirmada la sospecha de triple I se administran antipiréticos (paracetamol) e inmediatamente antibióticos de amplio espectro: ampicilina 2 g IV cada seis horas más gentamicina 5 mg/kg IV cada 24 horas (ajustar intervalo por TFG y evitar si TFG <30 salvo indicación vital), añadiendo clindamicina o metronidazol si termina en cesárea. En sepsis obstétrica, SMFM Consult 47 indica bolo inicial de 1 a 2 L de cristaloide con reevaluación hemodinámica.",
                            "La infección intraamniótica exige interrupción expedita del embarazo sin demora, pero no constituye por sí sola una indicación automática de cesárea: la vía vaginal es preferible si la progresión obstétrica y el monitoreo fetal lo permiten. En RPM o labor pretérmino con sospecha de triple I queda terminantemente proscrita la tocólisis y se evita prolongar innecesariamente la fase expulsiva.",
                            "Tras un parto pretérmino espontáneo o RPM temprana, el residente debe consignar la historia obstétrica completa, enviar placenta a estudio histopatológico, ofrecer consejería sobre anticoncepción segura y documentar el plan para el próximo embarazo: inicio de progesterona vaginal o evaluación de cerclaje profiláctico entre semanas 12 y 14, abandono del tabaco y cribado oportuno de infecciones genitourinarias.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 32+0 semanas con RPM de 30 horas presenta temperatura de 38.5 °C repetida a los 40 minutos, frecuencia cardíaca fetal basal de 172 lpm y leucocitos de 18,400/mm³ sin esteroide en los últimos cuatro días. ¿Cuál es la conducta inmediata?",
                            "respuesta": "Diagnosticar sospecha de triple I, suspender cualquier manejo expectante o tocólisis, iniciar ampicilina más gentamicina IV (ajustada si función renal alterada) y paracetamol, valorar profilaxis para anaerobios si se decide cesárea e indicar interrupción del embarazo con vía preferentemente vaginal si las condiciones obstétricas lo permiten.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Intervenciones críticas en parto pretérmino y RPM por edad gestacional",
                    "columnas": ["Edad gestacional", "Corticosteroide antenatal", "MgSO4 neuroprotección", "Tocólisis / RPM expectante"],
                    "filas": [
                        ["24+0 – 31+6 sem", "Sí (1 curso único)", "Sí, parto inminente <24 h (Cr/diuresis)", "Tocólisis máx. 48 h (indometacina <32 s); RPM: latencia 7 d"],
                        ["32+0 – 33+6 sem", "Sí (1 curso único)", "No rutinario para neuroprotección", "Nifedipino máx. 48 h (evitar indometacina); RPM: latencia 7 d"],
                        ["34+0 – 36+6 sem", "Sí si sin previo/triple I (ALPS)", "No", "Sin tocólisis; RPM: inducción o expectante compartida"],
                        [">=37+0 sem", "No", "No", "Sin tocólisis; RPM: interrupción del embarazo"],
                    ],
                },
                "banderas_rojas": [
                    "Realizar tacto digital vaginal repetido en RPM pretérmino sin trabajo de parto activo, acortando la latencia y elevando riesgo de triple I.",
                    "Indicar indometacina después de la semana 30–32 o prolongarla más de 48 horas ignorando la alerta FDA 2020 de oligohidramnios desde semana 20 y cierre ductal.",
                    "Mantener sulfato de magnesio a 2 g/h en presencia de creatinina >1.1 mg/dL, diuresis <30 mL/h o abolición de reflejos osteotendinosos.",
                    "Utilizar amoxicilina-clavulanato como antibiótico de latencia en RPM pretérmino por incremento demostrado de enterocolitis necrosante neonatal.",
                    "Retrasar la interrupción o iniciar tocólisis en una paciente con fiebre >=38.0 °C sostenida, taquicardia fetal y sospecha de triple I.",
                    "Omitir la profilaxis intraparto de SGB en una paciente con cultivo positivo esperando a que cumpla 18 horas de ruptura de membranas.",
                ],
                "perlas": [
                    "La tocólisis nunca detiene de forma definitiva el parto pretérmino: su único beneficio demostrado es ganar 48 horas para esteroides y traslado neonatal.",
                    "Desde la semana 20 los AINEs causan oligohidramnios (alerta FDA 2020) y tras la semana 30–32 favorecen el cierre prematuro del conducto arterioso fetal.",
                    "Con creatinina >1.1 mg/dL o diuresis <30 mL/h, ajusta el mantenimiento de MgSO4 a 1 g/h o suspéndelo vigilando reflejo patelar y FR >=12/min.",
                    "En RPM pretérmino <34 semanas, ampicilina más eritromicina por siete días (o azitromicina oral única en relevo) prolonga latencia; jamás uses amoxicilina-clavulanato.",
                    "Un cultivo positivo para SGB indica profilaxis intraparto inmediata en trabajo de parto o RPM, independientemente del tiempo transcurrido (ACOG CO 797).",
                    "La triple I obliga a antibióticos de amplio espectro e interrupción del embarazo, pero la vía vaginal sigue siendo preferible si el progreso fetal es adecuado.",
                ],
            },
            "guion": {
                "entrada": "Iniciamos el bloque dos de Obstetricia de Alto Riesgo con parto pretérmino y ruptura prematura de membranas. En este nivel R2 integrarás cervicometría, tocólisis segura bajo alerta FDA, neuroprotección renalmente ajustada, antibióticos de latencia y manejo oportuno de triple I.",
                "puentes": [
                    "Primero delimitemos las categorías de prematurez y cómo la longitud cervical con fibronectina ordena el riesgo real.",
                    "Ahora revisemos cómo confirmar parto pretérmino y RPM mediante especuloscopía estéril y biomarcadores sin contaminar la cavidad.",
                    "Pasemos a la tocólisis de 48 horas, destacando por qué el nifedipino lidera y qué exige la alerta FDA 2020 con indometacina.",
                    "Revisemos la maduración pulmonar y la neuroprotección fetal con sulfato de magnesio, incluyendo su ajuste estricto ante oliguria o elevación de creatinina.",
                    "Avancemos hacia el esquema antibiótico de latencia en RPM pretérmino, evitando amoxicilina-clavulanato y asegurando profilaxis SGB sin esperas artificiales.",
                    "Cerremos con el reconocimiento inmediato de triple I, antibióticos de amplio espectro y criterios para interrumpir el embarazo con seguridad.",
                ],
                "cierre": "Cuando sospeches parto pretérmino o RPM piensa en tres metas: confirmar sin tacto innecesario, proteger pulmón y cerebro fetal con dosis seguras, y detectar a tiempo cualquier infección intraamniótica.",
            },
            "tarjetas": [
                card("En gestación única asintomática sin parto pretérmino previo, ¿qué longitud cervical entre semanas 18 y 24 indica iniciar progesterona vaginal micronizada?", "Longitud cervical <=25 mm medida por vía transvaginal con vejiga vacía; se indica progesterona vaginal 200 mg cada noche hasta las 36+6 semanas."),
                card("En amenaza de parto pretérmino aguda (24–33+6 sem), ¿cómo se interpretan los cortes de longitud cervical <20 mm, 20–29 mm y >=30 mm?", "<20 mm indica alto riesgo de nacimiento en siete días; 20–29 mm se estratifica con fibronectina fetal; >=30 mm tiene alto valor predictivo negativo."),
                card("¿Por qué está contraindicado realizar tactos digitales repetidos ante sospecha de RPM pretérmino sin trabajo de parto activo?", "Porque el tacto vaginal introduce flora ascendente, acorta de forma significativa el periodo de latencia e incrementa el riesgo de infección intraamniótica (triple I)."),
                card("¿Qué advierte exactamente la alerta FDA 2020 respecto al uso de AINEs como la indometacina durante la gestación?", "Desde la semana 20 pueden causar disfunción renal fetal y oligohidramnios; después de la semana 30–32 aumentan el cierre prematuro del conducto arterioso e hipertensión pulmonar neonatal."),
                card("¿Cuál es el esquema y la duración máxima recomendada de nifedipino de liberación inmediata como tocolítico agudo?", "Carga de 20 mg VO seguida de 10–20 mg VO cada 4–6 horas por máximo 48 horas (<34 semanas), evitando vía sublingual y vigilar combinación con MgSO4."),
                card("¿Qué cambio en la pauta de mantenimiento de MgSO4 exige ACOG PB 222 si la creatinina supera 1.1 mg/dL o la diuresis cae <30 mL/h?", "Bajar el mantenimiento a 1 g/h o suspenderlo, vigilando reflejo patelar presente, frecuencia respiratoria >=12/min y magnesio sérico; antídoto gluconato de calcio 10 % 1 g IV."),
                card("¿Cuáles son los esquemas estándar de corticosteroides antenatales (24–33+6 sem) y cuándo se justifica un curso único de rescate?", "Betametasona 12 mg IM c/24 h × 2 o dexametasona 6 mg IM c/12 h × 4. Rescate único solo si <34+0 sem, >=14 días desde el primero y alto riesgo en siete días."),
                card("¿En qué consiste el esquema antibiótico clásico de latencia en RPM pretérmino <34+0 semanas y cuál es su alternativa oral para eritromicina?", "Ampicilina 2 g IV c/6 h + eritromicina 250 mg IV c/6 h × 48 h, luego amoxicilina 250 mg VO c/8 h + eritromicina 333 mg VO c/8 h × 5 días (o azitromicina 1 g VO única)."),
                card("¿Por qué el esquema de latencia en RPM pretérmino debe excluir siempre la amoxicilina con ácido clavulánico?", "Porque el ensayo ORACLE demostró un aumento significativo de enterocolitis necrosante neonatal sin beneficio añadido en latencia ni supervivencia perinatal."),
                card("Según ACOG CO 797 (2020), ¿se debe esperar >=18 horas de RPM para dar profilaxis intraparto en una paciente con cultivo positivo a SGB?", "No. Con cultivo positivo, bacteriuria SGB o recién nacido previo afectado, la profilaxis (penicilina G o ampicilina IV) se administra siempre de forma inmediata al iniciar labor o RPM."),
                card("¿Qué combinación clínica define sospecha de infección intraamniótica (triple I) según ACOG CO 712?", "Fiebre materna >=39.0 °C aislada, o 38.0–38.9 °C persistente >=30 min, más taquicardia fetal >160 lpm, leucocitosis materna >15,000/mm³ sin esteroide o descarga cervical purulenta."),
                card("¿La infección intraamniótica (triple I) obliga automáticamente a terminar el embarazo mediante cesárea?", "No. Obliga a antibióticos de amplio espectro e interrupción expedita del embarazo sin tocólisis, pero la vía vaginal es preferible si la progresión obstétrica y fetal lo permiten."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una primigesta de 29+2 semanas acude con contracciones cada cinco minutos. En la exploración transvaginal la longitud cervical es de 17 mm sin sangrado, temperatura 36.8 °C y membranas íntegras. ¿Cuál es el conjunto inicial de intervenciones prioritarias?",
                    [
                        ("Iniciar nifedipino oral por máximo 48 horas, betametasona 12 mg IM c/24 h × 2 y valorar MgSO4 para neuroprotección si se anticipa parto en <24 h", True, "Exacto: en <32 semanas la tocólisis gana 48 horas para completar maduración pulmonar y administrar neuroprotección con MgSO4 cuando el parto es inminente."),
                        ("Indicar terbutalina oral de mantenimiento hasta las 37 semanas y suspender la vigilancia materna", False, "La tocólisis de mantenimiento carece de eficacia demostrada y los beta-agonistas generan alto riesgo de edema pulmonar y taquicardia."),
                        ("Administrar indometacina por diez días continuos porque el conducto arterioso solo se cierra después de la semana 38", False, "Contradice la alerta FDA 2020: oligohidramnios desde semana 20 y riesgo de cierre ductal tras semana 30–32, limitándose siempre a <=48 h <32 sem."),
                        ("Realizar tactos vaginales cada dos horas y posponer los esteroides hasta alcanzar 6 cm de dilatación", False, "Retrasar esteroides priva al feto de maduración pulmonar y no ofrece ventaja en el manejo de la amenaza."),
                    ],
                ),
                preg(
                    2,
                    "Durante el monitoreo de una paciente de 28+5 semanas que recibe sulfato de magnesio para neuroprotección (2 g/h tras carga de 4 g), enfermería reporta creatinina sérica de 1.4 mg/dL, diuresis de 22 mL/h y reflejos patelares hipoactivos. ¿Qué decisión es correcta?",
                    [
                        ("Incrementar la infusión a 3 g/h para asegurar niveles neuroprotectores cerebrales", False, "El magnesio se elimina exclusivamente por vía renal; subir la dosis desencadenaría depresión respiratoria y paro cardíaco."),
                        ("Reducir el mantenimiento a 1 g/h o suspenderlo de inmediato, vigilar reflejos y FR >=12/min y tener disponible gluconato de calcio 10 % 1 g IV", True, "Correcto: siguiendo ACOG PB 222, con creatinina >1.1 mg/dL o diuresis <30 mL/h se reduce a 1 g/h o suspende previniendo toxicidad grave."),
                        ("Cambiar de inmediato el sulfato de magnesio por indometacina IV continua", False, "La indometacina no brinda neuroprotección fetal y agravaría la disfunción renal materna y fetal."),
                        ("Mantener 2 g/h siempre que la saturación de oxígeno sea mayor a 92 %", False, "La saturación disminuye muy tarde; la pérdida de reflejos patelares e hipodiuresis obligan a ajustar antes de la depresión respiratoria."),
                    ],
                ),
                preg(
                    3,
                    "Una gestante de 30+4 semanas acude por salida franca de líquido amniótico claro desde hace cuatro horas sin contracciones ni fiebre. ¿Cuál es la primera acción diagnóstica y la maniobra que debe evitarse?",
                    [
                        ("Especuloscopía estéril para confirmar acumulación y pruebas si hay duda, evitando el tacto digital vaginal", True, "Exacto: en RPM pretérmino sin labor activa, el tacto digital incrementa el riesgo de infección ascendente y acorta el periodo de latencia."),
                        ("Tacto bimanual repetido cada seis horas para descartar prolapso oculto aunque no haya labor", False, "El tacto digital de rutina en RPM pretérmino aumenta significativamente la corioamnionitis."),
                        ("Administración directa de misoprostol vaginal para inducir inmediatamente a las 30+4 semanas", False, "Sin triple I ni compromiso fetal, <34 semanas requiere manejo expectante para reducir morbilidad por prematurez."),
                        ("Realizar amniocentesis terapéutica para vaciar el líquido restante", False, "No existe indicación terapéutica de drenaje amniótico en RPM pretérmino."),
                    ],
                ),
                preg(
                    4,
                    "¿Cuál de los siguientes esquemas antibióticos de latencia está CONTRAINDICADO en RPM pretérmino por incrementar el riesgo de enterocolitis necrosante neonatal?",
                    [
                        ("Ampicilina IV más eritromicina IV por 48 horas", False, "Forma parte del esquema estándar validado de latencia por 48 horas iniciales."),
                        ("Amoxicilina oral más eritromicina base oral durante cinco días", False, "Es la continuación oral estándar tras 48 horas IV para completar siete días."),
                        ("Azitromicina 1 g oral dosis única en sustitución de eritromicina", False, "Es una alternativa aceptada y tolerada en lugar de eritromicina."),
                        ("Amoxicilina con ácido clavulánico", True, "Correcto: el ensayo ORACLE evidenció aumento significativo de enterocolitis necrosante neonatal con amoxicilina-clavulanato en RPM pretérmino."),
                    ],
                ),
                preg(
                    5,
                    "Una paciente de 35+1 semanas con cultivo positivo para estreptococo del grupo B (SGB) en la semana 34 ingresa por RPM de dos horas sin fiebre y se decide conducción del parto. ¿Cuándo corresponde administrar profilaxis antibiótica intraparto?",
                    [
                        ("Solo si cumple 18 horas o más con membranas rotas", False, "Error: ACOG CO 797 (2020) establece que un cultivo positivo elimina el requisito de esperar 18 horas."),
                        ("De forma inmediata al ingreso con penicilina G o ampicilina IV sin esperar 18 horas", True, "Exacto: el antecedente de cultivo SGB positivo obliga a profilaxis intraparto siempre desde el inicio de labor o RPM."),
                        ("Únicamente si desarrolla fiebre intraparto mayor a 38.5 °C", False, "La fiebre intraparto ya configura sospecha de triple I, no mera profilaxis SGB."),
                        ("No requiere antibióticos porque ya superó la semana 35", False, "La enfermedad temprana por SGB ocurre en términos y pretérminos por igual; el cultivo positivo siempre exige profilaxis."),
                    ],
                ),
                preg(
                    6,
                    "En una mujer de 34+5 semanas con gestación única, amenaza de parto probable en los próximos cinco días, sin esteroides previos ni sospecha de corioamnionitis, ¿qué conducta respalda el ensayo ALPS?",
                    [
                        ("Administrar un ciclo único de betametasona (12 mg IM c/24 h × 2) y vigilar hipoglucemia neonatal al nacimiento", True, "Correcto: en prematuros tardíos seleccionados (34+0–36+6 sem), ALPS demostró menor necesidad de reanimación y complicaciones respiratorias."),
                        ("Administrar sulfato de magnesio a dosis neuroprotectoras de 6 g carga y 2 g/h", False, "La neuroprotección con MgSO4 se reserva para nacimientos antes de las 32+0 semanas."),
                        ("Prohibir esteroides porque solo funcionan por debajo de 30 semanas", False, "Tanto 24–33+6 como el grupo tardío seleccionado (34–36+6) se benefician de un ciclo único."),
                        ("Iniciar tocólisis con indometacina durante 72 horas", False, "La indometacina está estrictamente contraindicada tras la semana 30–32 por cierre prematuro del conducto arterioso."),
                    ],
                ),
                preg(
                    7,
                    "Una paciente de 31+0 semanas con RPM de 48 horas desarrolla temperatura de 38.4 °C confirmada 35 minutos después, frecuencia cardíaca fetal de 174 lpm sostenida y dolor a la palpación uterina. ¿Cuál es el manejo correcto?",
                    [
                        ("Aplicar paracetamol, esperar 24 horas y mantener el esquema oral de latencia", False, "Retrasa el control de una sospecha de triple I con alto riesgo de sepsis materna y neonatal."),
                        ("Programar cesárea urgente sistemática sin administrar antibióticos previos", False, "Los antibióticos IV deben iniciarse de inmediato y la triple I no es indicación automática de cesárea si la vía vaginal es viable."),
                        ("Iniciar ampicilina más gentamicina IV (ajustada si función renal alterada), antipirético e interrupción del embarazo sin tocólisis", True, "Exacto: sospecha de triple I exige antibióticos de amplio espectro inmediatos y finalización del embarazo por la vía obstétrica más segura."),
                        ("Administrar nifedipino oral para frenar cualquier contracción hasta terminar los esteroides", False, "La tocólisis está absolutamente contraindicada en presencia de infección intraamniótica."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál de las siguientes pacientes con antecedente obstétrico cumple criterio para un curso ÚNICO de rescate de corticosteroides antenatales?",
                    [
                        ("35+4 semanas que recibió betametasona hace 10 días y presenta contracciones irregulares", False, "Supera el límite de 34+0 semanas y no cumple el intervalo mínimo de 14 días."),
                        ("31+2 semanas que recibió ciclo inicial hace 21 días y acude ahora con LC de 14 mm y trabajo de parto probable en <7 días", True, "Correcto: <34+0 semanas, >=14 días transcurridos desde el primer curso y riesgo elevado de parto en la siguiente semana."),
                        ("28+0 semanas que ya recibió tres ciclos previos y acude para profilaxis semanal", False, "No se indican cursos semanales repetidos por alteración del crecimiento fetal y circunferencia cefálica."),
                        ("33+0 semanas que recibió ciclo inicial hace cinco días y continúa hospitalizada estable", False, "El intervalo mínimo exigido para considerar rescate es de 14 días."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "RPM pretérmino en semana 29+3 que evoluciona a sospecha de triple I",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 27 años, G2P1, de 29+3 semanas con salida clara de líquido amniótico desde hace tres horas. Está afebril, sin contracciones intensas y con FCF basal de 140 lpm. ¿Cómo confirmas y manejas las primeras horas?",
                        "opciones": [
                            {"t": "Tacto digital seriado cada tres horas, indometacina por cinco días y amoxicilina-clavulanato", "ok": False, "ir": "n1", "fb": "Tres errores graves: tacto digital aumenta infección, indometacina prolongada genera alerta FDA y amoxicilina-clavulanato eleva enterocolitis necrosante."},
                            {"t": "Especuloscopía estéril (confirmar salida sin tacto), betametasona 12 mg IM c/24 h × 2 y ampicilina más eritromicina (esquema de latencia por 7 días)", "ok": True, "ir": "n2", "fb": "Excelente inicio: proteges contra infección ascendente, maduras pulmones y aplicas antibióticos validados."},
                            {"t": "Inducción inmediata con misoprostol por tratarse de RPM mayor de dos horas", "ok": False, "ir": "n1", "fb": "A las 29+3 semanas sin infección ni compromiso fetal se prefiere manejo expectante para disminuir mortalidad por prematurez."},
                        ],
                    },
                    "n2": {
                        "texto": "A las 36 horas inicia contracciones regulares y se registra fiebre de 38.6 °C confirmada 30 minutos después, taquicardia fetal de 172 lpm y leucocitosis de 19,200/mm³. La paciente tiene creatinina sérica de 1.3 mg/dL y diuresis de 24 mL/h. ¿Qué acción integras?",
                        "opciones": [
                            {"t": "Sospechar triple I, iniciar ampicilina más gentamicina ajustada a TFG y planear interrupción; iniciar MgSO4 neuroprotector con carga 4 g IV ajustando mantenimiento a 1 g/h o suspendiendo con vigilancia estrecha", "ok": True, "ir": "n3", "fb": "Manejo sobresaliente: tratas triple I, evitas tocólisis y previenes toxicidad por magnesio en disfunción renal aguda."},
                            {"t": "Mantener conducta expectante con nifedipino para ganar siete días más", "ok": False, "ir": "n2", "fb": "La tocólisis y la conducta expectante están contraindicadas en sospecha de triple I."},
                            {"t": "Iniciar MgSO4 a 2 g/h fijo sin considerar creatinina ni diuresis", "ok": False, "ir": "n2", "fb": "Con Cr >1.1 mg/dL y diuresis <30 mL/h existe alto riesgo de hipermagnesemia tóxica (ACOG PB 222)."},
                        ],
                    },
                    "n3": {
                        "texto": "La paciente presenta dilatación progresiva (6 cm a 8 cm en dos horas), bienestar fetal categoría II con taquicardia pero variabilidad moderada y sin contraindicación obstétrica. ¿Qué vía de nacimiento y cobertura anaerobia eliges?",
                        "opciones": [
                            {"t": "Detener la progresión y realizar cesárea clásica urgente sin cobertura adicional", "ok": False, "ir": "n3", "fb": "La triple I no indica cesárea automática y la incisión clásica compromete gravemente futuros embarazos."},
                            {"t": "Mantener antibióticos IV, vigilar evolución vaginal activa evitando segunda etapa prolongada y reservar clindamicina/metronidazol solo si requiriera cesárea", "ok": True, "ir": "fin", "fb": "Exacto: priorizas parto vaginal seguro, reduces morbilidad quirúrgica y reservas cobertura anaerobia extra para cesárea."},
                            {"t": "Suspender antibióticos al iniciar el expulsivo para no interferir con hemocultivos neonatales", "ok": False, "ir": "n3", "fb": "Suspender antibióticos en triple I activa eleva severamente la sepsis materna y neonatal."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste el abordaje integral de parto pretérmino y RPM: especuloscopía sin tacto innecesario, tocólisis segura bajo alerta FDA 2020, esteroides, neuroprotección renalmente ajustada, esquema ORACLE-seguro y manejo oportuno de triple I.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Practice Bulletin No. 234 — Prediction and Prevention of Spontaneous Preterm Birth", "anio": 2021, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2021/08/prediction-and-prevention-of-spontaneous-preterm-birth"},
                {"nombre": "ACOG Practice Bulletin No. 217 — Prelabor Rupture of Membranes", "anio": 2020, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2020/03/prelabor-rupture-of-membranes"},
                {"nombre": "ACOG Committee Opinion No. 797 — Prevention of Group B Streptococcal Early-Onset Disease in Newborns", "anio": 2020, "url": "https://www.acog.org/clinical/clinical-guidance/committee-opinion/articles/2020/02/prevention-of-group-b-streptococcal-early-onset-disease-in-newborns"},
                {"nombre": "ACOG Committee Opinion No. 712 — Intrapartum Management of Intraamniotic Infection", "anio": 2017, "url": "https://www.acog.org/clinical/clinical-guidance/committee-opinion/articles/2017/08/intrapartum-management-of-intraamniotic-infection"},
                {"nombre": "FDA Drug Safety Communication — Avoiding NSAIDs in Pregnancy at 20 Weeks or Later", "anio": 2020, "url": "https://www.fda.gov/drugs/drug-safety-and-availability/fda-recommends-avoiding-use-nsaids-pregnancy-20-weeks-or-later-because-they-can-result-low-amniotic"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b2-rciu-doppler-fetoplacentario",
            "numero": 2,
            "anio": "R2",
            "bloque": 2,
            "titulo": "Restricción del crecimiento intrauterino (RCIU) y Doppler fetoplacentario",
            "subtitulo": "Diferenciación entre feto pequeño para la edad gestacional y RCIU temprana o tardía, técnica y fisiopatología de arteria umbilical, uterina, cerebral media, razón cerebroplacentaria y ductus venoso, estadificación y criterios de nacimiento",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo hemodinámico fetoplacentario de RCIU: distinción PEG vs RCIU según Delphi/ISUOG, arteria umbilical con progresión a diástole ausente o reversa, vasodilatación de arteria cerebral media y RCP, ductus venoso y criterios de nacimiento por estadio",
            "preguntaInicial": "Evalúas a una gestante de 30+2 semanas con peso fetal estimado en percentil 4, índice de pulsatilidad de arteria umbilical >p95 y flujo diastólico ausente intermitente; ¿cómo clasificas el cuadro respecto a un feto constitucionalmente pequeño, qué vasos Doppler adicionales miden redistribución o acidosis inminente y qué criterio define el momento exacto del nacimiento?",
            "resumen": {
                "intro": "La restricción del crecimiento intrauterino (RCIU) refleja la incapacidad del feto para alcanzar su potencial genético de crecimiento y constituye una causa mayor de óbito intrauterino, asfixia perinatal y secuelas del neurodesarrollo a largo plazo. Para el residente de segundo año, diferenciar un feto sano constitucionalmente pequeño (PEG) de una verdadera insuficiencia placentaria mediante Doppler fetoplacentario estructurado permite evitar nacimientos prematuros innecesarios en fetos sanos y, al mismo tiempo, interrumpir oportunamente a los fetos comprometidos antes de la acidosis irreversible.",
                "secciones": [
                    {
                        "titulo": "Definiciones ISUOG y ACOG: PEG frente a RCIU temprana y tardía",
                        "rotulos": [
                            "Feto PEG frente a verdadera RCIU",
                            "Criterios Delphi e ISUOG de RCIU temprana",
                            "Criterios de RCIU tardía (>=32 semanas)",
                            "Diferencia práctica con ACOG/SMFM",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b2-svg-rciu-doppler",
                            "Resumen visual de PEG frente a RCIU, progresión Doppler de arteria umbilical, ACM con razón cerebroplacentaria, ductus venoso y criterios de nacimiento.",
                        ),
                        "puntos": [
                            "Un feto pequeño para la edad gestacional (PEG) presenta peso fetal estimado (PFE) o circunferencia abdominal (CA) por debajo del percentil 10 con velocidad de crecimiento normal, líquido amniótico conservado y estudio Doppler completamente normal; suele corresponder a variabilidad constitucional sana influida por talla y etnia materna. Por el contrario, la RCIU implica patología placentaria, fetal o infecciosa con riesgo elevado de hipoxia, acidosis, hipoglucemia neonatal y óbito intrauterino prevenible.",
                            "Siguiendo el consenso Delphi adoptado por ISUOG 2020, la RCIU temprana (<32+0 semanas, sin anomalías congénitas) se diagnostica por PFE o CA <p3 aislado, o flujo diastólico ausente en arteria umbilical, o bien la combinación de PFE o CA <p10 más índice de pulsatilidad (IP) uterino medio >p95 o IP umbilical >p95. Este fenotipo traduce casi siempre una remodelación vascular placentaria profundamente deficiente desde el inicio del embarazo.",
                            "La RCIU tardía (>=32+0 semanas) es más frecuente pero más sutil porque suele cursar con arteria umbilical normal y menor asociación con preeclampsia temprana. Se define por PFE o CA <p3 aislado, o al menos dos de tres criterios: PFE o CA <p10, caída >=2 cuartiles (50 percentiles) en curvas de crecimiento seriadas, y razón cerebroplacentaria (RCP) <p5 o IP de arteria umbilical >p95.",
                            "Por su parte, ACOG/SMFM (PB 227 y Consult Series #52) utiliza como definición operativa PFE o CA <p10 mediante curva poblacional estándar como Hadlock, estratificando el manejo según severidad (<p3 frente a p3–p9) y hallazgos Doppler. Sea cual sea la guía aplicada, una datación confiable del primer trimestre mediante longitud cráneo-caudal es requisito indispensable para no diagnosticar falsos casos de restricción ni provocar prematuridad iatrogénica.",
                        ],
                    },
                    {
                        "titulo": "Etiología, fisiopatología placentaria y estudio diagnóstico integral",
                        "rotulos": [
                            "Causas placentarias, fetales y maternas",
                            "Fenotipo de temprana frente a tardía",
                            "Evaluación estructural e infecciosa",
                            "Prevención basada en evidencia",
                        ],
                        "puntos": [
                            "La causa predominante es la insuficiencia útero-placentaria derivada de invasión trofoblástica defectuosa de las arterias espirales, aunque deben descartarse factores maternos (preeclampsia, hipertensión crónica, lupus, síndrome antifosfolípido, tabaco, desnutrición), causas fetales (aneuploidías, síndromes genéticos, defectos estructurales) e infecciones congénitas como citomegalovirus o toxoplasmosis, especialmente cuando el inicio es precoz.",
                            "La RCIU temprana (<32 semanas) suele asociar preeclampsia grave en más de la mitad de los casos, alteración temprana del Doppler umbilical y elevada mortalidad perinatal, aunque el feto tolera mayor latencia antes de descompensarse. La RCIU tardía (>=32 semanas) rara vez altera la arteria umbilical, presenta menor tolerancia a la hipoxia aguda y es la principal causa de muerte fetal inesperada al término.",
                            "Ante RCIU temprana, severa (<p3) o acompañada de malformaciones o polihidramnios, se indica ultrasonido estructural detallado de anatomía fetal y asesoría genética para valorar amniocentesis con microarreglo cromosómico (SMFM Consult #52). En casos con calcificaciones hepáticas, ventriculomegalia o inicio muy temprano se solicita serología materna o reacción en cadena de la polimerasa en líquido amniótico según sospecha.",
                            "La única intervención preventiva primaria sólida para RCIU mediada por placenta es el ácido acetilsalicílico (AAS) a 150 mg cada noche desde la semana 12 hasta la 36 en alto riesgo (GPC-IMSS-028-22, FIGO, ISSHP; ACOG/USPSTF 81 mg) y suspender tabaquismo. Reposo en cama, oxígeno, sildenafilo (ensayo STRIDER suspendido por mortalidad) y heparina sin antifosfolípido están desaconsejados.",
                        ],
                    },
                    {
                        "titulo": "Doppler de arteria umbilical y arteria uterina: técnica y gradiente de resistencia",
                        "rotulos": [
                            "Técnica correcta de insonación umbilical",
                            "Correlación anatómica del deterioro umbilical",
                            "Interpretación de arterias uterinas",
                            "Errores técnicos que alteran percentiles",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Optimización técnica del ultrasonido Doppler a la cabecera: ángulo de insonación bajo, filtro de pared adecuado, volumen de muestra limpio y ausencia de movimientos fetales.",
                        ),
                        "puntos": [
                            "El Doppler de arteria umbilical (AU) debe obtenerse en un asa libre de cordón, idealmente en ausencia de movimientos respiratorios o corporales fetales, usando ángulo de insonación cercano a 0° (siempre <30°), volumen de muestra que englobe la luz arterial y al menos tres a cinco ondas espectrales uniformes y bien delineadas para calcular el índice de pulsatilidad (IP).",
                            "La onda umbilical refleja la resistencia del árbol velloso placentario: se eleva (IP >p95) cuando cerca de 30 % de las vellosidades terciarias están obliteradas, progresa a flujo diastólico ausente (FDA) con daño de 50 a 70 %, y alcanza flujo diastólico reverso (FDR) cuando la pérdida funcional placentaria es crítica y predispone a hipoxia fetal grave.",
                            "Las arterias uterinas se evalúan identificando su cruce aparente con los vasos ilíacos externos mediante Doppler color y midiendo el IP medio bilateral. Un IP medio >p95 o persistencia de muesca protodiastólica bilateral indica alta resistencia útero-placentaria, aportando valor predictivo sobre riesgo de preeclampsia y diferenciación de RCIU temprana frente a feto PEG sano.",
                            "Las fallas técnicas generan falsos positivos peligrosos: medir durante respiración fetal irregular distiende la onda y distorsiona el IP; aplicar compresión excesiva con el transductor altera el flujo; usar un filtro de pared demasiado alto puede borrar artificialmente la señal diastólica baja creando un falso diagnóstico de diástole ausente; y medir en el extremo placentario o fetal cambia ligeramente los valores de referencia.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el estudio de una gestación de 31 semanas observas desaparición súbita del flujo diastólico en arteria umbilical justo cuando el filtro de pared está ajustado en 150 Hz. ¿Qué paso técnico verificas antes de diagnosticar estadio II?",
                            "respuesta": "Reducir el filtro de pared al mínimo (50–60 Hz o bajo), verificar ausencia de movimientos respiratorios fetales, ajustar ángulo <30° en un asa libre de cordón y repetir el registro en dos asas distintas para confirmar si el flujo diastólico ausente es real o artefacto.",
                        },
                    },
                    {
                        "titulo": "Arteria cerebral media (ACM), redistribución hemodinámica y razón cerebroplacentaria",
                        "rotulos": [
                            "Fisiopatología del efecto preservador cerebral",
                            "Técnica de medición de la ACM",
                            "Cálculo e interpretación de la RCP",
                            "Limitaciones en RCIU temprana frente a tardía",
                        ],
                        "puntos": [
                            "Frente a hipoxia crónica progresiva, el feto redistribuye su gasto cardíaco mediante quimiorreceptores carotídeos: produce vasoconstricción periférica, esplácnica y renal (que explica el oligohidramnios) y vasodilatación arterial cerebral preferente para priorizar oxígeno al encéfalo, miocardio y suprarrenales. En el Doppler se traduce en aumento del flujo diastólico y caída del IP de la arteria cerebral media (ACM <p5).",
                            "La ACM se obtiene en un plano axial transversal de la base del cráneo visualizando el polígono de Willis con Doppler color. El volumen de muestra se posiciona en el tercio proximal del vaso cercano al transductor, procurando ángulo lo más cercano a 0° (<15–20°). La presión suave es crucial, pues comprimir la calota eleva falsamente la resistencia y enmascara vasodilatación.",
                            "La razón cerebroplacentaria (RCP) se calcula dividiendo el IP de la ACM entre el IP de la arteria umbilical (RCP = IP ACM / IP AU). Un valor inferior a 1.0 o por debajo del percentil 5 para edad gestacional indica redistribución hemodinámica y predice sufrimiento fetal intraparto, cesárea de urgencia y morbilidad neonatal incluso en fetos tardíos con AU normal.",
                            "En RCIU temprana la vasodilatación cerebral puede preceder semanas a la acidosis y no suele bastar para indicar parto antes de la viabilidad madura. En contraste, en RCIU tardía (>=32 semanas) una RCP anormal constituye el marcador hemodinámico más sensible de insuficiencia placentaria oculta y ayuda a decidir inducción o vigilancia estrecha cerca del término.",
                        ],
                    },
                    {
                        "titulo": "Doppler venoso fetal: ductus venoso, vena umbilical y descompensación cardíaca",
                        "rotulos": [
                            "Anatomía funcional del ductus venoso",
                            "Onda trifásica y significado de onda a",
                            "Pulsatilidad de vena umbilical y cardiotocografía",
                            "Evidencia del ensayo multicéntrico TRUFFLE",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-pocus-vexus-tvp",
                            "Análogo fisiológico venoso de alta presión de llenado derecha: la inversión de onda a en ductus venoso y la pulsatilidad umbilical traducen falla cardíaca fetal y acidosis.",
                        ),
                        "puntos": [
                            "El ductus venoso (DV) es un pequeño cortocircuito en embudo que conduce sangre oxigenada desde la vena umbilical hacia la aurícula derecha y a través del foramen oval hacia el corazón izquierdo fetal. Se localiza en plano sagital o transversal oblicuo abdominal identificando el área de aliasing brillante justo sobre el diafragma, con volumen de muestra estrecho y ángulo <30°.",
                            "Su onda normal es trifásica anterógrada con tres componentes: pico S (sístole ventricular), pico D (diástole temprana) y valle a (contracción auricular). Cuando la hipoxia grave deteriora la distensibilidad miocárdica y eleva la presión en la aurícula derecha, aumenta el IP del DV (>p95), y finalmente la onda a se aplana o se vuelve reversa, señalando acidosis metabólica inminente.",
                            "La pulsatilidad en la vena umbilical (que normalmente exhibe flujo continuo monofásico sin ondas) constituye otro marcador tardío de congestión venosa derecha y fallo cardíaco fetal avanzado. Suele acompañarse de pérdida de variabilidad a corto plazo en la cardiotocografía computarizada (STV <3 ms), ausencia de movimientos respiratorios y desaceleraciones espontáneas tardías o prolongadas.",
                            "El ensayo TRUFFLE demostró que en RCIU temprana (26 a 32 semanas), guiar el momento de interrupción combinando cambios tardíos del ductus venoso (IP >p95 u onda a ausente/reversa) junto con seguridad por cardiotocografía computarizada maximiza la supervivencia libre de discapacidad neurodesarrollativa a los dos años en comparación con interrumpir prematuramente solo por variabilidad basal reducida.",
                        ],
                    },
                    {
                        "titulo": "Estadificación clínica (Gratacos), vigilancia seriada y criterios de nacimiento",
                        "rotulos": [
                            "Estadios I y II: vigilancia y momento",
                            "Estadios III y IV: acidosis y urgencia",
                            "Comparación con criterios ACOG/SMFM",
                            "Preparación neonatal y vía de nacimiento",
                        ],
                        "puntos": [
                            "En el estadio I (insuficiencia placentaria leve: PFE <p3, IP AU >p95, IP uterino >p95 o RCP <p5), el seguimiento se efectúa cada una a dos semanas y se planifica nacimiento alrededor de las 37+0 semanas, admitiendo intento de parto vaginal bajo monitoreo continuo. En el estadio II (FDA persistente en AU), se vigila dos veces por semana y se finaliza hacia las 34+0 semanas, frecuentemente por cesárea.",
                            "El estadio III (FDR en AU o IP de DV >p95) implica sospecha de acidosis metabólica progresiva, requiere control cada 24 a 48 horas hospitalizado y nacimiento alrededor de las 30+0 semanas tras maduración pulmonar y neuroprotección. El estadio IV (onda a ausente/reversa en DV, variabilidad <5 lpm, STV <3 ms o desaceleraciones repetitivas) obliga a interrupción inmediata por cesárea.",
                            "ACOG/SMFM (PB 227) converge en rangos similares: feto con PFE entre p3 y p10 y Doppler normal nace entre 38+0 y 39+0 semanas; PFE <p3 o IP AU >p95 nace a las 37+0 semanas (o 38–39 individualizado según severidad); FDA en AU nace entre 33+0 y 34+0 semanas; y FDR en AU nace entre 30+0 y 32+0 semanas, requiriendo esteroides y MgSO4 antes de 32 semanas.",
                            "Antes de cada parto prematuro por RCIU, administra corticosteroides antenatales y MgSO4 si es <32 semanas (ajustando a 1 g/h o suspendiendo si Cr >1.1 mg/dL o diuresis <30 mL/h, con vigilancia de reflejo patelar y frecuencia respiratoria), avisa a neonatología por mayor riesgo de asfixia, hipotermia, hipoglucemia, enterocolitis y policitemia, y envía la placenta a patología. Recuerda evaluar el crecimiento fetal con intervalo mínimo de dos a tres semanas para evitar errores de sobreestimación biométrica, integrando siempre la tendencia de líquido amniótico y la percepción materna de movimientos fetales.",
                        ],
                        "ejercicio": {
                            "pregunta": "Evalúas una RCIU de 28+4 semanas con flujo diastólico reverso en arteria umbilical e IP de ductus venoso en percentil 98, pero con onda a aún positiva y monitoreo sin desaceleraciones. ¿Qué estadio de Barcelona presenta y qué acciones inmediatas realizas?",
                            "respuesta": "Estadio III. Hospitalización inmediata, monitoreo diario/cada 24–48 horas con ductus venoso y CTG, administración de betametasona y preparación de MgSO4 neuroprotector (ajuste renal si aplica) para planificar nacimiento hacia las 30 semanas o antes si progresa a estadio IV.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Estadificación clínica de RCIU y decisión de nacimiento (Barcelona / ISUOG)",
                    "columnas": ["Estadio", "Criterio principal Doppler / Biometría", "Frecuencia control", "Nacimiento y vía habitual"],
                    "filas": [
                        ["PEG sano", "PFE/CA p3–p9, crecimiento y Doppler normal", "Cada 2 semanas", "38–40 sem (vaginal)"],
                        ["Estadio I", "PFE <p3, IP AU >p95, IP Ut >p95 o RCP <p5", "Cada 1–2 semanas", "37 sem (inducción / monitoreo)"],
                        ["Estadio II", "Flujo diastólico ausente (FDA) en AU", "2 veces por semana", "34 sem (cesárea frecuente)"],
                        ["Estadio III", "Flujo diastólico reverso (FDR) en AU o IP DV >p95", "Cada 24–48 h", "30 sem (cesárea)"],
                        ["Estadio IV", "Onda a DV ausente/reversa o CTG patológica", "Continuo / urgente", "Inmediato tras estabilización (cesárea)"],
                    ],
                },
                "banderas_rojas": [
                    "Repetir biometría fetal antes de 14 días esperando cambios reales de crecimiento e induciendo prematuramente por error de medición.",
                    "Prescribir reposo en cama, oxígeno materno o sildenafilo creyendo que mejoran la perfusión placentaria en la RCIU establecida.",
                    "Omitir el cálculo de la razón cerebroplacentaria (RCP) en sospecha de RCIU tardía (>=32 semanas) fiándose únicamente de una arteria umbilical normal.",
                    "Mantener un filtro de pared demasiado alto en Doppler umbilical que borre diástole baja y produzca un falso diagnóstico de FDA.",
                    "Demorar el nacimiento ante onda a reversa en ductus venoso o desaceleraciones espontáneas repetitivas en un feto viable.",
                ],
                "perlas": [
                    "La biometría con PFE <p10 no equivale siempre a RCIU: el Doppler y la velocidad de crecimiento separan al feto PEG sano de la insuficiencia placentaria.",
                    "El IP umbilical recién se altera al perder cerca del 30 % de vellosidades terciarias; la diástole ausente traduce daño del 50–70 %.",
                    "En RCIU tardía (>=32 semanas), la arteria umbilical suele ser normal: la razón cerebroplacentaria (IP ACM / IP AU <p5) es tu mejor radar.",
                    "La onda a ausente o reversa en el ductus venoso traduce aumento de presión auricular derecha y acidosis fetal inminente.",
                    "El estudio STRIDER descartó el sildenafilo por daño neonatal; la única prevención demostrada en alto riesgo es AAS 150 mg/noche desde semana 12 a 36 (GPC-IMSS-028-22).",
                    "Las biometrías seriadas deben espaciarse al menos dos a tres semanas, mientras que el Doppler se ajusta según estadio desde cada dos semanas hasta diario.",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al segundo tema del bloque: restricción del crecimiento intrauterino y Doppler fetoplacentario. Aquí aprenderás a separar al feto constitucionalmente pequeño de la verdadera insuficiencia placentaria y a leer la secuencia hemodinámica que marca el momento seguro de nacer.",
                "puentes": [
                    "Comencemos por la distinción clínica entre PEG y RCIU, tanto temprana como tardía, bajo los criterios ISUOG y ACOG.",
                    "Ahora revisemos las causas placentarias, genéticas e infecciosas y qué medidas preventivas realmente tienen respaldo.",
                    "Entremos a la técnica e interpretación de las arterias umbilical y uterina, evitando errores técnicos como un filtro de pared alto.",
                    "Pasemos a la arteria cerebral media y la razón cerebroplacentaria, indispensables cuando la arteria umbilical todavía luce normal.",
                    "Revisemos el compartimento venoso fetal: ductus venoso, onda a y la enseñanza práctica del ensayo TRUFFLE.",
                    "Cerremos integrando la estadificación de Barcelona para decidir frecuencia de seguimiento, preparación y momento exacto del parto.",
                ],
                "cierre": "Recuerda la secuencia de adaptación fetal: primero sube la resistencia umbilical, luego cae la cerebral media con RCP alterada y al final se invierte la onda a del ductus venoso. Interrumpir en el punto exacto salva vidas.",
            },
            "tarjetas": [
                card("¿Qué diferencia esencial separa a un feto PEG sano de una verdadera restricción del crecimiento intrauterino (RCIU)?", "El feto PEG tiene PFE/CA <p10 con Doppler y velocidad de crecimiento normales (variante constitucional); la RCIU implica falla para alcanzar el potencial genético por patología placentaria, fetal o infecciosa."),
                card("Según consenso Delphi/ISUOG 2020, ¿qué criterios aislados definen RCIU temprana (<32 semanas) sin requerir combinación adicional?", "PFE o CA menor al percentil 3, o presencia de flujo diastólico ausente/reverso en la arteria umbilical."),
                card("¿Qué porcentaje aproximado del lecho velloso placentario debe obliterarse para producir IP umbilical >p95 frente a flujo diastólico ausente?", "Cerca del 30 % para elevar el IP por encima del percentil 95, y entre 50 y 70 % para provocar flujo diastólico ausente."),
                card("¿Qué error técnico en el ajuste del ecógrafo puede simular falsamente un flujo diastólico ausente en arteria umbilical?", "Un filtro de pared (wall filter) ajustado demasiado alto, que borra las velocidades diastólicas bajas reales; además de medir durante respiración fetal o ángulo >30°."),
                card("¿Cómo se calcula la razón cerebroplacentaria (RCP) y qué indica un valor <p5 o <1.0?", "Se calcula como IP de ACM dividido entre IP de arteria umbilical; un valor <p5 o <1.0 traduce redistribución hemodinámica cerebral incluso con arteria umbilical normal en RCIU tardía."),
                card("¿Por qué no debe ejercerse presión excesiva con la sonda abdominal al medir el Doppler de la arteria cerebral media?", "Porque la compresión de la calota fetal eleva artificialmente la resistencia vascular cerebral y puede enmascarar una vasodilatación real (efecto preservador cerebral)."),
                card("¿Qué fenómeno fisiopatológico expresa la inversión o ausencia de la onda a en el ductus venoso fetal?", "Fallo en la distensibilidad miocárdica y aumento de la presión auricular derecha por hipoxia grave, anunciando acidosis metabólica y muerte fetal inminente."),
                card("Según la estadificación clínica de Barcelona (Gratacos), ¿en qué semanas aproximadas se indica nacimiento para los estadios I, II, III y IV?", "Estadio I alrededor de 37 sem; estadio II (FDA AU) ~34 sem; estadio III (FDR AU o IP DV >p95) ~30 sem; estadio IV (onda a DV alterada o CTG patológica) nacimiento inmediato."),
                card("Según ACOG/SMFM (PB 227), ¿qué ventana de parto se sugiere para un feto con PFE p3–p9 y Doppler normal frente a FDA en arteria umbilical?", "PFE p3–p9 con Doppler normal: 38+0 a 39+0 semanas; FDA en arteria umbilical: 33+0 a 34+0 semanas (y FDR: 30+0 a 32+0 semanas)."),
                card("¿Qué demostró el ensayo clínico STRIDER respecto al uso de sildenafilo para tratar la RCIU temprana grave?", "No prolongó el embarazo ni mejoró resultados perinatales y se asoció a mayor mortalidad neonatal por hipertensión pulmonar persistente, por lo que está contraindicado."),
                card("¿Cuál es la única pauta farmacológica preventiva primaria de RCIU placentaria y preeclampsia en pacientes de alto riesgo según GPC-IMSS-028-22?", "Ácido acetilsalicílico 150 mg cada noche desde la semana 12 (antes de la 16) hasta la semana 36 (ACOG/USPSTF indican 81 mg/día)."),
                card("¿Cuál es el intervalo mínimo recomendado entre biometrías seriadas para evaluar velocidad real de crecimiento fetal?", "Al menos dos a tres semanas (ideal tres semanas); medir antes produce errores altos por la variabilidad propia del método Hadlock."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una gestante de 35+0 semanas acude a control con PFE en percentil 7, IP de arteria umbilical en percentil 70 (normal) e IP de arteria cerebral media en percentil 3. ¿Cómo se clasifica y qué parámetro confirma redistribución?",
                    [
                        ("RCIU tardía probable con redistribución cerebral evidenciada por una razón cerebroplacentaria (RCP) baja (<p5)", True, "Exacto: en RCIU tardía la AU suele mantenerse normal y la RCP (IP ACM / IP AU) detecta la hipoxia adaptativa precoz."),
                        ("Feto PEG constitucionalmente sano que no requiere vigilancia adicional hasta las 41 semanas", False, "La caída marcada del IP de ACM refleja vasodilatación cerebral compensatoria, incompatible con un feto PEG sano."),
                        ("Fallo cardíaco terminal estadio IV por inversión del ductus venoso", False, "La ACM vasodilatada sola corresponde a estadio I, no a descompensación venosa estadio IV."),
                        ("Error técnico obligado porque la ACM nunca baja antes de que la AU se ausente", False, "En RCIU tardía la caída del IP cerebral precede frecuentemente a la alteración manifiesta del IP umbilical."),
                    ],
                ),
                preg(
                    2,
                    "¿Qué porcentaje de obliteración vascular del árbol velloso placentario se correlaciona aproximadamente con la aparición de flujo diastólico ausente (FDA) en la arteria umbilical?",
                    [
                        ("5 a 10 %", False, "Una afectación tan leve no altera todavía la impedancia umbilical macroscópica."),
                        ("15 a 20 %", False, "La resistencia suele permanecer en rangos normales en este nivel."),
                        ("50 a 70 %", True, "Correcto: cerca de 30 % eleva el IP >p95 y 50–70 % produce flujo diastólico ausente."),
                        ("100 % absoluto incompatible con vida inmediata", False, "Aunque muy grave, aún existe flujo sistólico suficiente para permitir vigilancia breve y maduración pulmonar."),
                    ],
                ),
                preg(
                    3,
                    "Al realizar el Doppler de una gestación de 30+0 semanas con RCIU severa encuentras onda a ausente persistente en el ductus venoso y variabilidad ausente con desaceleraciones tardías. ¿Cuál es la conducta correcta?",
                    [
                        ("Indicar sildenafilo oral y repetir control ambulatorio en dos semanas", False, "El sildenafilo está contraindicado (STRIDER) y la onda a ausente requiere nacimiento inmediato."),
                        ("Esperar hasta las 34+0 semanas para completar crecimiento fetal", False, "Esperar cuatro semanas en estadio IV conduce casi inevitablemente a óbito fetal."),
                        ("Programar inducción vaginal con misoprostol a dosis altas", False, "Un feto en estadio IV no tolera las contracciones del trabajo de parto; la vía indicada es cesárea."),
                        ("Clasificar como estadio IV, preparar equipo neonatal y realizar nacimiento inmediato por cesárea", True, "Exacto: la ausencia o reversión de la onda a del DV más CTG patológica traduce acidosis metabólica inminente."),
                    ],
                ),
                preg(
                    4,
                    "¿Qué parámetro técnico es indispensable verificar antes de validar un diagnóstico de flujo diastólico ausente en arteria umbilical?",
                    [
                        ("Utilizar un filtro de pared alto (>200 Hz) para limpiar toda señal lenta", False, "Un filtro alto borra precisamente la diástole baja real generando un falso positivo."),
                        ("Asegurar filtro de pared bajo, ausencia de respiración fetal, asa libre y ángulo <30°", True, "Correcto: esos requisitos evitan artefactos respiratorios y pérdida falsa de señal diastólica."),
                        ("Medir exclusivamente mientras el feto tiene hipo continuo", False, "Los movimientos respiratorios e hipo alteran severamente el contorno espectral."),
                        ("Ejercer fuerte compresión con la sonda para estabilizar el cordón", False, "Comprimir el cordón altera mecánicamente la hemodinamia umbilical."),
                    ],
                ),
                preg(
                    5,
                    "Una paciente de 33+4 semanas con RCIU presenta flujo diastólico ausente (FDA) persistente en arteria umbilical, ductus venoso normal y registro cardiotocográfico reactivo. Según ACOG/SMFM (PB 227) y Barcelona, ¿cuándo se planea habitualmente el nacimiento?",
                    [
                        ("Entre las 33+0 y 34+0 semanas tras esquema de esteroides antenatales", True, "Exacto: el estadio II (FDA en AU) equilibra riesgo de prematuridad frente a óbito fetal con parto programado hacia las 33–34 semanas."),
                        ("A las 28 semanas aunque todavía no las tenga", False, "Carece de sentido clínico y ya se superó esa edad."),
                        ("Hasta las 41+0 semanas esperando trabajo de parto espontáneo", False, "Excede gravemente el margen seguro con diástole ausente."),
                        ("De inmediato hoy mismo aunque no tenga esteroides y sea estadio II estable", False, "Si DV y CTG son tranquilizadores y está en 33+4 sem, completar esteroides antes de nacer hacia 34 sem es óptimo."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál de las siguientes medidas ha demostrado eficacia para la prevención primaria de la RCIU mediada por placenta en pacientes con alto riesgo?",
                    [
                        ("Reposo absoluto en cama desde la semana 20", False, "No reduce RCIU y aumenta significativamente el riesgo de tromboembolismo venoso materno (SMFM Consult #50)."),
                        ("Oxigenoterapia nocturna domiciliaria desde el segundo trimestre", False, "Sin evidencia de mejora en perfusión placentaria ni peso fetal."),
                        ("Heparina de bajo peso molecular rutinaria aunque no exista síndrome antifosfolípido", False, "SMFM Consult #52 recomienda en contra de HBPM para prevención aislada de RCIU recurrente."),
                        ("Ácido acetilsalicílico 150 mg cada noche desde la semana 12 hasta la 36 (GPC-IMSS-028-22)", True, "Correcto: el AAS iniciado antes de la semana 16 reduce la preeclampsia y la RCIU placentaria en alto riesgo (ACOG/USPSTF indican 81 mg)."),
                    ],
                ),
                preg(
                    7,
                    "En una RCIU temprana iniciada a las 25+0 semanas asociada a ventriculomegalia leve y calcificaciones hepáticas ecogénicas, ¿qué estudio complementario cobra prioridad?",
                    [
                        ("Descartar únicamente diabetes gestacional mediante curva oral", False, "La diabetes suele causar macrosomía, no RCIU temprana con calcificaciones."),
                        ("Evaluación estructural detallada, oferta de amniocentesis con microarreglo cromosómico y tamizaje infeccioso (p. ej. citomegalovirus)", True, "Correcto: las calcificaciones y el inicio precoz con anomalías obligan a excluir etiología cromosómica e infección congénita."),
                        ("Iniciar tocolíticos profilácticos hasta las 32 semanas", False, "No existe indicación de tocólisis sin contracciones ni labor pretérmino."),
                        ("Suspender toda vigilancia ecográfica hasta el nacimiento", False, "Inapropiado ante sospecha de infección congénita o anomalía genética."),
                    ],
                ),
                preg(
                    8,
                    "Según el ensayo multicéntrico TRUFFLE en RCIU temprana (26–32 semanas), ¿qué estrategia optimizó la sobrevida libre de discapacidad neurodesarrollativa a dos años?",
                    [
                        ("Interrumpir en cuanto el IP de arteria umbilical rebasaba el percentil 95", False, "Adelanta demasiado el nacimiento aumentando secuelas graves de prematuridad."),
                        ("Esperar siempre hasta las 37 semanas independientemente del Doppler", False, "Multiplica de manera inaceptable la tasa de muerte intrauterina."),
                        ("Guiar la interrupción combinando cambios tardíos del ductus venoso junto con límites de seguridad en cardiotocografía computarizada", True, "Correcto: TRUFFLE demostró mejor pronóstico neurológico combinando ductus venoso y CTG computarizada frente a CTG basal temprana aislada."),
                        ("Realizar únicamente perfil biofísico una vez por mes", False, "Intervalo insuficiente en RCIU temprana con riesgo de deterioro rápido."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Seguimiento hemodinámico de una RCIU temprana",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una primigesta de 28+0 semanas con PFE en percentil 2 (CA <p3), arterias uterinas con IP medio >p95 y arteria umbilical con IP >p95 pero con flujo diastólico aún presente; RCP <p5 y ductus venoso normal. ¿Cómo la clasificas?",
                        "opciones": [
                            {"t": "Feto PEG sano porque aún existe flujo diastólico en la arteria umbilical", "ok": False, "ir": "n1", "fb": "Tiene PFE <p3, IP AU >p95, IP uterino >p95 y RCP <p5: cumple todos los criterios de RCIU temprana."},
                            {"t": "RCIU temprana estadio I (insuficiencia placentaria leve) con vigilancia seriada y descartar etiología cromosómica o infecciosa según anatomía", "ok": True, "ir": "n2", "fb": "Clasificación precisa: integras biometría y Doppler correctamente y valoras causas no placentarias."},
                            {"t": "Estadio IV que requiere cesárea de urgencia hoy mismo", "ok": False, "ir": "n1", "fb": "Con diástole presente en AU y DV normal, interrumpir hoy causaría prematurez extrema innecesaria."},
                        ],
                    },
                    "n2": {
                        "texto": "Dos semanas después (30+0 semanas) acude a control y documentas flujo diastólico reverso persistente en arteria umbilical e IP de ductus venoso en p97 con onda a positiva y CTG sin desaceleraciones. ¿Cuál es la conducta correcta?",
                        "opciones": [
                            {"t": "Dar cita ambulatoria en dos semanas e indicar reposo en cama y sildenafilo", "ok": False, "ir": "n2", "fb": "Error crítico: el estadio III exige hospitalización y vigilancia estrecha; el sildenafilo está contraindicado."},
                            {"t": "Hospitalizar como estadio III, administrar betametasona 12 mg IM c/24 h × 2, vigilar DV/CTG cada 24–48 h y planear nacimiento con MgSO4 si <32 sem", "ok": True, "ir": "n3", "fb": "Excelente decisión: anticipas acidosis progresiva, maduras pulmón y preparas neuroprotección fetal."},
                            {"t": "Inducir trabajo de parto vaginal con prostaglandinas en ese instante", "ok": False, "ir": "n2", "fb": "Un feto con flujo diastólico reverso tolera pésimamente la hipoxia de contracciones sostenidas."},
                        ],
                    },
                    "n3": {
                        "texto": "Al día siguiente (30+1 semanas), tras completar la segunda dosis de betametasona, el ductus venoso muestra onda a ausente persistente y variabilidad mínima. ¿Qué decisión final adoptas?",
                        "opciones": [
                            {"t": "Mantener conducta expectante siete días más para alcanzar 31 semanas", "ok": False, "ir": "n3", "fb": "Prolongar un estadio IV con onda a ausente eleva drásticamente el riesgo de óbito fetal."},
                            {"t": "Progresión a estadio IV: administrar impregnación de MgSO4 (vigilando función renal) e interrupción inmediata por cesárea con equipo neonatal presente", "ok": True, "ir": "fin", "fb": "Impecable: actuaste en el momento exacto de descompensación venosa maximizando la supervivencia intacta."},
                            {"t": "Suspender vigilancia Doppler y repetir solo biometría en tres semanas", "ok": False, "ir": "n3", "fb": "Inaceptable ante acidosis metabólica fetal inminente."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la secuencia hemodinámica de RCIU temprana desde estadio I hasta estadio IV, aplicando los criterios ISUOG/Barcelona, ACOG/SMFM y TRUFFLE con preparación segura para el nacimiento.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Practice Bulletin No. 227 — Fetal Growth Restriction", "anio": 2021, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2021/02/fetal-growth-restriction"},
                {"nombre": "ISUOG Practice Guidelines — Diagnosis and Management of SGA and Fetal Growth Restriction", "anio": 2020, "url": "https://doi.org/10.1002/uog.22134"},
                {"nombre": "SMFM Consult Series #52 — Diagnosis and Management of Fetal Growth Restriction", "anio": 2020, "url": "https://www.smfm.org/publications"},
                {"nombre": "RCOG Green-top Guideline No. 31 — Small-for-Gestational-Age Fetus, Investigation and Management", "anio": 2024, "url": "https://www.rcog.org.uk/guidance/browse-all-guidance/green-top-guidelines/small-for-gestational-age-fetus-investigation-and-management-green-top-guideline-no-31/"},
                {"nombre": "ISUOG Clinical Resources — Doppler and Fetal Growth Guidelines", "anio": 2024, "url": "https://www.isuog.org/clinical-resources/isuog-guidelines.html"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b2-hemorragia-segunda-mitad",
            "numero": 3,
            "anio": "R2",
            "bloque": 2,
            "titulo": "Hemorragia de la segunda mitad del embarazo",
            "subtitulo": "Evaluación inicial sin tacto vaginal, placenta previa e inserción baja, desprendimiento prematuro de placenta normoinserta (DPPNI), vasa previa, ruptura uterina, reanimación hemostática y criterio OMS/FIGO/ICM 2025",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo diagnóstico y de reanimación en sangrado obstétrico >20 semanas: estabilización ABC sin tacto vaginal, placenta previa vs espectro acreta, DPPNI y CID, vasa previa, ruptura uterina y protocolo de transfusión masiva con criterios HPP 2025",
            "preguntaInicial": "Ingresa a urgencias una gestante de 33+2 semanas con sangrado transvaginal activo, palidez, frecuencia cardíaca de 122 lpm y presión arterial de 88/54 mmHg; ¿qué exploración está estrictamente prohibida antes del ultrasonido, qué datos clínicos y ecográficos diferencian previa, DPPNI, vasa previa y ruptura uterina, y qué metas hemostáticas aplicas durante la reanimación?",
            "resumen": {
                "intro": "La hemorragia obstétrica de la segunda mitad del embarazo (>20 semanas) constituye una emergencia vital donde minutos separan la recuperación materna y fetal del choque irreversible y la muerte. Las cuatro causas mayores —placenta previa, desprendimiento prematuro de placenta normoinserta (DPPNI), vasa previa y ruptura uterina— comparten la necesidad inmediata de estabilización hemodinámica y prohíben maniobras a ciegas como el tacto vaginal prematuro. El residente de segundo año debe reconocer sus firmas clínicas, anticipar coagulopatía y ejecutar con precisión la reanimación hemostática moderna.",
                "secciones": [
                    {
                        "titulo": "Enfoque inicial en urgencias: estabilización materna antes del tacto vaginal",
                        "rotulos": [
                            "Regla de oro: prohibido el tacto digital",
                            "Estabilización ABC y accesos venosos",
                            "Estudios críticos y fibrinógeno",
                            "Índice de choque y monitoreo fetal",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b2-svg-hemorragia-2mitad",
                            "Mapa comparativo de las cuatro causas mayores de hemorragia obstétrica de la segunda mitad: placenta previa, DPPNI, vasa previa y ruptura uterina.",
                        ),
                        "puntos": [
                            "En toda paciente con sangrado vaginal después de las 20 semanas queda absolutamente prohibido practicar tacto digital vaginal hasta que un ultrasonido confirme con certeza la ausencia de placenta previa y vasa previa. Una palpación inadvertida sobre el tejido placentario o un vaso fetal aberrante desencadena hemorragia torrencial materna o exsanguinación fetal en segundos; la especuloscopía estéril cuidadosa solo se realiza cuando la ecografía ya descartó inserción placentaria baja o previa.",
                            "La prioridad simultánea es el ABC: asegurar vía aérea permeable, oxígeno suplementario para sostener saturación materna, lateralización uterina izquierda para descomprimir la vena cava inferior, colocación de dos catéteres venosos periféricos gruesos (14 a 16 G) e inicio inmediato de cristaloide balanceado isotónico en bolos vigilados evitando sobrecarga. Se instala sonda urinaria para cuantificar diuresis horaria (meta >=0.5 mL/kg/h) y se activa Código Mater si existe compromiso hemodinámico o sangrado activo persistente.",
                            "Al momento de canalizar se toman biometría hemática, grupo sanguíneo y factor Rh, pruebas cruzadas (reservar paquetes globulares según gravedad y escenario quirúrgico), tiempos de coagulación, fibrinógeno sérico, ácido láctico y química renal basales. El fibrinógeno normal en tercer trimestre oscila entre 400 y 600 mg/dL, de modo que un valor <200 mg/dL predice hemorragia grave y coagulopatía progresiva con extraordinaria sensibilidad clínica.",
                            "El índice de choque obstétrico (frecuencia cardíaca dividida entre presión sistólica) suele ubicarse entre 0.7 y 0.9 en embarazo normal; >=0.9 alerta hipovolemia oculta y >=1.4 avisa riesgo elevado de transfusión masiva (la tabla clínica de signos vitales y estado mental siempre manda sobre el índice aislado). Simultáneamente se instala cardiotocografía continua porque el trazado fetal actúa como excelente barómetro temprano de perfusión útero-placentaria.",
                        ],
                    },
                    {
                        "titulo": "Placenta previa y placenta de inserción baja: diagnóstico, espectro acreta y parto",
                        "rotulos": [
                            "Nomenclatura vigente y clínica típica",
                            "Riesgo de espectro de acreción placentaria",
                            "Manejo expectante frente a interrupción",
                            "Momento óptimo de cesárea programada",
                        ],
                        "puntos": [
                            "La terminología vigente sustituyó los términos marginal y parcial por dos categorías precisas medidas por ultrasonido transvaginal: placenta previa cuando el tejido cubre el orificio cervical interno (OCI), y placenta de inserción baja cuando el borde placentario queda a menos de 20 mm sin cubrirlo. Su presentación clásica es sangrado rojo brillante, indoloro, de inicio súbito, con útero blando y feto inicialmente estable.",
                            "Todo caso de placenta previa o inserción baja anterior sobre una cicatriz uterina obliga a investigar espectro de acreción placentaria (PAS): el riesgo ronda 3 % sin cesáreas previas, pero asciende a 11 % con una, 40 % con dos y supera 60 % con tres cesáreas previas. Signos de alarma incluyen pérdida de zona clara retroplacentaria, lagunas en «queso suizo» y vasos en puente hacia vejiga.",
                            "En gestante hemodinámicamente estable cuyo sangrado remite y edad gestacional <34+0 semanas, se opta por manejo expectante hospitalario o ambulatorio muy seleccionado: corticosteroides antenatales, corrección de anemia, evitación de coito e inmunoglobulina anti-D si es Rh negativa. Si el sangrado es persistente, recurrente grave o hay inestabilidad materna o fetal, se realiza cesárea urgente sin demora.",
                            "En placenta previa no complicada se programa cesárea entre las 36+0 y 37+6 semanas (ACOG/SMFM) sin esperar inicio de trabajo de parto, asegurando reserva de hemoderivados, consentimiento informado sobre riesgo de histerectomía y quirófano preparado. Si coexiste sospecha de espectro acreta, la intervención se programa entre 34+0 y 35+6 semanas en centro de tercer nivel con equipo multidisciplinario entrenado en cesárea-histerectomía en bloque, urología, anestesiología obstétrica y banco de sangre.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 34+2 semanas con antecedente de dos cesáreas previas presenta placenta previa anterior con lagunas en «queso suizo» y pérdida de zona clara retroplacentaria, sin sangrado actual. ¿Por qué no debes intentar desprender la placenta manualmente durante la cesárea?",
                            "respuesta": "Ante alta sospecha de espectro de acreción placentaria (riesgo ~40 % con dos cesáreas previas), la extracción forzada desencadena hemorragia torrencial incoercible; se programa cesárea-histerectomía en bloque entre 34+0 y 35+6 semanas dejando la placenta in situ con equipo multidisciplinario.",
                        },
                    },
                    {
                        "titulo": "Desprendimiento prematuro de placenta normoinserta (DPPNI): grados, CID y manejo",
                        "rotulos": [
                            "Cuadro clínico y hemorragia oculta",
                            "Factores de riesgo y grados de Sher",
                            "Complicaciones: Couvelaire y CID",
                            "Conducta obstétrica según vitalidad fetal",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Reconocimiento precoz de choque hipovolémico oculto en DPPNI (hasta 20 % sin sangrado visible) usando perfusión periférica, lactato, diuresis e índice de choque obstétrico.",
                        ),
                        "puntos": [
                            "El DPPNI es la separación prematura total o parcial de una placenta normalmente insertada después de las 20 semanas. A diferencia de la previa, cursa con sangrado oscuro o escaso, dolor abdominal intenso y constante, hipertonía o tetania uterina («útero en tabla»), taquisistolia y compromiso fetal temprano. Hasta 20 % son desprendimientos ocultos retroplacentarios, donde el choque es desproporcionado al sangrado externo.",
                            "Sus principales factores son hipertensión crónica o preeclampsia, trauma abdominal cerrado, tabaquismo, consumo de cocaína, RPM prolongada, descompresión rápida por polihidramnios o parto del primer gemelo, y antecedente de DPPNI previo (recurrencia ~10 %). La clasificación de Sher divide en grado I (leve, diagnóstico retrospectivo), grado II (feto vivo con sufrimiento/hipertonía) y grado III (óbito fetal, IIIa sin CID y IIIb con CID).",
                            "Las complicaciones mayores incluyen extravasación hemática miometrial que ocasiona atonía grave (útero de Couvelaire), lesión renal aguda, síndrome de Sheehan y coagulación intravascular diseminada (CID) por liberación de tromboplastina tisular. El diagnóstico sigue siendo clínico: un ultrasonido negativo nunca excluye DPPNI porque el coágulo retroplacentario reciente puede resultar isoecoico con la placenta.",
                            "En DPPNI con feto vivo y comprometido o madre inestable se ejecuta cesárea inmediata con reposición simultánea de sangre y fibrinógeno. Si el feto ha fallecido (grado III) y la madre se encuentra estable y reanimable, suele preferirse parto vaginal supervisado con amniotomía y control riguroso de CID, reservando cesárea si existe hemorragia incontrolable, mala presentación o cicatriz uterina contraindicada.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 34 semanas con preeclampsia grave y accidente automovilístico presenta dolor intenso, útero leñoso, escaso manchado oscuro y frecuencia cardíaca de 128 lpm con bradicardia fetal de 75 lpm. El ultrasonido rápido no muestra hematoma claro. ¿Cuál es el diagnóstico y conducta?",
                            "respuesta": "DPPNI grave (grado II). El diagnóstico es clínico y el ultrasonido normal no lo excluye; activar Código Mater, doble vía gruesa, laboratorios con fibrinógeno, reserva de hemoderivados y cesárea inmediata sin retrasos.",
                        },
                    },
                    {
                        "titulo": "Vasa previa: cribado Doppler, presentación aguda y cesárea programada",
                        "rotulos": [
                            "Anatomía y clasificación (tipos I–III)",
                            "Tríada catastrófica y mortalidad",
                            "Diagnóstico prenatal transvaginal",
                            "Hospitalización y cesárea preventiva",
                        ],
                        "puntos": [
                            "La vasa previa consiste en la presencia de vasos sanguíneos fetales desprotegidos por gelatina de Wharton que discurren a través de las membranas sobre el OCI o a menos de 2 cm de él. Se clasifica en tipo I (asociada a inserción velamentosa del cordón), tipo II (vasos que conectan placenta principal con lóbulo succenturiado o bilobulado) y tipo III (vaso aberrante que recorre las membranas).",
                            "Su tríada clínica clásica es ruptura espontánea o artificial de membranas seguida de sangrado vaginal indoloro y bradicardia fetal grave o patrón sinusoidal súbito. Dado que la sangre proviene exclusivamente de la circulación fetal (volumen total ~80–100 mL/kg), una pérdida mínima exsanguina al feto en minutos, generando mortalidad de 56 a 95 % cuando no existe diagnóstico prenatal.",
                            "La detección prenatal mediante ultrasonido transvaginal con Doppler color en pacientes de riesgo (inserción velamentosa, placenta de baja inserción resuelta en segundo trimestre, lóbulo succenturiado, embarazo múltiple o fertilización in vitro) eleva la supervivencia neonatal por encima del 97 %. Nunca debe retrasarse una cesárea de urgencia por intentar pruebas académicas como Apt o Ogita.",
                            "Una vez confirmada la vasa previa (SMFM Consult #37), se indica vigilancia seriada, corticosteroides antenatales entre 28 y 32 semanas, consideración de ingreso hospitalario entre 30 y 34 semanas (según longitud cervical y sangrado) y cesárea programada electiva entre las 34+0 y 37+0 semanas antes del inicio del trabajo de parto, con equipo neonatal preparado para transfusión de emergencia.",
                        ],
                    },
                    {
                        "titulo": "Ruptura uterina: factores de riesgo, signos de alarma y rescate quirúrgico",
                        "rotulos": [
                            "Ruptura completa frente a dehiscencia",
                            "Riesgo según cicatriz y uterotónicos",
                            "Signos de alarma intraparto",
                            "Rescate quirúrgico y pronóstico futuro",
                        ],
                        "puntos": [
                            "La ruptura uterina completa implica solución de continuidad de todo el espesor miometrial incluida la serosa visceral, con expulsión parcial o total del feto o placenta a la cavidad abdominal. Se diferencia de la dehiscencia uterina asintomática («ventana uterina»), donde la serosa permanece intacta, el sangrado suele ser mínimo y rara vez compromete agudamente al binomio.",
                            "El factor de riesgo dominante es una cicatriz uterina previa: cerca de 0.5 a 0.9 % en cesárea segmentaria transversal baja única, pero se dispara a 4 a 9 % tras incisión clásica, corporal en T invertida o miomectomía con entrada amplia a cavidad. El uso de prostaglandinas (especialmente misoprostol) para inducción en cicatriz previa está contraindicado (ACOG PB 184), al igual que la maniobra de Kristeller.",
                            "El signo más frecuente y temprano de ruptura uterina intraparto es la aparición súbita de anomalías graves del trazado fetal (desaceleraciones variables profundas, prolongadas o bradicardia sostenida). Se agregan dolor suprapúbico en «puñalada» persistente entre contracciones (que puede enmascararse con analgesia epidural), cese súbito de la actividad uterina, pérdida de estación fetal («ascenso»), palpación fácil de partes fetales y choque materno.",
                            "Ante sospecha clínica se suspende inmediatamente cualquier infusión de oxitocina, se activa Código Mater, se avisa a anestesiología y pediatría y se procede a laparotomía exploradora de urgencia. Tras extraer al recién nacido, la reparación uterina en capas se valora si la lesión es limitada y la paciente desea fertilidad futura; en desgarros extensos hacia vasos uterinos o inestabilidad incontrolable procede histerectomía obstétrica.",
                        ],
                    },
                    {
                        "titulo": "Reanimación hemostática, criterio OMS/FIGO/ICM 2025 de HPP y profilaxis Rh",
                        "rotulos": [
                            "Criterio HPP OMS/FIGO/ICM 2025",
                            "Oxitocina lenta y ácido tranexámico",
                            "Transfusión masiva y metas de coagulación",
                            "Profilaxis anti-D en pacientes Rh negativas",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-transfusion-trali-paliativos",
                            "Protocolo de transfusión masiva equilibrada (1:1:1), reposición temprana de fibrinógeno y prevención de complicaciones transfusionales como TRALI y TACO.",
                        ),
                        "puntos": [
                            "Las cuatro causas de hemorragia de la segunda mitad conllevan riesgo altísimo de hemorragia posparto (HPP). Bajo el criterio consolidado OMS/FIGO/ICM 2025, toda pérdida >=300 mL acompañada de signos de inestabilidad hemodinámica (hipovolemia) o >=500 mL en las primeras 24 horas activa inmediatamente el paquete terapéutico sin aguardar pérdidas de 1,000 mL.",
                            "Como uterotónico de primera línea se administra oxitocina 20 a 40 UI diluidas en 1,000 mL de solución cristaloide en infusión IV lenta (nunca en bolo IV rápido por hipotensión grave y colapso). De forma simultánea se añade ácido tranexámico 1 g IV en 10 minutos dentro de las primeras tres horas del sangrado (ensayo WOMAN; repetible 1 g si persiste >30 minutos o recurre <24 horas).",
                            "Ante sangrado masivo o persistente se activa transfusión balanceada (concentrados eritrocitarios, plasma fresco congelado y plaquetas en proporción 1:1:1 o guiada por tromboelastografía). Se busca mantener fibrinógeno >200 mg/dL (crioprecipitado o concentrado de fibrinógeno), hemoglobina >=7–8 g/dL, plaquetas >50,000/mm³, calcio ionizado >1.0 mmol/L y normotermia >35–36 °C, vigilando siempre sobrecarga circulatoria (TACO) y lesión pulmonar (TRALI).",
                            "Toda gestante Rh negativa no sensibilizada que sufra sangrado significativo de la segunda mitad (previa, DPPNI, vasa previa o trauma) debe recibir 300 mcg IM de inmunoglobulina anti-D dentro de las primeras 72 horas. En sospecha de hemorragia fetomaterna extensa se solicita prueba de Kleihauer-Betke para calcular viales adicionales (300 mcg extra por cada 30 mL de sangre fetal total).",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Diagnóstico diferencial rápido de hemorragia >20 semanas",
                    "columnas": ["Entidad", "Sangrado y dolor", "Tono uterino / CTG", "Vía y momento de parto"],
                    "filas": [
                        ["Placenta previa", "Rojo brillante, indoloro", "Blando; CTG suele normal", "Cesárea 36+0–37+6 sem (si estable)"],
                        ["DPPNI", "Oscuro o 20 % oculto; dolor intenso", "Hipertonía «en tabla»; CTG alterada", "Cesárea urgente (feto vivo) / vaginal (óbito estable)"],
                        ["Vasa previa", "Indoloro tras RPM (sangre fetal)", "Blando; bradicardia/sinusoidal súbita", "Cesárea 34+0–37+0 sem (urgente si sangra)"],
                        ["Ruptura uterina", "Variable + dolor en puñalada", "Cese contracciones, ascenso; bradicardia", "Laparotomía inmediata"],
                    ],
                },
                "banderas_rojas": [
                    "Practicar tacto digital vaginal en sangrado >20 semanas antes de descartar placenta previa y vasa previa por ecografía.",
                    "Descartar DPPNI solo porque el ultrasonido abdominal no detecta hematoma retroplacentario visible.",
                    "Administrar oxitocina en bolo IV rápido o retrasar ácido tranexámico más allá de tres horas en hemorragia obstétrica activa.",
                    "Inducir con misoprostol a una paciente con cicatriz uterina previa de cesárea en tercer trimestre.",
                    "Subestimar un fibrinógeno <200 mg/dL en embarazo: en tercer trimestre ya representa coagulopatía avanzada y consumo severo.",
                    "Retrasar una cesárea urgente en sospecha de vasa previa rota para realizar prueba de Apt o Ogita.",
                ],
                "perlas": [
                    "En sangrado de la segunda mitad: estabiliza primero (ABC, dos vías 14–16 G, fibrinógeno y cruzadas) y prohíbe el tacto vaginal hasta ver la placenta.",
                    "Una cesárea previa más placenta previa anterior eleva drásticamente el riesgo de espectro acreta (11 % con 1, 40 % con 2, >60 % con 3 cesáreas).",
                    "Hasta 20 % de los DPPNI son ocultos: un choque desproporcionado con útero leñoso y fibrinógeno <200 mg/dL obliga a actuar de inmediato.",
                    "El signo más frecuente de ruptura uterina intraparto es la bradicardia fetal súbita o desaceleraciones prolongadas graves, no siempre el dolor abdominal.",
                    "Criterio HPP OMS/FIGO/ICM 2025: >=300 mL con inestabilidad hemodinámica o >=500 mL en 24 horas activa el paquete de tratamiento.",
                    "La oxitocina siempre se administra diluida (20–40 UI en 1,000 mL de cristaloide en infusión IV lenta), acompañada de TXA 1 g IV en las primeras tres horas.",
                ],
            },
            "guion": {
                "entrada": "Llegamos al tema de mayor adrenalina de la guardia obstétrica: la hemorragia de la segunda mitad del embarazo. Ordenar las cuatro causas clásicas y aplicar la reanimación hemostática correcta desde el primer minuto salva dos vidas al mismo tiempo.",
                "puentes": [
                    "Empecemos fijando la regla innegociable del abordaje inicial: estabilizar antes del tacto y leer fibrinógeno e índice de choque.",
                    "Revisemos la placenta previa y la placenta de inserción baja, junto con la detección obligatoria del espectro de acreción placentaria.",
                    "Pasemos al desprendimiento placentario, sus formas ocultas, el riesgo temprano de coagulopatía y la diferencia entre feto vivo y óbito.",
                    "Analicemos la vasa previa, por qué unos pocos mililitros resultan fatales y cómo el diagnóstico prenatal cambia todo el pronóstico.",
                    "Revisemos los signos tempranos de ruptura uterina intraparto y por qué el misoprostol está proscrito sobre cicatriz previa.",
                    "Cerremos integrando la transfusión masiva, el criterio HPP OMS/FIGO/ICM 2025, la oxitocina segura y la profilaxis Rh.",
                ],
                "cierre": "Recuerda siempre esta secuencia: ABC y vías gruesas, cero tacto digital a ciegas, identifica la firma clínica de las cuatro causas, corrige fibrinógeno mayor a 200 y activa el paquete HPP desde el primer signo de inestabilidad.",
            },
            "tarjetas": [
                card("¿Qué exploración clínica queda estrictamente prohibida en cualquier sangrado vaginal >20 semanas antes de realizar un ultrasonido?", "El tacto digital vaginal, porque puede lesionar directamente una placenta previa o vasos fetales en vasa previa provocando hemorragia masiva o exsanguinación fetal."),
                card("¿Cuál es la diferencia ecográfica actual entre placenta previa y placenta de inserción baja (sin usar «marginal» ni «parcial»)?", "Placenta previa cubre directamente el orificio cervical interno (OCI); inserción baja tiene su borde a menos de 20 mm del OCI sin cubrirlo."),
                card("¿Aproximadamente cuánto aumenta el riesgo de espectro de acreción placentaria (PAS) si coexiste placenta previa con 1, 2 o 3 cesáreas previas?", "Aproximadamente 11 % con una cesárea previa, 40 % con dos y alrededor de 61 % con tres cesáreas previas (frente a ~3 % sin cesáreas previas)."),
                card("¿Por qué un valor de fibrinógeno de 190 mg/dL en un sangrado obstétrico agudo se considera una alerta crítica de coagulopatía?", "Porque el fibrinógeno normal en tercer trimestre oscila entre 400 y 600 mg/dL; caer por debajo de 200 mg/dL predice hemorragia grave y coagulopatía de consumo."),
                card("¿Por qué un ultrasonido abdominal sin hematoma retroplacentario visible NO descarta un DPPNI clínico?", "Porque los coágulos retroplacentarios recientes pueden ser isoecoicos respecto a la placenta y hasta 20 % de los desprendimientos son ocultos; el diagnóstico es fundamentalmente clínico."),
                card("¿Qué diferencia la conducta obstétrica ante un DPPNI grado II (feto vivo) frente a grado III (óbito fetal con madre estable)?", "En grado II con feto comprometido se realiza cesárea urgente; en grado III con madre estable y control de CID suele preferirse parto vaginal supervisado con amniotomía."),
                card("¿Qué tríada clínica caracteriza la presentación aguda mortal de la vasa previa?", "Ruptura de membranas (espontánea o artificial), sangrado vaginal indoloro de origen fetal y bradicardia fetal súbita o trazado sinusoidal."),
                card("¿Cuál es el signo intraparto más frecuente de ruptura uterina en una paciente con cicatriz de cesárea previa?", "Las anomalías súbitas del trazado fetal (bradicardia prolongada o desaceleraciones variables graves); pueden acompañarse de dolor en puñalada, cese de contracciones y ascenso fetal."),
                card("Según el índice de choque obstétrico (FC / PAS), ¿qué valores indican alerta temprana y aviso de transfusión masiva?", "Normal 0.7–0.9; >=0.9 sugiere hipovolemia oculta; >=1.4 avisa alta probabilidad de requerir transfusión masiva (los signos clínicos siempre prevalecen)."),
                card("¿Cuál es la definición consolidada de hemorragia posparto (HPP) de OMS/FIGO/ICM 2025 para disparar el paquete terapéutico?", "Pérdida >=300 mL acompañada de signos de inestabilidad hemodinámica (hipovolemia), o >=500 mL de pérdida acumulada en las primeras 24 horas."),
                card("¿Cómo deben administrarse la oxitocina y el ácido tranexámico en hemorragia obstétrica activa?", "Oxitocina 20–40 UI en 1,000 mL de cristaloide en infusión IV lenta (nunca bolo rápido); TXA 1 g IV en 10 min dentro de las primeras tres horas (repetible 1 g si persiste)."),
                card("¿Qué dosis inicial de inmunoglobulina anti-D y qué estudio se indican en una gestante Rh negativa no sensibilizada con DPPNI o previa sangrante?", "300 mcg IM en las primeras 72 horas y prueba de Kleihauer-Betke para cuantificar hemorragia fetomaterna y calcular dosis adicionales (300 mcg extra por cada 30 mL de sangre fetal)."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una gestante de 32+4 semanas acude por sangrado vaginal rojo brillante de moderada cuantía, completamente indoloro. Se encuentra con útero blando, TA 106/68 mmHg, FC 98 lpm y FCF 144 lpm reactiva. No cuenta con ecografía reciente. ¿Cuál es la conducta inicial correcta?",
                    [
                        ("Instalar doble vía periférica, laboratorios con cruzadas y fibrinógeno, evitar tacto digital y realizar ultrasonido para localizar la placenta", True, "Exacto: priorizas estabilidad materna y confirmas ubicación placentaria antes de cualquier exploración cervical."),
                        ("Realizar tacto digital suave para verificar si existe dilatación y descartar trabajo de parto", False, "Absolutamente prohibido hasta descartar placenta previa por ultrasonido."),
                        ("Administrar misoprostol vaginal e inducir por tratarse de sangrado activo", False, "Si se trata de placenta previa, inducir parto provoca hemorragia catastrófica."),
                        ("Enviar a domicilio porque el feto tiene frecuencia cardíaca normal", False, "Todo sangrado de segundo o tercer trimestre exige diagnóstico etiológico hospitalario inmediato."),
                    ],
                ),
                preg(
                    2,
                    "Una paciente de 35+0 semanas con antecedente de dos cesáreas previas y ecografía actual con placenta previa anterior completa presenta múltiples lagunas vasculares en «queso suizo» y pérdida de la zona clara retroplacentaria. ¿Qué patología sospechas y cuál es la planeación correcta?",
                    [
                        ("Vasa previa tipo II que se resuelve con parto vaginal asistido", False, "Los hallazgos describen invasión miometrial placentaria, no vasos aberrantes sobre membranas."),
                        ("Espectro de acreción placentaria (riesgo ~40 % con dos cesáreas previas); planear cesárea-histerectomía multidisciplinaria hacia 34+0–35+6 sem", True, "Correcto: el riesgo de PAS se dispara con previa anterior y cicatrices; exige referencia y cirugía programada por equipo experto."),
                        ("Desprendimiento oculto que amerita parto vaginal inmediato con oxitocina", False, "Inapropiado y mortal en sospecha de acreta sobre placenta previa."),
                        ("Hallazgo benigno que permite esperar trabajo de parto espontáneo en semana 40", False, "Eleva enormemente el riesgo de hemorragia masiva de emergencia."),
                    ],
                ),
                preg(
                    3,
                    "Una mujer de 33+2 semanas con hipertensión crónica acude por dolor abdominal severo súbito y escaso sangrado oscuro. Presenta útero en tabla, TA 86/52 mmHg, FC 126 lpm, fibrinógeno de 145 mg/dL y bradicardia fetal de 78 lpm. ¿Qué diagnóstico explica mejor el cuadro?",
                    [
                        ("Placenta previa no complicada", False, "La previa es indolora, con útero blando y rara vez altera precozmente el tono ni el fibrinógeno."),
                        ("Vasa previa rota", False, "No causa hipertonía uterina dolorosa en tabla ni consumo materno rápido de fibrinógeno."),
                        ("Desprendimiento prematuro de placenta normoinserta (DPPNI) grado II con coagulopatía aguda", True, "Exacto: dolor, útero leñoso, compromiso fetal, choque desproporcionado e hipofibrinogenemia <200 mg/dL son la firma clásica de DPPNI grave."),
                        ("Amenaza de parto pretérmino idiopática", False, "Incompatible con choque, útero en tabla y fibrinógeno consumido."),
                    ],
                ),
                preg(
                    4,
                    "Durante una amniotomía artificial en una paciente de 38 semanas con dilatación de 4 cm ocurre sangrado rojo súbito sin dolor uterino ni hipertonía, seguido 90 segundos después de bradicardia fetal profunda de 60 lpm. ¿Cuál es la sospecha principal y conducta?",
                    [
                        ("Ruptura de vasa previa con exsanguinación fetal aguda; realizar cesárea de emergencia inmediata avisando al equipo neonatal para transfusión", True, "Correcto: la tríada amniotomía + sangrado indoloro + bradicardia súbita exige extracción fetal inmediata; nunca esperar pruebas de Apt."),
                        ("Desprendimiento placentario leve que requiere observación 30 minutos", False, "Una bradicardia profunda tras rotura artificial sugiere hemorragia fetal letal."),
                        ("Sangrado normal de dilatación cervical; esperar evolución espontánea", False, "El sangrado cervical normal nunca produce bradicardia aguda de 60 lpm."),
                        ("Tomar muestra para prueba de Apt y decidir cirugía en 45 minutos según resultado", False, "Retrasar 45 minutos produce muerte fetal o lesión cerebral grave irreversible."),
                    ],
                ),
                preg(
                    5,
                    "En una paciente con cesárea previa segmentaria en prueba de trabajo de parto con conducción de oxitocina, ¿cuál es el signo intraparto más frecuente de ruptura uterina?",
                    [
                        ("Fiebre materna mayor de 39 °C con escalofrío", False, "Sugiere triple I, no ruptura uterina."),
                        ("Hipertensión severa aislada con edema pulmonar", False, "Corresponde a preeclampsia con severidad."),
                        ("Aparición súbita de bradicardia fetal prolongada o desaceleraciones variables graves", True, "Exacto: el compromiso agudo del trazado fetal es el indicador más constante de ruptura uterina intraparto."),
                        ("Incremento progresivo y rítmico del descenso cefálico", False, "La ruptura provoca precisamente pérdida de estación (ascenso fetal), no descenso."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál de los siguientes agentes está CONTRAINDICADO para la inducción del trabajo de parto en tercer trimestre en una paciente con antecedente de cesárea previa?",
                    [
                        ("Balón intracervical mecánico de Foley", False, "Los métodos mecánicos son seguros y se recomiendan sobre prostaglandinas en cicatriz previa."),
                        ("Amniotomía controlada cuando el Bishop es favorable", False, "No aumenta por sí sola el riesgo de dehiscencia de cicatriz."),
                        ("Oxitocina en infusión titulada con vigilancia estricta cuando existe indicación obstétrica", False, "La oxitocina puede usarse con precaución y monitoreo continuo en cesárea transversal previa única."),
                        ("Misoprostol vaginal u oral", True, "Correcto: el misoprostol eleva drásticamente la incidencia de ruptura uterina sobre cicatriz previa y está contraindicado (ACOG PB 184)."),
                    ],
                ),
                preg(
                    7,
                    "Tras una cesárea por DPPNI la paciente presenta pérdida cuantificada de 400 mL en los primeros 30 minutos acompañada de taquicardia de 118 lpm, palidez y TA 88/54 mmHg. ¿Qué criterio OMS/FIGO/ICM 2025 aplica y cómo indicas la oxitocina y el TXA?",
                    [
                        ("Aún no es HPP porque no supera 1,000 mL; vigilar sin uterotónicos extra", False, "El criterio OMS/FIGO/ICM 2025 dispara paquete desde >=300 mL con signos de inestabilidad o >=500 mL."),
                        ("Cumple criterio de HPP (>=300 mL con inestabilidad); administrar oxitocina 20–40 UI en 1,000 mL de cristaloide IV lenta y TXA 1 g IV en 10 min", True, "Correcto: evita bolo rápido de oxitocina y administra ácido tranexámico temprano (<3 horas)."),
                        ("Aplicar oxitocina 40 UI en bolo IV directo en cinco segundos para frenar rápido", False, "Los bolos rápidos de oxitocina inducen hipotensión severa, arritmias e isquemia coronaria."),
                        ("Diferir el ácido tranexámico hasta cumplir 6 horas de sangrado continuo", False, "Su mayor beneficio ocurre dentro de las primeras 3 horas (estudio WOMAN)."),
                    ],
                ),
                preg(
                    8,
                    "Durante la reanimación masiva de un DPPNI con coagulopatía intravascular diseminada, ¿cuál es el objetivo mínimo de fibrinógeno sérico que debe alcanzarse y con qué hemoderivado se corrige preferentemente?",
                    [
                        ("Mantener fibrinógeno >80 mg/dL únicamente con solución salina al 0.9 %", False, "Los cristaloides diluyen factores de coagulación y 80 mg/dL es gravemente insuficiente."),
                        ("Mantener fibrinógeno >100 mg/dL administrando concentrados plaquetarios", False, "Las plaquetas no aportan fibrinógeno en cantidades terapéuticas."),
                        ("Mantener fibrinógeno >50 mg/dL suspendiendo transfusiones", False, "Asegura sangrado incontrolable y muerte materna."),
                        ("Mantener fibrinógeno >200 mg/dL mediante crioprecipitado o concentrado de fibrinógeno", True, "Exacto: en hemorragia obstétrica grave la meta es >200 mg/dL utilizando crioprecipitado o fibrinógeno concentrado."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Sangrado con inestabilidad hemodinámica en semana 34+1",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Ingresa a urgencias una gestante de 34+1 semanas con cesárea previa segmentaria, dolor abdominal agudo intenso, sangrado vaginal oscuro escaso, TA 84/50 mmHg y FC 128 lpm (índice de choque 1.52). ¿Cuál es tu paso inmediato?",
                        "opciones": [
                            {"t": "Practicar tacto digital bimanual para conocer dilatación antes de canalizar venas", "ok": False, "ir": "n1", "fb": "Prohibido el tacto vaginal sin descartar previa por ecografía y retrasas la estabilización vital."},
                            {"t": "Activar Código Mater, ABC, doble vía 14–16 G, laboratorios con cruzadas y fibrinógeno, lateralización izquierda, CTG y ecografía rápida sin tacto digital", "ok": True, "ir": "n2", "fb": "Exacto: índice de choque >=1.4 avisa alta probabilidad de transfusión masiva; proteges vía materna y evalúas feto simultáneamente."},
                            {"t": "Aplicar bolo de oxitocina 40 UI IV directo para controlar el tono uterino", "ok": False, "ir": "n1", "fb": "Nunca se da bolo rápido de oxitocina y menos con feto aún intraútero."},
                        ],
                    },
                    "n2": {
                        "texto": "La ecografía descarta placenta previa (inserción fúndica posterior), el útero está en tabla y la FCF cae a 72 lpm. El laboratorio rápido reporta fibrinógeno de 135 mg/dL y Hb 8.1 g/dL. ¿Cuál es el diagnóstico y conducta?",
                        "opciones": [
                            {"t": "DPPNI grave con feto vivo y coagulopatía: iniciar transfusión masiva balanceada 1:1:1 + crioprecipitado/fibrinógeno (meta >200 mg/dL) y realizar cesárea urgente", "ok": True, "ir": "n3", "fb": "Excelente manejo: tratas simultáneamente la causa obstétrica y la hipofibrinogenemia crítica."},
                            {"t": "Esperar parto vaginal espontáneo durante las próximas ocho horas", "ok": False, "ir": "n2", "fb": "Con bradicardia fetal persistente y coagulopatía activa el retraso resulta fatal."},
                            {"t": "Administrar solo 4 L de solución salina y reevaluar hemoglobina en dos horas", "ok": False, "ir": "n2", "fb": "El exceso de cristaloide agrava la coagulopatía dilucional, acidosis e hipotermia."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras extraer al recién nacido y reparar el útero de Couvelaire con algo de hipotonía, observas pérdida acumulada de 450 mL posparto con persistencia de FC 116 lpm e hipotensión limítrofe. ¿Qué fármacos cierran el paquete terapéutico?",
                        "opciones": [
                            {"t": "Suspender uterotónicos para evitar hipertensión y no administrar anti-D aunque sea Rh negativa", "ok": False, "ir": "n3", "fb": "Requiere manejo inmediato de HPP y profilaxis anti-D si es Rh negativa no sensibilizada."},
                            {"t": "Solo repetir cristaloide frío sin antifibrinolíticos", "ok": False, "ir": "n3", "fb": "Hipotermia empeora coagulopatía y se omite tratamiento causal esencial."},
                            {"t": "Cumple HPP OMS/FIGO/ICM 2025 (>=300 mL con inestabilidad): oxitocina 20–40 UI/1,000 mL IV lenta, TXA 1 g IV en 10 min, mantener normotermia y anti-D si es Rh negativa", "ok": True, "ir": "fin", "fb": "Manejo completo y alineado con las guías vigentes de hemorragia obstétrica."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Dominaste el abordaje de hemorragia de la segunda mitad: estabilización sin tacto ciego, diferenciación rápida de previa/DPPNI/vasa previa/ruptura, metas de fibrinógeno >200 mg/dL y paquete HPP OMS/FIGO/ICM 2025.",
                    },
                },
            },
            "guias": [
                {"nombre": "WHO, FIGO & ICM — Consolidated Guidelines for Prevention, Diagnosis and Treatment of Postpartum Haemorrhage", "anio": 2025, "url": "https://www.who.int/publications/i/item/9789240085398"},
                {"nombre": "ACOG Practice Bulletin No. 183 — Postpartum Hemorrhage", "anio": 2017, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2017/10/postpartum-hemorrhage"},
                {"nombre": "ACOG Practice Bulletin No. 184 — Vaginal Birth After Cesarean Delivery", "anio": 2017, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2017/11/vaginal-birth-after-cesarean-delivery"},
                {"nombre": "SMFM Consult Series #37 — Diagnosis and Management of Vasa Previa", "anio": 2015, "url": "https://www.smfm.org/publications"},
                {"nombre": "RCOG Green-top Guideline No. 27a — Placenta Praevia and Placenta Accreta: Diagnosis and Management", "anio": 2018, "url": "https://www.rcog.org.uk/guidance/browse-all-guidance/green-top-guidelines/placenta-praevia-and-placenta-accreta-diagnosis-and-management-green-top-guideline-no-27a/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b2-embarazo-multiple-prolongado",
            "numero": 4,
            "anio": "R2",
            "bloque": 2,
            "titulo": "Embarazo múltiple y embarazo prolongado",
            "subtitulo": "Corionicidad por signo lambda o T, complicaciones monocoriales (STFF Quintero, TAPS, RCIUs, TRAP), prevención de preeclampsia con AAS 150 mg, momento de parto gemelar, vigilancia >=41 semanas, índice de Bishop e inducción segura",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Doble mapa clínico de obstetricia de alto riesgo: corionicidad en primer trimestre y vigilancia monocorial cada dos semanas (STFF/TAPS/RCIUs/TRAP) frente a evaluación anteparto del embarazo en vías de prolongación (>=41 sem), Bishop e inducción",
            "preguntaInicial": "Atiendes en la misma consulta a dos pacientes de alto riesgo: una con gemelos monocoriónicos biamnióticos de 20+2 semanas con bolsillos de 1.5 cm y 10.5 cm sin vejiga visible en el feto pequeño, y otra con gestación única segura de 41+2 semanas y Bishop de 3; ¿qué diagnósticos y conductas definen ambos escenarios?",
            "resumen": {
                "intro": "Tanto el embarazo múltiple como la gestación en vías de prolongación o prolongada incrementan significativamente la morbimortalidad perinatal y las complicaciones maternas, incluida la preeclampsia y la hemorragia posparto por sobredistensión o macrosomía. El residente de segundo año requiere dominar el diagnóstico temprano de corionicidad para detectar a tiempo síndromes monocoriales potencialmente letales como la transfusión feto-fetal, así como vigilar y finalizar con seguridad las gestaciones que superan las 41 semanas evitando tanto el óbito fetal como las inducciones fallidas por mala datación.",
                "secciones": [
                    {
                        "titulo": "Embarazo múltiple: corionicidad, amnionicidad y vigilancia ecográfica",
                        "rotulos": [
                            "Cigosidad frente a corionicidad",
                            "Signo lambda frente a signo T",
                            "Calendario ecográfico dicoriónico y monocoriónico",
                            "Prevención y límites terapéuticos",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b2-svg-multiple-prolongado",
                            "Resumen clínico de corionicidad (signo lambda frente a T), complicaciones monocoriales (STFF, TAPS, RCIUs, TRAP) y manejo del embarazo >=41 semanas.",
                        ),
                        "puntos": [
                            "En obstetricia importa mucho más la corionicidad (número de placentas) que la cigosidad (número de óvulos fecundados), pues los embarazos monocoriales comparten una placenta única con anastomosis vasculares constantes en más de 95 % de casos. Dependiendo del día de división embrionaria (días 1–3, 4–8 o 9–12 tras la fecundación) resultan dicoriónicos biamnióticos (DCBA), monocoriónicos biamnióticos (MCBA) o monocoriónicos monoamnióticos (MCMA, ~1 %); una división posterior al día 13 origina gemelos unidos.",
                            "La corionicidad debe determinarse idealmente entre 11+0 y 13+6 semanas (y siempre antes de 14 semanas), momento de mayor precisión (>98 %) y obligatoriedad documental con fotografías en el expediente. El signo lambda o «pico gemelar» (proyección triangular de tejido placentario dentro de la membrana intergemelar) confirma gestación dicoriónica; el signo T (inserción perpendicular fina de la membrana sin cuña coriónica) indica gestación monocoriónica de mayor riesgo perinatal.",
                            "Siguiendo las guías actualizadas ISUOG 2025 y ACOG PB 231, los gemelos DCBA no complicados se controlan con biometría, discordancia de peso y líquido cada cuatro semanas desde la semana 20. En cambio, los gemelos MCBA exigen vigilancia ecográfica estricta cada dos semanas desde la semana 16 midiendo bolsillo vertical máximo (BVM) por saco, visualización vesical, crecimiento fetal y pico sistólico de arteria cerebral media (PSV-ACM) para detección precoz de STFF y TAPS.",
                            "A pesar del elevado riesgo de parto pretérmino en embarazo gemelar (más de la mitad nacen antes de 37 semanas), el reposo en cama, la progesterona vaginal universal con longitud cervical normal y el cerclaje profiláctico rutinario no han demostrado prevenir el nacimiento prematuro ni reducir mortalidad perinatal. Se recomienda tamizaje estructural de anomalías entre 18 y 22 semanas, etiquetado consistente de gemelo A y B, seguimiento nutricional temprano y suplementación adecuada de hierro y ácido fólico.",
                        ],
                    },
                    {
                        "titulo": "Complicaciones monocoriales: STFF (Quintero), TAPS, RCIUs y secuencia TRAP",
                        "rotulos": [
                            "Síndrome de transfusión feto-fetal (STFF)",
                            "Estadificación de Quintero y láser fetal",
                            "TAPS y restricción selectiva (RCIUs)",
                            "Secuencia TRAP y gemelos monoamnióticos",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Evaluación ecográfica enfocada por saco en embarazo monocorial: medición exacta del bolsillo vertical máximo (BVM), llenado vesical y PSV-ACM para detectar STFF y TAPS.",
                        ),
                        "puntos": [
                            "El síndrome de transfusión feto-fetal (STFF) afecta a 10–15 % de los embarazos MCBA por desequilibrio neto en anastomosis arteriovenosas profundas unidireccionales. Se diagnostica mediante la secuencia oligohidramnios-polihidramnios: BVM <2 cm en el feto donador (hipovolémico y oligúrico) y >8 cm antes de 20 semanas o >10 cm tras semana 20 (según ISUOG; ACOG usa >8 cm) en el receptor (hipervolémico).",
                            "La estadificación de Quintero guía el tratamiento: estadio I (oligo/poli con vejiga del donador visible); estadio II (vejiga del donador ausente por 60 min); estadio III (Doppler críticamente anormal en cualquiera: FDA/FDR en AU, onda a reversa en DV o pulsatilidad umbilical); estadio IV (hidrops fetal); estadio V (óbito de uno o ambos). La ablación láser fetoscópica de anastomosis es el tratamiento de elección en estadios II–IV (16–26 semanas).",
                            "La secuencia anemia-policitemia gemelar (TAPS) surge por anastomosis minúsculas (<1 mm) y causa discordancia de hemoglobina sin secuencia oligo/poli: PSV-ACM >1.5 MoM en el donador anémico y <0.8 MoM en el receptor policitémico (o diferencia delta >0.5 MoM, ISUOG). La restricción de crecimiento selectiva (RCIUs) se clasifica según la diástole en AU del feto pequeño: positiva (tipo I), ausente/reversa persistente (tipo II) o intermitente cíclica (tipo III).",
                            "La secuencia TRAP (perfusión arterial reversa gemelar) ocurre en ~1 % de monocoriales, donde un gemelo «bomba» perfunde retrógradamente a un gemelo acárdico carente de corazón funcional, arriesgando insuficiencia cardíaca de alto gasto e hidrops. Por su parte, los gemelos MCMA conllevan alto riesgo de entrelazamiento de cordón y requieren vigilancia estrecha y nacimiento temprano por cesárea.",
                        ],
                        "ejercicio": {
                            "pregunta": "En una gestación MCBA de 20+2 semanas documentas BVM de 1.5 cm sin vejiga visible durante 60 minutos en el gemelo A, BVM de 10.5 cm en el gemelo B y Doppler aún normal en ambos. ¿Qué estadio de Quintero corresponde y cuál es el tratamiento de elección?",
                            "respuesta": "STFF estadio II de Quintero (secuencia oligohidramnios-polihidramnios con vejiga ausente en el donador y Doppler normal). El tratamiento de elección entre semanas 16 y 26 es la coagulación láser fetoscópica de las anastomosis vasculares placentarias.",
                        },
                    },
                    {
                        "titulo": "Complicaciones maternas, prevención de preeclampsia y nacimiento en gemelar",
                        "rotulos": [
                            "Carga materna y prevención con AAS",
                            "Momento óptimo del nacimiento gemelar",
                            "Selección segura de la vía de parto",
                            "Prevención de HPP y atención posparto",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-obstetricia-preeclampsia-hellp",
                            "Vigilancia materna en gestación múltiple: alto riesgo de preeclampsia, diabetes gestacional, anemia, colestasis y hemorragia posparto por sobredistensión uterina.",
                        ),
                        "puntos": [
                            "La gestación múltiple duplica o triplica la incidencia de preeclampsia, diabetes gestacional, anemia, colestasis intrahepática, hiperémesis y tromboembolismo venoso. En cumplimiento con GPC-IMSS-028-22, FIGO e ISSHP, se indica ácido acetilsalicílico 150 mg/día por la noche desde la semana 12 (antes de la 16) hasta la semana 36 para prevenir preeclampsia (ACOG/USPSTF señalan 81 mg y la antigua IMSS-020-08 usaba 100 mg).",
                            "Según ACOG PB 231 (2021), el nacimiento en gestación gemelar no complicada se recomienda en ventanas específicas: DCBA entre 38+0 y 38+6 semanas; MCBA entre 34+0 y 37+6 semanas (habitual de 36+0 a 37+0 semanas); y MCMA entre 32+0 y 34+0 semanas, siempre mediante cesárea programada por riesgo catastrófico de entrelazamiento de cordón umbilical.",
                            "La vía vaginal puede intentarse de forma segura en gestaciones DCBA o MCBA >=32 semanas cuando el primer gemelo (A) está en presentación cefálica y no existen contraindicaciones obstétricas; si el segundo gemelo (B) no es cefálico, se requiere obstetra experto en versión podálica interna o extracción pélvica asistida y quirófano inmediato. Si el gemelo A no es cefálico, se indica cesárea.",
                            "Por sobredistensión uterina marcada, el embarazo gemelar presenta alto riesgo de atonía y hemorragia posparto. Se asegura doble acceso venoso, hemoderivados disponibles y manejo activo del tercer periodo; ante pérdida >=300 mL con inestabilidad hemodinámica o >=500 mL en 24 horas (OMS/FIGO/ICM 2025) se inicia oxitocina 20–40 UI en 1,000 mL de cristaloide IV lenta y TXA 1 g IV en menos de tres horas.",
                        ],
                    },
                    {
                        "titulo": "Embarazo en vías de prolongación (41+0–41+6) y prolongado (>=42+0)",
                        "rotulos": [
                            "Definiciones actuales de término ACOG",
                            "Valor de la datación precoz fiable",
                            "Riesgos fetales y neonatales crecientes",
                            "Riesgos maternos y dismadurez",
                        ],
                        "puntos": [
                            "ACOG CO 579 reemplazó la idea uniforme de «término» por cuatro categorías clínicas precisas: término temprano (37+0 a 38+6), término completo (39+0 a 40+6), término tardío o en vías de prolongación (41+0 a 41+6) y embarazo prolongado o postérmino (>=42+0 semanas). Precisar esta nomenclatura permite equilibrar madurez pulmonar y neurodesarrollativa neonatal con prevención oportuna de mortalidad fetal tardía.",
                            "La causa más frecuente de aparente embarazo prolongado es un error en el cálculo de la fecha probable de parto por ciclos irregulares o fecha de última menstruación incierta. La datación rutinaria por longitud cráneo-caudal (LCC) en el primer trimestre reduce a casi la mitad el diagnóstico erróneo de gestación postérmino y disminuye significativamente las inducciones innecesarias antes de tiempo.",
                            "A partir de las 41 semanas —y más drásticamente desde las 42+0— aumenta la insuficiencia placentaria relativa por envejecimiento trofoblástico: eleva riesgo de oligohidramnios, compresión funicular, expulsión intrauterina de meconio y síndrome de aspiración meconial, además de macrosomía (>4,000–4,500 g) con distocia de hombros, traumatismo obstétrico, hipoglucemia neonatal, convulsiones e incremento progresivo del óbito fetal inexplicable.",
                            "Para la madre, superar las 41–42 semanas incrementa trabajo de parto prolongado, cesárea de urgencia, desgarros perineales graves (OASIS), corioamnionitis y hemorragia posparto por atonía. El síndrome de dismadurez neonatal (piel seca y descamativa, uñas largas, pérdida de grasa subcutánea, vernix ausente y tinción verdosa meconial en cordón y piel) afecta a 10–20 % de los embarazos >=42 semanas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer refiere 41+5 semanas por fecha incierta de última menstruación, sin ecografía de primer trimestre, y presenta ecografía única de semana 36 que estimaba 33 semanas. ¿Por qué no debe etiquetarse como embarazo prolongado sin revisión crítica?",
                            "respuesta": "La datación incierta explica la mayoría de los falsos embarazos prolongados. Según ACOG CO 700, sin ecografía previa debe revisarse cualquier biometría de tercer trimestre (redatar si discrepancia >21 días) e individualizar vigilancia fetal anteparto mientras se confirma riesgo real.",
                        },
                    },
                    {
                        "titulo": "Vigilancia fetal anteparto, índice de Bishop y maduración cervical",
                        "rotulos": [
                            "Vigilancia dos veces por semana >=41 s",
                            "Componentes y corte del índice de Bishop",
                            "Despegamiento y maduración mecánica",
                            "Prostaglandinas y precauciones de seguridad",
                        ],
                        "puntos": [
                            "En embarazo único que alcanza 41+0 semanas mientras se aguarda inducción o inicio espontáneo, ACOG PB 146 respalda vigilancia anteparto dos veces por semana mediante prueba sin estrés (NST) y evaluación de líquido amniótico (perfil biofísico modificado), prefiriendo bolsillo vertical máximo (BVM). Un BVM <2 cm o NST no reactiva indica interrupción oportuna.",
                            "El índice de Bishop evalúa cinco parámetros cervicales por tacto vaginal antes de inducir: dilatación, borramiento, estación fetal, consistencia y posición (puntaje máximo 13). Un puntaje <=5–6 indica cérvix desfavorable con mayor probabilidad de inducción prolongada o falla si se usa oxitocina aislada, justificando maduración cervical previa.",
                            "El despegamiento digital de membranas (maniobra de Hamilton) a partir de las 38–39 semanas sin placenta previa ni contraindicación reduce embarazos prolongados. En cérvix desfavorable, la maduración mecánica con balón de Foley o doble balón de Cook ofrece eficacia comparable a prostaglandinas con menor tasa de taquisistolia y seguridad confirmada incluso en pacientes con cesárea previa.",
                            "Las prostaglandinas incluyen dinoprostona (inserto vaginal de 10 mg de liberación lenta o gel) y misoprostol (25 mcg cada cuatro a seis horas oral o vaginal, según protocolo local). Debe recordarse que las prostaglandinas —especialmente misoprostol— están estrictamente contraindicadas en tercer trimestre con antecedente de cesárea o cirugía uterina transmural por riesgo de ruptura uterina.",
                        ],
                    },
                    {
                        "titulo": "Inducción del parto, seguridad con oxitocina y manejo posparto",
                        "rotulos": [
                            "Ventana de inducción: ensayos INDEX y SWEPIS",
                            "Infusión titulada y taquisistolia",
                            "Vigilancia fetal intraparto y meconio",
                            "Riesgo de distocia y paquete HPP 2025",
                        ],
                        "puntos": [
                            "Los ensayos aleatorizados INDEX y SWEPIS, junto con revisiones Cochrane recientes, respaldan ofrecer inducción del trabajo de parto en la ventana de 41+0 a 41+6 semanas frente al manejo expectante hasta las 42+0 semanas, logrando reducción significativa de muerte perinatal y resultados adversos graves sin elevar la tasa de cesárea; nunca debe superarse las 42+0–42+6 semanas.",
                            "Una vez madurado el cérvix (Bishop >=6–8), la infusión de oxitocina requiere bomba de infusión con titulación baja progresiva y vigilancia continua de contractilidad. Se define taquisistolia como más de cinco contracciones en diez minutos promediadas en 30 minutos; ante su presencia con alteración fetal se suspende oxitocina, se lateraliza a la madre y se considera tocólisis aguda de rescate.",
                            "Durante la inducción del embarazo >=41 semanas se recomienda monitoreo fetal electrónico continuo ante mayor susceptibilidad a compresión de cordón por oligohidramnios y reservas placentarias limítrofes. Si existe líquido meconial, ya no se recomienda aspiración traqueal rutinaria del recién nacido vigoroso ni amnioinfusión profiláctica, pero sí presencia de equipo neonatal entrenado.",
                            "Al aproximarse el nacimiento de un embarazo prolongado o múltiple conviene anticipar distocia de hombros en fetos grandes y atonía uterina inmediata tras el alumbramiento. El manejo activo con oxitocina diluida (20–40 UI en 1,000 mL de cristaloide IV lenta) y la cuantificación objetiva de sangrado siguiendo OMS/FIGO/ICM 2025 protegen de hemorragia posparto grave.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una primigesta de 41+2 semanas con datación confiable por LCC de nueve semanas tiene BVM de 3.2 cm, NST reactiva y Bishop de 3 sin cicatrices uterinas. ¿Cuál es la mejor conducta?",
                            "respuesta": "Ofrecer inducción del trabajo de parto entre 41+0 y 41+6 semanas (respaldada por INDEX/SWEPIS). Al presentar Bishop desfavorable (3), iniciar maduración cervical con balón mecánico o dinoprostona/misoprostol 25 mcg antes de titular oxitocina bajo monitoreo continuo.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Momento de vigilancia y nacimiento: múltiple frente a >=41 semanas",
                    "columnas": ["Escenario", "Vigilancia prenatal", "Momento de nacimiento", "Vía habitual / nota"],
                    "filas": [
                        ["Gemelar DCBA sano", "USG c/4 sem desde sem 20", "38+0 – 38+6 sem", "Vaginal si gemelo A cefálico"],
                        ["Gemelar MCBA sano", "USG c/2 sem desde sem 16 (BVM/ACM)", "34+0 – 37+6 (usual 36–37) sem", "Vaginal si A cefálico; láser si STFF II–IV"],
                        ["Gemelar MCMA", "Vigilancia intensiva desde viabilidad", "32+0 – 34+0 sem", "Cesárea obligatoria siempre"],
                        ["Único 41+0–41+6 sem", "NST + BVM 2 veces/sem", "Inducción 41+0–41+6 sem", "Maduración si Bishop <=5–6; nunca >42 sem"],
                    ],
                },
                "banderas_rojas": [
                    "Omitir la determinación de corionicidad (lambda frente a T) antes de 14 semanas y vigilar gemelos monocoriales cada cuatro semanas como si fueran dicoriónicos.",
                    "Tratar STFF estadios II–IV (16–26 semanas) solo con amniorreducciones repetidas retrasando la ablación láser fetoscópica definitiva.",
                    "Permitir parto vaginal en un embarazo monocoriónico monoamniótico (MCMA) o con gemelo A no cefálico.",
                    "Omitir la profilaxis con AAS 150 mg/noche (sem 12–36) en embarazo gemelar sin contraindicaciones.",
                    "Usar misoprostol para madurar el cuello en un embarazo >=41 semanas con antecedente de cesárea previa.",
                    "Esperar pasivamente más allá de 42+0 semanas sin vigilancia fetal bisemanal ni propuesta clara de inducción.",
                ],
                "perlas": [
                    "Signo lambda confirma dicoriónico y signo T confirma monocoriónico: la corionicidad manda sobre la cigosidad y debe registrarse antes de las 14 semanas.",
                    "Los gemelos MCBA se vigilan cada dos semanas desde la semana 16 buscando secuencia oligo/poli (STFF) y discordancia PSV-ACM (TAPS).",
                    "En gestación gemelar se indica AAS 150 mg/día nocturno desde la semana 12 hasta la 36 para prevenir preeclampsia (GPC-IMSS-028-22, FIGO, ISSHP).",
                    "La ablación láser fetoscópica es el tratamiento de elección en STFF estadios II–IV entre 16 y 26 semanas.",
                    "Datar por LCC en primer trimestre reduce a casi la mitad el falso diagnóstico de embarazo prolongado.",
                    "La inducción en 41+0–41+6 semanas (ensayos INDEX/SWEPIS) disminuye muerte perinatal frente a esperar hasta las 42 semanas; con Bishop <=5 madura primero.",
                ],
            },
            "guion": {
                "entrada": "Continuamos el bloque dos con dos escenarios opuestos en duración pero unidos por alto riesgo perinatal: embarazo múltiple y embarazo prolongado. Dominarás corionicidad, STFF, momento de parto gemelar y manejo seguro de la gestación de 41 semanas o más.",
                "puentes": [
                    "Empecemos fijando la corionicidad temprana con los signos lambda y T, y el calendario de ultrasonido que salva gemelos monocoriales.",
                    "Pasemos a las cuatro complicaciones exclusivas de placenta compartida: STFF con Quintero, TAPS, RCIUs y secuencia TRAP.",
                    "Revisemos la prevención materna con AAS 150 mg nocturno, la ventana exacta de parto gemelar y la protección frente a hemorragia posparto.",
                    "Entremos ahora al embarazo en vías de prolongación y prolongado, revisando definiciones y por qué el riesgo de óbito aumenta tras la semana 41.",
                    "Analicemos la vigilancia fetal bisemanal, el índice de Bishop y cómo madurar el cuello con seguridad según antecedente de cicatriz uterina.",
                    "Cerremos con la evidencia de inducción en semana 41, seguridad con oxitocina y anticipación de distocia y atonía posparto.",
                ],
                "cierre": "En gemelares define corionicidad temprana y vigila monocoriales cada dos semanas; en embarazos de 41 semanas confirma datación, vigila NST más BVM y ofrece inducción oportuna antes de cruzar las 42 semanas.",
            },
            "tarjetas": [
                card("En el ultrasonido de primer trimestre (11–13+6 sem), ¿qué indican el signo lambda y el signo T en un embarazo gemelar?", "Signo lambda (pico gemelar) indica gestación dicoriónica; signo T (membrana delgada perpendicular sin cuña) indica gestación monocoriónica con riesgo de anastomosis placentarias."),
                card("¿Cada cuántas semanas y desde qué edad gestacional se vigilan ecográficamente los gemelos MCBA frente a DCBA no complicados?", "MCBA cada dos semanas desde la semana 16 (BVM por saco, vejiga, crecimiento y PSV-ACM); DCBA cada cuatro semanas desde la semana 20."),
                card("¿Qué cortes de bolsillo vertical máximo (BVM) definen la secuencia oligohidramnios-polihidramnios del STFF (ISUOG/ACOG)?", "BVM <2 cm en el feto donador y >8 cm antes de 20 sem o >10 cm tras 20 sem en el receptor (ACOG usa >8 cm como corte general)."),
                card("En la estadificación de Quintero para STFF, ¿qué distingue los estadios I, II, III, IV y V?", "I: vejiga donador visible; II: vejiga donador ausente (60 min); III: Doppler críticamente anormal (AU, DV o VU); IV: hidrops; V: óbito de uno o ambos."),
                card("¿Cuál es el tratamiento estándar de elección para STFF estadios II–IV entre 16 y 26 semanas de gestación?", "La ablación (coagulación) láser fetoscópica de las anastomosis vasculares placentarias, superior a amniorreducciones seriadas."),
                card("¿Qué parámetros Doppler distinguen la secuencia TAPS del STFF en embarazo monocorial?", "TAPS no tiene secuencia oligo/poli sino discordancia de hemoglobina medida por PSV-ACM (>1.5 MoM en donador anémico y <0.8 MoM en receptor policitémico; delta >0.5 MoM)."),
                card("¿Cómo se clasifica la restricción de crecimiento selectiva (RCIUs) en monocoriales según la diástole en arteria umbilical?", "Tipo I: diástole positiva; tipo II: diástole ausente o reversa persistente (peor pronóstico); tipo III: diástole ausente/reversa intermitente cíclica."),
                card("¿Qué dosis de AAS profiláctico se indica en embarazo gemelar para prevenir preeclampsia según GPC-IMSS-028-22, FIGO e ISSHP?", "150 mg/día por la noche desde la semana 12 (antes de la 16) hasta la semana 36 (ACOG/USPSTF indican 81 mg/día)."),
                card("Según ACOG PB 231, ¿en qué semanas se finalizan habitualmente los gemelos DCBA, MCBA y MCMA no complicados?", "DCBA: 38+0–38+6 sem; MCBA: 34+0–37+6 (habitual 36–37) sem; MCMA: 32+0–34+0 sem siempre por cesárea."),
                card("¿Qué categorías definen término tardío (vías de prolongación) y embarazo prolongado (postérmino) según ACOG CO 579?", "Término tardío: 41+0 a 41+6 semanas; embarazo prolongado o postérmino: >=42+0 semanas (término completo: 39+0–40+6)."),
                card("¿Qué cinco parámetros evalúa el índice de Bishop y a partir de qué puntaje se considera desfavorable antes de oxitocina?", "Dilatación, borramiento, estación fetal, consistencia y posición cervical; un puntaje <=5–6 es desfavorable e indica maduración cervical previa."),
                card("¿Qué demostraron los ensayos INDEX y SWEPIS respecto a la inducción en 41+0–41+6 semanas frente a esperar hasta las 42 semanas?", "La inducción en la semana 41 redujo muerte perinatal y morbilidad neonatal grave frente al manejo expectante hasta las 42 semanas sin aumentar cesáreas."),
            ],
            "preguntas": [
                preg(
                    1,
                    "En una ecografía de 12+2 semanas observas dos sacos amnióticos con inserción perpendicular fina de la membrana intergemelar en la placenta formando un claro signo T. ¿Cómo clasificas el embarazo y cuándo inicias vigilancia específica?",
                    [
                        ("Dicoriónico biamniótico; control cada cuatro semanas desde semana 20", False, "El signo T nunca representa dicorionicidad; corresponde al signo lambda."),
                        ("Monocoriónico biamniótico; vigilancia ecográfica cada dos semanas desde semana 16 buscando STFF, TAPS y RCIUs", True, "Exacto: el signo T confirma placenta compartida con anastomosis vasculares constantes."),
                        ("Monocoriónico monoamniótico con parto vaginal en semana 38", False, "Se observan dos sacos amnióticos; además los MCMA nunca paren por vía vaginal ni llegan a 38 semanas."),
                        ("No es posible definir corionicidad antes de la semana 28", False, "El momento de máxima exactitud (>98 %) es entre 11 y 13+6 semanas."),
                    ],
                ),
                preg(
                    2,
                    "Una paciente con embarazo MCBA de 21+4 semanas presenta BVM de 1.2 cm sin vejiga visible en el gemelo A, BVM de 11 cm en el gemelo B e inversión de la onda a en el ductus venoso del receptor. ¿Qué estadio de Quintero presenta?",
                    [
                        ("Estadio I", False, "Estadio I conserva visible la vejiga del donador."),
                        ("Estadio II", False, "Estadio II presenta vejiga ausente pero Doppler aún normal."),
                        ("Estadio III", True, "Correcto: el Doppler críticamente anormal (onda a reversa en DV, FDA/FDR en AU o VU pulsátil) clasifica el cuadro como estadio III."),
                        ("Estadio IV", False, "Estadio IV requiere presencia de hidrops fetal."),
                    ],
                ),
                preg(
                    3,
                    "En una gestación gemelar MCBA de 24 semanas con Doppler umbilical normal y sin secuencia oligo/poli, detectas PSV-ACM de 1.7 MoM en el gemelo A y 0.6 MoM en el gemelo B. ¿Qué complicación sospechas?",
                    [
                        ("Secuencia anemia-policitemia gemelar (TAPS)", True, "Exacto: discordancia marcada en PSV-ACM (>1.5 MoM donador anémico y <0.8 MoM receptor policitémico) sin oligo/poli define TAPS."),
                        ("Secuencia TRAP con gemelo acárdico", False, "TRAP involucra un feto sin corazón funcional perfundido retrógradamente."),
                        ("STFF estadio IV clásico", False, "STFF exige secuencia oligohidramnios-polihidramnios e hidrops para estadio IV."),
                        ("Placenta previa completa bilateral", False, "No guarda relación con la discordancia de velocidades cerebrales medias."),
                    ],
                ),
                preg(
                    4,
                    "¿Cuál es la conducta recomendada respecto a profilaxis de preeclampsia en una gestación gemelar dicoriónica de 11+5 semanas sin hipertensión previa ni alergias?",
                    [
                        ("No requiere ninguna profilaxis porque los gemelares tienen bajo riesgo", False, "La gestación múltiple duplica o triplica el riesgo de preeclampsia."),
                        ("Prescribir progesterona oral 400 mg diarios para prevenir preeclampsia", False, "La progesterona no previene preeclampsia ni está indicada rutinariamente en gemelar con cérvix normal."),
                        ("Indicar nifedipino 60 mg diarios desde el primer trimestre", False, "Los antihipertensivos no se indican profilácticamente sin hipertensión."),
                        ("Iniciar ácido acetilsalicílico 150 mg cada noche desde la semana 12 hasta la semana 36 (GPC-IMSS-028-22, FIGO, ISSHP)", True, "Correcto: el AAS nocturno iniciado antes de la semana 16 es la profilaxis estándar (ACOG/USPSTF indican 81 mg/día)."),
                    ],
                ),
                preg(
                    5,
                    "Una paciente con embarazo monocoriónico monoamniótico (MCMA) no complicado alcanza las 32+6 semanas. ¿Qué momento y vía de nacimiento recomienda ACOG PB 231?",
                    [
                        ("Parto vaginal inducido a las 38+0 semanas", False, "Riesgo altísimo de entrelazamiento mortal de cordón umbilical."),
                        ("Cesárea programada entre las 32+0 y 34+0 semanas tras maduración pulmonar", True, "Exacto: los MCMA siempre nacen por cesárea temprana entre 32 y 34 semanas."),
                        ("Manejo expectante hasta las 41+0 semanas si la NST es reactiva", False, "Conlleva mortalidad fetal inaceptable por accidentes funiculares."),
                        ("Versión cefálica externa en ambos fetos a las 36 semanas", False, "Contraindicada en embarazo múltiple."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál de las siguientes medidas ha demostrado reducir en mayor proporción el falso diagnóstico de embarazo prolongado y las inducciones innecesarias?",
                    [
                        ("Datación temprana por longitud cráneo-caudal (LCC) en el primer trimestre", True, "Correcto: la LCC precisa la edad gestacional (±5–7 días) y reduce casi a la mitad los falsos embarazos postérmino."),
                        ("Medición seriada de altura del fondo uterino en el tercer trimestre", False, "Margen de error amplio de ±2–3 semanas en tercer trimestre."),
                        ("Cálculo exclusivo por fecha recordada incierta de última menstruación", False, "Produce frecuentemente sobreestimación de la edad gestacional."),
                        ("Valorar la presencia de calcificaciones placentarias grado III de Grannum", False, "No determina con fiabilidad la edad gestacional."),
                    ],
                ),
                preg(
                    7,
                    "Una mujer de 41+3 semanas con embarazo único y cesárea segmentaria previa acude con NST reactiva, BVM de 4.0 cm e índice de Bishop de 3. ¿Cuál es la estrategia más segura si desea intentar parto vaginal?",
                    [
                        ("Administrar misoprostol 50 mcg vaginal cada cuatro horas", False, "Absolutamente contraindicado en cicatriz uterina previa por riesgo de ruptura uterina."),
                        ("Aplicar dinoprostona de inserción vaginal con dosis doble", False, "Las prostaglandinas incrementan sustancialmente el riesgo de ruptura uterina sobre cicatriz previa."),
                        ("Realizar maduración cervical mecánica con balón de Foley seguida de oxitocina titulada con monitoreo continuo", True, "Correcto: el balón mecánico es seguro con cesárea previa y evita la taquisistolia y ruptura asociada a prostaglandinas."),
                        ("Suspender controles y revaluar en la semana 43+0", False, "El riesgo de óbito fetal aumenta significativamente después de las 41–42 semanas."),
                    ],
                ),
                preg(
                    8,
                    "En una paciente en inducción de trabajo de parto de 41+2 semanas con oxitocina se registran siete contracciones en diez minutos durante los últimos 30 minutos acompañadas de desaceleraciones variables recurrentes. ¿Qué conducta corresponde primero?",
                    [
                        ("Duplicar la velocidad de oxitocina para acelerar el expulsivo", False, "Empeora la hipoxia fetal y eleva riesgo de ruptura uterina."),
                        ("Realizar maniobra de Kristeller para empujar al feto rápidamente", False, "La presión fúndica está proscrita por lesión materna y fetal."),
                        ("Ignorar el patrón si el cuello todavía mide menos de 6 cm", False, "La taquisistolia daña la oxigenación fetal en cualquier dilatación."),
                        ("Reconocer taquisistolia, suspender o reducir oxitocina, lateralizar a la madre, administrar líquidos/reevaluar y considerar tocólisis aguda si persiste compromiso", True, "Correcto: más de cinco contracciones en diez minutos con alteración fetal exige frenar inmediatamente el estímulo uterino."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Embarazo gemelar monocorial seguido de consulta de embarazo prolongado",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una paciente de 12+4 semanas con embarazo gemelar y signo T inequívoco en el ultrasonido. Niega alergias y no tiene hipertensión crónica. ¿Qué plan preventivo y calendario ecográfico estableces?",
                        "opciones": [
                            {"t": "Catalogar como bajo riesgo, control cada cuatro semanas desde semana 20 sin AAS", "ok": False, "ir": "n1", "fb": "El signo T indica embarazo monocoriónico (alto riesgo) y la gemelaridad indica profilaxis de preeclampsia."},
                            {"t": "Clasificar como monocoriónico, iniciar AAS 150 mg/noche desde sem 12 hasta 36 (GPC-IMSS-028-22) y programar USG cada dos semanas desde sem 16", "ok": True, "ir": "n2", "fb": "Excelente planificación preventiva y de vigilancia fetal temprana."},
                            {"t": "Programar cerclaje profiláctico hoy y progesterona oral hasta semana 38", "ok": False, "ir": "n1", "fb": "No están indicados de rutina en gemelar sin antecedente ni acortamiento cervical."},
                        ],
                    },
                    "n2": {
                        "texto": "A las 20+2 semanas detectas BVM de 1.5 cm en el gemelo A (vejiga ausente durante 60 minutos) y BVM de 10.5 cm en el gemelo B, con Doppler aún normal en ambos. ¿Qué diagnóstico y referencia urgente realizas?",
                        "opciones": [
                            {"t": "STFF estadio II de Quintero; referir urgentemente a unidad de terapia fetal para coagulación láser fetoscópica de anastomosis placentarias", "ok": True, "ir": "n3", "fb": "Decisión exacta: el láser fetoscópico entre 16 y 26 semanas es el tratamiento definitivo de elección."},
                            {"t": "Variante normal de gemelos monocoriales; citar en cuatro semanas", "ok": False, "ir": "n2", "fb": "Un STFF estadio II no tratado tiene altísima mortalidad intrauterina de ambos gemelos."},
                            {"t": "Secuencia TAPS aislada que solo requiere hierro materno oral", "ok": False, "ir": "n2", "fb": "La secuencia oligo/poli con vejiga ausente define STFF, no TAPS ni anemia ferropénica materna."},
                        ],
                    },
                    "n3": {
                        "texto": "En la cama contigua atiendes a una primigesta de 41+2 semanas (datación LCC de primer trimestre), NST reactiva, BVM de 3.4 cm, sin cicatrices uterinas y Bishop de 4. ¿Cuál es la conducta óptima?",
                        "opciones": [
                            {"t": "Dar alta sin vigilancia hasta las 43 semanas para evitar intervenciones", "ok": False, "ir": "n3", "fb": "Aumenta de forma inaceptable el riesgo de óbito, meconio y dismadurez."},
                            {"t": "Iniciar oxitocina a dosis máxima directa sobre Bishop 4 sin maduración previa", "ok": False, "ir": "n3", "fb": "Incrementa drásticamente falla de inducción y taquisistolia."},
                            {"t": "Explicar evidencia (INDEX/SWEPIS), ofrecer inducción en 41+0–41+6 sem iniciando maduración cervical (balón mecánico o prostaglandina) y vigilar atonía/HPP posparto", "ok": True, "ir": "fin", "fb": "Dominaste ambos polos del tema con criterio basado en evidencia y seguridad materna."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la práctica combinada de embarazo múltiple monocorial (signo T, AAS 150 mg/noche, STFF Quintero y láser) y embarazo en vías de prolongación (datación LCC, Bishop e inducción segura en semana 41).",
                    },
                },
            },
            "guias": [
                {"nombre": "ISUOG Practice Guidelines (updated) — Role of Ultrasound in Twin Pregnancy", "anio": 2025, "url": "https://doi.org/10.1002/uog.29166"},
                {"nombre": "ACOG Practice Bulletin No. 231 — Multifetal Gestations: Twin, Triplet, and Higher-Order Multifetal Pregnancies", "anio": 2021, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2021/06/multifetal-gestations-twin-triplet-and-higher-order-multifetal-pregnancies"},
                {"nombre": "ACOG Practice Bulletin No. 146 — Management of Late-Term and Postterm Pregnancies", "anio": 2014, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2014/08/management-of-late-term-and-postterm-pregnancies"},
                {"nombre": "ACOG Committee Opinion No. 579 — Definition of Term Pregnancy", "anio": 2013, "url": "https://www.acog.org/clinical/clinical-guidance/committee-opinion/articles/2013/11/definition-of-term-pregnancy"},
                {"nombre": "WHO, FIGO & ICM — Consolidated Guidelines for Prevention, Diagnosis and Treatment of Postpartum Haemorrhage", "anio": 2025, "url": "https://www.who.int/publications/i/item/9789240085398"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b2-distocia-hombros-pelvica-instrumentado",
            "numero": 5,
            "anio": "R2",
            "bloque": 2,
            "titulo": "Distocia de hombros, presentación pélvica y parto instrumentado",
            "subtitulo": "Maniobras escalonadas de McRoberts, presión suprapúbica, Rubin/Woods y brazo posterior, versión cefálica externa y selección de vía en pélvica, prerrequisitos de fórceps frente a ventosa, criterios de abandono y documentación médico-legal",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo práctico de emergencias mecánicas del expulsivo: secuencia cronometrada ante distocia de hombros, oferta de versión cefálica externa en presentación pélvica, lista de verificación de parto instrumentado con fórceps o ventosa y documentación de seguridad",
            "preguntaInicial": "Atiendes el parto de una mujer con diabetes gestacional: tras emerger la cabeza fetal, esta se retrae contra el periné y el hombro anterior no desciende con tracción axial suave; ¿qué maniobras prohibes estrictamente, cuál es la secuencia escalonada de rescate que debes cronometrar y cómo aplicas las reglas de seguridad si el expulsivo hubiese requerido ventosa o fórceps?",
            "resumen": {
                "intro": "Las complicaciones mecánicas del segundo periodo —distocia de hombros, presentación pélvica y parto vaginal instrumentado— demandan decisiones rápidas, destreza manual precisa y comunicación serena en equipo. Aunque ocurren con menor frecuencia que las hemorragias o los trastornos hipertensivos, un error técnico o unos minutos de parálisis pueden provocar lesión irreversible del plexo braquial, asfixia perinatal, hemorragia subgaleal fatal o desgarros graves del esfínter anal. El residente de segundo año debe automatizar estos algoritmos de seguridad antes de enfrentarlos en guardia.",
                "secciones": [
                    {
                        "titulo": "Distocia de hombros: definición, factores de riesgo y errores prohibidos",
                        "rotulos": [
                            "Definición operativa y signo de tortuga",
                            "Predicción limitada y factores de riesgo",
                            "Prohibiciones absolutas del expulsivo",
                            "Preparación inmediata de sala y equipo",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b2-svg-distocia-instrumentado",
                            "Síntesis visual de distocia de hombros, presentación pélvica con versión cefálica externa, requisitos de fórceps frente a ventosa y documentación de seguridad.",
                        ),
                        "puntos": [
                            "La distocia de hombros es una emergencia obstétrica ósea causada por la impactación del hombro anterior detrás de la sínfisis del pubis —y raramente del posterior sobre el promontorio sacro— tras el nacimiento cefálico. Se sospecha por el clásico signo de la tortuga (retracción cefálica contra el periné) y falla en el desprendimiento con tracción axial suave; operativamente corresponde a un intervalo cabeza-cuerpo mayor de 60 segundos.",
                            "Sus factores incluyen macrosomía fetal (>4,000–4,500 g), diabetes materna (que incrementa la proporción bisacromial-cefálica), obesidad, antecedente de distocia previa (recurrencia de 10 a 15 %), gestación prolongada y segundo periodo prolongado culminado con parto instrumentado. Sin embargo, más de la mitad de los casos ocurren en fetos menores de 4,000 g, de modo que resulta en gran parte impredecible.",
                            "Están estrictamente prohibidos la presión fúndica (maniobra de Kristeller), la tracción cervical lateral o excesiva y permitir que la madre siga pujando frenéticamente mientras el hombro permanece bloqueado. La presión sobre el fondo empotra aún más el hombro contra el pubis, multiplica el riesgo de rotura uterina y provoca avulsión del plexo braquial fetal (Erb-Duchenne C5–C6 o Klumpke C8–torácica 1). Conocer estos límites antes de ingresar a la sala evita reacciones impulsivas bajo presión.",
                            "En el segundo cero se anuncia «distocia de hombros» en voz alta, se solicita ayuda inmediata (obstetra de mayor jerarquía, anestesiología, pediatría y enfermería extra), se asigna a una persona para cronometrar cada minuto en voz alta, se baja la cabecera de la cama, se acerca la pelvis al borde, se evalúa vaciar vejiga si está distendida y se pide a la paciente detener el pujo hasta ejecutar las maniobras de forma coordinada.",
                        ],
                    },
                    {
                        "titulo": "Algoritmo escalonado: McRoberts, presión suprapúbica y maniobras de rescate",
                        "rotulos": [
                            "Primera línea: McRoberts y suprapúbica",
                            "Maniobras internas rotacionales",
                            "Extracción del brazo posterior y Gaskin",
                            "Último recurso y complicaciones",
                        ],
                        "puntos": [
                            "La maniobra de McRoberts (hiperflexión y abducción firme de ambos muslos maternos hacia el abdomen) rectifica la lordosis lumbosacra, eleva la sínfisis del pubis y resuelve sola cerca de 40 a 50 % de los casos. Se combina de inmediato con presión suprapúbica externa (Mazzanti / Rubin I): empuje firme sobre el dorso del hombro anterior en sentido lateral/oblicuo para aducir la cintura escapular, jamás sobre el fondo uterino.",
                            "Si 30 a 60 segundos no resuelven el bloqueo, se ejecutan maniobras internas rotacionales (la episiotomía solo se considera para dar espacio a la mano, nunca libera una impactación ósea por sí sola): Rubin II presiona la cara posterior del hombro anterior hacia el tórax fetal; el tornillo de Woods empuja la cara anterior del hombro posterior para rotar 180°; Woods invertido presiona el dorso del hombro posterior.",
                            "La extracción del brazo posterior (Jacquemier / Barnum) ofrece tasas muy altas de éxito y reduce el diámetro biacromial entre dos y tres centímetros: se sigue la extremidad posterior hasta el codo flexionado, se desliza el antebrazo cruzando el tórax fetal y se extrae por la cara (vigilar fractura humeral transitoria). Si la paciente tiene movilidad, girarla a cuatro puntos (maniobra de Gaskin) aprovecha la gravedad.",
                            "Si tras pocos minutos persiste el bloqueo (el pH arterial umbilical desciende ~0.01 a 0.04 por minuto; ideal resolver en <5 min), se escalan maniobras heroicas: fractura intencional de clavícula, sinfisiotomía excepcional o maniobra de Zavanelli (reposición cefálica vaginal bajo relajación uterina con terbutalina o nitroglicerina seguida de cesárea inmediata). Posparto se vigila estrechamente hemorragia (HPP) y desgarros del esfínter anal (OASIS).",
                        ],
                        "ejercicio": {
                            "pregunta": "Tras diagnosticar distocia de hombros, un asistente pide aplicar «solo un empujón suave sobre el fondo uterino» porque no hay avance en 30 segundos con McRoberts. ¿Qué orden das y qué maniobra sustituye a ese empujón?",
                            "respuesta": "Rechazar categóricamente la presión fúndica (Kristeller) por riesgo de empotramiento severo, avulsión braquial y rotura uterina. En su lugar, indicar presión suprapúbica lateralizada (Mazzanti/Rubin I) sobre la cara posterior del hombro anterior manteniendo McRoberts, o pasar a maniobras internas.",
                        },
                    },
                    {
                        "titulo": "Presentación pélvica: tipos, versión cefálica externa y vía de parto",
                        "rotulos": [
                            "Variedades y riesgo de prolapso de cordón",
                            "Versión cefálica externa (ACOG PB 221)",
                            "Contraindicaciones y profilaxis Rh en VCE",
                            "Evidencia y selección para parto vaginal",
                        ],
                        "puntos": [
                            "La presentación pélvica afecta de 3 a 4 % de los embarazos al término y se divide en tres tipos: franca o nalgas puras (60–70 %, caderas flexionadas y rodillas extendidas, menor riesgo de prolapso), completa (caderas y rodillas flexionadas) e incompleta o de pies/rodillas (con riesgo de prolapso de cordón de hasta 15–18 %, contraindicando parto vaginal planificado).",
                            "Siguiendo ACOG PB 221 (2020), debe ofrecerse versión cefálica externa (VCE) a todas las mujeres elegibles con gestación única pélvica a partir de las 36+0 semanas (ideal entre 36 y 37 semanas), con tasa promedio de éxito cercana al 58 %. La administración de tocolítico beta-agonista (como terbutalina 0.25 mg SC) y la analgesia neuroaxial selectiva incrementan significativamente el éxito del procedimiento.",
                            "La VCE exige monitoreo fetal continuo, disponibilidad inmediata de quirófano y se contraindica ante cualquier indicación de cesárea (placenta previa, vasa previa, cesárea clásica previa), desprendimiento placentario, sangrado reciente, oligohidramnios grave, anomalía uterina mayor, bienestar fetal anormal o gestación múltiple para el gemelo A. Toda mujer Rh negativa no sensibilizada recibe 300 mcg IM de anti-D tras la maniobra.",
                            "Aunque el Term Breech Trial (2000) redujo la morbimortalidad perinatal con cesárea programada a las 39 semanas, ACOG y RCOG aceptan parto vaginal pélvico planificado en centros con protocolo y operador experimentado cuando se cumplen criterios estrictos: variedad franca o completa, peso 2,500–3,800 g, cabeza flexionada sin hiperextensión, pelvimetría clínica adecuada, inicio espontáneo y quirófano inmediato (maniobras de Bracht, Rojas-Lovset, Mauriceau y fórceps de Piper).",
                        ],
                    },
                    {
                        "titulo": "Parto vaginal instrumentado: clasificación ACOG, prerrequisitos e indicaciones",
                        "rotulos": [
                            "Clasificación por estación y rotación",
                            "Lista estricta de prerrequisitos",
                            "Indicaciones maternas y fetales",
                            "Prueba de parto y doble preparación",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-perioperatorio-mins",
                            "Preparación perioperatoria segura ante parto vaginal operatorio o conversión a cesárea urgente: analgesia eficaz, evaluación de riesgo y vigilancia posparto materna.",
                        ),
                        "puntos": [
                            "ACOG PB 219 (2020) clasifica el parto vaginal asistido según la estación (escala -5 a +5 cm) y rotación: de salida (outlet), con cuero cabelludo visible en introito sin separar labios, cráneo en piso pélvico y rotación <=45°; bajo (low), con vértice >=+2 cm (<=45° o >45°); y medio (mid), de 0 a +1 cm (excepcional). Cualquier aplicación alta sobre estación 0 está contraindicada.",
                            "Antes de tomar fórceps o ventosa deben verificarse todos los prerrequisitos: dilatación cervical completa (10 cm), membranas rotas, cabeza encajada con posición fetal EXACTA conocida (suturas y fontanelas sin confundir caput con descenso), vejiga recién vaciada, analgesia adecuada, pelvis clínica suficiente, peso estimado razonable, consentimiento informado, operador competente y respaldo quirúrgico inmediato.",
                            "Sus indicaciones principales comprenden compromiso fetal agudo (CTG categoría II/III en periodo expulsivo), agotamiento materno o patología cardiopulmonar/neurológica que limita la maniobra de Valsalva, y segundo periodo prolongado según guías actuales (nulípara >3 horas sin analgesia epidural o >4 horas con ella; multípara >2 horas sin epidural o >3 horas con ella).",
                            "En casos técnicamente limítrofes —estación baja con ligera rotación o macrosomía moderada sospechada— se recomienda aplicar concepto de «doble preparación» en quirófano con anestesiología y equipo listos para cesárea inmediata ante falla del primer intento. Si existe duda mínima sobre la variedad de posición o la estación real, la conducta más segura es realizar ecografía intraparto o acudir directamente a cesárea.",
                        ],
                    },
                    {
                        "titulo": "Fórceps frente a ventosa (vacuum): técnica segura, criterios de abandono y riesgos",
                        "rotulos": [
                            "Ventajas y trauma específico de fórceps",
                            "Ventosa: contraindicaciones y hemorragia subgaleal",
                            "Reglas absolutas de abandono",
                            "Riesgo de instrumentación secuencial",
                        ],
                        "puntos": [
                            "Los fórceps obstétricos (Simpson, Elliot, Tucker-McLane, Kielland rotacional o Piper para cabeza última en pélvica) ejercen tracción y, en modelos especializados, rotación controlada. Logran mayor tasa de éxito vaginal que la ventosa y menos cefalohematoma o hemorragia retiniana fetal, pero aumentan significativamente el riesgo materno de laceración vaginal, dolor y desgarro del esfínter anal (OASIS grados III–IV).",
                            "La ventosa o vacuum coloca una copa blanda o rígida sobre el punto de flexión (3 cm delante de la fontanela posterior), generando menor trauma perineal materno. Sin embargo, incrementa cefalohematoma, laceración del cuero cabelludo y hemorragia subgaleal (emergencia neonatal mortal por colección bajo la aponeurosis). Está contraindicada en <34+0 semanas, cara/frente/pélvica, sospecha de coagulopatía fetal o pH previo múltiple.",
                            "Las reglas de abandono (ACOG PB 219 y RCOG) previenen lesiones catastróficas: detener inmediatamente ante falta de descenso claro en tres contracciones con tracción correcta, tiempo total de aplicación superior a 15–20 minutos o máximo tres desprendimientos («pop-offs») de la copa de ventosa (siempre reevaluando tras el primero). Jamás debe aplicarse tracción continua sin contracción materna.",
                            "No debe practicarse instrumentación secuencial rutinaria (colocar fórceps tras una falla de ventosa), pues multiplica exponencialmente el riesgo de hemorragia intracraneal, subgaleal, lesión facial y desgarros OASIS maternos. Solo se consideraría en casos rarísimos con cabeza ya visible en el plano de salida bajo juicio experto, siendo habitualmente preferible pasar a cesárea de urgencia.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante un parto asistido con ventosa en estación +3 cm en una gestante de 39 semanas, la copa se ha desprendido tres veces sin descenso perceptible en la última contracción. ¿Cuál es la conducta segura?",
                            "respuesta": "Abandonar definitivamente el intento de ventosa (criterio de seguridad: máximo tres pop-offs o falta de descenso en tres contracciones), evitar aplicar fórceps secuenciales de rutina y proceder de inmediato a cesárea de urgencia con equipo neonatal avisado por riesgo de hemorragia subgaleal.",
                        },
                    },
                    {
                        "titulo": "Debriefing, lista de verificación, prevención de HPP y documentación médico-legal",
                        "rotulos": [
                            "Elementos obligatorios de la nota clínica",
                            "Inspección posparto de esfínter anal y HPP",
                            "Comunicación con la familia y equipo",
                            "Simulación periódica y análisis causa-raíz",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-seguridad-acr-amfe",
                            "Cultura de seguridad en emergencias obstétricas: listas de verificación, comunicación en asa cerrada, debriefing interprofesional y documentación médico-legal objetiva.",
                        ),
                        "puntos": [
                            "En distocia de hombros o parto instrumentado la documentación objetiva protege al paciente y al equipo: hora exacta de nacimiento cefálico, confirmación de diagnóstico y hombro impactado (derecho o izquierdo materno/fetal), secuencia exacta, orden y duración de cada maniobra, personal participante, hora de extracción corporal, estado neonatal (Apgar, pH de arteria y vena umbilical) y ausencia de presión fúndica.",
                            "Tras toda distocia o aplicación de fórceps/ventosa debe practicarse exploración minuciosa de cérvix, vagina y tacto rectal sistemático para descartar lesiones ocultas del esfínter anal (OASIS), reparándolas en quirófano si existen. Conviene aplicar manejo activo intensificado vigilando HPP según OMS/FIGO/ICM 2025 (>=300 mL con inestabilidad o >=500 mL en 24 horas; oxitocina 20–40 UI/1,000 mL IV lenta y TXA 1 g IV <3 horas).",
                            "Finalizada la emergencia, el obstetra explica con claridad y empatía a la paciente y su familia qué ocurrió, qué maniobras se efectuaron, posibles hallazgos transitorios en el recién nacido (movilidad simétrica de brazos, dolor clavicular o marca de copa), signos de alarma neonatal por hemorragia subgaleal (palidez, somnolencia, aumento de perímetro cefálico) y el riesgo de recurrencia en futuros embarazos.",
                            "El debriefing breve en caliente con todo el equipo permite detectar fallas de comunicación o logística, cuidar el impacto emocional del personal y alimentar revisiones de seguridad sin cultura punitiva. Los hospitales con talleres periódicos de simulación de distocia de hombros han demostrado reducciones sostenidas de parálisis permanente del plexo braquial y mejoras objetivas en los tiempos de resolución.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparación operativa: fórceps frente a ventosa (vacuum)",
                    "columnas": ["Criterio", "Fórceps obstétrico", "Ventosa obstétrica (vacuum)"],
                    "filas": [
                        ["Edad gestacional mínima", "Individualizable (no rutinario <34 s)", "Contraindicada <34+0 sem"],
                        ["Éxito vaginal / trauma materno", "Mayor éxito / mayor riesgo OASIS", "Menor éxito / menor trauma perineal"],
                        ["Riesgo fetal específico", "Marcas faciales, lesión nervio facial", "Cefalohematoma, subgaleal mortal"],
                        ["Reglas de abandono", "Sin descenso en 3 contracciones / 15–20 min", "Máx. 3 pop-offs, 3 contracciones o 15–20 min"],
                        ["Presentación pélvica", "Solo fórceps de Piper (cabeza última)", "Estrictamente contraindicada"],
                    ],
                },
                "banderas_rojas": [
                    "Aplicar presión fúndica (Kristeller) o tracción lateral violenta durante una distocia de hombros.",
                    "Colocar ventosa obstétrica antes de las 34+0 semanas, en presentación pélvica o ante posición fetal desconocida.",
                    "Continuar tirando con ventosa tras tres desprendimientos (pop-offs) o más de 15–20 minutos sin descenso.",
                    "Realizar aplicación secuencial rutinaria de fórceps inmediatamente después de una ventosa fallida.",
                    "Omitir el tacto rectal posparto tras fórceps o distocia pasando por alto un desgarro del esfínter anal (OASIS).",
                    "Dejar sin documentar la hora cabeza-cuerpo, hombro anterior afectado, secuencia de maniobras o pH de cordón umbilical.",
                ],
                "perlas": [
                    "Más de 50 % de las distocias de hombros ocurren en fetos <4,000 g: prepárate siempre y jamás realices maniobra de Kristeller.",
                    "La secuencia McRoberts más presión suprapúbica lateralizada (no fúndica) resuelve hasta 60–90 % de distocias; la extracción del brazo posterior reduce 2–3 cm el diámetro biacromial.",
                    "Ofrece versión cefálica externa (VCE) desde 36+0 semanas en pélvica elegible; recuerda administrar 300 mcg IM de anti-D si la paciente es Rh negativa.",
                    "La ventosa está contraindicada antes de 34 semanas y exige vigilancia neonatal de hemorragia subgaleal (palidez, aumento de perímetro cefálico).",
                    "Criterio de abandono estricto: máximo tres pop-offs, tres contracciones sin descenso o 15–20 minutos totales; evita secuencialidad rutinaria.",
                    "Después de distocia o instrumentación vigila OASIS con tacto rectal y aplica el criterio HPP OMS/FIGO/ICM 2025 (>=300 mL con inestabilidad o >=500 mL en 24 h).",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque dos con las tres destrezas mecánicas decisivas del segundo periodo: distocia de hombros, presentación pélvica y parto vaginal instrumentado. Aquí el cronómetro, la técnica limpia y las prohibiciones claras marcan la diferencia.",
                "puentes": [
                    "Arranquemos con la distocia de hombros: signo de tortuga, por qué casi nunca se predice y qué maniobras están terminantemente prohibidas.",
                    "Repasemos la secuencia escalonada desde McRoberts y suprapúbica hasta extracción del brazo posterior y maniobras de último recurso.",
                    "Pasemos a la presentación pélvica: oferta de versión cefálica externa desde la semana 36 y criterios estrictos de vía de parto.",
                    "Revisemos la clasificación de parto instrumentado y la lista obligatoria de prerrequisitos antes de aplicar cualquier instrumento.",
                    "Comparemos fórceps frente a ventosa, sus contraindicaciones, los tres desprendimientos máximos y por qué evitamos instrumentación secuencial.",
                    "Cerremos con el registro médico-legal impecable, detección de OASIS, vigilancia HPP y debriefing con el equipo y la familia.",
                ],
                "cierre": "Cuando el expulsivo se complica, baja la voz, pide ayuda, prende el cronómetro y respeta el algoritmo: cero Kristeller, cero tracción ciega y criterios estrictos de abandono protegen siempre al binomio.",
            },
            "tarjetas": [
                card("¿Qué es el «signo de la tortuga» y qué criterio temporal define operativamente una distocia de hombros?", "Retracción brusca de la cabeza fetal recién salida contra el periné por impactación del hombro anterior tras el pubis; operativamente intervalo cabeza-cuerpo >60 segundos."),
                card("¿Qué tres acciones quedan estrictamente prohibidas durante la resolución de una distocia de hombros?", "Presión fúndica (maniobra de Kristeller), tracción cervical excesiva o lateral y permitir el pujo materno mientras el hombro permanece impactado."),
                card("¿Qué diferencia la presión suprapúbica (Mazzanti/Rubin I) de la maniobra prohibida de Kristeller?", "La suprapúbica empuja lateralmente sobre el dorso del hombro anterior arriba del pubis para aducirlo y desimpactarlo; Kristeller presiona el fondo uterino y empeora la impactación."),
                card("¿En qué consiste la extracción del brazo posterior (Jacquemier/Barnum) y cuánto reduce el diámetro biacromial?", "Consiste en localizar el brazo posterior cruzado sobre el tórax fetal y deslizarlo hacia afuera por la cara; reduce el diámetro biacromial entre 2 y 3 centímetros."),
                card("¿Qué maniobra heroica de último recurso reposiciona la cabeza fetal dentro de la vagina antes de una cesárea inmediata?", "La maniobra de Zavanelli, realizada bajo relajación uterina aguda (p. ej. terbutalina o nitroglicerina) seguida inmediatamente de laparotomía y cesárea."),
                card("Según ACOG PB 221, ¿desde qué semana se ofrece la versión cefálica externa (VCE) y qué profilaxis se aplica en Rh negativas?", "Desde las 36+0 semanas (ideal 36–37 sem) con éxito aproximado de 58 %; requiere 300 mcg IM de inmunoglobulina anti-D tras el intento en pacientes Rh negativas no sensibilizadas."),
                card("¿En qué variedad de presentación pélvica es mayor el riesgo de prolapso de cordón umbilical (hasta 15–18 %) contraindicando parto vaginal planificado?", "En la presentación pélvica incompleta (de pies o rodillas), frente a la pélvica franca (nalgas puras) que tiene el menor riesgo."),
                card("¿Cómo define ACOG PB 219 el parto instrumentado de salida (outlet), bajo (low) y medio (mid)?", "Salida: cuero cabelludo visible sin separar labios y rotación <=45°; bajo: vértice >=+2 cm; medio: estación 0 a +1 cm. Encima de 0 (alto) está contraindicado."),
                card("¿Cuáles son los prerrequisitos mínimos indispensables antes de aplicar fórceps o ventosa obstétrica?", "Dilatación 10 cm, membranas rotas, cabeza encajada (>=+2 cm) con posición fetal exacta, vejiga vacía, analgesia, pelvis adecuada, consentimiento y respaldo de quirófano."),
                card("¿Por qué está contraindicada la ventosa obstétrica (vacuum) antes de las 34+0 semanas y cuál es su complicación fetal más temida?", "Por altísimo riesgo de hemorragia intraventricular y coagulopatía craneal en prematuros; su complicación neonatal más letal es la hemorragia subgaleal."),
                card("¿Cuáles son las tres reglas clásicas de abandono del parto instrumentado con ventosa?", "Máximo tres desprendimientos (pop-offs) de la copa, falta de descenso tras tres contracciones correctas o duración total superior a 15–20 minutos."),
                card("¿Qué información específica debe quedar siempre escrita en la nota médico-legal tras una distocia de hombros?", "Hora cabeza y cuerpo, lado del hombro anterior impactado, secuencia/orden/duración de maniobras, personal asistente, confirmación de cero presión fúndica, Apgar/pH cordón y tacto rectal posparto."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Atiendes un expulsivo de 40+1 semanas en madre diabética: emerge la cabeza, se retrae contra el periné y tras 60 segundos con tracción axial suave no desciende el hombro anterior. ¿Cuál es la primera secuencia de maniobras correcta?",
                    [
                        ("Anunciar distocia, pedir ayuda, cronometrar, suspender pujo, ejecutar McRoberts y presión suprapúbica lateralizada sobre el hombro anterior", True, "Exacto: McRoberts más presión suprapúbica (Mazzanti/Rubin I) resuelve entre 60 y 90 % de los casos sin lesionar el plexo."),
                        ("Aplicar presión fúndica (Kristeller) intensa y tracción lateral inmediata de la cabeza", False, "Prohibido: agrava la impactación y causa rotura uterina y avulsión del plexo braquial."),
                        ("Realizar episiotomía mediolateral profunda esperando que por sí sola libere el hueso púbico", False, "La episiotomía no libera una impactación ósea; solo facilita espacio para la mano en maniobras internas."),
                        ("Colocar una copa de ventosa directamente sobre la cara fetal para tirar", False, "Totalmente absurdo y gravemente lesivo."),
                    ],
                ),
                preg(
                    2,
                    "Una distocia de hombros no se resuelve con McRoberts ni presión suprapúbica tras 60 segundos. Al introducir la mano decides efectuar una maniobra de altísima eficacia que reduce 2–3 cm el diámetro biacromial. ¿A cuál corresponde?",
                    [
                        ("Tracción axilar anterior brusca desde el pubis", False, "Eleva enormemente riesgo de parálisis braquial."),
                        ("Extracción del brazo posterior (Jacquemier / Barnum)", True, "Correcto: deslizar el antebrazo posterior flexionado sobre el tórax reduce inmediatamente 2–3 cm el diámetro biacromial."),
                        ("Empujar nuevamente sobre el fondo uterino entre dos ayudantes", False, "Kristeller está absolutamente proscrito."),
                        ("Aumentar la oxitocina al doble para que puje más fuerte", False, "Incrementa la fuerza de impactación contra la sínfisis del pubis."),
                    ],
                ),
                preg(
                    3,
                    "¿Qué porcentaje aproximado de distocias de hombros ocurre en recién nacidos con peso menor a 4,000 gramos, justificando la preparación constante en cualquier parto?",
                    [
                        ("Menos del 5 %", False, "Subestima drásticamente la impredecibilidad real del evento."),
                        ("Aproximadamente 10 %", False, "Sigue siendo mucho mayor en la práctica clínica."),
                        ("Más de la mitad (>50 %)", True, "Correcto: aunque la macrosomía eleva el riesgo relativo, más del 50 % de los casos se presentan en fetos <4,000 g."),
                        ("Ninguna, solo ocurre sobre 5,000 gramos", False, "Mito peligroso desmentido ampliamente por la evidencia epidemiológica."),
                    ],
                ),
                preg(
                    4,
                    "Una paciente primigesta Rh negativa no sensibilizada de 36+3 semanas acude con feto único en presentación pélvica franca, placenta posterior fúndica y BVM de 5 cm sin contraindicaciones. ¿Qué conducta recomienda ACOG PB 221?",
                    [
                        ("Prohibir versión cefálica externa por ser primigesta", False, "La nuliparidad reduce ligeramente el éxito pero no contraindica la VCE."),
                        ("Programar inducción con misoprostol en presentación pélvica", False, "No se recomienda inducción de pélvica ni sin criterios estrictos de parto vaginal."),
                        ("Realizar VCE en el consultorio sin equipo de monitoreo ni quirófano de respaldo", False, "Requiere ambiente hospitalario con CTG y capacidad de cesárea urgente."),
                        ("Ofrecer versión cefálica externa bajo monitoreo fetal continuo, valorar tocolítico y aplicar 300 mcg IM de anti-D posterior al procedimiento", True, "Correcto: debe ofrecerse VCE desde 36+0 sem con profilaxis anti-D obligatoria en Rh negativas."),
                    ],
                ),
                preg(
                    5,
                    "¿En qué situación obstétrica se encuentra CONTRAINDICADA la aplicación de ventosa obstétrica (vacuum)?",
                    [
                        ("Gestación de 32+5 semanas con sospecha de compromiso fetal en estación +2 cm", True, "Correcto: la ventosa está estrictamente contraindicada antes de las 34+0 semanas por alto riesgo de hemorragia intraventricular."),
                        ("Gestación de 39+2 semanas en estación +3 cm con agotamiento materno", False, "Escenario típico apropiado para ventosa si cumple prerrequisitos."),
                        ("Segunda etapa con analgesia epidural de 4 horas y vértice visible en introito", False, "Corresponde a parto asistido de salida en embarazo de término."),
                        ("Paciente con cardiopatía materna que requiere abreviar el Valsalva en semana 38", False, "Indicación materna clásica si se cumplen requisitos."),
                    ],
                ),
                preg(
                    6,
                    "Al asistir un parto vaginal con ventosa, notas dos desprendimientos previos y ahora la copa se vuelve a desprender por tercera vez sin progreso tras tres contracciones. ¿Cuál es la decisión obligada?",
                    [
                        ("Cambiar a una copa rígida y realizar tres intentos adicionales", False, "Duplicar intentos tras tres pop-offs eleva dramáticamente riesgo de hemorragia subgaleal."),
                        ("Aplicar fórceps rotacionales altos de rescate inmediatamente", False, "La instrumentación secuencial rutinaria multiplica hemorragia intracraneal y desgarros OASIS."),
                        ("Abandonar el parto instrumentado, realizar cesárea de urgencia y alertar a neonatología para vigilar hemorragia subgaleal", True, "Exacto: cumplir los criterios de abandono (máx. 3 pop-offs) salva al neonato de lesiones catastróficas."),
                        ("Esperar dos horas más con oxitocina alta antes de decidir", False, "Inapropiado ante falla de parto asistido con indicación de término."),
                    ],
                ),
                preg(
                    7,
                    "Comparada con la ventosa obstétrica, ¿cuál es el perfil típico de ventajas y complicaciones de los fórceps obstétricos?",
                    [
                        ("Menor éxito de parto vaginal y nulo riesgo de desgarros perineales", False, "Es exactamente al revés: los fórceps logran más éxito pero causan más desgarro perineal."),
                        ("Mayor tasa de éxito vaginal y menor cefalohematoma/subgaleal, a costa de mayor riesgo materno de desgarro del esfínter anal (OASIS)", True, "Correcto: el perfil diferencial fórceps vs ventosa guía la elección según contexto clínico."),
                        ("Son el instrumento de elección en presentación de frente y cara sin rotación", False, "Presentación de frente impide parto vaginal y no admite instrumentación."),
                        ("Cero riesgo de marcas faciales ni parálisis transitoria del nervio facial", False, "Los fórceps sí pueden ocasionar abrasiones faciales y neuropraxia facial transitoria."),
                    ],
                ),
                preg(
                    8,
                    "Después de resolver exitosamente una distocia de hombros con McRoberts y brazo posterior, ¿qué exploración posparto y umbral de sangrado debes aplicar?",
                    [
                        ("Dar alta directa a recuperación sin tacto rectal y actuar solo si sangra >=1,200 mL", False, "Puede ocultar un OASIS grave y retrasar el tratamiento de HPP."),
                        ("Administrar oxitocina 40 UI en bolo IV rápido profiláctico a todas las pacientes", False, "Nunca se administra oxitocina en bolo IV rápido."),
                        ("Omitir registro escrito del tiempo cabeza-cuerpo si el Apgar fue mayor de 7", False, "La documentación completa es obligatoria independientemente del Apgar inicial."),
                        ("Inspección cuidadosa de cérvix/vagina más tacto rectal sistemático para descartar OASIS y activar paquete HPP OMS/FIGO/ICM 2025 desde >=300 mL con inestabilidad o >=500 mL en 24 h", True, "Correcto: garantiza detección temprana de trauma esfinteriano y hemorragia posparto."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Resolución segura de distocia de hombros tras expulsivo instrumentado",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una secundigesta de 39+4 semanas con diabetes gestacional y cuatro horas de segundo periodo con analgesia epidural. La exploración muestra dilatación completa, membranas rotas, vejiga vacía, estación +3 cm y occípito-anterior exacta. Decides abreviar el expulsivo. ¿Qué prerrequisitos verificaste y qué regla de abandono estableces si eliges ventosa?",
                        "opciones": [
                            {"t": "Posición exacta conocida, estación >=+2 cm, >=34 semanas, analgesia y respaldo quirúrgico; abandonar si hay 3 pop-offs, 3 contracciones sin descenso o 15–20 min", "ok": True, "ir": "n2", "fb": "Lista de verificación impecable conforme a ACOG PB 219."},
                            {"t": "No se requiere saber posición exacta ni vaciar vejiga siempre que sea de término", "ok": False, "ir": "n1", "fb": "Aplicar instrumentos con posición desconocida o vejiga llena multiplica lesiones fetales y maternas."},
                            {"t": "Se permiten hasta ocho pop-offs si la frecuencia cardíaca es mayor de 110 lpm", "ok": False, "ir": "n1", "fb": "Inaceptable: más de tres desprendimientos dispara la hemorragia subgaleal."},
                        ],
                    },
                    "n2": {
                        "texto": "Con una sola contracción de tracción suave emerge la cabeza fetal, pero inmediatamente se retrae contra el periné (signo de la tortuga) y el hombro anterior queda bloqueado. ¿Cuál es la primera secuencia inmediata?",
                        "opciones": [
                            {"t": "Pedir a dos asistentes aplicar Kristeller fuerte mientras tiras lateralmente hacia el suelo", "ok": False, "ir": "n2", "fb": "Acción prohibida de altísimo riesgo de avulsión del plexo braquial y rotura uterina."},
                            {"t": "Anunciar distocia, pedir ayuda, iniciar cronómetro en voz alta, suspender pujo y ejecutar McRoberts más presión suprapúbica lateralizada sobre dorso de hombro anterior", "ok": True, "ir": "n3", "fb": "Secuencia ejemplar: ordenada, cronometrada y libre de maniobras dañinas."},
                            {"t": "Hacer una episiotomía amplia antes de intentar McRoberts", "ok": False, "ir": "n2", "fb": "La episiotomía no corrige la impactación ósea; inicia siempre por McRoberts y suprapúbica."},
                        ],
                    },
                    "n3": {
                        "texto": "Al no liberarse en 45 segundos logras extraer el brazo posterior (Jacquemier) con nacimiento rápido a los dos minutos 20 segundos. ¿Qué acciones cierran de forma segura la atención?",
                        "opciones": [
                            {"t": "Omitir tacto rectal y no anotar quién hizo cada maniobra para abreviar el expediente", "ok": False, "ir": "n3", "fb": "Incumple seguridad obstétrica y estándares médico-legales."},
                            {"t": "No informar nada a la familia porque el bebé ya lloró", "ok": False, "ir": "n3", "fb": "Es esencial explicar con empatía lo ocurrido y signos de alarma neonatal (subgaleal, plexo)."},
                            {"t": "Tomar gasometría de cordón, descartar OASIS con tacto rectal, vigilar HPP OMS/FIGO/ICM 2025, realizar debriefing con el equipo/familia y documentar secuencia y tiempos exactos", "ok": True, "ir": "fin", "fb": "Atención integral de excelencia técnica, clínica y médico-legal."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la simulación de parto asistido y distocia de hombros: verificación de prerrequisitos, reglas de abandono, algoritmo cronometrado sin Kristeller, prevención de OASIS/HPP y documentación objetiva.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Practice Bulletin No. 178 — Shoulder Dystocia", "anio": 2017, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2017/05/shoulder-dystocia"},
                {"nombre": "RCOG Green-top Guideline No. 42 — Shoulder Dystocia", "anio": 2012, "url": "https://www.rcog.org.uk/guidance/browse-all-guidance/green-top-guidelines/shoulder-dystocia-green-top-guideline-no-42/"},
                {"nombre": "ACOG Practice Bulletin No. 221 — External Cephalic Version", "anio": 2020, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2020/09/external-cephalic-version"},
                {"nombre": "ACOG Practice Bulletin No. 219 — Operative Vaginal Birth", "anio": 2020, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2020/04/operative-vaginal-birth"},
                {"nombre": "WHO, FIGO & ICM — Consolidated Guidelines for Prevention, Diagnosis and Treatment of Postpartum Haemorrhage", "anio": 2025, "url": "https://www.who.int/publications/i/item/9789240085398"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_gyo_block(2, build_lessons(), anio="R2")
