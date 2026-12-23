"""Generador de Ginecología y Obstetricia R1 Bloque 3: Urgencias Obstétricas de Primera Línea y Pérdida Gestacional.
Produce apps/study/galeria/gyo-r1-b3.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en gyo.json (1,880–2,050 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gyo_helpers import card, fig_png, fig_svg, preg, save_gyo_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "gyo-r1-b3-svg-hemorragia-1t",
        "Hemorragia del primer trimestre",
        "Estabilización ABCDE · Espectro del aborto · Aborto séptico · Misoprostol y AMEU · Anti-D",
        [
            (
                "EVALUACIÓN INICIAL",
                "Estabilidad y exclusión de ectópico",
                "Vitales, índice de choque, dos vías IV, grupo y Rh, BH y beta-hCG. Descartar embarazo ectópico antes de diagnosticar aborto.",
            ),
            (
                "ESPECTRO CLÍNICO",
                "Amenaza, incompleto, diferido y séptico",
                "Especuloscopía confirma orificio cervical y restos. USG: LCC >=7 mm sin LCF o saco medio >=25 mm sin embrión.",
            ),
            (
                "EVACUACIÓN SEGURA",
                "Mifepristona + misoprostol o AMEU",
                "Médico: mifepristona 200 mg VO + misoprostol 800 mcg vaginal. Quirúrgico: AMEU preferida sobre legrado cortante.",
            ),
            (
                "PROTECCIÓN RhD",
                "Aborto séptico y profilaxis anti-D",
                "Séptico: antibióticos IV de amplio espectro y evacuación urgente. Inmunoglobulina anti-D en Rh negativas no sensibilizadas.",
            ),
        ],
        nota="Toda mujer en edad fértil con sangrado y dolor pélvico tiene embarazo ectópico hasta demostrar lo contrario.",
    )
    write_clinical_svg(
        "gyo-r1-b3-svg-ectopico-mola",
        "Embarazo ectópico y enfermedad trofoblástica",
        "PUL y zona discriminatoria · Criterios de metotrexato · Cirugía · Mola completa y parcial",
        [
            (
                "SOSPECHA Y PUL",
                "beta-hCG seriada y USG transvaginal",
                "Repetir beta-hCG cada 48 h y vigilar ascenso anormal. Zona discriminatoria conservadora: 3,510 mUI/mL antes de descartar IUP.",
            ),
            (
                "METOTREXATO",
                "Criterios estrictos ACOG PB 193",
                "Solo si estable, sin actividad cardiaca fetal y masa <3.5 cm. Dosis única 50 mg/m² IM; descenso >=15 % entre días 4 y 7.",
            ),
            (
                "MANEJO QUIRÚRGICO",
                "Salpingectomía vs. salpingostomía",
                "Indicado si inestable, ruptura, LCF positiva, masa >=3.5 cm o falla médica. Laparoscopía de elección si estable.",
            ),
            (
                "MOLA HIDATIFORME",
                "Completa vs. parcial y seguimiento hCG",
                "Completa: diploide paterna sin embrión y tormenta de nieve. Parcial: triploide con tejido fetal. Aspiración y hCG seriada.",
            ),
        ],
        nota="Nunca administrar metotrexato ante inestabilidad hemodinámica, líquido libre en Morison o embarazo intrauterino no descartado.",
    )
    write_clinical_svg(
        "gyo-r1-b3-svg-hpp-codigo-mater",
        "Hemorragia posparto y Código Mater",
        "OMS/FIGO/ICM 2025 · Regla de las 4 T · Oxitocina segura · TXA · Bakri y TANN",
        [
            (
                "DEFINICIÓN 2025",
                "Umbral >=300 mL o >=500 mL en 24 h",
                "Pérdida >=300 mL con inestabilidad hemodinámica o >=500 mL activa de inmediato el paquete MOTIVE y Código Mater.",
            ),
            (
                "REGLA DE LAS 4 T",
                "Tono, trauma, tejido y trombina",
                "Atonía (70 %), desgarros/ruptura (20 %), retención/acretismo (10 %) y coagulopatía (1 %). Explorar canal y vaciar vejiga.",
            ),
            (
                "FÁRMACOS CLAVE",
                "Oxitocina en infusión y TXA precoz",
                "Oxitocina 20–40 UI en 1,000 mL IV lenta (nunca bolo rápido). TXA 1 g IV <=3 h; evitar ergometrina en hipertensión.",
            ),
            (
                "RESCATE Y PTM",
                "Bakri, TANN y reanimación 1:1:1",
                "Compresión bimanual, balón de Bakri y traje antichoque no neumático. Meta de fibrinógeno >=200 mg/dL y control térmico.",
            ),
        ],
        nota="La cuantificación objetiva con paños calibrados y la respuesta en equipo salvan más vidas que la estimación visual.",
    )
    write_clinical_svg(
        "gyo-r1-b3-svg-hipertensivos-r1",
        "Estados hipertensivos del embarazo (R1)",
        "Clasificación · AAS 150 mg · MgSO4 y ajuste renal · HTA grave aguda · Mantenimiento seguro",
        [
            (
                "DIAGNÓSTICO",
                "Criterios de severidad sin proteinuria",
                "PA >=160/110, plaquetas <100 mil, AST/ALT >=2x, Cr >1.1 mg/dL, edema pulmonar o síntomas cerebrales/visuales.",
            ),
            (
                "PREVENCIÓN AAS",
                "150 mg nocturnos semanas 12 a 36",
                "GPC-IMSS-028-22, FIGO e ISSHP recomiendan 150 mg/día (ACOG/USPSTF citan 81 mg) ante >=1 factor alto o >=2 moderados.",
            ),
            (
                "MAGNESIO SEGURO",
                "Impregnación 4–6 g y ajuste renal",
                "Si Cr >1.1 mg/dL o diuresis <30 mL/h: bajar a 1 g/h o suspender. Vigilar reflejo patelar, FR >=12 y Mg sérico.",
            ),
            (
                "HTA GRAVE AGUDA",
                "Algoritmo ACOG CO 767 (<60 min)",
                "Labetalol IV 20->40->80 mg (máx 300), hidralazina IV 5–10 mg o nifedipino VO inmediato 10–20 mg sin acceso IV.",
            ),
        ],
        nota="Mantenimiento oral: labetalol 100–200 mg c/12 h o nifedipino LP 30–60 mg c/24 h; prohibidos IECA, ARA-II y amlodipino 1.a línea.",
    )
    write_clinical_svg(
        "gyo-r1-b3-svg-infecciones-obstetricas",
        "Infecciones obstétricas frecuentes",
        "SGB intraparto · IVU y pielonefritis · Sepsis 1–2 L · Triple I · Endometritis posparto",
        [
            (
                "TAMIZAJE SGB",
                "Cultivo positivo: profilaxis siempre",
                "Tamizaje 36 0/7–37 6/7 sem (ACOG CO 797). SGB positivo indica penicilina IV intraparto sin exigir >=18 h de ruptura.",
            ),
            (
                "IVU EN GESTACIÓN",
                "Cistitis frente a pielonefritis",
                "Tratar toda bacteriuria asintomática. Nitrofurantoína solo en cistitis; nunca en pielonefritis (ceftriaxona IV y vigilar pulmón).",
            ),
            (
                "SEPSIS OBSTÉTRICA",
                "Bolo 1–2 L con reevaluación dinámica",
                "SMFM Consult 47: evitar 30 mL/kg fijo por riesgo de edema pulmonar. Antibióticos <=1 h, lactato y norepinefrina si choque.",
            ),
            (
                "TRIPLE I",
                "Corioamnionitis y endometritis",
                "Triple I: ampicilina + gentamicina (no obliga a cesárea). Endometritis: clindamicina + gentamicina hasta 24–48 h afebril.",
            ),
        ],
        nota="Evitar AINE desde semana 20 por oligohidramnios (FDA 2020) y contraindicados tras semana 30 por cierre del conducto arterioso.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b3-hemorragia-primer-trimestre",
            "numero": 1,
            "anio": "R1",
            "bloque": 3,
            "titulo": "Hemorragia del primer trimestre",
            "subtitulo": "Evaluación hemodinámica inicial, espectro clínico del aborto espontáneo, aborto séptico, criterios ultrasonográficos de pérdida gestacional temprana, manejo médico con misoprostol y aspiración manual endouterina (AMEU)",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo de sangrado en primer trimestre: ABCDE, exclusión de ectópico, criterios USG de pérdida temprana, mifepristona + misoprostol, AMEU y profilaxis anti-D",
            "preguntaInicial": "Una mujer de 26 años, G2P1, con nueve semanas de amenorrea y prueba de embarazo positiva llega a urgencias con sangrado transvaginal moderado, cólico hipogástrico y tensión arterial de 98/62 mmHg con frecuencia cardiaca de 108 lpm: ¿qué pasos ejecutas en los primeros diez minutos antes de atribuir el cuadro a un aborto espontáneo?",
            "resumen": {
                "intro": "La hemorragia transvaginal durante las primeras doce semanas ocurre en cerca de uno de cada cuatro embarazos clínicos y representa uno de los motivos de urgencia más frecuentes para el residente de primer año. Aunque la mayoría corresponde a amenaza de aborto o pérdida gestacional temprana, el abordaje sistemático exige estabilizar primero la hemodinamia, excluir un embarazo ectópico o molar, definir el tipo de aborto mediante especuloscopía y ultrasonido transvaginal, y ofrecer manejo médico o aspiración manual endouterina con trato empático y prevención de aloinmunización RhD.",
                "secciones": [
                    {
                        "titulo": "Evaluación hemodinámica inicial y exclusión obligatoria de ectópico",
                        "rotulos": [
                            "ABCDE e índice de choque",
                            "Historia obstétrica y síntomas",
                            "Especuloscopía y tacto bimanual",
                            "Estudios basales y grupo Rh",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b3-svg-hemorragia-1t",
                            "Mapa integrador de atención de la hemorragia del primer trimestre: estabilización, diagnóstico diferencial, evacuación segura y prevención RhD.",
                        ),
                        "puntos": [
                            "Toda paciente en edad reproductiva con sangrado vaginal o dolor abdominal bajo se valora primero bajo el esquema ABCDE con signos vitales completos, oximetría y cálculo del índice de choque (frecuencia cardiaca dividida entre presión sistólica). Un valor mayor o igual a 0.9 obliga a colocar dos vías periféricas de calibre grueso, tomar muestras sanguíneas e iniciar reanimación con cristaloides balanceados mientras se identifica la causa.",
                            "La anamnesis dirigida precisa fecha de última menstruación confiable, regularidad de ciclos, cantidad de sangrado en toallas por hora, expulsión de vesículas o tejido organizado, fiebre, mareo, dolor referido al hombro por irritación frénica y factores de riesgo de ectópico como infección pélvica previa, cirugía tubaria o uso de dispositivo intrauterino.",
                            "La especuloscopía estéril permite visualizar sangrado activo, descartar lesiones cervicales, laceraciones o pólipos, retirar suavemente tejido retenido en el orificio cervical con pinza de anillos —maniobra que suele reducir el dolor vasovagal y la hemorragia— y evaluar si el orificio cervical interno está abierto o cerrado antes del tacto bimanual suave.",
                            "Los laboratorios indispensables comprenden biometría hemática completa, grupo sanguíneo con factor Rh, cuantificación sérica de fracción beta de gonadotropina coriónica humana (beta-hCG) y pruebas cruzadas si existe hipovolemia. Hasta documentar un embarazo intrauterino inequívoco mediante ultrasonido, el embarazo ectópico permanece abierto como diagnóstico diferencial prioritario en urgencias.",
                        ],
                    },
                    {
                        "titulo": "Espectro clínico del aborto y criterios ultrasonográficos de pérdida",
                        "rotulos": [
                            "Amenaza y aborto inevitable",
                            "Aborto incompleto y completo",
                            "Aborto diferido y anembriónico",
                            "Criterios estrictos de viabilidad",
                        ],
                        "puntos": [
                            "La amenaza de aborto cursa con sangrado escaso o moderado, dolor leve y orificio cervical interno cerrado en presencia de gestación intrauterina viva; alrededor de la mitad continúa favorablemente sin necesidad de progesterona rutinaria salvo indicación selectiva en pérdidas previas recurrentes. El aborto en evolución o inevitable presenta dilatación cervical y rotura de membranas o contracciones dolorosas con expulsión inminente.",
                            "El aborto incompleto se caracteriza por expulsión parcial de productos de la concepción con orificio cervical aún abierto, útero menor que la edad gestacional esperada, sangrado persistente y material heterogéneo intracavitario. En el aborto completo, el sangrado cede, el cuello se cierra y la cavidad endometrial aparece vacía y delgada, aunque sin ultrasonido previo confirmado siempre se correlaciona con descenso de beta-hCG.",
                            "El aborto diferido describe la retención intrauterina de un embrión sin actividad cardiaca, mientras que la gestación anembriónica muestra un saco gestacional intrauterino vacío sin polo embrionario detectable. Ambos pueden cursar con sangrado mínimo o asintomáticos y requieren criterios ultrasonográficos rigurosos antes de interrumpir el embarazo para evitar dañar una gestación deseada temprana.",
                            "De acuerdo con el consenso radiológico internacional adoptado por el Colegio Americano de Obstetras y Ginecólogos, se confirma pérdida gestacional temprana ante una longitud cráneo-caudal mayor o igual a 7 milímetros sin latido cardiaco fetal, un diámetro medio del saco gestacional mayor o igual a 25 milímetros sin embrión, o ausencia de embrión con latido tras 14 días desde visualizar un saco sin vesícula vitelina (o 11 días con vesícula vitelina).",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer estable de siete semanas por fecha incierta presenta en ultrasonido transvaginal un saco gestacional intrauterino de 20 milímetros de diámetro medio con vesícula vitelina visible y sin embrión. ¿Confirmas pérdida gestacional hoy o qué conducta ejecutas?",
                            "respuesta": "No se confirma pérdida gestacional porque el saco es menor de 25 milímetros. Es un embarazo intrauterino de viabilidad incierta: debes dar signos de alarma y repetir el ultrasonido transvaginal en al menos 11 días (o 7 a 10 días para seguimiento según disponibilidad) buscando embrión con actividad cardiaca.",
                        },
                    },
                    {
                        "titulo": "Aborto séptico y prevención de aloinmunización RhD",
                        "rotulos": [
                            "Reconocimiento del aborto séptico",
                            "Antibióticos y evacuación urgente",
                            "Indicaciones de inmunoglobulina anti-D",
                            "Errores frecuentes con Rh negativo",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-hematopoyesis-hemostasia",
                            "Vigilancia de anemia aguda, coagulopatía asociada a sepsis obstétrica o retención prolongada y compatibilidad sanguínea RhD en urgencias.",
                        ),
                        "puntos": [
                            "El aborto séptico es una emergencia ginecoobstétrica potencialmente mortal que suele asociarse a instrumentación no segura o retención prolongada de restos ovulares. Se manifiesta con fiebre mayor o igual a 38 °C, escalofríos, dolor hipogástrico intenso, hipersensibilidad uterina y anexial, loquios purulentos o fétidos, taquicardia, leucocitosis e hipotensión o alteración del estado mental cuando progresa a choque séptico.",
                            "Su tratamiento no admite demora ni manejo ambulatorio: se obtienen dos juegos de hemocultivos y cultivos endocervicales, se inicia reanimación hídrica balanceada y antibióticos intravenosos de amplio espectro de inmediato —por ejemplo clindamicina 900 miligramos cada 8 horas más gentamicina 5 miligramos por kilogramo cada 24 horas ajustada por función renal, o ampicilina, gentamicina y metronidazol— seguidos de evacuación uterina expedita una vez iniciada la cobertura.",
                            "La prevención de la aloinmunización RhD exige tipificar a toda paciente con hemorragia del primer trimestre. En mujeres Rh negativas no sensibilizadas con pareja Rh positiva o desconocida se administra inmunoglobulina anti-D intramuscular dentro de las 72 horas posteriores al sangrado o procedimiento: la dosis de 50 microgramos basta antes de las 12 semanas según guías norteamericanas, pero en México suele emplearse la presentación estándar de 300 microgramos (1,500 unidades).",
                            "Omitir la tipificación Rh o diferir la profilaxis tras una aspiración manual endouterina expone a futuras gestaciones a enfermedad hemolítica perinatal. Conviene recordar también que si existe duda sobre sensibilización previa, un rastreo de anticuerpos irregulares (Coombs indirecto) ayuda a documentar que no haya aloinmunización establecida; además, algunos consensos recientes como la Organización Mundial de la Salud individualizan su necesidad bajo 12 semanas en aborto médico espontáneo sin instrumentación.",
                        ],
                    },
                    {
                        "titulo": "Manejo expectante y manejo médico con mifepristona y misoprostol",
                        "rotulos": [
                            "Candidatas a conducta expectante",
                            "Esquema combinado recomendado",
                            "Misoprostol en monoterapia",
                            "Contraindicaciones y efectos esperados",
                        ],
                        "puntos": [
                            "La conducta expectante es una opción válida hasta por ocho semanas en pacientes estables y con aborto incompleto o diferido sin infección ni hemorragia severa, alcanzando tasas de expulsión completa cercanas a 80 % en aborto incompleto y menores en aborto diferido. Siempre debe pactarse acceso rápido a urgencias, seguimiento clínico y preferencia informada de la paciente.",
                            "En la pérdida gestacional temprana menor de 12 semanas, el estándar médico más eficaz descrito por el Colegio Americano de Obstetras y Ginecólogos (Boletín de Práctica 200) y la Organización Mundial de la Salud combina mifepristona 200 miligramos vía oral seguida 24 horas después por misoprostol 800 microgramos vía vaginal, bucal o sublingual, logrando expulsión completa superior a 83 % frente a 67 % con misoprostol solo.",
                            "Cuando no se dispone de mifepristona, se administra misoprostol 800 microgramos vía vaginal (preferible por menores efectos gastrointestinales) o sublingual; si no ocurre expulsión completa, puede repetirse una segunda dosis de 800 microgramos tras un mínimo de 3 horas y dentro de los primeros 7 días. Se acompaña de analgesia adecuada con ibuprofeno o paracetamol y antieméticos según necesidad.",
                            "El manejo médico está contraindicado ante inestabilidad hemodinámica, sepsis o aborto séptico, anemia grave, coagulopatía activa, sospecha de embarazo ectópico o molar, dispositivo intrauterino no retirado y alergia a prostaglandinas. Se debe advertir que el sangrado intenso con coágulos, cólicos, náusea, diarrea y febrícula autolimitada durante las primeras 24 horas son esperables, pero empapar más de dos toallas grandes por hora durante dos horas consecutivas obliga a acudir a urgencias.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 31 años con diagnóstico confirmado de aborto diferido de ocho semanas desea evitar quirófano, está hemodinámicamente estable, afebril y cuenta con hemoglobina de 12.1 g/dL. ¿Qué esquema farmacológico ofrece mayor tasa de éxito sin requerir aspiración posterior?",
                            "respuesta": "Mifepristona 200 miligramos vía oral seguida 24 horas después de misoprostol 800 microgramos vía vaginal, bucal o sublingual, junto con analgesia oral, consejería sobre signos de alarma y cita de verificación en una a dos semanas.",
                        },
                    },
                    {
                        "titulo": "Manejo quirúrgico: aspiración manual endouterina frente a legrado",
                        "rotulos": [
                            "Ventajas de la AMEU",
                            "Preparación cervical y profilaxis",
                            "Indicaciones de evacuación quirúrgica",
                            "Complicaciones que debes vigilar",
                        ],
                        "puntos": [
                            "La aspiración manual endouterina (AMEU) constituye el método quirúrgico de elección en pérdidas del primer trimestre frente al legrado uterino instrumentado cortante. Emplea cánulas plásticas flexibles conectadas a una jeringa de vacío manual de 60 mililitros bajo bloqueo paracervical y analgesia multimodal, reduciendo significativamente el dolor, el sangrado, la estancia hospitalaria, el riesgo de perforación y las sinequias uterinas del síndrome de Asherman.",
                            "El procedimiento ofrece resolución rápida mayor al 98 % y permite enviar tejido para estudio anatomopatológico cuando se sospecha enfermedad trofoblástica o cuando se busca confirmar vellosidades coriales para excluir embarazo ectópico oculto. Se recomienda profilaxis antibiótica con doxiciclina 200 miligramos vía oral en dosis única una hora antes del procedimiento quirúrgico conforme al Boletín de Práctica 200.",
                            "La evacuación quirúrgica inmediata se indica ante sangrado abundante con compromiso hemodinámico, aborto séptico una vez iniciados antibióticos intravenosos, fracaso o contraindicación del manejo médico, anemia moderada a grave o preferencia explícita de la paciente por concluir el evento en un solo momento. El legrado cortante metálico se reserva únicamente cuando no existe aspiración disponible y requiere máxima cautela en útero grávido.",
                            "Las complicaciones inmediatas incluyen perforación uterina —que si ocurre con cánula o sangrado activo exige observación hospitalaria estrecha o laparoscopía según estabilidad y compromiso visceral—, laceración cervical, reacción vasovagal y evacuación incompleta. La inspección sistemática del material aspirado sobre malla con agua estéril confirmando vellosidades coriales y saco gestacional protege contra pasar por alto un embarazo extrauterino.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una aspiración manual endouterina por aborto incompleto de nueve semanas pierdes súbitamente la resistencia apical al avanzar la cánula y la paciente refiere dolor abdominal agudo. ¿Cuál es la primera acción segura?",
                            "respuesta": "Suspender inmediatamente el procedimiento y el vacío, retirar la cánula suavemente sin explorar a ciegas, evaluar signos vitales, saturación y dolor abdominal, y definir observación estricta frente a laparoscopía exploradora si existe inestabilidad, sangrado activo o sospecha de lesión intestinal o vesical.",
                        },
                    },
                    {
                        "titulo": "Ultrasonido en cabecera, seguimiento y consejería posaborto",
                        "rotulos": [
                            "Ultrasonido de verificación",
                            "Cuidado del duelo y salud mental",
                            "Anticoncepción posaborto inmediata",
                            "Planificación de próximo embarazo",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Uso del ultrasonido en punto de atención para confirmar localización intrauterina, descartar líquido libre y verificar vaciamiento tras manejo médico.",
                        ),
                        "puntos": [
                            "Tras el manejo médico o expectante no es obligatorio medir un grosor endometrial milimétrico rígido para decidir legrado: el criterio principal de éxito es la ausencia de saco gestacional intrauterino junto con cese progresivo del sangrado y síntomas. Un endometrio engrosado aislado sin restos ecogénicos vascularizados en una paciente asintomática suele resolverse con la siguiente menstruación.",
                            "Cuando no se observaron vellosidades coriales en el aspirado ni un saco intrauterino previo confirmado, se impone seguimiento seriado de beta-hCG hasta alcanzar negatividad menor de 5 mUI/mL para descartar embarazo ectópico oculto o enfermedad trofoblástica persistente. Todo tejido con apariencia vesicular se remite obligatoriamente a patología.",
                            "La pérdida gestacional temprana genera un duelo real que suele minimizarse en urgencias saturadas. El residente debe comunicar el diagnóstico con lenguaje claro y compasivo, evitar frases culpabilizadoras, aclarar que la causa más frecuente son aneuploidías embrionarias aleatorias no prevenibles y explicar los signos de depresión o duelo complicado para referencia oportuna.",
                            "La ovulación puede reanudarse apenas dos semanas después de un aborto del primer trimestre; por ello se ofrece anticoncepción inmediata el mismo día si la paciente lo desea, incluidos implante subdérmico o dispositivo intrauterino (salvo infección pélvica activa o sospecha de perforación). En parejas que desean nuevo embarazo tras una pérdida no complicada, no hace falta esperar meses: pueden intentar de nuevo tras el primer ciclo menstrual cuando estén emocionalmente listas.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Diferenciación clínica rápida de los tipos de aborto en primer trimestre",
                    "columnas": ["Entidad", "Orificio cervical", "Ultrasonido / Vitalidad", "Manejo principal"],
                    "filas": [
                        ["Amenaza de aborto", "Cerrado", "Embrión vivo intrauterino", "Vigilancia, signos de alarma y anti-D si aplica"],
                        ["Aborto inevitable", "Abierto", "Saco/embrión en expulsión", "Expectante, médico o AMEU según sangrado"],
                        ["Aborto incompleto", "Abierto o semicerrado", "Restos heterogéneos intracavitarios", "Misoprostol o AMEU según estabilidad"],
                        ["Aborto completo", "Cerrado", "Cavidad vacía sin saco previo retenido", "Seguimiento clínico y beta-hCG si no hubo USG previo"],
                        ["Aborto diferido", "Cerrado", "LCC >=7 mm sin LCF o saco >=25 mm vacío", "Mifepristona + misoprostol, expectante o AMEU"],
                        ["Aborto séptico", "Usualmente abierto", "Restos + fiebre y dolor uterino", "Antibióticos IV amplios + evacuación urgente"],
                    ],
                },
                "banderas_rojas": [
                    "Atribuir un sangrado del primer trimestre a aborto completo sin haber confirmado nunca un embarazo intrauterino ni descartar ectópico mediante ultrasonido y beta-hCG.",
                    "Diagnosticar pérdida gestacional temprana con un saco menor de 25 mm o un embrión menor de 7 mm sin repetir ultrasonido dentro del intervalo de seguridad.",
                    "Retrasar la evacuación uterina o los antibióticos intravenosos ante fiebre, hipotensión, taquicardia o flujo fétido compatibles con aborto séptico.",
                    "Omitir la tipificación RhD y la inmunoglobulina anti-D oportuna en una paciente Rh negativa no sensibilizada tras hemorragia o instrumentación uterina.",
                    "Utilizar legrado uterino cortante de rutina cuando existe disponibilidad de aspiración manual endouterina o manejo médico seguro.",
                ],
                "perlas": [
                    "La primera pregunta en urgencias no es qué tipo de aborto es, sino si la paciente está estable y si el embarazo es realmente intrauterino.",
                    "LCC >=7 mm sin latido o saco gestacional medio >=25 mm sin embrión confirman pérdida gestacional temprana sin necesidad de esperar más.",
                    "Mifepristona 200 mg VO 24 h antes de misoprostol 800 mcg vaginal supera claramente en eficacia al misoprostol en monoterapia.",
                    "La AMEU con bloqueo paracervical y profilaxis con doxiciclina 200 mg VO es más segura que el legrado cortante metálico.",
                    "Un endometrio grueso tras misoprostol sin saco gestacional ni sangrado abundante en una mujer asintomática no exige legrado inmediato.",
                    "La ovulación retorna en tan solo 14 días tras un aborto temprano: ofrece anticoncepción reversible de larga duración desde el egreso.",
                ],
            },
            "guion": {
                "entrada": "Arrancamos el bloque de urgencias obstétricas con la hemorragia del primer trimestre. Veremos cómo estabilizar en minutos, excluir embarazo ectópico, aplicar criterios estrictos de viabilidad y elegir con criterio entre manejo médico con misoprostol y aspiración manual endouterina.",
                "puentes": [
                    "Empecemos por el primer contacto en urgencias: ABCDE, índice de choque, especuloscopía segura y estudios basales con grupo y Rh.",
                    "Revisemos ahora el espectro clínico del aborto y las medidas exactas en ultrasonido que evitan interrumpir por error una gestación viable.",
                    "Detengámonos en el aborto séptico y en la profilaxis anti-D, dos errores evitables que generan mortalidad materna y aloinmunización.",
                    "Comparemos la conducta expectante con el esquema combinado de mifepristona y misoprostol según el Boletín 200 del Colegio Americano.",
                    "Pasemos al quirófano para dominar por qué la aspiración manual endouterina supera al legrado cortante y cómo reaccionar ante una perforación.",
                    "Cerremos con el ultrasonido de verificación, el acompañamiento empático del duelo y la anticoncepción posaborto inmediata.",
                ],
                "cierre": "En hemorragia del primer trimestre, ordena tu mente en tres pasos: estabiliza primero, demuestra localización intrauterina después y ejecuta una evacuación respetuosa, segura y protegida con profilaxis RhD.",
            },
            "tarjetas": [
                card("¿Qué dos umbrales biométricos en ultrasonido transvaginal confirman pérdida gestacional temprana en una sola exploración?", "Longitud cráneo-caudal >=7 mm sin actividad cardiaca fetal o diámetro medio del saco gestacional >=25 mm sin embrión visible."),
                card("¿Cuánto tiempo debe esperarse para confirmar pérdida gestacional si hoy ves un saco intrauterino sin embrión ni vesícula vitelina?", "Al menos 14 días desde el ultrasonido inicial sin aparición de embrión con latido cardiaco fetal (y 11 días si ya había vesícula vitelina)."),
                card("¿Qué ventaja ofrece agregar mifepristona 200 mg VO 24 horas antes del misoprostol 800 mcg vaginal en pérdida temprana <12 semanas?", "Aumenta significativamente la expulsión completa (>83 % vs. ~67 % con misoprostol solo) y reduce la necesidad de aspiración uterina posterior."),
                card("¿Qué dosis y momento de profilaxis antibiótica recomienda ACOG PB 200 antes de una aspiración manual endouterina?", "Doxiciclina 200 mg vía oral en dosis única administrada aproximadamente una hora antes de iniciar la evacuación quirúrgica."),
                card("En el aborto séptico, ¿qué secuencia terapéutica inmediata salva la vida de la paciente?", "Reanimación hídrica balanceada, hemocultivos y antibióticos intravenosos de amplio espectro (p. ej., clindamicina + gentamicina) seguidos de evacuación uterina urgente."),
                card("¿Cuál es la regla de alarma por cantidad de sangrado para regresar a urgencias tras recibir misoprostol domiciliario?", "Empapar más de dos toallas sanitarias grandes por hora durante dos horas consecutivas, mareo/síncope o fiebre >=38 °C sostenida."),
                card("¿Qué riesgo tardío grave disminuye la AMEU al preferirse sobre el legrado uterino instrumentado metálico cortante?", "Las sinequias o adherencias intrauterinas (síndrome de Asherman), además de menor perforación, dolor y pérdida sanguínea."),
                card("¿Cuál es la conducta ante un grosor endometrial de 16 mm tras aborto médico cuando no hay saco gestacional y la paciente está estable?", "Manejo expectante con vigilancia de síntomas; el grosor aislado sin saco ni hemorragia abundante no justifica instrumentación uterina innecesaria."),
                card("¿En qué plazo máximo debe administrarse inmunoglobulina anti-D tras un sangrado o evacuación en una paciente Rh negativa no sensibilizada?", "Dentro de las primeras 72 horas; la guía norteamericana permite 50 mcg antes de la semana 12, aunque en México suele aplicarse la dosis estándar de 300 mcg IM."),
                card("¿Por qué es obligatorio inspeccionar visualmente el material obtenido durante una AMEU en busca de vellosidades coriales?", "Para confirmar que el embarazo evacuado era realmente intrauterino y evitar pasar por alto un embarazo ectópico concomitante u oculto."),
                card("¿En cuántos días puede reiniciarse la ovulación después de un aborto espontáneo del primer trimestre?", "En apenas 14 días (dos semanas), motivo por el que la anticoncepción posaborto inmediata resulta fundamental si no se desea gestación pronta."),
                card("¿Qué maniobra inicial debe realizarse al perder súbitamente resistencia apical con dolor agudo durante una AMEU?", "Detener de inmediato el vacío y la maniobra, retirar la cánula suavemente y valorar estabilidad hemodinámica para definir observación o laparoscopía."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Mujer de 24 años, G1P0, acude por sangrado escaso de 48 horas tras 6 semanas de amenorrea. El orificio cervical está cerrado y el ultrasonido transvaginal muestra un saco gestacional intrauterino de 19 mm con vesícula vitelina pero sin embrión. ¿Cuál es la conducta correcta?",
                    [
                        ("Programar aspiración manual endouterina urgente por aborto anembriónico confirmado", False, "Un saco menor de 25 mm no confirma pérdida gestacional; intervenir hoy podría dañar un embarazo intrauterino viable."),
                        ("Indicar manejo expectante con signos de alarma y repetir ultrasonido transvaginal en al menos 11 días para confirmar embrión con latido", True, "Exacto: con saco <25 mm y vesícula vitelina visible, se requiere esperar >=11 días sin embrión con latido para diagnosticar pérdida temprana."),
                        ("Iniciar metotrexato 50 mg/m² IM de forma empírica", False, "El metotrexato está absolutamente contraindicado ante embarazo intrauterino potencialmente viable."),
                        ("Administrar tres ciclos sucesivos de misoprostol 800 mcg sublingual hoy mismo", False, "No existe confirmación de inviabilidad fetal; el tratamiento abortivo médico es inapropiado."),
                    ],
                ),
                preg(
                    2,
                    "Una paciente de 29 años con aborto diferido de 9 semanas (embrión de 18 mm sin latido) desea manejo médico domiciliario. Está estable, afebril y con Hb de 12.4 g/dL. ¿Qué esquema alcanza la mayor tasa de evacuación completa?",
                    [
                        ("Mifepristona 200 mg VO seguida 24 horas después por misoprostol 800 mcg vaginal", True, "Correcto: según ACOG PB 200, el pretratamiento con mifepristona eleva la resolución completa sobre 83 % frente a 67 % con misoprostol solo."),
                        ("Progesterona micronizada 200 mg vaginal cada 12 horas por 10 días", False, "La progesterona no expulsa un aborto diferido ya confirmado."),
                        ("Oxitocina 10 UI intramuscular en dosis única ambulatoria", False, "En el primer trimestre los receptores de oxitocina miometriales son muy escasos y resulta ineficaz."),
                        ("Ergometrina 0.2 mg vía oral cada 8 horas por tres días", False, "No es un agente adecuado para expulsión de aborto diferido en primer trimestre."),
                    ],
                ),
                preg(
                    3,
                    "Ingresa una mujer de 33 años con antecedente de manipulación uterina extrahospitalaria hace 72 horas, temperatura de 39.1 °C, FC 124 lpm, TA 86/54 mmHg, dolor abdominal intenso y salida de restos fétidos por cérvix abierto. ¿Cuál es el paso prioritario tras asegurar accesos IV?",
                    [
                        ("Enviar a domicilio con amoxicilina oral y revalorar en 48 horas", False, "Conducta mortal ante un choque séptico ginecoobstétrico."),
                        ("Realizar legrado metálico antes de tomar cultivos o iniciar antibióticos", False, "Instrumentar sin antibióticos previos favorece bacteriemia masiva y empeora el choque."),
                        ("Iniciar cristaloides balanceados, hemocultivos, antibióticos IV de amplio espectro de inmediato y proceder a evacuación uterina expedita", True, "Exacto: el aborto séptico exige control simultáneo de reanimación, antibioticoterapia temprana y remoción del foco séptico."),
                        ("Esperar 72 horas de antibióticos IV sin evacuar el útero hasta normalizar leucocitos", False, "Sin remover el tejido necrótico infectado la sepsis no cede y progresa a falla multiorgánica."),
                    ],
                ),
                preg(
                    4,
                    "Una paciente Rh negativa con Coombs indirecto negativo requiere AMEU por aborto incompleto de 10 semanas. ¿Qué medida profiláctica debes ejecutar antes de su egreso?",
                    [
                        ("Omitir inmunoglobulina anti-D porque el feto aún es menor de 12 semanas", False, "Los eritrocitos fetales ya pueden sensibilizar a la madre tras instrumentación uterina en el primer trimestre."),
                        ("Administrar dosis doble de metotrexato IM para eliminar trofoblasto residual", False, "El metotrexato no previene la aloinmunización RhD."),
                        ("Transfundir una unidad de sangre Rh positiva para inducir tolerancia", False, "Error catastrófico que provoca hemólisis y aloinmunización grave."),
                        ("Aplicar inmunoglobulina anti-D intramuscular dentro de las 72 horas posteriores (50 mcg si disponible <12 sem o 300 mcg presentación estándar)", True, "Correcto: previene eficazmente la enfermedad hemolítica perinatal en embarazos futuros."),
                    ],
                ),
                preg(
                    5,
                    "Al realizar una AMEU por aborto incompleto de 9 semanas, ¿qué profilaxis antibiótica se indica y cuál es la ventaja clave de esta técnica frente al legrado cortante?",
                    [
                        ("Doxiciclina 200 mg VO dosis única una hora antes; menor riesgo de perforación y sinequias uterinas", True, "Exacto: ACOG PB 200 recomienda doxiciclina profiláctica antes de evacuación quirúrgica y la AMEU reduce trauma endometrial."),
                        ("Ciprofloxacino 500 mg VO por 14 días; mayor dilatación cervical forzada", False, "Las fluoroquinolonas se evitan y no requieren 14 días de profilaxis."),
                        ("No requiere ningún antibiótico; siempre debe hacerse bajo anestesia general endotraqueal", False, "La profilaxis con doxiciclina reduce endometritis y la AMEU suele realizarse con bloqueo paracervical."),
                        ("Vancomicina IV por 7 días; menor necesidad de inspeccionar el tejido aspirado", False, "Esquema innecesario y la inspección de vellosidades siempre es obligatoria."),
                    ],
                ),
                preg(
                    6,
                    "Una paciente de 27 años acude siete días después de usar misoprostol por aborto diferido. Está afebril, sin sangrado activo ni dolor. El ultrasonido muestra cavidad sin saco gestacional y línea endometrial homogénea de 15 mm. ¿Qué decides?",
                    [
                        ("Legrado uterino instrumentado inmediato por endometrio mayor de 10 mm", False, "Un grosor endometrial aislado sin saco ni sangrado no indica retención clínicamente significativa."),
                        ("Seguimiento clínico sin instrumentación, pues la ausencia de saco gestacional y síntomas confirma éxito", True, "Correcto: tanto ACOG como OMS desaconsejan intervenir únicamente por un grosor endometrial aislado en mujeres asintomáticas."),
                        ("Histeroscopía diagnóstica de urgencia bajo anestesia general", False, "Invasivo e innecesario ante evolución clínica favorable."),
                        ("Segunda ronda de mifepristona seguida de tres días de oxitocina IV", False, "No aporta beneficio y expone a efectos adversos innecesarios."),
                    ],
                ),
                preg(
                    7,
                    "En una paciente en edad fértil con seis semanas de amenorrea, sangrado vaginal moderado y ausencia de saco intrauterino visible en el ultrasonido transvaginal, ¿cuál es el diagnóstico que NO debes descartar prematuramente?",
                    [
                        ("Embarazo ectópico no diagnosticado", True, "Exacto: hasta demostrar un saco intrauterino con vesícula vitelina o embrión, toda paciente con beta-hCG positiva puede tener un ectópico."),
                        ("Hemorragia uterina disfuncional por anovulación pura", False, "Con prueba de embarazo positiva jamás se asume anovulación sin descartar complicación obstétrica."),
                        ("Miomatosis uterina subserosa aislada como única causa", False, "Los miomas subserosos rara vez causan sangrado y nunca sustituyen la búsqueda de ectópico."),
                        ("Aborto completo definitivo sin necesidad de beta-hCG", False, "Asumir aborto completo sin ultrasonido intrauterino previo es la causa clásica de ectópico roto tardío."),
                    ],
                ),
                preg(
                    8,
                    "¿Qué orientación reproductiva correcta proporcionas al egreso a una mujer sana tras una AMEU no complicada por pérdida temprana que pregunta cuándo puede intentar otro embarazo o usar anticonceptivo?",
                    [
                        ("Debe guardar abstinencia estricta durante dos años completos antes de concebir", False, "Sin sustento científico; el retraso prolongado puede afectar fertilidad en mujeres mayores."),
                        ("Es imposible ovular durante los primeros tres meses, por lo que no requiere anticoncepción", False, "Falso: la ovulación suele regresar a las dos semanas."),
                        ("No puede colocarse implante ni dispositivo intrauterino hasta completar seis ciclos menstruales", False, "La anticoncepción inmediata, incluidos LARC, es segura si no hay infección ni perforación."),
                        ("La ovulación puede volver en ~14 días; puede iniciar anticoncepción inmediata (incluidos LARC) o intentar nuevo embarazo tras su recuperación emocional sin esperar meses", True, "Exacto: consejería basada en evidencia que respeta la autonomía y salud reproductiva de la paciente."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Sangrado de primer trimestre con inestabilidad limítrofe en urgencias",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 25 años, G2P1, Rh negativa, 8 semanas de amenorrea, llega pálida con sangrado moderado, cólico intenso, TA 94/60 mmHg y FC 112 lpm (índice de choque 1.19). No tiene ultrasonido previo. ¿Cuál es tu acción inmediata?",
                        "opciones": [
                            {"t": "Alta con progesterona oral y cita en consulta externa en siete días", "ok": False, "ir": "n1", "fb": "Peligroso: el índice de choque de 1.19 sugiere hipovolemia significativa y podría tratarse de un ectópico o aborto hemorrágico."},
                            {"t": "Colocar dos vías IV gruesas, tomar BH, grupo/Rh, beta-hCG, iniciar cristaloides balanceados, hacer especuloscopía y ultrasonido transvaginal urgente", "ok": True, "ir": "n2", "fb": "Excelente abordaje R1: estabilizas primero la perfusión y obtienes los datos para distinguir aborto de ectópico sin demora."},
                            {"t": "Administrar misoprostol 800 mcg vaginal de inmediato antes de hacer ultrasonido", "ok": False, "ir": "n1", "fb": "Error crítico: nunca indiques misoprostol sin confirmar embarazo intrauterino ni en una paciente hemodinámicamente comprometida."},
                        ],
                    },
                    "n2": {
                        "texto": "En la especuloscopía ves el orificio cervical abierto con tejido ovular obstruyéndolo y sangrado activo; el ultrasonido transvaginal confirma cavidad uterina ocupada por restos heterogéneos sin masa anexial ni líquido libre. Hb 9.1 g/dL, temperatura 36.8 °C. ¿Qué tratamiento eliges?",
                        "opciones": [
                            {"t": "Conducta expectante domiciliaria por ocho semanas sin seguimiento", "ok": False, "ir": "n2", "fb": "Con sangrado activo, índice de choque elevado previo y anemia de 9.1 g/dL, no es candidata a observación domiciliaria."},
                            {"t": "Preparación para AMEU con doxiciclina 200 mg VO profiláctica y retiro suave de tejido cervical para cohibir el sangrado agudo", "ok": True, "ir": "n3", "fb": "Decisión impecable: la AMEU resuelve de forma rápida y segura el aborto incompleto sintomático con menor riesgo que el legrado cortante."},
                            {"t": "Laparotomía exploradora media infraumbilical inmediata", "ok": False, "ir": "n2", "fb": "No hay sospecha de ectópico roto ni perforación; la vía de resolución es transcervical."},
                        ],
                    },
                    "n3": {
                        "texto": "La AMEU concluye sin complicaciones con inspección positiva de vellosidades coriales. La paciente está estable y tolera vía oral. Es Rh negativa con Coombs indirecto negativo y desea evitar otro embarazo por un año. ¿Qué cierras antes del alta?",
                        "opciones": [
                            {"t": "Alta solo con hierro oral omitiendo profilaxis Rh porque ya se evacuó el útero", "ok": False, "ir": "n3", "fb": "Error grave: precisamente tras la instrumentación uterina hay riesgo de transfusión fetomaterna y aloinmunización."},
                            {"t": "Inmunoglobulina anti-D IM antes de 72 h (dosis estándar 300 mcg en México), anticoncepción inmediata si la desea, hierro y signos de alarma", "ok": True, "ir": "fin", "fb": "Manejo integral perfecto: proteges futuros embarazos, atiendes salud mental y previenes recurrencias con anticoncepción efectiva."},
                            {"t": "Citar en seis meses para colocar implante subdérmico y aplicar anti-D", "ok": False, "ir": "n3", "fb": "A los seis meses la ventana de 72 horas para anti-D se perdió y la ovulación ya habrá regresado."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Dominaste la hemorragia del primer trimestre: reanimación por índice de choque, confirmación anatómica antes de evacuar, AMEU segura y prevención RhD oportuna.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Practice Bulletin No. 200: Early Pregnancy Loss", "anio": 2018, "url": "https://doi.org/10.1097/AOG.0000000000002899"},
                {"nombre": "WHO Abortion Care Guideline", "anio": 2022, "url": "https://www.who.int/publications/i/item/9789240039483"},
                {"nombre": "NICE NG126: Ectopic pregnancy and miscarriage — diagnosis and initial management", "anio": 2023, "url": "https://www.nice.org.uk/guidance/ng126"},
                {"nombre": "ACOG Practice Bulletin No. 181: Prevention of Rh D Alloimmunization", "anio": 2017, "url": "https://doi.org/10.1097/AOG.0000000000002232"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b3-ectopico-trofoblastica-inicial",
            "numero": 2,
            "anio": "R1",
            "bloque": 3,
            "titulo": "Embarazo ectópico y enfermedad trofoblástica gestacional inicial",
            "subtitulo": "Embarazo de localización desconocida, cinética de beta-hCG y zona discriminatoria, criterios estrictos de metotrexato (<3.5 cm sin actividad cardiaca), indicaciones quirúrgicas, mola completa frente a parcial y seguimiento posmolar",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Ruta de diagnóstico del embarazo ectópico (PUL, hCG seriada, POCUS), criterios ACOG PB 193 de metotrexato, cirugía tubaria y diferenciación de mola completa vs. parcial",
            "preguntaInicial": "Una paciente de 30 años con seis semanas de amenorrea, sangrado escaso y dolor en fosa ilíaca derecha está estable, con beta-hCG de 2,900 mUI/mL y masa anexial derecha de 2.8 cm sin actividad cardiaca fetal ni líquido libre: ¿cumple criterios para metotrexato, qué monitoreo exacto debes programar en los días 4 y 7 y qué signos te harían cambiar a cirugía?",
            "resumen": {
                "intro": "El embarazo ectópico continúa siendo la primera causa de mortalidad materna relacionada con hemorragia durante el primer trimestre, mientras que la enfermedad trofoblástica gestacional inicial exige un diagnóstico precoz para evitar hemorragia masiva, crisis hipertiroidea o progresión inadvertida a neoplasia trofoblástica. El residente de primer año debe interpretar correctamente la cinética de beta-hCG junto con el ultrasonido transvaginal, respetar de manera estricta las indicaciones de metotrexato y reconocer cuándo la mola hidatiforme requiere evacuación inmediata y vigilancia seriada.",
                "secciones": [
                    {
                        "titulo": "Embarazo ectópico: sospecha clínica, PUL y zona discriminatoria",
                        "rotulos": [
                            "Factores de riesgo y tríada",
                            "Embarazo de localización desconocida",
                            "Cinética seriada de beta-hCG",
                            "Zona discriminatoria conservadora",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b3-svg-ectopico-mola",
                            "Esquema integrador del embarazo de localización desconocida, criterios de metotrexato ACOG PB 193, indicaciones quirúrgicas y mola hidatiforme.",
                        ),
                        "puntos": [
                            "Más de 95 % de los embarazos ectópicos se implantan en la trompa uterina, principalmente en su porción ampular. Los factores de riesgo mayores son antecedente de ectópico previo, cirugía o patología tubaria, enfermedad pélvica inflamatoria previa y falla de un método de esterilización o dispositivo intrauterino; sin embargo, casi la mitad carece de factores identificables, por lo que la sospecha clínica depende de amenorrea, dolor pélvico y sangrado.",
                            "Cuando una paciente estable presenta prueba de embarazo positiva sin embarazo intrauterino ni extrauterino inequívoco en el ultrasonido transvaginal, se clasifica como embarazo de localización desconocida (PUL). Esta etiqueta es transitoria y nunca un diagnóstico final: obliga a seguimiento estrecho cada 48 horas hasta confirmar gestación intrauterina viable, pérdida espontánea o embarazo ectópico.",
                            "La beta-hCG sérica seriada orienta la vitalidad pero no la localización por sí sola. En gestaciones intrauterinas viables tempranas el incremento mínimo esperado en 48 horas oscila entre 35 y 49 % según la cifra inicial (más rápido con valores bajos). Un ascenso plano en meseta menor de 35 % o un descenso errático sugiere fuertemente embarazo ectópico, mientras que una caída mayor de 50 % apunta hacia resolución espontánea.",
                            "La zona discriminatoria —umbral de beta-hCG sobre el cual un saco intrauterino suele visualizarse por vía transvaginal— debe fijarse de manera conservadora en 3,510 mUI/mL según el Boletín de Práctica 193 del Colegio Americano de Obstetras y Ginecólogos. Nunca se diagnostica inviabilidad ni se administra metotrexato ante una sola cifra cercana a 1,500 o 2,000 mUI/mL porque existe riesgo real de dañar un embarazo intrauterino temprano viable o múltiple.",
                        ],
                    },
                    {
                        "titulo": "Ultrasonido diagnóstico y criterios estrictos de metotrexato",
                        "rotulos": [
                            "Signos ultrasonográficos ectópicos",
                            "Tres reglas cardinales ACOG 193",
                            "Factores relativos y laboratorio",
                            "Contraindicaciones absolutas",
                        ],
                        "puntos": [
                            "El hallazgo transvaginal más frecuente en embarazo ectópico tubario es una masa anexial extraovárica móvil y heterogénea separada del ovario (a menudo con el signo del anillo tubario hiperecogénico alrededor del saco), mientras que la visualización de un saco extrauterino con vesícula vitelina o embrión confirma el diagnóstico. El líquido libre ecogénico abundante en fondo de saco o en el espacio hepatorrenal de Morison alerta hemoperitoneo significativo.",
                            "Conforme al Boletín de Práctica 193 (2018) del Colegio Americano de Obstetras y Ginecólogos, el manejo médico con metotrexato se reserva exclusivamente para pacientes que cumplen tres requisitos cardinales: estabilidad hemodinámica absoluta, ausencia total de actividad cardiaca fetal y masa anexial menor de 3.5 centímetros de diámetro máximo. Incumplir cualquiera de estas tres condiciones incrementa notablemente la falla y la ruptura tubaria.",
                            "Antes de administrar metotrexato se solicitan biometría hemática, pruebas de función hepática, creatinina sérica, grupo y Rh, y beta-hCG basal. Aunque un nivel inicial mayor de 5,000 mUI/mL no es contraindicación absoluta aislada, sí aumenta de manera marcada la tasa de fracaso; además, la paciente debe estar dispuesta a regresar de inmediato y cumplir un seguimiento seriado estricto durante varias semanas.",
                            "Constituyen contraindicaciones absolutas de metotrexato el embarazo intrauterino coexistente (heterotópico), inestabilidad hemodinámica o signos de ruptura, lactancia materna, inmunodeficiencia, anemia moderada a grave, leucopenia o trombocitopenia significativas, enfermedad hepática o renal activa, úlcera péptica, neumopatía activa e hipersensibilidad conocida al fármaco. Tampoco se ofrece cuando la paciente carece de acceso confiable a servicios de urgencias.",
                        ],
                        "ejercicio": {
                            "pregunta": "Acude una mujer de 28 años hemodinámicamente estable con dolor leve, masa anexial derecha de 3.1 cm, beta-hCG de 4,200 mUI/mL y embrión con frecuencia cardiaca de 128 lpm. ¿Es candidata a dosis única de metotrexato?",
                            "respuesta": "No. Aunque está estable y la masa mide menos de 3.5 cm, la presencia de actividad cardiaca fetal excluye el uso seguro de metotrexato según ACOG PB 193 por elevado riesgo de fracaso y ruptura; requiere manejo quirúrgico laparoscópico.",
                        },
                    },
                    {
                        "titulo": "Protocolos de metotrexato, vigilancia seriada y alerta de ruptura",
                        "rotulos": [
                            "Esquema de dosis única IM",
                            "Control obligatorio días 4 y 7",
                            "Precauciones durante el tratamiento",
                            "Ultrasonido ante dolor agudo",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Evaluación rápida con ultrasonido en cabecera del fondo de saco de Douglas y del espacio de Morison para identificar hemoperitoneo por ectópico roto.",
                        ),
                        "puntos": [
                            "El metotrexato es un antagonista del ácido fólico que inhibe la dihidrofolato reductasa y frena la proliferación trofoblástica. El régimen más empleado en primer contacto es la dosis única intramuscular de 50 miligramos por metro cuadrado de superficie corporal (día 1). En pacientes con beta-hCG relativamente alta o factores de riesgo de falla existen también protocolos de dos dosis (días 1 y 4) y multidosis.",
                            "La vigilancia exige repetir beta-hCG los días 4 y 7 posteriores a la inyección. Es normal que el día 4 suba transitoriamente por lisis celular trofoblástica, pero entre el día 4 y el día 7 debe descender al menos 15 %. Si cae >=15 %, se mide semanalmente hasta ser menor de 5 mUI/mL; si el descenso es inferior a 15 %, se administra una dosis adicional o se valora cirugía.",
                            "Durante el seguimiento se prohíben vitaminas con ácido fólico, antiinflamatorios no esteroideos (disminuyen depuración renal y elevan toxicidad), alcohol, exposición solar intensa por fotosensibilidad y relaciones sexuales o tactos pélvicos vigorosos por riesgo de ruptura. Conviene evitar nuevo embarazo durante al menos tres meses o según indicación local tras completar el tratamiento.",
                            "Hasta la mitad de las pacientes experimenta dolor pélvico leve y transitorio por separación tubaria entre los días 3 y 7. Sin embargo, dolor abdominal súbito e intenso, síncope, taquicardia, hipotensión o descenso de hemoglobina obligan a sospechar ruptura tubaria, ejecutar ultrasonido en cabecera buscando líquido libre en espacio de Morison y trasladar sin dilación a quirófano.",
                        ],
                    },
                    {
                        "titulo": "Indicaciones quirúrgicas: salpingectomía frente a salpingostomía",
                        "rotulos": [
                            "Indicaciones absolutas de cirugía",
                            "Laparoscopía frente a laparotomía",
                            "Salpingectomía vs. salpingostomía",
                            "Trofoblasto persistente y RhD",
                        ],
                        "puntos": [
                            "La cirugía es obligatoria ante inestabilidad hemodinámica, sospecha de ruptura tubaria, actividad cardiaca fetal, masa anexial mayor o igual a 3.5 centímetros, imposibilidad de seguimiento, contraindicación o fracaso del metotrexato y embarazo heterotópico. En el posparto de ectópico también se administra inmunoglobulina anti-D a toda mujer Rh negativa no sensibilizada.",
                            "En pacientes hemodinámicamente estables, la laparoscopía quirúrgica es el abordaje de elección porque ofrece recuperación más rápida, menor dolor posoperatorio, menor pérdida sanguínea y menores adherencias pélvicas. La laparotomía se reserva para pacientes en choque hipovolémico grave o cuando la experiencia y equipo laparoscópico no permiten control hemostático inmediato.",
                            "Cuando la trompa contralateral luce sana y funcional, la salpingectomía laparoscópica es generalmente preferida: el ensayo aleatorizado ESEP demostró tasas similares de embarazo intrauterino posterior y elimina el riesgo de trofoblasto persistente en la trompa afectada. La salpingostomía lineal se reserva sobre todo para mujeres con deseo reproductivo cuya trompa contralateral está ausente o severamente dañada.",
                            "Siempre que se realice una salpingostomía conservadora resulta obligatorio dar seguimiento semanal con beta-hCG hasta alcanzar negatividad completa, porque entre 5 y 20 % conserva tejido trofoblástico persistente que podría exigir metotrexato adyuvante o nueva cirugía. El estudio histopatológico de la pieza quirúrgica confirma vellosidades coriales y descarta mola ectópica excepcional.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una laparoscopía por embarazo ectópico ampular no roto de 3.8 cm en una mujer de 27 años con deseo de fertilidad futura, observas que la trompa contralateral se encuentra normal y permeable. ¿Qué técnica quirúrgica ofrece mejor balance de seguridad?",
                            "respuesta": "Salpingectomía laparoscópica. Con una trompa contralateral sana, la fertilidad posterior es comparable a la salpingostomía, se evita el seguimiento prolongado por trofoblasto persistente y se elimina el riesgo de ectópico recurrente en la misma trompa.",
                        },
                    },
                    {
                        "titulo": "Enfermedad trofoblástica gestacional inicial: mola completa y parcial",
                        "rotulos": [
                            "Mola hidatiforme completa",
                            "Mola hidatiforme parcial",
                            "Presentación clínica clásica",
                            "Riesgo de progresión maligna",
                        ],
                        "puntos": [
                            "La mola hidatiforme completa es una anomalía genética diploide (46,XX o raramente 46,XY) derivada enteramente del padre por fecundación de un ovocito vacío. Presenta proliferación trofoblástica difusa e intensa con vellosidades edematosas y ausencia total de embrión, amnios o eritrocitos fetales. En el ultrasonido produce el patrón clásico en «tormenta de nieve» o vesículas anecoicas múltiples que llenan la cavidad uterina.",
                            "La mola parcial suele ser triploide (69,XXX, 69,XXY o 69,XYY) por fecundación de un ovocito normal por dos espermatozoides. Combina hiperplasia trofoblástica focal con presencia de feto o embrión habitualmente con malformaciones graves y retraso del crecimiento; en ultrasonido puede semejar un aborto diferido con placenta engrosada y espacios quísticos focales, confirmándose a menudo solo en patología.",
                            "Clínicamente ambas pueden producir sangrado vaginal del primer trimestre (en ocasiones oscuro o con vesículas «en racimo de uvas»), útero mayor que la edad gestacional y quistes tecaluteínicos ováricos bilaterales por hiperestimulación. En la mola completa destacan beta-hCG frecuentemente mayores de 100,000 mUI/mL, hiperémesis gravídica grave, preeclampsia precoz antes de la semana 20 e hipertiroidismo bioquímico o clínico por similitud molecular entre beta-hCG y tirotropina.",
                            "Distinguirlas es crucial para el pronóstico oncológico: el riesgo de evolucionar a neoplasia trofoblástica gestacional (mola invasora o coriocarcinoma) alcanza 15 a 20 % tras mola completa frente a 1 a 5 % tras mola parcial. Por ello se debe remitir toda pieza de pérdida gestacional sospechosa a histopatología e inmunohistoquímica p57 cuando exista duda diagnóstica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Llega una mujer de 22 años con 11 semanas de amenorrea, sangrado vaginal oscuro, útero palpable a 16 centímetros, PA 150/96 mmHg, FC 122 lpm y beta-hCG de 240,000 mUI/mL. En el ultrasonido ves patrón en tormenta de nieve y quistes anexiales bilaterales. ¿Qué riesgo agudo adicional buscas antes de evacuar?",
                            "respuesta": "Crisis hipertiroidea (solicitar perfil tiroideo urgente), preeclampsia temprana con datos de severidad, edema pulmonar o embolización trofoblástica y hemorragia masiva. Requiere estabilización hemodinámica y betabloqueador si hay tirotoxicosis, más reserva de sangre antes de aspiración uterina.",
                        },
                    },
                    {
                        "titulo": "Evacuación molar segura, anti-D y seguimiento con beta-hCG",
                        "rotulos": [
                            "Preparación y aspiración preferida",
                            "Cuidados con uterotónicos y RhD",
                            "Esquema de seguimiento beta-hCG",
                            "Anticoncepción y criterios FIGO",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Control de choque hemorrágico en ectópico roto o evacuación molar masiva: accesos gruesos, hemoderivados disponibles y monitoreo hemodinámico estrecho.",
                        ),
                        "puntos": [
                            "La evacuación de elección en mujeres con deseo reproductivo es la aspiración uterina (preferentemente eléctrica o manual bajo control ultrasonográfico en úteros grandes), evitando el legrado cortante vigoroso por el altísimo riesgo de perforación y hemorragia. Previamente se solicitan biometría hemática, tiempos de coagulación, pruebas hepáticas y renales, perfil tiroideo, radiografía de tórax basal y reserva de hemoderivados cruzados.",
                            "No se recomienda maduración cervical prolongada con prostaglandinas como misoprostol antes de evacuar una mola completa voluminosa por riesgo teórico de embolización trofoblástica e incremento de sangrado. Durante la evacuación se inicia infusión de oxitocina para favorecer hemostasia y reducir perforación. Respecto a RhD, la inmunoglobulina anti-D es obligatoria en mola parcial en mujeres Rh negativas y en México suele aplicarse también ante mola completa si no se descarta antígeno D temprano.",
                            "Tras la evacuación se vigila la beta-hCG semanalmente hasta obtener tres determinaciones negativas consecutivas (<5 mUI/mL). Posteriormente, el protocolo clásico mexicano y de FIGO vigila mensualmente durante seis meses en mola completa (en mola parcial, la guía británica RCOG 38 permite concluir tras un mes si hubo normalización rápida en menos de 56 días; muchos centros mantienen seis meses).",
                            "Durante todo el seguimiento resulta indispensable indicar anticoncepción altamente efectiva para impedir que un nuevo embarazo confunda la curva de beta-hCG; se prefieren anticonceptivos hormonales o de barrera seguros una vez normalizados riesgos, evitando el dispositivo intrauterino mientras exista riesgo de perforación o neoplasia persistente. Una meseta en cuatro valores en tres semanas o elevación >=10 % en dos semanas define neoplasia trofoblástica según criterios FIGO y amerita referencia oncológica inmediata.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa clínica: mola hidatiforme completa frente a parcial",
                    "columnas": ["Característica", "Mola completa", "Mola parcial"],
                    "filas": [
                        ["Cariotipo típico", "46,XX o 46,XY (diploide paterno)", "69,XXX / 69,XXY / 69,XYY (triploide)"],
                        ["Tejido fetal / embrión", "Ausente por completo", "Presente (feto malformado o restos)"],
                        ["beta-hCG inicial", "Muy elevada (frecuente >100,000 mUI/mL)", "Moderadamente elevada o normal-alta"],
                        ["Ultrasonido típico", "Tormenta de nieve / vesículas difusas", "Placenta gruesa quística focal + feto"],
                        ["Inmunohistoquímica p57", "Negativa en citotrofoblasto", "Positiva en citotrofoblasto"],
                        ["Riesgo de neoplasia (NTG)", "15–20 %", "1–5 %"],
                    ],
                },
                "banderas_rojas": [
                    "Administrar metotrexato en un embarazo ectópico con actividad cardiaca fetal, masa >=3.5 cm o cualquier grado de inestabilidad hemodinámica.",
                    "Confiar en una sola beta-hCG de 1,800 mUI/mL sin saco intrauterino para diagnosticar ectópico y terminar una gestación intrauterina potencialmente viable.",
                    "Evacuar una mola hidatiforme voluminosa sin reserva de hemoderivados, perfil tiroideo ni vigilancia de preeclampsia o insuficiencia respiratoria aguda.",
                    "Perder el seguimiento semanal y mensual de beta-hCG tras una evacuación molar, retrasando el diagnóstico de neoplasia trofoblástica gestacional.",
                    "Indicar suplementos con ácido fólico o antiinflamatorios no esteroideos de forma simultánea al tratamiento con metotrexato.",
                ],
                "perlas": [
                    "Los tres pilares ACOG PB 193 para metotrexato son: paciente estable, SIN actividad cardiaca fetal y masa anexial <3.5 cm.",
                    "La zona discriminatoria conservadora de 3,510 mUI/mL evita interrumpir accidentalmente embarazos intrauterinos viables tempranos.",
                    "Tras dosis única de metotrexato (50 mg/m² IM), es normal que la beta-hCG suba el día 4; exige descenso >=15 % entre los días 4 y 7.",
                    "Si la trompa contralateral está sana, la salpingectomía ofrece igual fertilidad que la salpingostomía sin riesgo de trofoblasto persistente.",
                    "Preeclampsia antes de la semana 20, hiperémesis incoercible o hipertiroidismo bioquímico obligan a buscar mola hidatiforme completa.",
                    "Los criterios FIGO de neoplasia trofoblástica son meseta en 4 valores durante 3 semanas o ascenso >=10 % en 3 mediciones durante 2 semanas.",
                ],
            },
            "guion": {
                "entrada": "Continuamos en urgencias del primer trimestre con dos entidades que no admiten errores: el embarazo ectópico y la enfermedad trofoblástica gestacional inicial. Repasaremos la zona discriminatoria, los tres candados del metotrexato y la evacuación segura de la mola.",
                "puentes": [
                    "Primero ubiquemos el embarazo de localización desconocida, cómo leer la beta-hCG en 48 horas y por qué subimos la zona discriminatoria a 3,510.",
                    "Revisemos ahora el ultrasonido transvaginal y los tres criterios estrictos del Boletín 193 para indicar metotrexato sin poner en riesgo a la paciente.",
                    "Acompañemos el protocolo de dosis única IM: qué pasa los días 4 y 7, qué fármacos se prohíben y cómo detectar ruptura en cabecera.",
                    "Pasemos a las indicaciones quirúrgicas y al eterno debate entre salpingectomía y salpingostomía según la salud de la trompa contralateral.",
                    "Cambiemos de entidad hacia la mola completa y parcial: genética, imagen ecográfica, tormenta tiroidea y riesgo real de progresión maligna.",
                    "Cerremos con la aspiración molar controlada, profilaxis anti-D, vigilancia seriada de beta-hCG y criterios FIGO de referencia oncológica.",
                ],
                "cierre": "En ectópico y mola, respeta los números y la clínica: sin masa menor de 3.5 cm, estabilidad y ausencia de latido no hay metotrexato; y toda mola termina en aspiración cuidadosa, anatomopatología y curva de beta-hCG.",
            },
            "tarjetas": [
                card("¿Qué valor conservador de zona discriminatoria recomienda ACOG PB 193 para evitar diagnosticar ectópico por error?", "3,510 mUI/mL de beta-hCG sérica; una cifra única menor sin saco visible no descarta un embarazo intrauterino temprano viable."),
                card("¿Cuáles son los tres criterios clínicos y ecográficos indispensables para ofrecer metotrexato en un embarazo ectópico?", "Estabilidad hemodinámica absoluta, ausencia total de actividad cardiaca fetal y masa anexial menor de 3.5 cm (ACOG PB 193, 2018)."),
                card("¿Qué dosis y vía corresponden al esquema clásico de dosis única de metotrexato y cómo se interpreta el cambio entre los días 4 y 7?", "50 mg/m² intramuscular el día 1; se espera un descenso >=15 % entre la beta-hCG del día 4 y la del día 7 (el alza del día 4 puede ser normal)."),
                card("¿Qué dos sustancias cotidianas deben evitarse durante el tratamiento con metotrexato por antagonizar su efecto o elevar su toxicidad?", "Suplementos con ácido fólico (bloquean el mecanismo antifolato) y antiinflamatorios no esteroideos (reducen depuración renal y elevan toxicidad)."),
                card("¿En qué situación anatómica del embarazo ectópico se prefiere realizar salpingostomía lineal en vez de salpingectomía?", "En una mujer hemodinámicamente estable con deseo de fertilidad futura cuya trompa contralateral se encuentra ausente o gravemente dañada."),
                card("¿Qué hallazgo en el ultrasonido en cabecera sugiere hemoperitoneo abundante por ruptura de embarazo ectópico?", "Líquido libre ecogénico en el fondo de saco de Douglas y especialmente en el espacio hepatorrenal de Morison."),
                card("¿Qué porcentaje aproximado de pacientes sometidas a salpingostomía presenta tejido trofoblástico persistente y cómo se detecta?", "Entre 5 y 20 %, detectado mediante beta-hCG semanal hasta alcanzar negatividad completa (<5 mUI/mL)."),
                card("¿Qué diferencia citogenética y de contenido fetal separa a la mola hidatiforme completa de la mola parcial?", "La completa es diploide (46,XX/46,XY) de origen paterno sin embrión ni tejido fetal; la parcial es triploide (69 cromosomas) y suele contener tejido fetal o amnios."),
                card("¿Por qué una mola hidatiforme completa con beta-hCG >100,000 mUI/mL puede desencadenar síntomas de hipertiroidismo?", "Porque la subunidad alfa de la hCG comparte homología estructural con la hormona estimulante de tiroides (TSH) y estimula al receptor tiroideo."),
                card("¿Cuál es el riesgo relativo de neoplasia trofoblástica gestacional tras una mola completa frente a una mola parcial?", "Aproximadamente 15 a 20 % en mola completa frente a 1 a 5 % en mola parcial."),
                card("¿Qué marcador inmunohistoquímico ayuda al patólogo a distinguir entre mola completa y mola parcial en casos dudosos?", "p57: resulta negativo en el citotrofoblasto de la mola completa (ausencia de genoma materno) y positivo en la mola parcial y aborto hidrópico."),
                card("¿Qué dos patrones en la curva de beta-hCG definen neoplasia trofoblástica gestacional posmolar según criterios FIGO?", "Meseta de +/-10 % en cuatro mediciones durante al menos tres semanas, o aumento >=10 % en tres valores consecutivos durante al menos dos semanas."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Mujer de 29 años con amenorrea de 6 semanas, estable, beta-hCG de 3,800 mUI/mL y masa anexial izquierda de 2.7 cm sin latido cardiaco fetal ni líquido libre. ¿Qué esquema eliges y qué seguimiento indicas?",
                    [
                        ("Salpingectomía laparoscópica obligatoria porque la beta-hCG rebasa 3,510 mUI/mL", False, "Rebasar la zona discriminatoria solo ayuda a interpretar la ausencia de saco intrauterino; no impide metotrexato si cumple criterios."),
                        ("Metotrexato 50 mg/m² IM dosis única, midiendo beta-hCG los días 4 y 7 esperando descenso >=15 %", True, "Exacto: cumple estabilidad, ausencia de LCF y masa <3.5 cm según ACOG PB 193, con monitoreo estándar días 4 y 7."),
                        ("Conducta expectante con ácido fólico 5 mg diarios", False, "El ácido fólico no resuelve el ectópico y está contraindicado si se opta por metotrexato."),
                        ("Aspiración manual endouterina para vaciar la cavidad y repetir ultrasonido en un mes", False, "Evacuar el útero no resuelve un embarazo anexial ya visualizado y retrasa su tratamiento."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál de las siguientes pacientes con embarazo ectópico ampular NO es candidata a manejo médico con metotrexato según ACOG PB 193?",
                    [
                        ("Paciente estable, masa de 2.4 cm, sin actividad cardiaca fetal y beta-hCG de 1,900 mUI/mL", False, "Esta paciente cumple plenamente los criterios para metotrexato."),
                        ("Paciente estable con deseo reproductivo, masa de 2.9 cm sin latido y buen acceso hospitalario", False, "Cumple todos los requisitos clínicos y de seguridad."),
                        ("Paciente estable, masa anexial de 4.2 cm sin latido cardiaco fetal", True, "Correcto: una masa >=3.5 cm rebasa el umbral de seguridad de ACOG PB 193 por alta tasa de falla y riesgo de ruptura."),
                        ("Paciente estable con embarazo ectópico de 2.0 cm y beta-hCG en meseta de 2,200 mUI/mL", False, "Sin LCF ni contraindicaciones médicas, sí es candidata."),
                    ],
                ),
                preg(
                    3,
                    "Tras aplicar dosis única de metotrexato (50 mg/m² IM) el día 1, la beta-hCG inicial era 2,400 mUI/mL; el día 4 resulta 2,750 mUI/mL y el día 7 desciende a 2,100 mUI/mL. ¿Cómo interpretas estos resultados?",
                    [
                        ("Éxito inicial esperado: el alza en día 4 es frecuente y el descenso de día 4 a día 7 es de 23.6 % (>=15 %); continuar semanal hasta negativa", True, "Exacto: (2750-2100)/2750 = 23.6 %, superando la meta mínima del 15 % entre los días 4 y 7."),
                        ("Fracaso terapéutico absoluto que obliga a laparotomía urgente hoy mismo", False, "No se compara el día 4 con el día 1, sino el día 7 frente al día 4."),
                        ("Indicación de añadir mifepristona oral para acelerar el descenso", False, "La combinación no forma parte del seguimiento estándar tras respuesta adecuada."),
                        ("Alta definitiva porque la cifra ya bajó respecto al inicio", False, "Sigue siendo positiva (2,100 mUI/mL); todavía puede romperse hasta que sea <5 mUI/mL."),
                    ],
                ),
                preg(
                    4,
                    "Llega una mujer de 32 años con TA 82/48 mmHg, FC 128 lpm, dolor abdominal difuso con irritación peritoneal, beta-hCG de 6,000 mUI/mL y líquido libre ecogénico abundante en el espacio de Morison. ¿Cuál es la conducta inmediata?",
                    [
                        ("Administrar metotrexato dos dosis e ingresar a observación de piso", False, "Absolutamente contraindicado en choque hemorrágico por ruptura tubaria."),
                        ("Repetir beta-hCG en 48 horas para confirmar tendencia", False, "Demorar la cirugía provocará exanguinación y muerte materna."),
                        ("Resucitación hemodinámica con accesos gruesos, hemoderivados y cirugía urgente (laparotomía o laparoscopía según equipo) para control vascular y salpingectomía", True, "Correcto: el ectópico roto inestable es una emergencia quirúrgica tiempo-dependiente."),
                        ("Indicar analgésico IV potente y realizar resonancia magnética pélvica", False, "No se traslada a resonancia a una paciente con choque hemorrágico activo."),
                    ],
                ),
                preg(
                    5,
                    "Una mujer de 21 años con 10 semanas de amenorrea presenta útero de 15 cm, hiperémesis severa, TA 148/94 mmHg y beta-hCG de 190,000 mUI/mL. El ultrasonido revela imagen difusa en tormenta de nieve sin feto y quistes ováricos bilaterales. ¿Cuál es el diagnóstico más probable?",
                    [
                        ("Mola hidatiforme completa", True, "Exacto: útero mayor para edad gestacional, beta-hCG muy alta, ausencia de embrión, preeclampsia temprana y tormenta de nieve son clásicos."),
                        ("Mola hidatiforme parcial", False, "La mola parcial suele acompañarse de embrión/feto o placenta focal y menor elevación de beta-hCG."),
                        ("Embarazo ectópico abdominal avanzado", False, "La imagen intrauterina en tormenta de nieve descarta esta presentación."),
                        ("Aborto diferido simple por trisomía 16", False, "Un aborto diferido no eleva beta-hCG a 190,000 mUI/mL ni produce preeclampsia en semana 10."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál es el método quirúrgico preferido para evacuar una mola hidatiforme completa en una paciente de 24 años que desea preservar fertilidad?",
                    [
                        ("Inducción prolongada con misoprostol por 72 horas sin aspiración", False, "Las prostaglandinas solas prolongan la exposición y se asocian a mayor riesgo teórico de embolización trofoblástica."),
                        ("Histerectomía total abdominal con salpingooforectomía bilateral", False, "La ooforectomía no se realiza por quistes tecaluteínicos (regresan solos) y la histerectomía se reserva para paridad satisfecha o casos seleccionados."),
                        ("Legrado uterino cortante metálico enérgico a ciegas", False, "Eleva sustancialmente el riesgo de perforación del útero molar reblandecido y hemorragia masiva."),
                        ("Aspiración endouterina (preferentemente bajo guía ultrasonográfica en úteros grandes) con oxitocina y hemoderivados disponibles", True, "Correcto: minimiza perforación, sangrado y retención molar protegiendo la fertilidad futura."),
                    ],
                ),
                preg(
                    7,
                    "Durante el seguimiento posmolar semanal, una paciente presenta valores consecutivos de beta-hCG de 420, 405, 430 y 418 mUI/mL a lo largo de cuatro semanas. ¿Qué diagnóstico e indicación proceden?",
                    [
                        ("Neoplasia trofoblástica gestacional según criterios FIGO (meseta); referir a oncología ginecológica para estadificación y quimioterapia", True, "Exacto: cuatro valores en meseta (+/-10 %) durante >=3 semanas cumplen criterios diagnósticos FIGO de neoplasia trofoblástica."),
                        ("Descenso fisiológico lento normal; citar hasta el próximo año", False, "Una meseta sostenida nunca es normal y retrasar el tratamiento permite metástasis pulmonares o cerebrales."),
                        ("Colocar dispositivo intrauterino de cobre de inmediato para proteger el endometrio", False, "Se contraindica el DIU antes de resolver la enfermedad trofoblástica persistente."),
                        ("Indicar ácido fólico y repetir únicamente un examen general de orina", False, "Inapropiado e inseguro ante sospecha de mola invasora o coriocarcinoma."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál es la razón por la que se indica un método anticonceptivo eficaz durante el seguimiento de beta-hCG posterior a una mola hidatiforme?",
                    [
                        ("El embarazo acelera directamente la transformación maligna hacia coriocarcinoma", False, "No es el mecanismo principal; el problema es la confusión diagnóstica."),
                        ("Evitar que un nuevo embarazo eleve la beta-hCG y enmascare el diagnóstico temprano de neoplasia trofoblástica persistente", True, "Correcto: una nueva gestación impide interpretar la curva de beta-hCG y retrasa el tratamiento oncológico oportuno."),
                        ("Prevenir la aparición de quistes tecaluteínicos permanentes en el ovario", False, "Los quistes tecaluteínicos desaparecen espontáneamente al descender la beta-hCG."),
                        ("Sustituir la necesidad de realizar mediciones séricas mensuales de beta-hCG", False, "El seguimiento seriado sigue siendo obligatorio aunque use anticoncepción."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Masa anexial de 3.0 cm frente a ruptura y mola inicial",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 27 años, G1P0, amenorrea de 6.5 semanas, dolor leve en fosa ilíaca izquierda y sangrado mínimo. Estable (TA 116/74, FC 84). Beta-hCG de 2,800 mUI/mL. Ultrasonido: cavidad uterina vacía y masa anexial izquierda de 3.0 cm sin actividad cardiaca ni líquido libre. ¿Qué eliges?",
                        "opciones": [
                            {"t": "Repetir beta-hCG y verificar laboratorios basales (BH, PFH, Cr, Rh) para administrar metotrexato dosis única 50 mg/m² IM con vigilancia días 4 y 7", "ok": True, "ir": "n2", "fb": "Criterio exacto ACOG PB 193: paciente estable, masa <3.5 cm y ausencia de actividad cardiaca fetal."},
                            {"t": "Indicar misoprostol 800 mcg vaginal por aborto diferido", "ok": False, "ir": "n1", "fb": "Error crítico: la masa anexial de 3.0 cm con útero vacío señala un embarazo ectópico, no un aborto intrauterino."},
                            {"t": "Enviar a casa sin seguimiento porque la beta-hCG está debajo de 3,510", "ok": False, "ir": "n1", "fb": "La zona discriminatoria nunca excluye un ectópico ya visible ecográficamente; requiere tratamiento inmediato."},
                        ],
                    },
                    "n2": {
                        "texto": "Recibió metotrexato el día 1. El día 4 la beta-hCG subió ligeramente a 3,050 mUI/mL. La paciente está asintomática, con signos vitales normales. ¿Qué le explicas y qué haces?",
                        "opciones": [
                            {"t": "Le indicas cirugía inmediata porque cualquier aumento sobre el día 1 significa fracaso", "ok": False, "ir": "n2", "fb": "El ascenso entre el día 1 y el día 4 ocurre con frecuencia por liberación trofoblástica y no indica falla por sí solo."},
                            {"t": "Tranquilizas a la paciente, refuerzas evitar AINE/ácido fólico/relaciones sexuales y repites beta-hCG el día 7 esperando caída >=15 % respecto al día 4", "ok": True, "ir": "n3", "fb": "Correcto: el éxito inicial se evalúa comparando día 7 contra día 4 (meta <=2,592 mUI/mL)."},
                            {"t": "Prescribes ibuprofeno 800 mg c/8 h y ácido fólico 5 mg diarios para reducir molestias", "ok": False, "ir": "n2", "fb": "Tanto AINE como ácido fólico están contraindicados junto con metotrexato."},
                        ],
                    },
                    "n3": {
                        "texto": "Sin embargo, la madrugada del día 6 regresa con dolor súbito en fosa ilíaca izquierda irradiado al hombro derecho, TA 86/52 mmHg y FC 126 lpm. El ultrasonido en cabecera muestra líquido libre ecogénico abundante en Morison. ¿Qué procede?",
                        "opciones": [
                            {"t": "Administrar una segunda dosis de metotrexato IM y observar dos horas", "ok": False, "ir": "n3", "fb": "Letal: hay signos claros de ruptura tubaria y choque hemorrágico."},
                            {"t": "Activar equipo quirúrgico inmediato, resucitar con vías gruesas y hemoderivados y realizar cirugía urgente para hemostasia y salpingectomía", "ok": True, "ir": "fin", "fb": "Rescate perfecto: reconociste el hemoperitoneo por signo frénico y líquido en Morison e indicaste cirugía inmediata."},
                            {"t": "Esperar el resultado de beta-hCG del día 7 antes de llamar a quirófano", "ok": False, "ir": "n3", "fb": "En inestabilidad hemodinámica la clínica y el POCUS mandan; jamás se espera un laboratorio diferido."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste el manejo escalonado del ectópico: criterios estrictos de metotrexato, vigilancia correcta días 4 y 7 y reacción inmediata ante ruptura tubaria.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Practice Bulletin No. 193: Tubal Ectopic Pregnancy", "anio": 2018, "url": "https://doi.org/10.1097/AOG.0000000000002560"},
                {"nombre": "RCOG Green-top Guideline No. 38: Management of Gestational Trophoblastic Disease", "anio": 2020, "url": "https://doi.org/10.1111/1471-0528.16266"},
                {"nombre": "FIGO Cancer Report 2021: Diagnosis and management of gestational trophoblastic disease (Ngan et al.)", "anio": 2021, "url": "https://doi.org/10.1002/ijgo.13877"},
                {"nombre": "NICE NG126: Ectopic pregnancy and miscarriage — diagnosis and initial management", "anio": 2023, "url": "https://www.nice.org.uk/guidance/ng126"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b3-hpp-codigo-mater-r1",
            "numero": 3,
            "anio": "R1",
            "bloque": 3,
            "titulo": "Hemorragia posparto (enfoque R1 — Código Mater)",
            "subtitulo": "Definición OMS/FIGO/ICM 2025 (>=300 mL con inestabilidad o >=500 mL), activación de Código Mater y paquete MOTIVE, regla de las 4 T, oxitocina segura sin bolo rápido, ácido tranexámico, balón de Bakri, traje antichoque no neumático y transfusión masiva",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo Código Mater: umbral 2025 (>=300 mL con signos o >=500 mL), 4 T, oxitocina 20–40 UI en 1,000 mL IV, TXA 1 g <=3 h, Bakri, TANN y protocolo de transfusión masiva 1:1:1",
            "preguntaInicial": "Cinco minutos después de un parto eutócico de producto macrosómico, una mujer de 29 años acumula 380 mL en la bolsa calibrada, está pálida, con FC de 114 lpm y TA de 96/58 mmHg (índice de choque 1.19), y el fondo uterino se palpa flácido arriba del ombligo: ¿cumple ya criterios de hemorragia posparto 2025 y qué acciones simultáneas detonan el Código Mater?",
            "resumen": {
                "intro": "La hemorragia posparto (HPP) sigue siendo la principal causa prevenible de mortalidad materna en México y en el mundo. El residente de primer año es casi siempre quien detecta el sangrado en la sala de expulsión y activa el Código Mater. La publicación de las guías consolidadas OMS/FIGO/ICM 2025 transformó el punto de corte diagnóstico para iniciar el tratamiento antes de que aparezca el choque irreversible, exigiendo cuantificación objetiva, diagnóstico causal por las 4 T y ejecución en paralelo de uterotónicos seguros, ácido tranexámico, medidas mecánicas y reanimación hemostática.",
                "secciones": [
                    {
                        "titulo": "Definición OMS/FIGO/ICM 2025, cuantificación y Código Mater",
                        "rotulos": [
                            "Nuevo umbral >=300 o >=500 mL",
                            "Adiós a la estimación visual",
                            "Activación inmediata Código Mater",
                            "Paquete MOTIVE en paralelo",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b3-svg-hpp-codigo-mater",
                            "Algoritmo operativo Código Mater: definición OMS/FIGO/ICM 2025, regla de las 4 T, oxitocina segura, TXA, balón de Bakri, TANN y reanimación 1:1:1.",
                        ),
                        "puntos": [
                            "Las guías consolidadas OMS/FIGO/ICM 2025 redefinen el disparador para iniciar el paquete de primera respuesta dentro de las primeras 24 horas posparto (con vigilancia crítica en las primeras dos horas): pérdida sanguínea objetiva mayor o igual a 300 mililitros acompañada de cualquier signo hemodinámico anormal —pulso >100 lpm, PAS <100 mmHg, PAD <60 mmHg o índice de choque >1.0—, O pérdida mayor o igual a 500 mililitros independientemente de los signos vitales.",
                            "La estimación visual subestima de forma sistemática entre 30 y 50 % del sangrado real y retrasa el rescate. Con base en el ensayo aleatorizado E-MOTIVE, debe implementarse cuantificación objetiva rutinaria mediante bolsas o paños colectores calibrados bajo los glúteos tras parto vaginal y pesaje gravimétrico de compresas y gasas (1 gramo equivalente aproximado a 1 mililitro de sangre) durante cesárea o recuperación.",
                            "Al alcanzar cualquiera de los dos umbrales —o ante juicio clínico de sangrado excesivo— se activa inmediatamente el Código Mater convocando al Equipo de Respuesta Inmediata Obstétrica (ERIO). Para evitar caos en sala de expulsión se asignan roles claros: líder coordinador, encargado de vía aérea y accesos IV, encargado de fármacos y banco de sangre, encargado de tiempo y registro exacto de dosis y pérdidas.",
                            "El paquete de primera respuesta MOTIVE integra seis acciones simultáneas en minutos y no de forma secuencial lenta: masaje uterino vigoroso, fármacos oxitócicos/uterotónicos, ácido tranexámico, líquidos intravenosos con criterio, examen completo del tracto genital y uterino, y escalamiento rápido a medidas mecánicas o quirúrgicas si la hemorragia persiste.",
                        ],
                    },
                    {
                        "titulo": "Regla diagnóstica de las 4 T y exploración dirigida",
                        "rotulos": [
                            "Tono: atonía uterina (70 %)",
                            "Trauma del canal (20 %)",
                            "Tejido y acretismo (10 %)",
                            "Trombina y coagulopatía (1 %)",
                        ],
                        "puntos": [
                            "El Tono (atonía uterina) explica aproximadamente 70 % de los casos. Se presenta con útero blando, aumentado de tamaño y mal delimitado sobre el ombligo, y se asocia a sobredistensión (gemelar, macrosomía, polihidramnios), trabajo de parto prolongado o precipitado, corioamnionitis, agotamiento miometrial por oxitocina prolongada y anestésicos inhalados. El primer paso mecánico es vaciar la vejiga con sonda Foley y realizar masaje uterino bimanual.",
                            "El Trauma abarca alrededor de 20 % e incluye desgarros cervicales, vaginales o perineales profundos, hematomas retroperitoneales o vulvovaginales, episiotomía sangrante, ruptura uterina e inversión uterina aguda. Si el útero se encuentra firmemente contraído y el sangrado rojo brillante persiste, debe revisarse sistemáticamente todo el canal con valvas iluminadas antes de asumir atonía.",
                            "El Tejido explica cerca de 10 % por retención de cotiledones, membranas, placenta retenida o espectro de acretismo placentario. Inspecciona siempre la cara materna y fetal de la placenta tras el alumbramiento y explora suavemente la cavidad uterina si falta algún lóbulo o existe sangrado persistente; si la placenta no se desprende con tracción controlada, nunca fuerces una extracción violenta que cause inversión o hemorragia catastrófica.",
                            "La Trombina (~1 %) agrupa coagulopatías congénitas (enfermedad de von Willebrand, hemofilias) o adquiridas en obstetricia aguda como desprendimiento prematuro de placenta normoinserta, preeclampsia severa con síndrome HELLP, muerte fetal retenida, sepsis grave o embolia de líquido amniótico. Se sospecha cuando la sangre no forma coágulos en los paños o sangran sitios de venopunción e incisiones quirúrgicas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Diez minutos después de un parto instrumentado con fórceps, la paciente acumula 620 mL de sangre roja brillante; al palpar el abdomen encuentras el fondo uterino firme, globoso y bajo el ombligo. ¿Cuál de las 4 T debes descartar de inmediato?",
                            "respuesta": "Trauma del canal genital (especialmente desgarros cervicales, vaginales altos o hematoma paravaginal). Aunque debes activar el paquete completo con ácido tranexámico y accesos IV, no basta administrar más uterotónicos: urge revisión armada con valvas y reparación quirúrgica bajo analgesia adecuada.",
                        },
                    },
                    {
                        "titulo": "Uterotónicos seguros y ácido tranexámico (ensayo WOMAN)",
                        "rotulos": [
                            "Oxitocina en infusión IV segura",
                            "Ácido tranexámico precoz (WOMAN)",
                            "Ergometrina y carbetocina",
                            "Misoprostol y carboprost",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Identificación del choque hipovolémico obstétrico mediante índice de choque, perfusión periférica, accesos gruesos y monitoreo continuo durante Código Mater.",
                        ),
                        "puntos": [
                            "La oxitocina es el uterotónico de primera línea, pero su vía de administración exige estricto respeto: se infunden 20 a 40 unidades internacionales diluidas en 1,000 mililitros de solución cristaloide en infusión intravenosa continua titulada según respuesta. NUNCA debe administrarse en bolo intravenoso rápido porque produce vasodilatación sistémica brusca, hipotensión grave, taquicardia refleja e isquemia miocárdica (especialmente peligrosa en hemorragia activa o cardiopatía).",
                            "El ácido tranexámico reduce de forma significativa la muerte materna por sangrado según el ensayo internacional WOMAN (Lancet 2017). Se administra 1 gramo intravenoso en 10 minutos tan pronto se diagnostica hemorragia posparto y obligatoriamente dentro de las primeras tres horas del nacimiento; si el sangrado continúa a los 30 minutos o reinicia en las primeras 24 horas, se aplica una segunda dosis de 1 gramo intravenoso.",
                            "La metilergonovina o ergometrina (0.2 miligramos intramuscular, repetible según protocolo) produce contracción tetánica sostenida eficaz en atonía, pero está estrictamente contraindicada en hipertensión arterial crónica, preeclampsia, eclampsia o cardiopatía isquémica por riesgo de crisis hipertensiva y evento vascular cerebral. La carbetocina termoestable (100 microgramos intravenosa lenta) se emplea principalmente en profilaxis institucional de parto o cesárea.",
                            "El misoprostol (800 microgramos sublingual o rectal) actúa como alternativa o coadyuvante de segunda línea muy útil cuando los refrigerados no están disponibles, advirtiendo temblor y fiebre transitoria. El carboprost (prostaglandina F2alfa, 250 microgramos intramuscular cada 15 a 90 minutos, máximo 8 dosis) es altamente potente en atonía refractaria pero está contraindicado en pacientes con asma bronquial por broncoespasmo severo.",
                        ],
                    },
                    {
                        "titulo": "Rescate mecánico: compresión bimanual, balón de Bakri y TANN",
                        "rotulos": [
                            "Compresión uterina bimanual y aórtica",
                            "Balón hidrostático de Bakri",
                            "Traje antichoque no neumático (TANN)",
                            "Errores al colocar y retirar el TANN",
                        ],
                        "puntos": [
                            "Ante atonía refractaria al masaje abdominal y uterotónicos iniciales, la compresión bimanual inmediata introduce el puño en el fondo vaginal anterior mientras la mano abdominal flexiona y comprime firmemente la pared posterior del útero. De forma transitoria en choque extremo puede realizarse compresión aórtica externa justo sobre el ombligo confirmando desaparición del pulso femoral hasta obtener control definitivo.",
                            "El taponamiento intrauterino con balón de Bakri detiene entre 75 y 85 % de las hemorragias por atonía cuando el canal está descartado. Tras confirmar ausencia de restos o ruptura, se introduce el balón en la cavidad y se insufla con 300 a 500 mililitros de solución salina tibia colocando gasas vaginales para evitar su expulsión, profilaxis antibiótica y drenaje conectado a colector calibrado para vigilar sangrado persistente.",
                            "El traje antichoque no neumático (TANN) es una prenda de neopreno de seis segmentos con velcro que redirige sangre desde las extremidades inferiores y pelvis hacia órganos vitales (cerebro, corazón y pulmones) mientras comprime vasos pélvicos. Se coloca siempre de distal a proximal: segmentos 1 (tobillos), 2 (pantorrillas), 3 (muslos), 4 (pelvis) y 5–6 (abdomen con esfera compresiva sobre ombligo), reduciendo la mortalidad en traslados.",
                            "El error más peligroso con el traje antichoque no neumático es retirarlo antes de tiempo o desde arriba hacia abajo: desencadena caída súbita de la presión arterial y paro cardiaco por secuestro vascular abrupto. Solo se retira cuando se logró hemostasia definitiva y estabilidad durante al menos dos horas, progresando lentamente de distal a proximal y reevaluando presión arterial tras abrir cada par de segmentos.",
                        ],
                        "ejercicio": {
                            "pregunta": "En un hospital general sin quirófano disponible de inmediato, una mujer puérpera con atonía refractaria presenta TA de 76/44 mmHg y FC de 136 lpm tras iniciar oxitocina en infusión, ácido tranexámico y balón de Bakri parcialmente efectivo. ¿En qué orden colocas el traje antichoque no neumático?",
                            "respuesta": "De distal a proximal: segmento 1 (tobillos), 2 (pantorrillas), 3 (muslos), 4 (pelvis) y finalmente 5–6 (abdomen), dejando el segmento abdominal sin obstruir la ventilación materna y manteniéndolo puesto durante todo el traslado hasta lograr estabilización definitiva.",
                        },
                    },
                    {
                        "titulo": "Reanimación hemostática y protocolo de transfusión masiva (PTM)",
                        "rotulos": [
                            "Cristaloides balanceados restringidos",
                            "Activación precoz del PTM 1:1:1",
                            "Meta crítica de fibrinógeno",
                            "Tríada mortal e hipocalcemia",
                        ],
                        "puntos": [
                            "La administración agresiva de cristaloides fríos supera los dos litros y diluye factores de coagulación y plaquetas, precipita acidosis hiperclorémica y agrava la hemorragia. Se prefieren bolos cautos de cristaloides tibios balanceados (como Ringer lactato) mientras se solicita activación temprana del protocolo de transfusión masiva ante sangrado continuo mayor de 1,000 a 1,500 mililitros o inestabilidad grave persistente.",
                            "Mientras llegan unidades cruzadas, las pacientes en choque extremo reciben concentrados eritrocitarios O negativo (en mujeres en edad fértil) sin demora. La estrategia hemostática obstétrica busca una relación balanceada cercana a 1:1:1 entre concentrados eritrocitarios, plasma fresco congelado y plaquetas, evitando esperar resultados tardíos de biometría hemática o tiempos de coagulación en hemorragia exsanguinante activa.",
                            "El fibrinógeno es el primer factor que cae críticamente durante la hemorragia obstétrica. Aunque en población general suele bastar >=150 mg/dL, en obstetricia se persigue una meta mayor o igual a 200 miligramos por decilitro mediante crioprecipitados o concentrado de fibrinógeno guiados por laboratorio o tromboelastografía; un fibrinógeno <200 mg/dL predice con enorme precisión progresión a hemorragia grave.",
                            "Vigilar y romper la tríada mortal —hipotermia (<36 °C), acidosis metabólica (pH <7.2) y coagulopatía— define la supervivencia. Además, la transfusión rápida aporta citrato que quela el calcio sérico provocando hipocalcemia, menor contractilidad miometrial y miocárdica e hipotensión refractaria; por ello debe medirse calcio iónico y reponer cloruro o gluconato de calcio según necesidad durante la reanimación.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la activación de un protocolo de transfusión masiva tras hemorragia obstétrica de 1,800 mL, los reportes muestran hemoglobina de 8.4 g/dL, plaquetas de 115,000/µL y fibrinógeno de 135 mg/dL con sangrado difuso en capa. ¿Qué componente es prioritario administrar?",
                            "respuesta": "Crioprecipitados (habitualmente 10 unidades) o concentrado de fibrinógeno intravenoso para elevar rápidamente el fibrinógeno a la meta obstétrica >=200 mg/dL, además de continuar ácido tranexámico, control térmico y vigilancia de calcio iónico.",
                        },
                    },
                    {
                        "titulo": "Escalamiento quirúrgico, cuidados posreanimación y seguridad transfusional",
                        "rotulos": [
                            "Suturas compresivas y ligaduras",
                            "Embolización e histerectomía",
                            "Metas en terapia intensiva obstétrica",
                            "Prevención de TRALI/TACO y auditoría",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-transfusion-trali-paliativos",
                            "Seguridad transfusional en reanimación obstétrica masiva: vigilancia de sobrecarga circulatoria (TACO), lesión pulmonar (TRALI) y metas fisiológicas poscontrol.",
                        ),
                        "puntos": [
                            "Cuando las medidas farmacológicas y el balón intrauterino fracasan (prueba de taponamiento negativa), el equipo quirúrgico ERIO escala sin demora a laparotomía exploradora: suturas compresivas uterinas (tipo B-Lynch, Hayman o Cho para atonía localizada), ligadura bilateral escalonada de arterias uterinas y, en casos avanzados, de arterias hipogástricas o ilíacas internas por cirujano experto.",
                            "La embolización arterial selectiva por radiología intervencionista constituye una opción excelente para preservar fertilidad en centros con disponibilidad inmediata y únicamente en pacientes hemodinámicamente estables. En contraste, ante hemorragia refractaria con inestabilidad grave, coagulopatía incontrolable o espectro de acretismo placentario, la histerectomía obstétrica salvadora no debe retrasarse hasta el colapso irreversibile.",
                            "Tras controlar el foco hemorrágico, la paciente ingresa a unidad de cuidados intensivos obstétricos o área de vigilancia estrecha con metas claras: estabilidad hemodinámica sin vasopresores, diuresis >=30 mililitros por hora, temperatura >=36 °C, depuración de lactato sérico, fibrinógeno >=200 mg/dL y control seriado de hemoglobina y calcio iónico. Es indispensable retirar el balón de Bakri de forma gradual habitualmente entre las 12 y 24 horas.",
                            "Una reanimación masiva exitosa exige también vigilar complicaciones transfusionales como sobrecarga circulatoria asociada a transfusión (TACO) y lesión pulmonar aguda relacionada con transfusión (TRALI), especialmente en pacientes con preeclampsia por mayor permeabilidad capilar. Por último, todo Código Mater debe cerrarse con una sesión breve de retroalimentación del equipo (debriefing) y apoyo psicológico a la madre y su familia.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Fármacos uterotónicos y hemostáticos de primera línea en HPP",
                    "columnas": ["Fármaco", "Dosis / Vía segura", "Contraindicación clave", "Advertencia práctica"],
                    "filas": [
                        ["Oxitocina", "20–40 UI en 1,000 mL cristaloide IV lenta", "Hipersensibilidad", "NUNCA en bolo IV rápido (hipotensión grave)"],
                        ["Ácido tranexámico", "1 g IV en 10 min (<=3 h); repetir 1 g si sigue", "Evento tromboembólico agudo", "Máximo beneficio cuanto antes (WOMAN)"],
                        ["Ergometrina", "0.2 mg IM (repetible según protocolo)", "HTA, preeclampsia, cardiopatía", "Riesgo de crisis hipertensiva y EVC"],
                        ["Misoprostol", "800 mcg sublingual o rectal", "Alergia a prostaglandinas", "Fiebre/escalofríos transitorios frecuentes"],
                        ["Carboprost (PGF2a)", "250 mcg IM c/15–90 min (máx. 8 dosis)", "Asma bronquial activa", "Vigilar broncoespasmo y diarrea"],
                    ],
                },
                "banderas_rojas": [
                    "Esperar a alcanzar 500 mL o una hipotensión severa para activar Código Mater cuando la paciente ya perdió >=300 mL con taquicardia o índice de choque >1.0.",
                    "Administrar oxitocina en bolo intravenoso rápido sin diluir, precipitando colapso hemodinámico e isquemia miocárdica.",
                    "Omitir el ácido tranexámico o administrarlo más allá de las tres horas del nacimiento cuando la pérdida pudo tratarse precozmente.",
                    "Aplicar ergometrina o metilergonovina en una paciente con hipertensión gestacional, preeclampsia o hipertensión crónica.",
                    "Retirar el traje antichoque no neumático de arriba hacia abajo o antes de lograr hemostasia definitiva y estabilidad sostenida.",
                ],
                "perlas": [
                    "Según OMS/FIGO/ICM 2025: >=300 mL con signo hemodinámico anormal (IC >1.0, FC >100, PAS <100 o PAD <60) O >=500 mL ya disparan el paquete MOTIVE.",
                    "Oxitocina siempre diluida: 20–40 UI en 1,000 mL de cristaloide IV en infusión titulada, nunca en bolo intravenoso rápido.",
                    "El ensayo WOMAN demostró que el ácido tranexámico 1 g IV dentro de las primeras 3 horas reduce de forma directa la mortalidad por sangrado.",
                    "Si el útero está firme como piedra y la sangre roja brillante continúa, revisa el canal con valvas: busca Trauma antes que más uterotónicos.",
                    "En hemorragia obstétrica activa la meta de fibrinógeno es >=200 mg/dL; es el primer factor que cae y predice hemorragia grave.",
                    "Coloca el TANN de 1 a 6 (distal a proximal) y solo retíralo en sentido inverso tras estabilización y control definitivo comprobado.",
                ],
            },
            "guion": {
                "entrada": "Entramos al tema más tiempo-dependiente del R1 de ginecoobstetricia: la hemorragia posparto y el Código Mater. Aplicaremos el nuevo umbral 2025 de OMS, FIGO e ICM, la regla de las 4 T, oxitocina segura, ácido tranexámico, balón de Bakri y traje antichoque no neumático.",
                "puentes": [
                    "Comencemos con el cambio histórico de 2025: qué dispara ahora el paquete MOTIVE desde 300 mililitros y cómo se organiza el Código Mater.",
                    "Repasemos la regla diagnóstica de las 4 T para no tratar únicamente atonía cuando la causa real es trauma, tejido o trombina.",
                    "Revisemos la farmacología que salva vidas: oxitocina siempre en infusión lenta, ácido tranexámico en tres horas y qué uterotónicos evitar.",
                    "Bajemos a las maniobras mecánicas de rescate: compresión bimanual, balón de Bakri y colocación segura del traje antichoque no neumático.",
                    "Pasemos al protocolo de transfusión masiva 1:1:1, la meta obstétrica de fibrinógeno de 200 y la corrección de hipocalcemia.",
                    "Cerremos con el escalamiento quirúrgico del ERIO, vigilancia poscontrol en terapia intensiva y prevención de complicaciones transfusionales.",
                ],
                "cierre": "En Código Mater el minuto que ganas salva un útero y una vida: cuantifica objetivamente, activa desde 300 mL con signos o 500 mL, infunde oxitocina diluida sin bolo rápido y coordina fármacos, balón y TANN en paralelo.",
            },
            "tarjetas": [
                card("Según las guías consolidadas OMS/FIGO/ICM 2025, ¿qué dos criterios disparan de inmediato el paquete de primera respuesta de HPP en las primeras 24 horas?", "Pérdida objetiva >=300 mL acompañada de cualquier signo hemodinámico anormal (FC >100, PAS <100, PAD <60 o IC >1.0), O pérdida >=500 mL sin importar los vitales."),
                card("¿Qué representan las siglas del paquete de primera respuesta MOTIVE demostrado por el ensayo E-MOTIVE?", "Masaje uterino, Oxitócicos, ácido Tranexámico, líquidos IV, exploración Vaginal/genital y Escalamiento oportuno (aplicados en paralelo, no secuenciales lentos)."),
                card("¿Por qué está estrictamente contraindicado administrar oxitocina en bolo IV rápido durante una hemorragia posparto?", "Porque provoca vasodilatación periférica abrupta, hipotensión grave, taquicardia refleja e isquemia miocárdica; debe infundirse diluida (20–40 UI en 1,000 mL IV)."),
                card("¿Qué dosis y ventana temporal máxima respalda el ensayo WOMAN para el ácido tranexámico en hemorragia posparto?", "1 g IV en 10 minutos dentro de las primeras 3 horas del nacimiento (repetible 1 g IV a los 30 minutos si persiste sangrado o recurre en 24 h)."),
                card("¿Qué dos uterotónicos de segunda línea tienen contraindicaciones críticas en preeclampsia y en asma bronquial, respectivamente?", "Ergometrina/metilergonovina está contraindicada en hipertensión o preeclampsia (riesgo de crisis hipertensiva y EVC), y carboprost (PGF2a) en asma activa (broncoespasmo)."),
                card("¿Qué volumen de solución salina tibia se emplea típicamente para insuflar un balón hidrostático de Bakri en atonía uterina?", "Entre 300 y 500 mL de solución salina tibia, verificando prueba de taponamiento positiva, gasas vaginales de contención, antibiótico profiláctico y colector calibrado."),
                card("¿En qué orden exacto se coloca el traje antichoque no neumático (TANN) y cuál es la consecuencia de retirarlo de arriba hacia abajo?", "Se coloca de distal a proximal (segmentos 1 a 6: tobillos -> pantorrillas -> muslos -> pelvis -> abdomen). Retirarlo desde arriba o prematuramente causa colapso hemodinámico súbito."),
                card("¿Cuál es la proporción empírica de componentes buscada al activar un protocolo de transfusión masiva obstétrica?", "Relación balanceada 1:1:1 entre concentrados eritrocitarios, plasma fresco congelado y plaquetas (empleando eritrocitos O negativo si la urgencia impide esperar pruebas cruzadas)."),
                card("¿Qué umbral mínimo de fibrinógeno sérico se persigue en hemorragia obstétrica activa y qué hemoderivado lo repone rápidamente?", "Fibrinógeno >=200 mg/dL (el primer factor que cae), repuesto con crioprecipitados o concentrado de fibrinógeno."),
                card("¿Por qué las transfusiones rápidas de hemoderivados pueden empeorar la hipotensión y la atonía en Código Mater?", "El citrato conservador quela el calcio sérico produciendo hipocalcemia, lo que reduce la contractilidad miocárdica y miometrial; requiere vigilar y reponer calcio."),
                card("En la regla de las 4 T, ¿cuál es el porcentaje aproximado de cada causa de hemorragia posparto?", "Tono ~70 % (atonía), Trauma ~20 % (desgarros/ruptura/inversión), Tejido ~10 % (retención/acretismo) y Trombina ~1 % (coagulopatía)."),
                card("¿Cuál es la equivalencia gravimétrica práctica utilizada en quirófano para cuantificar sangrado real en compresas y gasas?", "Aproximadamente 1 gramo de peso neto (peso húmedo menos peso seco) equivale a 1 mililitro de sangre perdida."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Quince minutos tras parto eutócico, la bolsa colectora calibrada marca 350 mL. La paciente registra TA 94/56 mmHg y FC 116 lpm (índice de choque 1.23). ¿Qué corresponde hacer según OMS/FIGO/ICM 2025?",
                    [
                        ("Esperar a acumular 500 mL antes de iniciar ácido tranexámico o uterotónicos", False, "Bajo la definición 2025, >=300 mL con inestabilidad hemodinámica ya exige iniciar todo el paquete de primera respuesta."),
                        ("Registrar como sangrado fisiológico porque no supera 500 mL", False, "El índice de choque de 1.23 indica hipovolemia temprana significativa; ignorarlo conduce a choque grave."),
                        ("Diagnosticar hemorragia posparto, activar Código Mater y ejecutar en paralelo el paquete MOTIVE (masaje, oxitocina en infusión, TXA 1 g IV, líquidos y revisión)", True, "Exacto: >=300 mL más cualquier signo hemodinámico anormal (FC >100, PAS <100, PAD <60 o IC >1.0) dispara el tratamiento inmediato."),
                        ("Administrar únicamente 100 mL de solución glucosada y repetir signos en una hora", False, "Insuficiente y peligroso ante sangrado activo con taquicardia."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál es la forma segura de administrar oxitocina intravenosa al activar el manejo de primera línea en una hemorragia posparto por atonía?",
                    [
                        ("20–40 UI diluidas en 1,000 mL de solución cristaloide en infusión IV controlada", True, "Correcto: mantiene eficacia uterotónica sin provocar vasodilatación brusca ni colapso cardiovascular."),
                        ("20 UI sin diluir en bolo intravenoso directo de 5 segundos", False, "Produce hipotensión aguda grave, taquicardia refleja e isquemia miocárdica."),
                        ("100 UI en bolo IV rápido repetido cada dos minutos", False, "Dosis tóxica peligrosa con riesgo extremo de choque e intoxicación hídrica."),
                        ("Esperar a que termine la infusión de plasma antes de iniciar oxitocina", False, "La oxitocina en infusión se inicia de inmediato en paralelo."),
                    ],
                ),
                preg(
                    3,
                    "Mujer con preeclampsia con datos de severidad desarrolla atonía uterina tras cesárea con 900 mL de pérdida. Ya recibe infusión de oxitocina y ácido tranexámico 1 g IV. ¿Qué uterotónico de segunda línea está ESTRICTAMENTE CONTRAINDICADO?",
                    [
                        ("Misoprostol 800 mcg sublingual", False, "Puede emplearse con vigilancia térmica en preeclampsia."),
                        ("Metilergonovina / ergometrina 0.2 mg intramuscular", True, "Exacto: su intensa vasoconstricción puede desencadenar crisis hipertensiva grave, edema pulmonar y evento vascular cerebral en preeclampsia."),
                        ("Carbetocina 100 mcg en infusión lenta en lugar de oxitocina", False, "No suele asociarse al pico hipertensivo agudo característico de los alcaloides del cornezuelo."),
                        ("Infusión complementaria controlada de oxitocina diluida", False, "Es segura cuando se administra correctamente diluida."),
                    ],
                ),
                preg(
                    4,
                    "Respecto al uso de ácido tranexámico en hemorragia posparto (ensayo WOMAN), ¿cuál afirmación es correcta?",
                    [
                        ("Solo funciona si se administra por vía oral antes del nacimiento", False, "En HPP establecida se indica por vía intravenosa en 10 minutos."),
                        ("Su eficacia máxima se obtiene cuando se retrasa hasta cumplir seis horas de sangrado", False, "Después de las 3 horas desaparece el beneficio en supervivencia por sangrado."),
                        ("Se indica 1 g IV en 10 minutos dentro de las primeras 3 horas del parto, con opción de repetir 1 g IV a los 30 minutos si continúa el sangrado", True, "Correcto: reduce significativamente la muerte por hemorragia sin elevar eventos tromboembólicos."),
                        ("Sustituye por completo al masaje uterino y a la reparación de desgarros cervicales", False, "Es coadyuvante hemostático; nunca reemplaza el control mecánico o quirúrgico del foco."),
                    ],
                ),
                preg(
                    5,
                    "Tras vaciar vejiga y administrar oxitocina y TXA por sangrado de 700 mL posterior a parto difícil, palpas el útero firme y contraído, pero persiste salida constante de sangre roja brillante por vagina. ¿Qué acción es prioritaria?",
                    [
                        ("Colocar únicamente balón de Bakri a ciegas sin revisar el cérvix", False, "Un desgarro cervical o vaginal seguirá sangrando alrededor del balón si no se repara."),
                        ("Aumentar dosis de oxitocina hasta 80 UI en bolo directo", False, "Peligroso e ineficaz cuando el útero ya está contraído."),
                        ("Diferir la exploración hasta el turno matutino", False, "Provoca choque hipovolémico progresivo."),
                        ("Realizar exploración sistemática del canal genital con valvas e iluminación para identificar y reparar trauma cervical o vaginal", True, "Correcto: útero duro con sangre roja brillante sugiere causa Traumática dentro de las 4 T."),
                    ],
                ),
                preg(
                    6,
                    "Una paciente en hospital rural con hemorragia posparto refractaria requiere traslado urgente. Vas a colocar el traje antichoque no neumático (TANN). ¿Cuál es la técnica correcta de colocación y retiro?",
                    [
                        ("Colocar de distal a proximal (segmentos 1 a 6) y retirarlo solo tras >=2 h de estabilidad y hemostasia definitiva, también en orden distal a proximal", True, "Exacto: maximiza el retorno venoso seguro hacia órganos vitales y evita colapso por secuestro al retirarlo."),
                        ("Colocar primero los segmentos abdominales 5 y 6 y al final los tobillos", False, "Invertir el orden atrapa sangre distalmente en lugar de redirigirla al compartimento central."),
                        ("Retirarlo de golpe inmediatamente al entrar a la ambulancia", False, "Causa caída abrupta de la precarga y paro cardiaco."),
                        ("Inflar los segmentos abdominales hasta impedir la expansión torácica materna", False, "Debe permitir respiración adecuada durante toda la estabilización."),
                    ],
                ),
                preg(
                    7,
                    "En una hemorragia posparto grave de 1,700 mL con coagulopatía activa y sangrado en capa, ¿qué umbral de fibrinógeno sérico debes alcanzar como meta específica obstétrica?",
                    [
                        (">=50 mg/dL", False, "Nivel gravemente bajo asociado a falla hemostática catastrófica."),
                        (">=100 mg/dL", False, "Insuficiente en obstetricia aguda según consenso internacional."),
                        (">=200 mg/dL mediante crioprecipitados o concentrado de fibrinógeno", True, "Exacto: en obstetricia <200 mg/dL predice progresión a HPP severa y exige reposición temprana."),
                        ("No importa el fibrinógeno si el hematocrito supera 21 %", False, "Sin fibrinógeno adecuado no se forma un coágulo estable aunque se transfundan eritrocitos."),
                    ],
                ),
                preg(
                    8,
                    "Durante la transfusión rápida de seis unidades de concentrado eritrocitario y cuatro de plasma en Código Mater, la paciente presenta hipotensión refractaria y prolongación del QT en el monitor. ¿Qué alteración electrolítica ligada a transfusión debes corregir de inmediato?",
                    [
                        ("Hipermagnesemia grave por plasma", False, "El citrato de las bolsas no contiene exceso de magnesio."),
                        ("Hipocalcemia por quelación con el citrato de los hemoderivados", True, "Correcto: la hipocalcemia empeora la contractilidad cardiaca y uterina y requiere calcio intravenoso."),
                        ("Hipernatremia por eritrocitos lavados", False, "No explica de forma típica el QT prolongado ni la refractariedad aguda en PTM."),
                        ("Hipofosfatemia benigna asintomática", False, "No constituye la urgencia clásica de transfusión masiva."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Atonía refractaria con activación completa de Código Mater",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 31 años, G3P3, tras parto eutócico de gemelos, presenta 360 mL en bolsa calibrada a los 8 minutos con FC 118 lpm, TA 92/58 mmHg y útero blando sobre el ombligo. ¿Cuál es tu decisión inmediata?",
                        "opciones": [
                            {"t": "Vigilar 30 minutos hasta que el sangrado alcance 500 mL", "ok": False, "ir": "n1", "fb": "Retraso peligroso: con >=300 mL e índice de choque de 1.28 ya cumple criterios OMS/FIGO/ICM 2025."},
                            {"t": "Activar Código Mater, vaciar vejiga, masaje uterino, 2 vías IV, oxitocina 20–40 UI en 1,000 mL IV lenta y ácido tranexámico 1 g IV en 10 min", "ok": True, "ir": "n2", "fb": "Ejecución ejemplar del paquete MOTIVE y la definición 2025 evitando el bolo rápido de oxitocina."},
                            {"t": "Administrar 20 UI de oxitocina en bolo IV rápido sin diluir para ahorrar tiempo", "ok": False, "ir": "n1", "fb": "Error crítico: el bolo rápido de oxitocina agrava la hipotensión por vasodilatación abrupta."},
                        ],
                    },
                    "n2": {
                        "texto": "Quince minutos después el sangrado asciende a 950 mL. Descartaste restos placentarios y desgarros con valvas; la paciente tiene antecedente de preeclampsia leve (PA previa 144/94) y asma controlada. ¿Qué medida farmacológica/mecánica agregas?",
                        "opciones": [
                            {"t": "Aplicar ergometrina 0.2 mg IM y carboprost 250 mcg IM simultáneos", "ok": False, "ir": "n2", "fb": "Doble contraindicación: ergometrina en preeclampsia y carboprost en asma bronquial."},
                            {"t": "Administrar misoprostol 800 mcg sublingual, colocar balón de Bakri (300–500 mL), repetir TXA a los 30 min si sigue y activar PTM", "ok": True, "ir": "n3", "fb": "Perfecto: eliges uterotónico seguro para preeclampsia y asma, inicias taponamiento intrauterino y preparas sangre sin demora."},
                            {"t": "Infundir tres litros adicionales de solución salina fría al 0.9 % antes de pedir sangre", "ok": False, "ir": "n2", "fb": "Los cristaloides fríos excesivos causan coagulopatía dilucional, acidosis e hipotermia."},
                        ],
                    },
                    "n3": {
                        "texto": "En el traslado hacia quirófano para eventual sutura compresiva B-Lynch, la pérdida alcanza 1,450 mL, el fibrinógeno reportado es de 140 mg/dL y el calcio iónico está bajo. ¿Qué completas en paralelo?",
                        "opciones": [
                            {"t": "Suspender el balón de Bakri y esperar hemoglobina posoperatoria", "ok": False, "ir": "n3", "fb": "Perderías el taponamiento mecánico que contiene parte del sangrado en traslado."},
                            {"t": "Colocar TANN de distal a proximal (1 a 6), transfundir relación 1:1:1, administrar crioprecipitados (meta fibrinógeno >=200 mg/dL), calcio IV y mantener calor activo", "ok": True, "ir": "fin", "fb": "Dominio absoluto de Código Mater y reanimación hemostática obstétrica integral."},
                            {"t": "Aplicar solo concentrados eritrocitarios sin plasma ni crioprecipitados", "ok": False, "ir": "n3", "fb": "No revierte la coagulopatía obstétrica ni la caída crítica de fibrinógeno."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Superaste un caso completo de Código Mater: disparador OMS/FIGO/ICM 2025, oxitocina segura, contraindicaciones de segunda línea, Bakri, TANN y reanimación hemostática.",
                    },
                },
            },
            "guias": [
                {"nombre": "WHO/FIGO/ICM Consolidated guidelines for the prevention, diagnosis and treatment of postpartum haemorrhage", "anio": 2025, "url": "https://www.ncbi.nlm.nih.gov/books/NBK605481/"},
                {"nombre": "WOMAN Trial: Early tranexamic acid in postpartum haemorrhage (Lancet)", "anio": 2017, "url": "https://doi.org/10.1016/S0140-6736(17)30638-4"},
                {"nombre": "E-MOTIVE Trial: Early Detection and Treatment of Postpartum Hemorrhage (NEJM)", "anio": 2023, "url": "https://doi.org/10.1056/NEJMoa2303966"},
                {"nombre": "ACOG Practice Bulletin No. 183: Postpartum Hemorrhage", "anio": 2017, "url": "https://doi.org/10.1097/AOG.0000000000002351"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b3-estados-hipertensivos-r1",
            "numero": 4,
            "anio": "R1",
            "bloque": 3,
            "titulo": "Estados hipertensivos del embarazo (enfoque R1)",
            "subtitulo": "Clasificación y criterios de severidad, prevención con aspirina 150 mg/día, sulfato de magnesio con ajuste renal, algoritmo de hipertensión grave aguda (ACOG CO 767), mantenimiento oral seguro y manejo inicial de eclampsia y HELLP",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo integral de preeclampsia: criterios de severidad, AAS 150 mg nocturno sem 12–36, MgSO4 con ajuste si Cr >1.1 mg/dL, labetalol/hidralazina/nifedipino VO y mantenimiento",
            "preguntaInicial": "Una primigesta de 33 semanas ingresa con PA de 168/114 mmHg persistente a los 15 minutos, cefalea holocraneana, fosfenos, creatinina de 1.4 mg/dL y diuresis de 20 mL/h: ¿qué antihipertensivo agudo eliges dentro de la primera hora, cómo ajustas el sulfato de magnesio tras la impregnación y qué signos de toxicidad vigilas?",
            "resumen": {
                "intro": "Los trastornos hipertensivos afectan entre 5 y 10 % de los embarazos y constituyen una causa líder de morbimortalidad materna en Latinoamérica por evento vascular cerebral, eclampsia, desprendimiento placentario y síndrome HELLP. Para el residente de primer año es indispensable dominar la clasificación actualizada, la profilaxis temprana con aspirina, la dosificación segura del sulfato de magnesio en falla renal u oliguria, el algoritmo agudo de hipertensión grave y los fármacos orales de mantenimiento permitidos en gestación.",
                "secciones": [
                    {
                        "titulo": "Clasificación clínica y criterios de preeclampsia con datos de severidad",
                        "rotulos": [
                            "Cuatro categorías diagnósticas",
                            "Técnica exacta de toma de PA",
                            "Proteinuria ya no es obligatoria",
                            "Criterios de severidad ACOG 222",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b3-svg-hipertensivos-r1",
                            "Mapa integrador de diagnóstico de preeclampsia, prevención con AAS 150 mg, sulfato de magnesio ajustado a función renal y manejo de HTA grave aguda.",
                        ),
                        "puntos": [
                            "Las cuatro categorías principales comprenden: hipertensión crónica (detectada antes de las 20 semanas o previa al embarazo), hipertensión gestacional (PA >=140/90 mmHg por primera vez desde la semana 20 sin proteinuria ni daño orgánico), preeclampsia con o sin datos de severidad, y preeclampsia sobreagregada a hipertensión crónica. Cada una exige un calendario distinto de vigilancia materno-fetal y momento de interrupción.",
                            "La medición precisa evita sobrediagnósticos y retrasos peligrosos: la paciente debe reposar sentada al menos cinco minutos con espalda apoyada, pies en el piso, brazo sostenido a la altura del corazón y brazalete adecuado a la circunferencia braquial (un manguito pequeño sobreestima la cifra). Una lectura >=160/110 mmHg se confirma tras 15 minutos, pero jamás se esperan cuatro horas para tratar hipertensión grave.",
                            "La definición moderna establecida en el Boletín de Práctica 222 (2020) del Colegio Americano de Obstetras y Ginecólogos reconoce que la preeclampsia puede diagnosticarse incluso SIN proteinuria (>=300 mg/24 h o relación proteína/creatinina >=0.3) cuando la hipertensión nueva se acompaña de daño a órgano blanco. La severidad tampoco depende ya de cifras masivas de proteinuria aislada sino de marcadores clínicos y bioquímicos de disfunción sistémica.",
                            "Son criterios de severidad: PAS >=160 o PAD >=110 mmHg en dos tomas, trombocitopenia menor de 100,000/µL, elevación de transaminasas hepáticas al doble del límite superior normal o dolor epigástrico/en hipocondrio derecho severo y persistente, insuficiencia renal (creatinina sérica >1.1 mg/dL o duplicación del basal), edema pulmonar, o cefalea refractaria y alteraciones visuales o cerebrales de nueva aparición.",
                        ],
                    },
                    {
                        "titulo": "Prevención con aspirina a dosis bajas (semanas 12 a 36)",
                        "rotulos": [
                            "Dosis mexicana e internacional",
                            "Criterios de alto riesgo",
                            "Criterios de riesgo moderado",
                            "Medidas coadyuvantes preventivas",
                        ],
                        "puntos": [
                            "En México y en la evidencia internacional de referencia (GPC-IMSS-028-22, Federación Internacional de Ginecología y Obstetricia 2019 e ISSHP 2021), la profilaxis de preeclampsia se indica con ácido acetilsalicílico (AAS) 150 miligramos vía oral cada 24 horas por la noche, iniciando desde la semana 12 (siempre idealmente antes de la 16) hasta la semana 36. Conviene recordar que ACOG y USPSTF en Estados Unidos emplean 81 miligramos/día (y la guía IMSS-020-08 previa sugería 100 miligramos/día).",
                            "Se prescribe con al menos un factor de alto riesgo: antecedente de preeclampsia (sobre todo temprana con parto <34 semanas o resultado adverso), embarazo múltiple, hipertensión arterial crónica, diabetes mellitus pregestacional tipo 1 o 2, enfermedad renal crónica y enfermedades autoinmunes como lupus eritematoso sistémico o síndrome antifosfolípidos.",
                            "También está indicada cuando convergen al menos dos factores de riesgo moderado: nuliparidad, obesidad (índice de masa corporal >=30 kg/m²), antecedente familiar de preeclampsia en madre o hermana, edad materna >=35 años, características sociodemográficas de vulnerabilidad, periodo intergenésico prolongado >=10 años o embarazo por fertilización in vitro según las listas de consenso.",
                            "La toma nocturna mejora la respuesta circadiana plaquetaria y disminuye preeclampsia pretérmino hasta en más de 60 % cuando se inicia oportunamente antes de completarse la segunda oleada de invasión trofoblástica. En poblaciones con baja ingesta dietética de calcio se añade suplementación con 1.5 a 2 gramos diarios de calcio elemental. No está indicada la restricción de sal ni el reposo absoluto en cama para prevenir preeclampsia.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 36 años, primigesta, con índice de masa corporal de 32 kg/m² acude a su primera consulta prenatal en la semana 13 con presión arterial normal de 112/70 mmHg. ¿Qué indicación preventiva estableces hoy?",
                            "respuesta": "Reúne tres factores de riesgo moderado (nuliparidad, obesidad >=30 kg/m² y edad >=35 años), por lo que se indica ácido acetilsalicílico 150 mg vía oral por la noche desde ahora hasta la semana 36 (GPC-IMSS-028-22 / FIGO / ISSHP; ACOG/USPSTF mencionan 81 mg).",
                        },
                    },
                    {
                        "titulo": "Sulfato de magnesio: neuroprotección materna, ajuste renal y toxicidad",
                        "rotulos": [
                            "Esquema estándar de impregnación",
                            "Ajuste crítico en falla renal",
                            "Vigilancia clínica obligatoria",
                            "Antídoto ante toxicidad aguda",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-obstetricia-preeclampsia-hellp",
                            "Evaluación sistémica de preeclampsia con datos de severidad y síndrome HELLP: vigilancia hepática, renal, hematológica y neuroprotección con sulfato de magnesio.",
                        ),
                        "puntos": [
                            "El sulfato de magnesio es el fármaco de elección para prevenir convulsiones en preeclampsia con datos de severidad y para tratar la eclampsia (reduciendo el riesgo convulsivo en más de la mitad frente a fenitoína o diazepam). La impregnación intravenosa estándar es de 4 a 6 gramos diluidos en 100 mililitros de solución cristaloide pasados en 15 a 20 minutos, seguida habitualmente por infusión de mantenimiento de 1 a 2 gramos por hora.",
                            "Como el magnesio se excreta exclusivamente por vía renal, la disfunción renal aguda multiplica el riesgo de paro respiratorio y cardiaco. De acuerdo con ACOG PB 222 (2020), si la paciente presenta creatinina sérica >1.1 mg/dL o diuresis <30 mL/h, la dosis de impregnación se mantiene sin cambio, pero el mantenimiento se reduce estrictamente a 1 g/h o se suspende vigilando niveles séricos seriados de magnesio.",
                            "Durante toda la infusión el residente vigila cuatro parámetros clave cada hora: reflejos osteotendinosos profundos (reflejo patelar conservado), frecuencia respiratoria >=12 respiraciones por minuto, diuresis >=30 mililitros por hora (con sonda Foley) y saturación de oxígeno. El rango terapéutico es 4.8 a 8.4 mg/dL (4 a 7 mEq/L); la arreflexia aparece entre 9 y 12 mg/dL, la parálisis respiratoria sobre 12 mg/dL y el paro cardiaco cerca de 25 a 30 mg/dL.",
                            "Ante pérdida del reflejo patelar, depresión respiratoria o bradipnea <12 rpm se suspende de inmediato la infusión de magnesio, se solicita magnesio sérico urgente y se administra el antídoto específico: gluconato de calcio al 10 %, 1 gramo (10 mililitros) intravenoso lento en 3 a 10 minutos mientras se asegura la vía aérea. El sulfato de magnesio está contraindicado en miastenia gravis y requiere precaución extrema ante edema pulmonar.",
                        ],
                    },
                    {
                        "titulo": "Algoritmo de hipertensión arterial grave aguda (ACOG CO 767)",
                        "rotulos": [
                            "Ventana crítica de 30–60 minutos",
                            "Labetalol IV escalonado",
                            "Hidralazina IV y límite de 20 mg",
                            "Nifedipino VO sin acceso IV",
                        ],
                        "puntos": [
                            "La hipertensión arterial grave aguda de nueva aparición (PAS >=160 o PAD >=110 mmHg persistente por 15 minutos) es una emergencia obstétrica que exige iniciar tratamiento dentro de los primeros 30 a 60 minutos para prevenir hemorragia intracraneal y disección vascular. La meta aguda no es normalizar de golpe, sino reducir la presión arterial a 140–150 / 90–100 mmHg preservando la perfusión uteroplacentaria.",
                            "Bajo el algoritmo ACOG Committee Opinion 767 (2019), el esquema de labetalol intravenoso administra 20 miligramos en 2 minutos; si persiste >=160/110 a los 10 minutos, se aplica 40 miligramos; y si persiste a los siguientes 10 minutos, 80 miligramos (máximo acumulado 300 miligramos; si no controla, cambiar a hidralazina). Está contraindicado en asma activa, bradicardia <60 lpm, bloqueo auriculoventricular avanzado o insuficiencia cardiaca descompensada.",
                            "La alternativa parenteral es hidralazina intravenosa: bolo de 5 o 10 miligramos en 1 a 2 minutos, reevaluando en 20 minutos; si persiste grave se repite una segunda dosis de 10 miligramos, y si no responde tras un total acumulado de 20 miligramos se cambia de fármaco a labetalol o nifedipino oral. Sus efectos frecuentes son taquicardia refleja, cefalea e hipotensión materna súbita.",
                            "El nifedipino de liberación inmediata vía oral (10 a 20 miligramos, repetible a los 20 minutos según protocolo CO 767) es una excelente primera opción cuando todavía no se cuenta con acceso intravenoso, con rapidez equivalente al labetalol. NUNCA debe administrarse nifedipino sublingual (absorción impredecible con infarto o sufrimiento fetal) ni infusiones de nitroprusiato como primera línea por riesgo de toxicidad fetal por cianuro.",
                        ],
                        "ejercicio": {
                            "pregunta": "Ingresa a triage obstétrico una gestante de 34 semanas con TA de 174/112 mmHg confirmada a los 15 minutos; es difícil canalizar vena periférica y aún no hay acceso IV instalado. ¿Qué antihipertensivo de primera línea inicias mientras el equipo continúa canalizando?",
                            "respuesta": "Nifedipino de liberación inmediata 10 a 20 mg por vía oral (deglutido, nunca sublingual), siguiendo el algoritmo ACOG CO 767, reevaluando presión arterial a los 20 minutos y manteniendo monitorización fetal continua.",
                        },
                    },
                    {
                        "titulo": "Mantenimiento antihipertensivo oral y fármacos contraindicados",
                        "rotulos": [
                            "Labetalol oral de primera línea",
                            "Nifedipino LP como alternativa",
                            "Por qué no amlodipino 1.ª línea",
                            "Fármacos teratogénicos prohibidos",
                        ],
                        "puntos": [
                            "Para el control antihipertensivo oral de mantenimiento durante el embarazo (hipertensión crónica o preeclampsia estable), las dosis canónicas basadas en ACOG Practice Bulletin 203 (2019) utilizan labetalol como fármaco preferente a dosis de 100 a 200 miligramos vía oral cada 12 horas, titulable hasta un máximo de 2,400 miligramos al día repartidos en dos o tres tomas.",
                            "La alternativa de primera línea equivalente —particularmente útil en pacientes con asma bronquial o bradicardia— es el nifedipino de liberación prolongada (LP) a dosis de 30 a 60 miligramos vía oral cada 24 horas, ajustable hasta un máximo de 120 miligramos al día. Se traga entero sin partir ni masticar y ofrece perfil hemodinámico sostenido durante las 24 horas sin picos peligrosos.",
                            "No debe iniciarse amlodipino como primera línea en el embarazo debido a la menor robustez de evidencia obstétrica comparada con labetalol y nifedipino LP. En cuanto a metas en hipertensión crónica leve, el ensayo aleatorizado CHAP (2022) demostró que mantener la presión arterial menor de 140/90 mmHg reduce preeclampsia grave y parto pretérmino sin afectar el crecimiento fetal. La metildopa conserva un papel secundario por menor potencia y mayor somnolencia.",
                            "Quedan absolutamente contraindicados durante todo el embarazo los inhibidores de la enzima convertidora de angiotensina (IECA), los antagonistas del receptor de angiotensina II (ARA-II) y los inhibidores directos de la renina por causar fetopatía grave: disgenesia tubular renal, anuria, oligohidramnios severo, hipoplasia pulmonar y defectos craneales. Si una paciente llega embarazada tomándolos, se suspenden de inmediato y se sustituyen por labetalol o nifedipino LP.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 32 años con hipertensión crónica toma losartán 50 mg diarios y acude con prueba de embarazo positiva a las siete semanas y TA de 148/94 mmHg. ¿Qué ajuste farmacológico realizas?",
                            "respuesta": "Suspender de inmediato el losartán (ARA-II contraindicado por fetopatía renal y oligohidramnios) e iniciar mantenimiento seguro como labetalol 100 mg VO cada 12 h (o nifedipino LP 30 mg VO cada 24 h), además de programar AAS 150 mg/día nocturnos al llegar a la semana 12.",
                        },
                    },
                    {
                        "titulo": "Eclampsia, síndrome HELLP, nacimiento y vigilancia posparto",
                        "rotulos": [
                            "Rescate inmediato ante eclampsia",
                            "Síndrome HELLP y diagnósticos afines",
                            "Momento óptimo de finalización",
                            "Balance hídrico y puerperio",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-electrolitos",
                            "Vigilancia hidroelectrolítica y del equilibrio ácido-base en preeclampsia grave, oliguria, toxicidad por magnesio y prevención de edema pulmonar.",
                        ),
                        "puntos": [
                            "La eclampsia se define como convulsiones tónico-clónicas generalizadas de nueva aparición sin otra causa neurológica en una paciente con preeclampsia. El manejo inmediato es estabilización de vía aérea y respiración, decúbito lateral izquierdo para prevenir aspiración, oxígeno suplementario y sulfato de magnesio (4 a 6 g IV de carga; 2 g adicionales si recurre). La mayoría cede en menos de dos minutos: la prioridad NO es realizar cesárea urgente con la madre convulsionando, sino estabilizarla primero.",
                            "El síndrome HELLP —hemólisis microangiopática, elevación de enzimas hepáticas (AST/ALT >=2 veces el límite superior) y plaquetopenia (<100,000/µL)— conlleva alto riesgo de hematoma subcapsular hepático, CID y desprendimiento placentario. Si no muestra tendencia clara a mejorar a las 48–72 horas posparto, debe diferenciarse de hígado graso agudo del embarazo, púrpura trombocitopénica trombótica o síndrome hemolítico urémico atípico.",
                            "El único tratamiento definitivo de la preeclampsia es la finalización del embarazo tras estabilizar a la madre. En hipertensión gestacional o preeclampsia sin severidad se finaliza a partir de las 37 0/7 semanas; con datos de severidad estables, a las 34 0/7 semanas (aplicando corticoides de maduración pulmonar si es factible sin retraso inseguro); y de inmediato en cualquier edad gestacional ante eclampsia, edema pulmonar, desprendimiento, HELLP, CID o estado fetal no tranquilizador.",
                            "El peligro no termina al salir la placenta: hasta un tercio de los casos de eclampsia ocurre en el puerperio, sobre todo en los primeros días y hasta seis semanas posparto. Conviene restringir líquidos totales para evitar edema agudo pulmonar, mantener sulfato de magnesio 24 horas posparto en enfermedad severa, evitar antiinflamatorios no esteroideos si persiste hipertensión de difícil control o creatinina elevada y reevaluar presión arterial entre las 72 horas y la primera semana.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Esquema rápido de antihipertensivos en el embarazo",
                    "columnas": ["Escenario", "Fármaco de elección", "Esquema / dosis máxima", "No usar / precaución"],
                    "filas": [
                        ["Prevención (sem 12–36)", "AAS (GPC-IMSS-028-22 / FIGO)", "150 mg VO noche (ACOG cita 81 mg)", "Iniciar idealmente antes de sem 16"],
                        ["Agudo >=160/110 (con IV)", "Labetalol IV (ACOG CO 767)", "20 -> 40 -> 80 mg c/10 min (máx. 300 mg)", "Evitar en asma, bradicardia o bloqueo AV"],
                        ["Agudo >=160/110 (alt. IV)", "Hidralazina IV (ACOG CO 767)", "5–10 mg c/20 min (si falla tras 20 mg, cambiar)", "Taquicardia e hipotensión brusca"],
                        ["Agudo >=160/110 (sin IV)", "Nifedipino liberación inmediata", "10–20 mg VO deglutido c/20 min", "NUNCA sublingual"],
                        ["Mantenimiento oral", "Labetalol VO / Nifedipino LP", "100–200 mg c/12 h (máx 2.4 g) / 30–60 mg c/24 h (máx 120)", "No amlodipino 1.ª línea; prohibidos IECA/ARA-II"],
                    ],
                },
                "banderas_rojas": [
                    "Diferir el inicio de antihipertensivos más de 60 minutos ante una lectura confirmada >=160/110 mmHg esperando resultados de orina de 24 horas.",
                    "Mantener sulfato de magnesio a 2 g/h en una paciente con creatinina >1.1 mg/dL u oliguria <30 mL/h sin ajustar a 1 g/h ni vigilar reflejos y respiración.",
                    "Llevar a cesárea de emergencia inmediata en plena convulsión eclámptica antes de estabilizar vía aérea, oxígeno, presión arterial y sulfato de magnesio.",
                    "Utilizar nifedipino sublingual o conservar IECA/ARA-II durante la gestación por desconocimiento de su toxicidad hemodinámica y fetal.",
                    "Dar de alta tras preeclampsia grave sin citar a revisión de presión arterial entre los días 3 y 7 ni advertir riesgo de eclampsia posparto.",
                ],
                "perlas": [
                    "En preeclampsia con severidad ya no se requiere proteinuria: basta hipertensión más daño a órgano blanco o PA >=160/110 mmHg.",
                    "En México y FIGO/ISSHP la profilaxis es AAS 150 mg/día nocturno de la semana 12 a la 36 (ACOG/USPSTF recomiendan 81 mg).",
                    "Con Cr >1.1 mg/dL o diuresis <30 mL/h: impregnación de MgSO4 normal, mantenimiento 1 g/h o suspender vigilando reflejo patelar, FR >=12 y Mg sérico.",
                    "El antídoto inmediato de toxicidad por magnesio es gluconato de calcio al 10 %, 1 g (10 mL) IV lento en 3 a 10 minutos.",
                    "Sin acceso intravenoso ante HTA >=160/110 mmHg, inicia nifedipino VO de liberación inmediata 10–20 mg (jamás sublingual).",
                    "Los dos pilares de mantenimiento oral son labetalol (máx. 2,400 mg/día) y nifedipino LP (máx. 120 mg/día); evita amlodipino como primera línea.",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al cuarto tema de urgencias obstétricas: los estados hipertensivos del embarazo con enfoque R1. Dominaremos los criterios de severidad, la aspirina de 150 miligramos, el ajuste renal del sulfato de magnesio y el algoritmo de hipertensión grave ACOG 767.",
                "puentes": [
                    "Repasemos primero cómo tomar bien la presión arterial y por qué ya no necesitamos proteinuria para reconocer preeclampsia con severidad.",
                    "Pasemos a la prevención en primer trimestre: aspirina 150 miligramos por la noche entre semanas 12 y 36 según GPC-IMSS-028-22 y FIGO.",
                    "Entremos al sulfato de magnesio: impregnación de 4 a 6 gramos, ajuste obligatorio cuando la creatinina rebasa 1.1 y antídoto exacto.",
                    "Revisemos minuto a minuto el algoritmo ACOG CO 767 para hipertensión grave: labetalol, hidralazina y nifedipino oral inmediato si no hay vía.",
                    "Diferenciemos ahora el mantenimiento oral seguro con labetalol o nifedipino de liberación prolongada de los fármacos contraindicados.",
                    "Cerremos con la estabilización de eclampsia, el síndrome HELLP, los momentos de nacimiento y la vigilancia crítica del puerperio.",
                ],
                "cierre": "En preeclampsia recuerda tres reflejos automáticos: trata la PA grave antes de 60 minutos, protege el riñón ajustando el magnesio y jamás olvides que la eclampsia puede aparecer después del parto.",
            },
            "tarjetas": [
                card("¿Qué dosis y horario de ácido acetilsalicílico recomiendan GPC-IMSS-028-22, FIGO e ISSHP para prevenir preeclampsia (y qué dosis cita ACOG/USPSTF)?", "150 mg vía oral cada 24 h por la noche desde la semana 12 (antes de la 16) hasta la 36 ante >=1 factor alto o >=2 moderados; ACOG/USPSTF citan 81 mg/día."),
                card("En el diagnóstico moderno de preeclampsia según ACOG PB 222, ¿sigue siendo obligatoria la proteinuria para confirmar enfermedad con severidad?", "No. Puede diagnosticarse sin proteinuria si la hipertensión gestacional nueva se acompaña de daño a órgano blanco o PA >=160/110 mmHg."),
                card("¿Cómo se ajusta el sulfato de magnesio si una paciente con preeclampsia severa tiene creatinina >1.1 mg/dL o diuresis <30 mL/h?", "La dosis de impregnación (4–6 g IV en 15–20 min) no cambia; el mantenimiento se reduce a 1 g/h o se suspende vigilando reflejo patelar, FR >=12 rpm y Mg sérico."),
                card("¿Qué cuatro parámetros clínicos horarios obligan a suspender el sulfato de magnesio ante riesgo de toxicidad neuromuscular o respiratoria?", "Pérdida del reflejo patelar, frecuencia respiratoria <12 rpm, diuresis <30 mL/h o saturación de oxígeno en descenso (junto con elevación de Mg sérico)."),
                card("¿Cuál es la escalada exacta de dosis de labetalol IV en hipertensión arterial grave aguda según ACOG CO 767 (2019)?", "20 mg IV -> 40 mg -> 80 mg cada 10 minutos según persistencia >=160/110 mmHg, hasta un máximo acumulado de 300 mg (evitar en asma o bradicardia)."),
                card("En el algoritmo ACOG CO 767, ¿después de qué dosis acumulada sin respuesta debe cambiarse la hidralazina IV por otro fármaco?", "Hidralazina 5–10 mg IV cada 20 minutos; si no hay respuesta tras un total acumulado de 20 mg, cambiar de antihipertensivo."),
                card("Cuando una embarazada presenta PA >=160/110 mmHg confirmada y aún NO tiene acceso IV instalado, ¿qué fármaco de primera línea se administra?", "Nifedipino de liberación inmediata 10–20 mg vía oral (deglutido, nunca sublingual), reevaluando en 20 minutos."),
                card("¿Qué dosis y máximos diarios se emplean en mantenimiento oral con labetalol y nifedipino LP según ACOG PB 203?", "Labetalol 100–200 mg VO c/12 h (máximo 2,400 mg/día) o nifedipino de liberación prolongada 30–60 mg VO c/24 h (máximo 120 mg/día)."),
                card("¿Por qué no se recomienda amlodipino como primera línea ni IECA/ARA-II durante la gestación?", "Amlodipino cuenta con menor evidencia obstétrica de referencia frente a labetalol y nifedipino LP; IECA y ARA-II son fetotóxicos (oligohidramnios y disgenesia renal)."),
                card("¿A qué edad gestacional se recomienda finalizar el embarazo en preeclampsia sin severidad frente a preeclampsia con severidad estable?", ">=37 0/7 semanas sin severidad y >=34 0/7 semanas con datos de severidad estables (antes si existe deterioro materno o fetal refractario)."),
                card("¿Por qué debe restringirse el aporte de líquidos intravenosos durante la vigilancia de preeclampsia con datos de severidad?", "Por la menor presión oncótica y mayor permeabilidad capilar endotelial, que elevan marcadamente el riesgo de edema agudo pulmonar materno."),
                card("¿En qué ventana temporal posterior al nacimiento persiste riesgo significativo de preeclampsia o eclampsia posparto?", "Principalmente en los primeros 3 a 7 días, pero con riesgo documentado hasta las seis semanas del puerperio."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer con diabetes tipo 1 y embarazo de 12 semanas acude a control prenatal normotensa. Según GPC-IMSS-028-22, FIGO e ISSHP, ¿qué profilaxis indicas?",
                    [
                        ("Enalapril 5 mg VO diarios hasta la semana 36", False, "Los IECA están absolutamente contraindicados en el embarazo por fetopatía renal."),
                        ("AAS 150 mg vía oral por la noche desde la semana 12 hasta la semana 36", True, "Exacto: la diabetes pregestacional es un factor de alto riesgo; en México/FIGO/ISSHP se indican 150 mg nocturnos (ACOG/USPSTF citan 81 mg)."),
                        ("Sulfato de magnesio oral preventivo desde la semana 12", False, "No existe indicación de magnesio profiláctico en primer trimestre."),
                        ("Nifedipino LP 30 mg diarios profilácticos aunque esté normotensa", False, "Los antihipertensivos no previenen la preeclampsia en mujeres normotensas."),
                    ],
                ),
                preg(
                    2,
                    "Ingresa una gestante de 32 semanas con preeclampsia grave, PA 166/108 mmHg, creatinina sérica de 1.5 mg/dL y diuresis de 18 mL/h tras colocar sonda Foley. ¿Cómo manejas el sulfato de magnesio?",
                    [
                        ("Impregnación 4–6 g IV en 15–20 min y mantenimiento reducido a 1 g/h o suspendido, vigilando reflejo patelar, FR >=12 rpm y magnesio sérico", True, "Correcto: con Cr >1.1 mg/dL o diuresis <30 mL/h (ACOG PB 222), se mantiene la carga pero se ajusta o suspende el mantenimiento por excreción renal."),
                        ("Omitir impregnación y nunca vigilar reflejos osteotendinosos", False, "La carga sigue indicada para prevenir eclampsia y la vigilancia clínica es indispensable."),
                        ("Aumentar mantenimiento a 3 g/h para compensar la oliguria", False, "Duplicar la dosis en falla renal provoca paro respiratorio y cardiaco letal."),
                        ("Sustituir por fenitoína profiláctica en todas las pacientes con creatinina >1.1 mg/dL", False, "El sulfato de magnesio ajustado y vigilado sigue siendo muy superior a la fenitoína."),
                    ],
                ),
                preg(
                    3,
                    "Paciente asmática con 35 semanas y PA confirmada de 172/114 mmHg en dos tomas separadas 15 minutos; cuenta con acceso IV permeable. ¿Qué fármaco de primera línea es más seguro evitar?",
                    [
                        ("Nifedipino de liberación inmediata 10–20 mg VO", False, "Es seguro y eficaz en pacientes con asma."),
                        ("Hidralazina 5–10 mg IV cada 20 minutos", False, "No induce broncoespasmo; es una alternativa parenteral válida."),
                        ("Labetalol IV 20->40->80 mg", True, "Exacto: por su bloqueo beta no selectivo, el labetalol está contraindicado en asma bronquial activa."),
                        ("Sulfato de magnesio para neuroprotección materna", False, "No está contraindicado en asma y de hecho tiene leve efecto broncodilatador."),
                    ],
                ),
                preg(
                    4,
                    "Durante la infusión de sulfato de magnesio, una paciente con preeclampsia severa muestra ausencia de reflejos patelares y frecuencia respiratoria de 9 rpm. ¿Cuál es la secuencia inmediata correcta?",
                    [
                        ("Esperar 30 minutos y repetir presión arterial sin tocar la infusión", False, "Progresará rápidamente a apnea y paro cardiaco."),
                        ("Administrar naloxona 0.4 mg IV para revertir el magnesio", False, "La naloxona solo revierte opioides, no tiene efecto sobre el magnesio."),
                        ("Duplicar la velocidad de cristaloides con furosemida sin dar antídoto", False, "Tarda demasiado y no antagoniza la parálisis neuromuscular aguda."),
                        ("Suspender inmediatamente la infusión de MgSO4, asegurar vía aérea/oxígeno y administrar gluconato de calcio al 10 %, 1 g (10 mL) IV lento", True, "Correcto: el calcio antagoniza directamente la toxicidad neuromuscular del magnesio."),
                    ],
                ),
                preg(
                    5,
                    "¿Cuál de los siguientes hallazgos establece por sí solo diagnóstico de preeclampsia con datos de severidad en una mujer de 31 semanas con PA de 146/94 mmHg y tira reactiva de orina negativa?",
                    [
                        ("Plaquetas de 84,000/µL nuevas", True, "Exacto: la trombocitopenia <100,000/µL es criterio de severidad que confirma preeclampsia incluso sin proteinuria."),
                        ("Edema maleolar bilateral leve vespertino", False, "El edema declive es fisiológico frecuente y ya no es criterio diagnóstico ni de severidad."),
                        ("Creatinina sérica de 0.6 mg/dL", False, "Es un valor normal en el tercer trimestre."),
                        ("Hemoglobina de 11.4 g/dL sin síntomas", False, "Compatible con hemodilución fisiológica gestacional."),
                    ],
                ),
                preg(
                    6,
                    "Una gestante de 22 semanas con hipertensión crónica requiere iniciar mantenimiento antihipertensivo oral (PA 152/96 mmHg). ¿Qué esquema refleja las dosis canónicas y preferencia de primera línea?",
                    [
                        ("Amlodipino 10 mg VO c/24 h como primera elección", False, "No se recomienda amlodipino como primera línea frente a labetalol o nifedipino LP."),
                        ("Labetalol 100–200 mg VO c/12 h (máx. 2,400 mg/día) o nifedipino LP 30–60 mg VO c/24 h (máx. 120 mg/día)", True, "Correcto: pautas de primera línea de ACOG PB 203 para control sostenido seguro en el embarazo."),
                        ("Losartán 50 mg VO c/24 h con hidroclorotiazida", False, "Los ARA-II están estrictamente contraindicados por toxicidad renal fetal."),
                        ("Nifedipino sublingual 10 mg cada 6 horas de mantenimiento", False, "Prohibido sublingual por caídas bruscas de perfusión uteroplacentaria."),
                    ],
                ),
                preg(
                    7,
                    "Una paciente de 34 semanas con preeclampsia presenta súbitamente convulsión tónico-clónica generalizada en el cuarto de valoración. ¿Qué prioridad es INCORRECTA en el primer minuto?",
                    [
                        ("Proteger la vía aérea, colocar en decúbito lateral izquierdo y administrar oxígeno", False, "Esa sí es una prioridad inmediata obligatoria."),
                        ("Iniciar impregnación de sulfato de magnesio IV de 4 a 6 g en 15–20 min", False, "Es el tratamiento anticonvulsivante de primera elección."),
                        ("Trasladar a cesárea de urgencia antes de controlar la convulsión y estabilizar a la madre", True, "Exacto: intentar operar durante la convulsión activa eleva la mortalidad materna y fetal; primero se estabiliza."),
                        ("Vigilar presión arterial grave y monitorizar frecuencia cardiaca fetal tras la crisis", False, "Es parte obligatoria de la estabilización posictal."),
                    ],
                ),
                preg(
                    8,
                    "Una paciente con preeclampsia severa es atendida por parto vaginal hace 48 horas y pregunta cuándo desaparece el riesgo de complicaciones hipertensivas o convulsiones. ¿Qué le informas?",
                    [
                        ("Desaparece inmediatamente al expulsar la placenta", False, "Error frecuente: hasta un tercio de las eclampsias ocurre en el posparto."),
                        ("Finaliza estrictamente a las 12 horas del alumbramiento", False, "El riesgo permanece alto en los primeros días y semanas."),
                        ("No requiere ningún control de presión arterial hasta el mes siguiente", False, "Se exige revisión temprana entre los días 3 y 7 tras preeclampsia grave."),
                        ("Persiste riesgo elevado los primeros días y hasta las seis semanas posparto; requiere cita en 3–7 días y signos de alarma estrictos", True, "Correcto: el puerperio inmediato y mediato sigue siendo periodo de alto riesgo cerebrovascular y eclámptico."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Preeclampsia severa con oliguria y crisis hipertensiva aguda",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Secundigesta de 33 semanas ingresa por cefalea intensa y fosfenos. PA confirmada a los 15 min: 170/112 mmHg. FC 88 lpm, sin asma, sin acceso IV aún logrado. ¿Qué haces mientras continúan canalizando?",
                        "opciones": [
                            {"t": "Administrar nifedipino de liberación inmediata 10 mg VO deglutido (no sublingual) y vigilar PA a los 20 min", "ok": True, "ir": "n2", "fb": "Excelente aplicación de ACOG CO 767: sin acceso IV, nifedipino oral inmediato previene EVC antes de superar la hora."},
                            {"t": "Esperar tres horas hasta lograr vía central y tener resultado de proteínas en 24 h", "ok": False, "ir": "n1", "fb": "Peligrosísimo: retrasar tratamiento >60 minutos dispara el riesgo de hemorragia intracraneal."},
                            {"t": "Romper cápsula de nifedipino bajo la lengua para absorción ultrarrápida", "ok": False, "ir": "n1", "fb": "Estrictamente prohibido sublingual por hipotensión impredecible y sufrimiento fetal."},
                        ],
                    },
                    "n2": {
                        "texto": "Ya se instaló vía IV y la PA bajó a 148/96 mmHg. El laboratorio urgente reporta plaquetas 92,000/µL, AST 110 U/L, creatinina 1.4 mg/dL y la sonda Foley da 20 mL en la primera hora. ¿Cómo pautas el sulfato de magnesio?",
                        "opciones": [
                            {"t": "Omitir completamente el sulfato de magnesio por creatinina de 1.4 mg/dL", "ok": False, "ir": "n2", "fb": "Tiene criterios severos cerebrales y visuales con altísimo riesgo de eclampsia; sí requiere carga de magnesio."},
                            {"t": "Administrar impregnación de 4–6 g IV en 15–20 min y reducir mantenimiento a 1 g/h (o suspender) vigilando reflejo patelar, FR >=12 rpm y Mg sérico", "ok": True, "ir": "n3", "fb": "Ajuste exacto ACOG PB 222: la falla renal y oliguria (<30 mL/h) exigen limitar el mantenimiento y estrechar monitoreo."},
                            {"t": "Administrar 6 g IV de carga y 2 g/h fijos de mantenimiento sin revisar diuresis", "ok": False, "ir": "n2", "fb": "Con creatinina de 1.4 mg/dL y oliguria esto causará toxicidad severa por acumulación."},
                        ],
                    },
                    "n3": {
                        "texto": "A las cuatro horas la paciente presenta hiperreflexia sustituida por arreflexia patelar y FR de 10 rpm. ¿Cuál es tu acción inmediata?",
                        "opciones": [
                            {"t": "Suspender infusión de MgSO4, asegurar vía aérea/oxígeno, tomar Mg sérico y administrar gluconato de calcio 10 % 1 g (10 mL) IV lento", "ok": True, "ir": "fin", "fb": "Rescate perfecto de toxicidad aguda por sulfato de magnesio antes del paro respiratorio."},
                            {"t": "Bajar únicamente la infusión a 0.5 g/h sin antídoto", "ok": False, "ir": "n3", "fb": "Con bradipnea de 10 rpm requiere suspensión total inmediata y gluconato de calcio."},
                            {"t": "Administrar bolo de labetalol 80 mg IV", "ok": False, "ir": "n3", "fb": "La presión no es el problema actual; el riesgo inmediato es la apnea por hipermagnesemia."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Dominaste los estados hipertensivos R1: algoritmo ACOG CO 767 sin vía IV, ajuste renal de MgSO4 y reversión inmediata con gluconato de calcio.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Practice Bulletin No. 222: Gestational Hypertension and Preeclampsia", "anio": 2020, "url": "https://doi.org/10.1097/AOG.0000000000003891"},
                {"nombre": "ACOG Committee Opinion No. 767: Emergent Therapy for Acute-Onset, Severe Hypertension", "anio": 2019, "url": "https://doi.org/10.1097/AOG.0000000000003075"},
                {"nombre": "ACOG Practice Bulletin No. 203: Chronic Hypertension in Pregnancy", "anio": 2019, "url": "https://doi.org/10.1097/AOG.0000000000003020"},
                {"nombre": "FIGO Initiative on Pre-eclampsia: First-trimester screening and prevention (aspirin 150 mg)", "anio": 2019, "url": "https://doi.org/10.1002/ijgo.12802"},
                {"nombre": "ISSHP 2021 Classification, Diagnosis & Management Recommendations for Hypertensive Disorders of Pregnancy", "anio": 2022, "url": "https://doi.org/10.1016/j.preghy.2021.09.008"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b3-infecciones-obstetricas",
            "numero": 5,
            "anio": "R1",
            "bloque": 3,
            "titulo": "Infecciones obstétricas frecuentes",
            "subtitulo": "Profilaxis intraparto de estreptococo del grupo B (SGB), bacteriuria asintomática/cistitis/pielonefritis, sepsis obstétrica inicial (bolo 1–2 L), infección intraamniótica (Triple I) y endometritis posparto",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Esquema práctico de infecciones obstétricas: SGB positivo siempre recibe profilaxis (ACOG CO 797), IVU/pielonefritis, sepsis con bolo 1–2 L (SMFM 47), Triple I y endometritis posparto",
            "preguntaInicial": "Una primigesta de 38 semanas con cultivo rectovaginal positivo para estreptococo del grupo B ingresa en fase activa con membranas íntegras; simultáneamente, en otra cama una mujer de 28 semanas presenta fiebre de 38.8 °C, dolor lumbar derecho y taquicardia de 122 lpm: ¿qué antibiótico exacto recibe la primera paciente sin esperar rotura de membranas y cómo reanimas e intervienes a la segunda evitando errores fatales con nitrofurantoína o fluidos?",
            "resumen": {
                "intro": "Las infecciones durante el embarazo y el puerperio explican una proporción sustancial de partos pretérmino, sepsis neonatal temprana y mortalidad materna evitable. Los cambios fisiológicos gestacionales —taquicardia basal, leucocitosis fisiológica y alcalosis respiratoria— suelen enmascarar los estadios tempranos de infección grave. El residente de primer año debe dominar la profilaxis intraparto de estreptococo del grupo B, el tratamiento seguro de las infecciones urinarias, la reanimación hídrica cauta de la sepsis obstétrica, la corioamnionitis y la endometritis posparto.",
                "secciones": [
                    {
                        "titulo": "Estreptococo del grupo B (SGB): tamizaje y profilaxis intraparto",
                        "rotulos": [
                            "Ventana de tamizaje 36–37 sem",
                            "Cultivo positivo: SIEMPRE profilaxis",
                            "Otras indicaciones obligatorias",
                            "Esquemas según alergia a penicilina",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b3-svg-infecciones-obstetricas",
                            "Panorama clínico de infecciones obstétricas R1: profilaxis SGB intraparto, manejo de IVU/pielonefritis, sepsis 1–2 L, Triple I y endometritis posparto.",
                        ),
                        "puntos": [
                            "El estreptococo del grupo B (Streptococcus agalactiae) coloniza el tracto genital o rectal de 15 a 30 % de las embarazadas y es la principal causa bacteriana de sepsis neonatal de inicio temprano. Conforme al Comité de Opinión 797 (2020) del Colegio Americano de Obstetras y Ginecólogos, se realiza tamizaje universal mediante cultivo rectovaginal entre las semanas 36 0/7 y 37 6/7 (las pruebas rápidas de amplificación de ácidos nucleicos [NAAT] solo ayudan en escenarios específicos intraparto).",
                            "Regla clínica innegociable de ACOG CO 797: toda mujer con cultivo SGB positivo en la gestación actual DEBE recibir profilaxis antibiótica intraparto desde el inicio del trabajo de parto o la rotura de membranas, SIN condicionarla jamás a que existan >=18 horas de membranas rotas. La regla de >=18 horas aplica únicamente como factor de riesgo cuando el estatus del cultivo es desconocido.",
                            "También reciben profilaxis intraparto obligatoria las mujeres con bacteriuria por SGB en cualquier momento del embarazo actual (aun sin nuevo cultivo en tercer trimestre), antecedente de un recién nacido previo con enfermedad invasiva por SGB y estatus desconocido con trabajo de parto <37 semanas, fiebre intraparto >=38.0 °C o rotura de membranas >=18 horas. En cambio, una cesárea electiva con membranas íntegras y sin trabajo de parto no requiere profilaxis SGB.",
                            "El antibiótico de primera elección es penicilina G intravenosa (5 millones de unidades de carga, luego 2.5 a 3 millones cada 4 horas hasta el nacimiento), con ampicilina como alternativa equivalente. En alergia de bajo riesgo a penicilina se administra cefazolina 2 g IV seguido de 1 g cada 8 h; en alergia de alto riesgo (anafilaxia), clindamicina 900 mg IV cada 8 h solo si hay sensibilidad demostrada, o vancomicina basada en peso si se desconoce sensibilidad o hay resistencia.",
                        ],
                    },
                    {
                        "titulo": "Bacteriuria asintomática, cistitis aguda y pielonefritis en el embarazo",
                        "rotulos": [
                            "Tamizaje de bacteriuria asintomática",
                            "Cistitis no complicada en gestación",
                            "Pielonefritis: nunca nitrofurantoína",
                            "Edema pulmonar y control pospielonefritis",
                        ],
                        "puntos": [
                            "La estasis ureteral por compresión uterina y efecto progestacional predispone a que 20 a 40 % de las bacteriurias asintomáticas no tratadas progresen a pielonefritis aguda materna, asociada a sepsis, parto pretérmino y bajo peso al nacer. Por ello, según el Consenso Clínico 4 (2023) del Colegio Americano de Obstetras y Ginecólogos, se realiza urocultivo en el primer control prenatal y toda bacteriuria significativa se trata durante 4 a 7 días.",
                            "En cistitis aguda o bacteriuria asintomática suelen emplearse cefalexina, amoxicilina-clavulanato, fosfomicina trometamol (3 g dosis única en cistitis no complicada) o nitrofurantoína (100 mg VO cada 12 h por 5 a 7 días, evitando su uso en el primer trimestre cuando existan alternativas y evitándola cerca del término por riesgo raro de anemia hemolítica neonatal en déficit de G6PD). Las fluoroquinolonas y tetraciclinas están contraindicadas.",
                            "La pielonefritis aguda (fiebre, escalofríos, dolor en ángulo costovertebral, náusea y vómito) exige hospitalización, hidratación intravenosa y antibióticos parenterales inmediatos como ceftriaxona 1 a 2 g IV cada 24 h o ampicilina más gentamicina (ajustando intervalo de gentamicina por función renal y evitándola con TFG <30 salvo indicación vital). La nitrofurantoína está PROHIBIDA en pielonefritis porque no alcanza concentraciones terapéuticas en el parénquima renal.",
                            "Una complicación grave y particular de la pielonefritis gestacional es la lesión pulmonar aguda o edema pulmonar mediado por endotoxinas bacterianas en 1 a 2 % de los casos; exige vigilar saturación de oxígeno, frecuencia respiratoria y evitar sobrecarga hídrica excesiva. Tras completar 48 horas afebril con tolerancia oral se completa 10 a 14 días totales de antibiótico guiado por urocultivo y posteriormente suele indicarse prueba de curación.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 24 semanas con disuria, fiebre de 38.9 °C, escalofríos y signo de Giordano derecho positivo tiene urocultivo previo con Escherichia coli sensible a nitrofurantoína y ceftriaxona. ¿Por qué NO debes prescribir nitrofurantoína ambulatoria?",
                            "respuesta": "Porque el cuadro es pielonefritis aguda y la nitrofurantoína solo se concentra en orina vesical sin alcanzar niveles terapéuticos en el parénquima renal ni en sangre; requiere hospitalización y ceftriaxona IV (1–2 g c/24 h) vigilando estrechamente saturación y riesgo de edema pulmonar.",
                        },
                    },
                    {
                        "titulo": "Sepsis obstétrica inicial: detección temprana y bolo de 1–2 L",
                        "rotulos": [
                            "Cambios que enmascaran la sepsis",
                            "Criterios obstétricos de alerta",
                            "Bolo inicial 1–2 L, NO 30 mL/kg",
                            "Hora dorada y vasopresores",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Fisiopatología endotelial y de microcirculación en sepsis obstétrica: mayor permeabilidad capilar y necesidad de reanimación hídrica cauta sin sobrecarga.",
                        ),
                        "puntos": [
                            "La sepsis materna es una emergencia mortal frecuentemente subestimada porque el embarazo normal eleva la frecuencia cardiaca, la frecuencia respiratoria y los leucocitos basales y disminuye ligeramente la presión arterial y la creatinina. Por ello, los criterios generales del adulto pueden fallar y conviene emplear herramientas adaptadas a obstetricia como el puntaje qSOFA obstétrico (omqSOFA), MEOWS o el puntaje de sepsis obstétrica.",
                            "Ante sospecha de infección con disfunción orgánica (alteración mental, hipotensión, taquipnea, oliguria, lactato elevado o trombocitopenia) se activa código de respuesta inmediata: toma de lactato sérico, dos pares de hemocultivos, urocultivo y cultivos de foco sin retrasar la primera dosis antibiótica. Los focos más frecuentes son urinarios, respiratorios, intraamnióticos, endometritis e infección de herida.",
                            "Regla crítica de la Sociedad de Medicina Materno-Fetal (SMFM Consult Series 47, 2019): en la sepsis obstétrica el bolo inicial de cristaloide balanceado es de 1 a 2 litros con reevaluación hemodinámica dinámica (perfusión, presión, lactato, auscultación pulmonar), y NO un bolo fijo agresivo de 30 mililitros por kilogramo. La menor presión oncótica y la mayor permeabilidad endotelial materna aumentan notablemente el riesgo de edema pulmonar agudo letal.",
                            "Dentro de la primera hora se inician antibióticos intravenosos de amplio espectro adaptados al foco (p. ej., cefalosporina de tercera o cuarta generación o piperacilina-tazobactam más cobertura anaerobia/SARM según gravedad) y se planea el control definitivo del foco. Si la presión arterial media permanece <65 mmHg tras la carga cauta inicial, la norepinefrina es el vasopresor de primera línea y no perjudica desproporcionadamente la perfusión fetal cuando evita la hipotensión materna.",
                        ],
                    },
                    {
                        "titulo": "Infección intraamniótica (corioamnionitis / Triple I)",
                        "rotulos": [
                            "Definición clínica ACOG CO 712",
                            "Antibióticos intraparto inmediatos",
                            "No es indicación automática de cesárea",
                            "Cobertura anaerobia y neonatología",
                        ],
                        "puntos": [
                            "La infección intraamniótica o corioamnionitis (nomenclatura Triple I) suele producirse por ascenso polimicrobiano tras rotura prolongada de membranas o múltiples tactos vaginales. Conforme a ACOG Committee Opinion 712 (2017) y su actualización clínica de 2024, se sospecha ante fiebre materna aislada >=39.0 °C, o temperatura de 38.0 a 38.9 °C persistente acompañada de >=1 factor clínico: taquicardia fetal >160 lpm, leucocitosis materna >15,000/µL (sin esteroides previos) o secreción cervical purulenta.",
                            "Una vez sospechada la infección intraamniótica, se administran antibióticos intraparto sin esperar el nacimiento ni el resultado de cultivos amnióticos. El esquema de primera línea combina ampicilina 2 g IV cada 6 horas más gentamicina 5 mg/kg IV cada 24 horas (ajustando intervalo por TFG y evitando si <30 salvo indicación vital). En alergia grave a penicilina se emplea clindamicina o vancomicina junto con gentamicina.",
                            "Se añade paracetamol antipirético para reducir la fiebre materna y atenuar la taquicardia fetal y el riesgo de encefalopatía neonatal. Principio obstétrico fundamental: la corioamnionitis por sí sola NO es indicación automática de cesárea; se debe apoyar el progreso del trabajo de parto con vigilancia fetal continua y oxitocina si existe hipodinamia, reservando la cesárea para indicaciones obstétricas habituales.",
                            "Cuando una paciente con infección intraamniótica termina en cesárea, se añade una dosis posoperatoria adicional con cobertura anaerobia —clindamicina 900 mg IV o metronidazol 500 mg IV— para disminuir endometritis e infección de herida. Es obligatorio notificar oportunamente al equipo de pediatría o neonatología sobre el diagnóstico, la hora de antibióticos maternos y la evolución térmica para la valoración de sepsis neonatal.",
                        ],
                        "ejercicio": {
                            "pregunta": "Primigesta de 39 semanas con rotura de membranas de 20 horas presenta temperatura de 38.5 °C persistente y frecuencia cardiaca fetal basal de 172 lpm; cérvix en 6 cm con progresión adecuada. ¿Cuál es la conducta inmediata?",
                            "respuesta": "Diagnosticar sospecha de infección intraamniótica (Triple I), iniciar ampicilina 2 g IV c/6 h más gentamicina 5 mg/kg IV c/24 h y paracetamol, notificar a neonatología y continuar el trabajo de parto monitorizado sin indicar cesárea únicamente por la fiebre.",
                        },
                    },
                    {
                        "titulo": "Endometritis posparto e infección de herida quirúrgica",
                        "rotulos": [
                            "Presentación clínica y riesgo",
                            "Esquema clindamicina + gentamicina",
                            "Cuándo suspender antibióticos",
                            "Fracaso a 48–72 h y prevención",
                        ],
                        "puntos": [
                            "La endometritis posparto es una infección polimicrobiana ascendente de la decidua y el miometrio y representa la causa más común de fiebre puerperal; la cesárea (especialmente tras trabajo de parto o rotura prolongada de membranas) constituye su principal factor de riesgo. Clínicamente cursa con fiebre >=38.0 °C en dos ocasiones separadas 4 a 6 horas tras las primeras 24 horas, hipersensibilidad uterina marcada, subinvolución uterina y loquios malolientes o purulentos.",
                            "El tratamiento de referencia de amplio espectro es clindamicina 900 mg IV cada 8 horas más gentamicina 5 mg/kg IV cada 24 horas en dosis única diaria (vigilando función renal y ajustando intervalo si TFG disminuida). Si existe sospecha de Enterococcus resistente o mala evolución temprana, se agrega ampicilina 2 g IV cada 6 horas; en alergia o riesgo renal significativo puede usarse ampicilina-sulbactam.",
                            "La mayoría mejora en 48 horas. El esquema intravenoso se suspende cuando la paciente permanece afebril durante 24 a 48 horas consecutivas con resolución del dolor uterino y normalización clínica; NO requiere prescribir antibióticos orales de continuación al egreso tras una respuesta completa. Conviene verificar tolerancia oral y consejería sobre signos de alarma.",
                            "Si la fiebre persiste más de 48 a 72 horas a pesar de antibióticos correctos, deben buscarse complicaciones anatómicas mediante exploración y ultrasonido o tomografía: infección o hematoma de herida quirúrgica, absceso pélvico, retención de restos placentarios, osteomielitis/fasciitis necrosante o tromboflebitis pélvica séptica (diagnóstico de exclusión). La profilaxis preincisión en cesárea con cefazolina más azitromicina reduce drásticamente esta morbilidad.",
                        ],
                        "ejercicio": {
                            "pregunta": "A las 72 horas de una cesárea intraparto, una paciente tiene temperatura de 38.4 °C en dos tomas, útero subinvolucionado y muy doloroso a la palpación con loquios fétidos, sin absceso de herida. ¿Qué antibiótico inicias y necesitas prescribir pastillas al egreso si cede?",
                            "respuesta": "Iniciar clindamicina 900 mg IV c/8 h más gentamicina 5 mg/kg IV c/24 h (si función renal normal). Una vez que cumpla 24 a 48 horas afebril con mejoría clínica se suspende el tratamiento IV y NO necesita continuar antibióticos orales al alta.",
                        },
                    },
                    {
                        "titulo": "Control del foco, seguridad de AINE en embarazo y lactancia",
                        "rotulos": [
                            "Infecciones necrosantes y choque",
                            "Seguridad FDA de AINE en gestación",
                            "Lactancia y antibióticos compatibles",
                            "Prevención y vacunación materna",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-infecciones-foco",
                            "Búsqueda dirigida y control anatómico oportuno del foco infeccioso en el embarazo y puerperio: abscesos, restos retenidos y prevención de fascitis necrosante.",
                        ),
                        "puntos": [
                            "Aunque raros, el choque tóxico por Streptococcus del grupo A y la fascitis necrosante de la herida de cesárea o episiotomía son cuadros devastadores. Se sospechan ante dolor desproporcionado fuera de escala, crepitación, bulas violáceas, necrosis rápida o inestabilidad hemodinámica desproporcionada; requieren desbridamiento quirúrgico inmediato, antibióticos con cobertura antitoxina (clindamicina añadida a betalactámico) y cuidados intensivos.",
                            "En el manejo sintomático de fiebre y dolor anteparto, el paracetamol es el analgésico y antipirético preferente. Por seguridad fetal (alerta FDA 2020), los antiinflamatorios no esteroideos (AINE) deben evitarse a partir de la semana 20 de gestación debido al riesgo de disfunción renal fetal y oligohidramnios, y están estrictamente contraindicados después de la semana 30 por riesgo de cierre prematuro del conducto arterioso fetal e hipertensión pulmonar.",
                            "En el puerperio, casi todos los antibióticos de primera línea —penicilinas, cefalosporinas, clindamicina, gentamicina y vancomicina— son compatibles con la lactancia materna, permitiendo mantener el vínculo y el aporte inmunológico sin suspender el amamantamiento. Se recomienda vigilar diarrea leve en el lactante sin alarmar innecesariamente a la madre.",
                            "La prevención en primera línea descansa en medidas simples y de altísimo impacto: urocultivo prenatal temprano, tamizaje SGB en semanas 36–37, restricción de tactos vaginales tras rotura de membranas, higiene de manos, preparación cutánea quirúrgica adecuada, profilaxis antibiótica antes de la incisión de cesárea (con azitromicina en cesárea intraparto o RPM) y vacunación materna actualizada contra influenza, Tdap y virus sincitial respiratorio según normativa.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Esquemas antibióticos obstétricos de primera línea (enfoque R1)",
                    "columnas": ["Cuadro clínico", "Primera línea", "Alternativa / ajuste clave", "Regla crítica"],
                    "filas": [
                        ["SGB cultivo positivo", "Penicilina G IV 5 M -> 2.5–3 M c/4 h", "Cefazolina (bajo riesgo) / clinda o vanco", "SIEMPRE intraparto, sin exigir >=18 h RPM"],
                        ["Cistitis / bacteriuria", "Cefalexina, fosfomicina o nitrofurantoína", "Evitar quinolonas y tetraciclinas", "Tratar toda bacteriuria asintomática"],
                        ["Pielonefritis aguda", "Ceftriaxona 1–2 g IV c/24 h", "Ampicilina + gentamicina (ajustar TFG)", "NUNCA nitrofurantoína; vigilar edema pulmonar"],
                        ["Sepsis obstétrica", "Amplio espectro IV <=1 h + norepinefrina", "Control de foco y lactato seriado", "Bolo inicial 1–2 L + reevaluar, NO 30 mL/kg"],
                        ["Triple I (corioamnionitis)", "Ampicilina 2 g c/6 h + gentamicina 5 mg/kg", "Añadir anaerobios si cesárea", "NO indica cesárea automática"],
                        ["Endometritis posparto", "Clindamicina 900 mg c/8 h + gentamicina", "Añadir ampicilina si falla 48–72 h", "Suspender tras 24–48 h afebril (sin VO)"],
                    ],
                },
                "banderas_rojas": [
                    "Omitir la profilaxis intraparto contra SGB en una paciente con cultivo positivo simplemente porque lleva menos de 18 horas de rotura de membranas.",
                    "Prescribir nitrofurantoína oral para una pielonefritis aguda en el embarazo, permitiendo bacteriemia y sepsis materna.",
                    "Infundir un bolo rígido de 30 mL/kg de cristaloides en sepsis obstétrica sin reevaluación dinámica, provocando edema pulmonar agudo.",
                    "Indicar cesárea de urgencia exclusivamente por el diagnóstico de corioamnionitis cuando el trabajo de parto progresa normalmente.",
                    "Administrar antiinflamatorios no esteroideos de rutina desde la semana 20 (riesgo de oligohidramnios) o después de la semana 30 (cierre del conducto arterioso).",
                ],
                "perlas": [
                    "Cultivo SGB positivo en el embarazo actual equivale a profilaxis antibiótica intraparto SIEMPRE, sin importar las horas de ruptura (ACOG CO 797).",
                    "Nitrofurantoína solo sirve en vejiga (cistitis); en pielonefritis gestacional está prohibida por no alcanzar parénquima renal.",
                    "En sepsis obstétrica (SMFM Consult 47) inicia 1–2 L de cristaloide balanceado con reevaluación dinámica, nunca 30 mL/kg fijos.",
                    "La infección intraamniótica (Triple I) se trata con ampicilina + gentamicina y paracetamol, pero no es indicación automática de cesárea.",
                    "En endometritis posparto con clindamicina + gentamicina, al lograr 24–48 h afebril no hace falta continuar antibiótico oral en casa.",
                    "La gentamicina siempre se ajusta por TFG y se evita con TFG <30 salvo indicación vital; los AINE se evitan >=20 sem y se prohíben >30 sem.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque de urgencias obstétricas con las infecciones más frecuentes y peligrosas del embarazo y puerperio: SGB, infecciones urinarias, sepsis obstétrica con su regla de líquidos, Triple I y endometritis posparto.",
                "puentes": [
                    "Iniciemos con el estreptococo del grupo B: cuándo tamizamos y por qué un cultivo positivo obliga a profilaxis sin esperar 18 horas.",
                    "Pasemos a bacteriuria asintomática, cistitis y pielonefritis, recalcando por qué la nitrofurantoína jamás trata el parénquima renal.",
                    "Detengámonos en la sepsis obstétrica según SMFM 47: por qué el embarazo obliga a limitar la carga inicial a uno o dos litros con reevaluación.",
                    "Revisemos los criterios clínicos de corioamnionitis o Triple I y por qué no debemos convertirla automáticamente en cesárea.",
                    "Avancemos al puerperio con la endometritis posparto, el esquema clindamicina más gentamicina y cuándo buscar complicaciones si persiste la fiebre.",
                    "Cerremos con control rápido del foco en infecciones graves, la alerta FDA sobre AINE en el embarazo y la compatibilidad con lactancia.",
                ],
                "cierre": "En infecciones obstétricas tres reglas marcan la diferencia: SGB positivo se cubre siempre, pielonefritis nunca se trata con nitrofurantoína y en sepsis materna se reanima con 1 a 2 litros vigilando el pulmón.",
            },
            "tarjetas": [
                card("Según ACOG CO 797 (2020), ¿en qué semanas se realiza el tamizaje universal rectovaginal de estreptococo del grupo B (SGB)?", "Entre las semanas 36 0/7 y 37 6/7 de gestación (antes se realizaba desde la semana 35)."),
                card("Si una gestante tiene cultivo SGB positivo en la gestación actual e ingresa con membranas íntegras en trabajo de parto, ¿requiere profilaxis intraparto?", "Sí, SIEMPRE (penicilina G IV), independientemente de si tiene o no >=18 horas de rotura de membranas."),
                card("¿En qué situación obstétrica del parto a término una mujer con cultivo SGB positivo NO requiere profilaxis antibiótica intraparto?", "Cuando se realiza una cesárea programada electiva con membranas íntegras y sin haber iniciado trabajo de parto."),
                card("¿Por qué está contraindicada la nitrofurantoína en el tratamiento de la pielonefritis aguda durante el embarazo?", "Porque solo alcanza concentraciones terapéuticas en la orina vesical y no penetra eficazmente en el parénquima renal ni en sangre; usar ceftriaxona IV u otro agente parenteral."),
                card("¿Qué complicación respiratoria aguda específica deben vigilar los médicos durante las primeras 48 horas de una pielonefritis gestacional?", "Lesión pulmonar aguda o edema pulmonar mediado por endotoxinas bacterianas (1–2 % de los casos), evitando sobrecarga excesiva de líquidos."),
                card("Según SMFM Consult Series 47 (2019), ¿qué volumen inicial de cristaloide se recomienda en sepsis obstétrica en lugar del clásico 30 mL/kg fijo?", "Un bolo inicial de 1 a 2 litros de cristaloide balanceado con reevaluación hemodinámica y pulmonar dinámica, para evitar edema agudo pulmonar materno."),
                card("¿Cuál es el antibiótico vasopresor de primera línea si la presión arterial media permanece <65 mmHg tras la carga inicial en choque séptico obstétrico?", "Norepinefrina en infusión titulada, ya que restaurar la presión materna protege tanto a la madre como la perfusión placentaria."),
                card("Según ACOG CO 712, ¿qué combinación térmica y clínica define sospecha de infección intraamniótica (Triple I)?", "Temperatura materna aislada >=39.0 °C, o 38.0–38.9 °C persistente acompañada de taquicardia fetal >160 lpm, leucocitosis >15,000/µL o secreción cervical purulenta."),
                card("¿Qué ajuste antibiótico adicional se realiza si una paciente con infección intraamniótica en manejo con ampicilina y gentamicina termina en cesárea?", "Agregar cobertura anaerobia posoperatoria (clindamicina 900 mg IV o metronidazol 500 mg IV) para reducir endometritis e infección de herida."),
                card("¿Cuál es el esquema antibiótico estándar de primera línea para endometritis posparto y cuándo se suspende?", "Clindamicina 900 mg IV c/8 h más gentamicina 5 mg/kg IV c/24 h (ajustada por TFG); se suspende al cumplir 24–48 h afebril con mejoría clínica sin necesidad de antibióticos orales."),
                card("¿Qué entidad rara debe descartarse si una endometritis posparto mantiene fiebre tras 48–72 h de antibióticos adecuados sin absceso ni restos en imagen?", "Tromboflebitis pélvica séptica (diagnóstico de exclusión tras descartar absceso pélvico, hematoma infectado, infección de herida o retención ovular)."),
                card("¿Cuál es la regla de seguridad de la FDA (2020) respecto al uso de AINE durante el segundo y tercer trimestre del embarazo?", "Emitir precaución/evitar desde la semana 20 por riesgo de disfunción renal fetal y oligohidramnios; estrictamente contraindicados tras la semana 30 por cierre del conducto arterioso."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una gestante de 38 semanas con cultivo rectovaginal positivo para SGB llega en trabajo de parto activo (6 cm) con membranas íntegras. No tiene alergias ni fiebre. ¿Cuál es la conducta correcta según ACOG CO 797?",
                    [
                        ("Esperar a que cumpla 18 horas de rotura de membranas para iniciar penicilina", False, "Error crítico: la regla de >=18 h solo aplica cuando el estatus de SGB es desconocido, nunca cuando ya es positivo."),
                        ("Iniciar de inmediato penicilina G IV (5 millones UI carga, luego 2.5–3 millones UI c/4 h hasta el parto)", True, "Exacto: todo cultivo SGB positivo obliga a profilaxis intraparto sin importar el estado ni tiempo de las membranas."),
                        ("Omitir antibióticos porque no presenta fiebre intraparto", False, "La colonización asintomática materna transmite sepsis neonatal temprana grave."),
                        ("Administrar amoxicilina oral al egreso posparto únicamente", False, "No protege al neonato durante el paso por el canal de parto."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál de los siguientes esquemas corresponde al tratamiento adecuado de una mujer de 26 semanas con pielonefritis aguda no complicada por alergias?",
                    [
                        ("Nitrofurantoína 100 mg VO c/12 h en casa por 7 días", False, "Prohibida en pielonefritis porque no logra niveles terapéuticos en el parénquima renal."),
                        ("Fosfomicina 3 g VO dosis única ambulatoria", False, "Solo está indicada para cistitis aguda no complicada."),
                        ("Ciprofloxacino 500 mg VO c/12 h por 10 días", False, "Las fluoroquinolonas están contraindicadas durante la gestación."),
                        ("Hospitalización, hidratación cauta y ceftriaxona 1–2 g IV cada 24 h", True, "Correcto: cobertura parenteral segura que alcanza excelentes concentraciones renales y séricas."),
                    ],
                ),
                preg(
                    3,
                    "Ingresa una gestante de 30 semanas con neumonía grave, FC 128 lpm, TA 84/50 mmHg, FR 28 rpm y lactato de 4.2 mmol/L (peso 80 kg). Según SMFM Consult Series 47 (2019), ¿cómo inicias la reanimación hídrica?",
                    [
                        ("Bolo inicial de 1–2 L de cristaloide balanceado con reevaluación hemodinámica y pulmonar dinámica", True, "Exacto: en sepsis obstétrica se evita el bolo fijo de 30 mL/kg (2.4 L rígidos) por riesgo elevado de edema agudo pulmonar."),
                        ("Administrar 30 mL/kg fijos de inmediato y repetir otros 30 mL/kg sin auscultar pulmones", False, "Sobrecarga peligrosa en el embarazo por baja presión oncótica y permeabilidad endotelial."),
                        ("Restringir totalmente los líquidos a 0 mL/h pese a la hipotensión", False, "Mantiene la hipoperfusión placentaria y falla orgánica materna."),
                        ("Usar únicamente albúmina al 25 % sin antibióticos durante seis horas", False, "Los antibióticos IV deben iniciar dentro de la primera hora y los cristaloides balanceados son primera línea."),
                    ],
                ),
                preg(
                    4,
                    "Una mujer de 39 semanas en trabajo de parto (7 cm, buena progresión) presenta temperatura de 39.2 °C y taquicardia fetal de 170 lpm. ¿Qué afirmación sobre su manejo es correcta?",
                    [
                        ("El diagnóstico de corioamnionitis obliga a realizar cesárea inmediata sin importar el avance del parto", False, "Triple I no es indicación automática de cesárea; se apoya el parto vaginal salvo indicación obstétrica."),
                        ("Deben retrasarse los antibióticos hasta obtener cultivo de líquido amniótico", False, "Retrasar antibióticos empeora sepsis materna y morbilidad neonatal."),
                        ("Se inicia ampicilina 2 g IV c/6 h más gentamicina 5 mg/kg IV c/24 h y paracetamol, manteniendo trabajo de parto vigilado y avisando a neonatología", True, "Correcto: esquema de elección ACOG CO 712 que protege al binomio y reduce morbilidad neonatal."),
                        ("Basta administrar ibuprofeno 600 mg VO sin antibióticos", False, "Los AINE están contraindicados tras la semana 30 y omiten la cobertura antibiótica indispensable."),
                    ],
                ),
                preg(
                    5,
                    "Tres días después de una cesárea de urgencia por distocia, una paciente presenta fiebre de 38.6 °C persistente, dolor uterino intenso, útero subinvolucionado y loquios fétidos. ¿Cuál es el esquema antibiótico IV estándar?",
                    [
                        ("Nitrofurantoína oral cada 12 horas", False, "No cubre infección polimicrobiana endometrial ni anaerobios."),
                        ("Clindamicina 900 mg IV c/8 h más gentamicina 5 mg/kg IV c/24 h (vigilando función renal)", True, "Exacto: es el estándar de oro para endometritis posparto por su excelente cobertura polimicrobiana y anaerobia."),
                        ("Penicilina G benzatínica intramuscular dosis única", False, "Totalmente insuficiente ante infección mixta poscesárea."),
                        ("Doxiciclina oral en casa con retiro temprano del apósito", False, "Requiere tratamiento IV intrahospitalario hasta 24–48 h afebril."),
                    ],
                ),
                preg(
                    6,
                    "Una paciente con endometritis posparto tratada con clindamicina y gentamicina IV permanece afebril durante 36 horas, sin dolor abdominal ni taquicardia y tolera vía oral. ¿Qué conducta corresponde al alta?",
                    [
                        ("Mantener antibióticos orales por 21 días adicionales obligatoriamente", False, "No mejora el pronóstico y aumenta efectos adversos y resistencia."),
                        ("Realizar legrado uterino profiláctico antes de irse a casa", False, "Innecesario y arriesgado sin sospecha de restos retenidos."),
                        ("Indicar alta sin necesidad de antibiótico oral de continuación", True, "Correcto: una vez cumplidas 24–48 h afebril con resolución clínica, suspender el tratamiento IV es seguro y suficiente."),
                        ("Prohibir la lactancia materna durante un mes entero", False, "Tanto clindamicina como gentamicina son compatibles con la lactancia."),
                    ],
                ),
                preg(
                    7,
                    "Una gestante de 33 semanas con lumbalgia y febrícula consulta si puede tomar ibuprofeno 600 mg cada 8 horas por una semana. ¿Qué le indicas?",
                    [
                        ("Contraindicado tras la semana 30 por riesgo de cierre prematuro del conducto arterioso fetal e hipertensión pulmonar; preferir paracetamol", True, "Exacto: además desde la semana 20 los AINE ya exigen alerta FDA 2020 por oligohidramnios fetal."),
                        ("Es totalmente seguro hasta el día previo al parto a término", False, "Falso: genera graves complicaciones fetales cardiopulmonares y renales."),
                        ("Solo está contraindicado antes de la semana 12", False, "El cierre del conducto arterioso ocurre sobre todo a partir de la semana 30."),
                        ("Sustituirlo por aspirina a dosis antiinflamatoria de 1,500 mg/día", False, "Dosis analgésicas altas de salicilatos también resultan peligrosas en tercer trimestre."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál es la conducta recomendada respecto a gentamicina intravenosa cuando tratas pielonefritis o endometritis en una paciente con TFG estimada de 22 mL/min?",
                    [
                        ("Mantener dosis plena cada 8 horas sin cambios", False, "Conduce a nefrotoxicidad severa y ototoxicidad irreversible."),
                        ("Triplicar la dosis diaria para asegurar niveles séricos máximos", False, "Peligroso y contrario a la farmacocinética renal."),
                        ("Acompañarla de ibuprofeno para proteger el riñón", False, "Los AINE empeoran la insuficiencia renal aguda."),
                        ("Evitar gentamicina con TFG <30 mL/min salvo indicación vital, o elegir alternativa no nefrotóxica como ceftriaxona; si es imprescindible, ajustar intervalo y niveles", True, "Correcto: alinea directamente con la seguridad renal obstétrica aprobada en las guías y decisiones institucionales."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "SGB positivo intraparto y sepsis materna en urgencias obstétricas",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes en labor a una mujer de 38 semanas con cultivo rectovaginal positivo para SGB, contracciones regulares en 5 cm y membranas íntegras. Un colega opina esperar a que rompa membranas o cumpla 18 h. ¿Qué decides?",
                        "opciones": [
                            {"t": "Esperar 18 horas de rotura de membranas antes de indicar antibiótico", "ok": False, "ir": "n1", "fb": "Error de concepto grave: con cultivo SGB positivo NO se espera >=18 h de ruptura (ACOG CO 797)."},
                            {"t": "Iniciar de inmediato penicilina G IV (5 millones UI carga, luego 2.5–3 millones UI c/4 h hasta el parto)", "ok": True, "ir": "n2", "fb": "Exacto: proteges al recién nacido contra sepsis neonatal temprana desde este momento."},
                            {"t": "Aplicar una dosis de nitrofurantoína oral antes del nacimiento", "ok": False, "ir": "n1", "fb": "La nitrofurantoína no sirve como profilaxis intraparto de SGB."},
                        ],
                    },
                    "n2": {
                        "texto": "En la cama contigua ingresa una gestante de 29 semanas (peso 75 kg) con fiebre de 39.0 °C, dolor en ángulo costovertebral derecho, TA 84/52 mmHg, FC 128 lpm, FR 28 rpm y lactato de 3.8 mmol/L. ¿Cuál es tu manejo inicial de líquidos y antibióticos?",
                        "opciones": [
                            {"t": "Bolo fijo rígido de 30 mL/kg (2.25 L) y nitrofurantoína oral", "ok": False, "ir": "n2", "fb": "Doble error: riesgo de edema pulmonar por carga fija y falla terapéutica de nitrofurantoína en pielonefritis."},
                            {"t": "Tomar hemocultivos/urocultivo, iniciar ceftriaxona IV (o amplio espectro IV <=1 h) y bolo inicial de 1–2 L de cristaloide balanceado con reevaluación hemodinámica y pulmonar", "ok": True, "ir": "n3", "fb": "Impecable: cumples hora dorada antibiótica y la regla SMFM Consult 47 evitando sobrecarga hídrica obstétrica."},
                            {"t": "Esperar el resultado del urocultivo en 48 h antes de iniciar antibióticos", "ok": False, "ir": "n2", "fb": "La demora antibiótica en choque séptico multiplica exponencialmente la mortalidad."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras completar 1.5 L de cristaloide balanceado, los pulmones siguen limpios pero la PAM permanece en 58 mmHg; además refiere molestia lumbar y pregunta por ibuprofeno. ¿Cuál es el siguiente paso?",
                        "opciones": [
                            {"t": "Infundir otros tres litros rápidos y administrar ibuprofeno 600 mg IV", "ok": False, "ir": "n3", "fb": "Sobrecarga pulmonar grave y riesgo fetal por AINE en semana 29."},
                            {"t": "Iniciar norepinefrina IV titulada para mantener PAM >=65 mmHg, vigilar saturación y usar paracetamol como antipirético (evitando AINE)", "ok": True, "ir": "fin", "fb": "Excelente resolución integral: vasopresor de primera línea, protección pulmonar y seguridad fetal FDA 2020."},
                            {"t": "Administrar ergometrina intramuscular para elevar la presión arterial", "ok": False, "ir": "n3", "fb": "La ergometrina no es vasopresor para choque séptico y desencadena contracción uterina sostenida peligrosa en pretérmino."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste el manejo de infecciones obstétricas frecuentes: SGB sin esperar 18 h, pielonefritis sin nitrofurantoína y sepsis obstétrica con bolo 1–2 L y norepinefrina.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Committee Opinion No. 797: Prevention of Group B Streptococcal Early-Onset Disease in Newborns", "anio": 2020, "url": "https://doi.org/10.1097/AOG.0000000000003668"},
                {"nombre": "SMFM Consult Series #47: Sepsis during pregnancy and the puerperium", "anio": 2019, "url": "https://doi.org/10.1016/j.ajog.2019.01.216"},
                {"nombre": "ACOG Clinical Consensus No. 4: Urinary Tract Infections in Pregnant Individuals", "anio": 2023, "url": "https://doi.org/10.1097/AOG.0000000000005269"},
                {"nombre": "ACOG Committee Opinion No. 712: Intrapartum Management of Intraamniotic Infection", "anio": 2017, "url": "https://doi.org/10.1097/AOG.0000000000002236"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_gyo_block(3, build_lessons(), anio="R1")
