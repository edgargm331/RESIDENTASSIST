"""Generador de Ginecología y Obstetricia R1 Bloque 2: Control Prenatal y Atención del Parto Normal (NOM-007).
Produce apps/study/galeria/gyo-r1-b2.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en gyo.json (1,880–2,050 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gyo_helpers import card, fig_png, fig_svg, preg, save_gyo_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "gyo-r1-b2-svg-control-prenatal",
        "Control prenatal integral (NOM-007-SSA2-2016)",
        "Calendario y edad gestacional · AAS 150 mg/noche · Vacunas seguras · SGB sem 35–37",
        [
            (
                "CALENDARIO Y EG",
                "Mínimo 5 consultas (ideal 8+ OMS 2016)",
                "Primera cita antes de 12–14 sdg; fechar por LCC del primer trimestre si hay duda o ciclo irregular.",
            ),
            (
                "PREECLAMPSIA",
                "AAS 150 mg/día nocturno sem 12 a 36",
                "Indicado con >=1 factor alto o >=2 moderados (GPC-IMSS-028-22, FIGO, ISSHP); ACOG/USPSTF usa 81 mg.",
            ),
            (
                "VACUNACIÓN",
                "Tdpa sem 20–36 e influenza cualquier trim.",
                "CENSIA / NOM-036: repetir Tdpa en cada embarazo. Vacunas vivas atenuadas (SRP, varicela) contraindicadas.",
            ),
            (
                "TAMIZAJE Y SGB",
                "Serologías, CTOG 24–28 y SGB sem 35–37",
                "VIH, sífilis, HBsAg, Rh/Coombs y bacteriuria. Cultivo SGB positivo exige profilaxis intraparto SIEMPRE.",
            ),
        ],
        nota="El control prenatal temprano y estructurado reduce morbilidad materna y perinatal prevenible.",
    )
    write_clinical_svg(
        "gyo-r1-b2-svg-mecanica-parto",
        "Mecánica y fisiología del trabajo de parto",
        "Leopold y estática · Pelvimetría · Fase activa >=6 cm (Zhang/ACOG) · 7 movimientos",
        [
            (
                "ESTÁTICA FETAL",
                "Cuatro maniobras de Leopold y pelvimetría",
                "Evaluar situación, presentación, dorso y encajamiento. Variedad más común: OIA; espinas ciáticas = plano 0.",
            ),
            (
                "CURVA DE PARTO",
                "Fase activa >=6 cm (Zhang / ACOG 2024)",
                "De 4 a 6 cm progresa más lento fisiológicamente. Labour Care Guide OMS sustituye líneas rígidas.",
            ),
            (
                "7 MOVIMIENTOS",
                "Encajamiento hasta expulsión del tronco",
                "Encajamiento, descenso, flexión, rotación interna, extensión, rotación externa (restitución) y expulsión.",
            ),
            (
                "APOYO Y ANALGESIA",
                "Parto respetuoso y analgesia neuroaxial",
                "Acompañamiento, libertad de posición y líquidos claros. Epidural disponible por solicitud materna sin esperar cm.",
            ),
        ],
        nota="No diagnosticar detención de fase activa antes de 6 cm ni apresurar cesáreas por curvas antiguas.",
    )
    write_clinical_svg(
        "gyo-r1-b2-svg-parto-eutocico",
        "Parto eutócico y alumbramiento activo",
        "Episiotomía restrictiva · Pinzamiento tardío · Oxitocina 10 UI IM · HPP 2025",
        [
            (
                "EXPULSIVO SEGURO",
                "Protección perineal y episiotomía restrictiva",
                "Sin Kristeller ni episiotomía rutinaria; si es indispensable, mediolateral a 60°. Respetar posición elegida.",
            ),
            (
                "APEGOS Y CORDÓN",
                "Piel con piel y pinzamiento tardío >=60 s",
                "Secar sobre el tórax materno, favorecer lactancia temprana y vigilar tono/llanto sin frenar reanimación.",
            ),
            (
                "ALUMBRAMIENTO",
                "Oxitocina 10 UI IM y tracción controlada",
                "Contratracción suprapúbica con útero contraído. NUNCA oxitocina en bolo IV rápido (hipotensión grave).",
            ),
            (
                "HPP Y DESGARROS",
                "Criterio OMS/FIGO/ICM 2025 y grados I–IV",
                "HPP: >=300 mL con inestabilidad o >=500 mL en 24 h. Tacto rectal si desgarro >=II; sutura continua absorbible.",
            ),
        ],
        nota="Cuantificar el sangrado con campos calibrados detecta hemorragia antes de la descompensación.",
    )
    write_clinical_svg(
        "gyo-r1-b2-svg-monitoreo-ctg",
        "Monitoreo fetal intraparto (cardiotocografía)",
        "Basal 110–160 lpm · Variabilidad 6–25 · Desaceleraciones · Categorías NICHD I–III",
        [
            (
                "PARÁMETROS BASE",
                "Basal, variabilidad y aceleraciones",
                "Normal: 110–160 lpm y variabilidad moderada 6–25 lpm. Aceleración >=15x15 (>=32 sdg) o >=10x10 (<32 sdg).",
            ),
            (
                "DESACELERACIONES",
                "Temprana, variable, tardía y prolongada",
                "Temprana: compresión cefálica. Variable abrupta: cordón. Tardía gradual: insuficiencia uteroplacentaria.",
            ),
            (
                "CATEGORÍAS NICHD",
                "I normal · II indeterminada · III anormal",
                "Cat III: variabilidad AUSENTE con tardías/variables recurrentes o bradicardia, o bien patrón sinusoidal.",
            ),
            (
                "RESUCITACIÓN",
                "Medidas dirigidas ante Cat II–III",
                "Decúbito lateral, suspender oxitocina si taquisistolia, bolo IV si hipotensión, tacto y evitar O2 rutinario.",
            ),
        ],
        nota="La variabilidad moderada (6–25 lpm) es el marcador más confiable de ausencia de acidemia fetal.",
    )
    write_clinical_svg(
        "gyo-r1-b2-svg-puerperio-lactancia",
        "Puerperio fisiológico y lactancia materna",
        "Involución y loquios · Lactancia exclusiva · Mastitis ABM #36 · APEO sin estrógenos",
        [
            (
                "VIGILANCIA",
                "Primeras 24 h, loquios y cuarto trimestre",
                "Globo de seguridad y TA frecuente. Loquios rubra, serosa y alba. Seguimiento ACOG: <=3 sem y <=12 sem.",
            ),
            (
                "LACTANCIA SEGURA",
                "Exclusiva 6 meses y signos de buen agarre",
                "Calostro con IgA, boca abierta y labio evertido; >=6 pañales húmedos tras día 5. Paracetamol e ibuprofeno OK.",
            ),
            (
                "MASTITIS Y ALERTA",
                "Espectro ABM #36 y evitar tramadol",
                "Inflamatoria: vaciar sin sobreestimular + frío + AINE. Bacteriana: dicloxacilina sin destetar. FDA 2017: NO tramadol.",
            ),
            (
                "APEO POSPARTO",
                "Anticoncepción antes del alta (OMS MEC)",
                "DIU posplacenta <=48 h, implante o progestágeno solo. Combinados con estrógeno: contraindicados <6 sem en lactancia.",
            ),
        ],
        nota="Mantener la lactancia con analgesia segura protege el vínculo materno-neonatal y evita complicaciones.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b2-control-prenatal-nom007",
            "numero": 1,
            "anio": "R1",
            "bloque": 2,
            "titulo": "Control prenatal integral (NOM-007-SSA2-2016)",
            "subtitulo": "Calendario normativo y OMS 2016, redatación por ultrasonido, profilaxis con ácido acetilsalicílico 150 mg/noche (GPC-IMSS-028-22), inmunizaciones seguras (NOM-036/CENSIA) y tamizaje de estreptococo del grupo B (ACOG CO 797)",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Calendario de 5 a 8+ consultas NOM-007/OMS, AAS 150 mg nocturno sem 12–36, vacunación Tdpa e influenza, tamizaje serológico y SGB sem 35–37 con profilaxis intraparto universal",
            "preguntaInicial": "Acude una primigesta de 34 años con hipertensión crónica e IMC de 33 kg/m² a su primera consulta prenatal a las 12.4 semanas por longitud cráneo-caudal confiable, sin recordar su fecha de última menstruación: ¿qué dosis y horario de ácido acetilsalicílico inicias, qué vacunas programas a lo largo del embarazo y cuándo realizas el tamizaje de estreptococo del grupo B?",
            "resumen": {
                "intro": "El control prenatal sistemático constituye la intervención ambulatoria de mayor impacto para prevenir muerte materna, preeclampsia grave, sepsis neonatal y restricción del crecimiento fetal. En México, la NOM-007-SSA2-2016 establece los pisos mínimos obligatorios de atención, complementados por la recomendación de ocho o más contactos de la Organización Mundial de la Salud (OMS 2016), la GPC-IMSS-028-22 y las pautas de CENSIA. Dominar fechas, suplementos, vacunas, serologías y prevención de preeclampsia define la práctica segura del residente de primer año.",
                "secciones": [
                    {
                        "titulo": "Marco normativo, calendario de consultas y cálculo de edad gestacional",
                        "rotulos": [
                            "Mínimo 5 consultas NOM-007",
                            "Ideal de 8+ contactos OMS",
                            "Regla de Naegele y FUM",
                            "Redatación por LCC temprana",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b2-svg-control-prenatal",
                            "Síntesis operativa de consultas prenatales NOM-007, profilaxis con AAS nocturno, vacunación materna segura y tamizaje de estreptococo del grupo B.",
                        ),
                        "puntos": [
                            "La NOM-007-SSA2-2016 exige un mínimo de cinco consultas prenatales para embarazos de bajo riesgo: la primera idealmente en el primer trimestre (antes de las 12 a 14 semanas), seguida de visitas estratégicas entre las semanas 22–24, 27–29, 33–35 y 38–40. En paralelo, la guía OMS 2016 promueve al menos ocho contactos distribuidos para detectar complicaciones tardías con mayor sensibilidad y fortalecer la consejería educativa.",
                            "La fecha probable de parto se estima clínicamente con la regla de Naegele sumando siete días y restando tres meses a la fecha de última menstruación (FUM) confiable, asumiendo ciclos regulares de 28 días sin anticoncepción hormonal reciente. Cuando el ciclo es irregular, existe duda sobre el último sangrado o la paciente lactaba al concebir, la FUM pierde precisión clínica y debe confirmarse con ultrasonido temprano.",
                            "La longitud cráneo-caudal (LCC) medida en el primer trimestre hasta las 13.6 semanas constituye el método más exacto para fijar la edad gestacional definitiva, con margen de error de apenas cinco a siete días. Si la discrepancia entre FUM y LCC supera cinco días antes de las nueve semanas o siete días entre las nueve y las trece punto seis semanas, prevalece obligatoriamente la fecha ecográfica según criterios ACOG/SMFM.",
                            "Una vez establecida la fecha probable de parto definitiva mediante el estudio más preciso del primer trimestre, queda estrictamente prohibido redatarla en el segundo o tercer trimestre ante un feto más grande o más pequeño. Modificar la edad gestacional tardíamente enmascara restricción del crecimiento intrauterino o macrosomía y conduce a interrupciones obstétricas prematuras o innecesariamente prolongadas.",
                        ],
                    },
                    {
                        "titulo": "Estratificación de riesgo y prevención de preeclampsia con ácido acetilsalicílico",
                        "rotulos": [
                            "Historia clínica y tamizaje",
                            "Factores altos y moderados",
                            "Dosis 150 mg/día nocturna",
                            "Diferencias entre guías",
                        ],
                        "puntos": [
                            "La primera consulta debe incluir historia clínica obstétrica y familiar completa (con registro en expediente NOM-004), exploración física integral, detección de violencia doméstica o sexual conforme a NOM-046, tamizaje breve de depresión y ansiedad perinatal y consumo de tabaco, alcohol o sustancias. Esta estratificación permite decidir quién continúa en atención primaria y quién requiere derivación oportuna a segundo o tercer nivel por alto riesgo obstétrico.",
                            "Los factores de alto riesgo de preeclampsia incluyen antecedente de preeclampsia en embarazo previo (sobre todo de inicio temprano), hipertensión crónica, diabetes pregestacional tipo 1 o 2, enfermedad renal crónica, enfermedades autoinmunes como lupus eritematoso sistémico o síndrome antifosfolípido, y gestación múltiple. Entre los factores moderados destacan nuliparidad, edad igual o mayor a 35 años, índice de masa corporal igual o mayor a 30 kg/m², intervalo intergenésico mayor a diez años y antecedente familiar directo.",
                            "Con base en la GPC-IMSS-028-22 y las recomendaciones internacionales de FIGO 2019 e ISSHP 2021, toda paciente con al menos un factor de alto riesgo o al menos dos factores moderados debe recibir ácido acetilsalicílico 150 mg por vía oral cada noche. El tratamiento debe iniciarse desde la semana 12 (siempre antes de la semana 16) y mantenerse hasta la semana 36 de gestación para favorecer la invasión trofoblástica y disminuir preeclampsia pretérmino.",
                            "En la discusión académica conviene conocer la coexistencia histórica de otras posologías: la antigua guía IMSS-020-08 recomendaba 100 mg diarios antes de la semana 16, mientras que ACOG y USPSTF utilizan 81 mg diarios por la disponibilidad comercial estadounidense. En la práctica mexicana vigente de Resident Study y GyO se estandariza 150 mg nocturnos por su respaldo farmacodinámico y superior reducción de preeclampsia pretérmino.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 37 años, nulípara, con IMC de 32 kg/m² e historia familiar de preeclampsia en su madre acude a las 13.0 semanas sin hipertensión basal ni comorbilidades. ¿Cumple criterios para profilaxis con ácido acetilsalicílico y cuál es la prescripción exacta?",
                            "respuesta": "Sí cumple criterios porque reúne al menos dos factores moderados (nuliparidad, edad mayor o igual a 35 años, IMC mayor o igual a 30 y antecedente familiar). Se prescribe ácido acetilsalicílico 150 mg vía oral por la noche desde ahora hasta la semana 36 de gestación (GPC-IMSS-028-22, FIGO 2019).",
                        },
                    },
                    {
                        "titulo": "Suplementación nutricional e inmunización materna segura",
                        "rotulos": [
                            "Ácido fólico preconcepcional",
                            "Hierro elemental y calcio",
                            "Tdpa e influenza materna",
                            "Vacunas vivas contraindicadas",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-preventiva-vacunas-determinantes",
                            "Esquema preventivo prenatal integrando suplementación con micronutrientes, vacunación materna Tdpa/influenza y determinantes sociales de salud.",
                        ),
                        "puntos": [
                            "El ácido fólico reduce sustancialmente los defectos del tubo neural cuando se inicia al menos uno a tres meses antes de la concepción y se continúa en el primer trimestre: la dosis estándar en población general es 0.4 mg diarios (400 microgramos), mientras que mujeres con antecedente de hijo previo afectado, uso de anticonvulsivantes teratogénicos o diabetes mal controlada requieren 4 mg diarios bajo supervisión médica.",
                            "La suplementación profiláctica diaria con 30 a 60 mg de hierro elemental (idealmente separado de lácteos o calcio y acompañado de vitamina C para mejorar absorción) previene anemia materna ferropénica; en caso de hemoglobina menor a 11 g/dL en primer o tercer trimestre o menor a 10.5 g/dL en segundo trimestre, se escala a dosis terapéutica. El calcio elemental de 1.5 a 2 g diarios reduce preeclampsia en poblaciones con baja ingesta dietética.",
                            "De acuerdo con la NOM-036-SSA2-2012 y los lineamientos de CENSIA, se indica vacuna Tdpa (tétanos, difteria y tos ferina acelular) en cada embarazo independientemente del tiempo transcurrido desde la dosis previa, aplicándola entre las semanas 20 y 36 (idealmente entre 27 y 36 para maximizar paso transplacentario de anticuerpos IgG contra Bordetella pertussis). También se recomienda influenza inactivada en cualquier trimestre de la temporada y refuerzo contra COVID-19 con plataforma autorizada.",
                            "Las vacunas de virus vivos atenuados —incluyendo triple viral (SRP: sarampión, rubéola y parotiditis), varicela, fiebre amarilla y vacuna intranasal viva de influenza— están contraindicadas durante la gestación por el riesgo teórico de viremia y afección fetal. Si se detecta susceptibilidad a rubéola o varicela en el control prenatal, se registra para vacunar a la mujer inmediatamente en el puerperio antes del egreso o en la primera revisión posparto.",
                        ],
                    },
                    {
                        "titulo": "Tamizaje serológico, bacteriuria y estreptococo del grupo B (SGB)",
                        "rotulos": [
                            "Laboratorio basal y Rh",
                            "Serologías infecciosas clave",
                            "Bacteriuria y CTOG 24–28",
                            "SGB universal sem 35–37",
                        ],
                        "puntos": [
                            "Los estudios iniciales obligatorios comprenden biometría hemática completa, grupo sanguíneo y factor Rh (con prueba de Coombs indirecto si la madre es Rh negativa para planear inmunoglobulina anti-D 300 microgramos hacia la semana 28 si no está sensibilizada), glucosa en ayuno para descartar diabetes pregestacional oculta, examen general de orina y urocultivo. Toda bacteriuria asintomática confirmada se trata con antibiótico seguro para prevenir pielonefritis y parto pretérmino.",
                            "El tamizaje serológico universal incluye VIH (con consentimiento informado y referencia inmediata a terapia antirretroviral si resulta positivo), sífilis mediante prueba no treponémica (VDRL o RPR) confirmada con prueba treponémica específica, y antígeno de superficie de hepatitis B (HBsAg). En pacientes con factores de riesgo conductuales o edad joven se añade pesquisa de Chlamydia trachomatis y Neisseria gonorrhoeae mediante pruebas de amplificación de ácidos nucleicos (NAAT).",
                            "Entre las semanas 24 y 28 de gestación se realiza el tamizaje de diabetes gestacional (curva de tolerancia oral a la glucosa de 75 g en un paso según criterios IADPSG/NOM, o dos pasos según protocolo institucional) y se repite biometría hemática para detectar anemia del tercer trimestre. También se actualiza la prueba de VIH y sífilis en el tercer trimestre en pacientes de alto riesgo o en regiones de alta incidencia.",
                            "El cultivo rectovaginal universal para estreptococo betahemolítico del grupo B (SGB) se realiza entre las semanas 35 y 37 (36.0 a 37.6 semanas según ACOG CO 797, 2020) con vigencia aproximada de cinco semanas. Ante un cultivo positivo o bacteriuria previa por SGB en el embarazo actual, se indica profilaxis antibiótica intraparto con penicilina G intravenosa SIEMPRE, sin condicionarla a una duración de ruptura de membranas igual o mayor a 18 horas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente con embarazo de 38.2 semanas acude en trabajo de parto activo con ruptura de membranas de solo 3 horas y un cultivo rectovaginal positivo para estreptococo del grupo B tomado a las 36.4 semanas. ¿Debes iniciar profilaxis antibiótica intraparto o esperar a cumplir 18 horas de ruptura?",
                            "respuesta": "Debes iniciar profilaxis antibiótica intraparto inmediatamente con penicilina G intravenosa (dosis de carga de 5 millones UI seguida de 2.5 a 3 millones UI cada 4 horas; alternativa ampicilina o cefazolina/clindamicina según alergia y sensibilidad). Con cultivo positivo la profilaxis aplica siempre sin importar cuánto tiempo lleve la ruptura de membranas (ACOG CO 797, 2020).",
                        },
                    },
                    {
                        "titulo": "Vigilancia clínica longitudinal y tamizaje ecográfico escalonado",
                        "rotulos": [
                            "Peso, IMC y presión arterial",
                            "Fondo uterino y vitalidad",
                            "Esquema de ultrasonidos",
                            "Movimientos fetales sem 28",
                        ],
                        "puntos": [
                            "En cada consulta se registra el peso para contrastar la ganancia ponderal frente al IMC pregestacional (por ejemplo, 11.5 a 16 kg en normopeso, 7 a 11.5 kg en sobrepeso y 5 a 9 kg en obesidad según el Instituto de Medicina), además de tomar la presión arterial con técnica estandarizada: reposo previo de cinco minutos, brazo a la altura del corazón, brazalete adecuado y paciente sentada con espalda apoyada, evitando subestimar hipertensión.",
                            "A partir de la semana 20 se mide sistemáticamente la altura del fondo uterino (en centímetros desde el borde superior de la sínfisis púbica hasta el fondo) utilizando la cinta métrica sin estirar. Entre las semanas 20 y 36 la medida en centímetros aproxima la edad gestacional; una discordancia persistente mayor o igual a tres centímetros orienta hacia alteración del crecimiento fetal, polihidramnios, oligohidramnios o embarazo múltiple y amerita ultrasonido dirigido.",
                            "En el esquema ecográfico básico se busca un ultrasonido de primer trimestre entre las 11 y 13.6 semanas (vitalidad, número de fetos, corionicidad si es gemelar, LCC y translucencia nucal), un estudio anatómico estructural detallado entre las semanas 18 y 22 para evaluar morfología y localización placentaria, y ultrasonidos de crecimiento en el tercer trimestre (32 a 36 semanas) únicamente cuando existan factores de riesgo o discordancia clínica.",
                            "La frecuencia cardiaca fetal se ausculta con Doppler portátil desde las 10 a 12 semanas (documentando rango normal de 110 a 160 lpm) y con estetoscopio de Pinard más adelante. Desde la semana 28 se instruye a la paciente en el reconocimiento de movimientos fetales diarios; cualquier disminución súbita o cambio claro en el patrón habitual obliga a evaluación inmediata con cardiotocografía o perfil biofísico, sin esperar a la cita programada.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 32 semanas con edad gestacional confiable por LCC de las 11.2 semanas presenta altura uterina de 26 cm en dos consultas separadas por 10 días. ¿Redatas la fecha probable de parto o qué estudio solicitas?",
                            "respuesta": "Nunca redatas una edad gestacional ya fijada por LCC del primer trimestre. Ante una altura uterina 6 cm menor a la esperada (discordancia >=3 cm), solicitas de inmediato ultrasonido obstétrico con biometría fetal, estimación de peso en percentiles, bolsillo vertical máximo de líquido amniótico y Doppler uteroplacentario/umbilical si se sospecha restricción del crecimiento fetal.",
                        },
                    },
                    {
                        "titulo": "Seguridad farmacológica, signos de alarma y referencia oportuna",
                        "rotulos": [
                            "Restricción de AINE FDA 2020",
                            "Fármacos teratogénicos clave",
                            "Signos de alarma obstétrica",
                            "Plan de parto y referencia",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-obstetricia-preeclampsia-hellp",
                            "Reconocimiento temprano de signos de alarma hipertensiva, preeclampsia y criterios de derivación obstétrica urgente desde el control prenatal.",
                        ),
                        "puntos": [
                            "En el manejo del dolor y afecciones comunes durante el embarazo se prefiere paracetamol como analgésico de primera línea. Respecto a los antiinflamatorios no esteroideos (AINE), la alerta de seguridad FDA 2020 indica evitarlos desde la semana 20 de gestación por riesgo de disfunción renal fetal y oligohidramnios, y permanecen estrictamente contraindicados después de la semana 30 por riesgo de cierre prematuro del conducto arterioso fetal.",
                            "En toda mujer en edad fértil o embarazada deben suspenderse o sustituirse de inmediato los fármacos teratogénicos o fetotóxicos conocidos: inhibidores de la enzima convertidora de angiotensina, antagonistas del receptor de angiotensina II, warfarina (sustituir según ventana gestacional por heparina de bajo peso molecular), ácido valproico, metotrexato, isotretinoína, misoprostol y estatinas. Toda indicación farmacológica pondera beneficio materno frente a transferencia placentaria documentada.",
                            "En cada visita se repasan por escrito y de forma verbal los signos de alarma obstétrica que exigen acudir inmediatamente a urgencias: cefalea intensa persistente, fosfenos, acúfenos, dolor en epigastrio o cuadrante superior derecho, edema facial o súbito de manos, sangrado vaginal de cualquier cantidad, salida de líquido transvaginal, actividad uterina regular antes de la semana 37, fiebre mayor a 38 °C o disminución de movimientos fetales.",
                            "Durante el tercer trimestre se construye con la paciente un plan de parto informado que contempla acompañante de su elección, posición para el trabajo de parto, preferencias de manejo del dolor, contacto piel con piel, lactancia materna exclusiva y anticoncepción posparto. Asimismo, se formaliza la referencia oportuna a segundo o tercer nivel ante preeclampsia, placenta previa, diabetes pregestacional, embarazo gemelar o comorbilidades descompensadas.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Esquema operativo de control prenatal (NOM-007 / GPC-IMSS-028-22 / CENSIA)",
                    "columnas": ["Intervención", "Ventana gestacional", "Esquema o conducta estándar", "Fuente clave"],
                    "filas": [
                        ["Consultas prenatales", "Inicio <12–14 sdg hasta término", "Mínimo 5 (NOM-007); ideal ≥8 contactos (OMS)", "NOM-007 / OMS 2016"],
                        ["Prevención preeclampsia", "Inicio sem 12 (<16) a sem 36", "AAS 150 mg VO noche si ≥1 alto o ≥2 moderados", "GPC-IMSS-028-22 / FIGO"],
                        ["Vacuna Tdpa", "Sem 20–36 (ideal 27–36)", "1 dosis intramuscular en CADA embarazo", "NOM-036 / CENSIA"],
                        ["Tamizaje SGB", "Sem 35–37 (ACOG 36–37)", "Cultivo rectovaginal; + = penicilina G siempre", "ACOG CO 797 (2020)"],
                        ["CTOG diabetes gest.", "Sem 24–28 (antes si alto riesgo)", "Curva 75 g o protocolo de 2 pasos local", "NOM-007 / ADA"],
                        ["Anti-D en Rh negativa", "Sem 28 y ≤72 h posparto", "300 mcg IM si Coombs indirecto negativo", "ACOG / NOM-007"],
                    ],
                },
                "banderas_rojas": [
                    "Redatar la edad gestacional en el segundo o tercer trimestre con base en biometría fetal tardía ignorando una LCC confiable del primer trimestre.",
                    "Omitir el inicio de ácido acetilsalicílico 150 mg nocturno antes de la semana 16 en pacientes con ≥1 factor de alto riesgo o ≥2 moderados de preeclampsia.",
                    "Aplicar vacunas de virus vivos atenuados (SRP, varicela, fiebre amarilla) durante el embarazo o dejar sin vacunar Tdpa en una gestación nueva.",
                    "Negar o retrasar la profilaxis antibiótica intraparto en una paciente con cultivo SGB positivo por llevar menos de 18 horas de ruptura de membranas.",
                    "Prescribir AINE rutinarios desde la semana 20 (oligohidramnios) o después de la semana 30 (cierre prematuro del conducto arterioso).",
                ],
                "perlas": [
                    "La NOM-007 exige mínimo cinco consultas prenatales; la OMS 2016 recomienda ocho o más contactos para reducir eventos adversos tardíos.",
                    "La longitud cráneo-caudal antes de las 13.6 semanas es el estándar más preciso de edad gestacional y jamás se corrige después.",
                    "En México (GPC-IMSS-028-22, FIGO, ISSHP) se indica AAS 150 mg por la noche desde la semana 12 hasta la 36; ACOG/USPSTF emplean 81 mg.",
                    "Tdpa se repite entre las semanas 20 y 36 en cada embarazo e influenza inactivada puede aplicarse en cualquier trimestre de la temporada.",
                    "Un cultivo rectovaginal positivo para SGB (sem 35–37) obliga a profilaxis intraparto siempre, independientemente de las horas de ruptura de membranas.",
                    "Toda bacteriuria asintomática en el embarazo requiere tratamiento dirigido para prevenir pielonefritis aguda y amenaza de parto pretérmino.",
                ],
            },
            "guion": {
                "entrada": "Abrimos el bloque de Obstetricia normal con el cimiento de toda atención materna segura: el control prenatal integral bajo la NOM-007-SSA2-2016. En los próximos minutos integraremos el calendario de consultas, la prevención de preeclampsia con ácido acetilsalicílico, la vacunación materna, el tamizaje de estreptococo del grupo B y la seguridad farmacológica.",
                "puentes": [
                    "Empecemos por cuántas consultas exige la norma mexicana frente a la OMS y cómo fijar sin error la edad gestacional desde el primer trimestre.",
                    "Revisemos ahora la estratificación de riesgo y por qué la dosis de 150 miligramos nocturnos de ácido acetilsalicílico salva embarazos antes de la semana dieciséis.",
                    "Pasemos a los suplementos diarios —ácido fólico, hierro y calcio— junto con las vacunas permitidas y prohibidas según CENSIA.",
                    "Abordemos el paquete serológico, la bacteriuria asintomática y la regla absoluta de profilaxis intraparto ante estreptococo del grupo B positivo.",
                    "Analicemos el seguimiento longitudinal con presión arterial correcta, altura uterina y la secuencia ideal de ultrasonidos sin redatar tardíamente.",
                    "Cerremos con la alerta sobre antiinflamatorios no esteroideos desde la semana veinte, los fármacos teratogénicos y los signos de alarma que toda paciente debe llevar claros.",
                ],
                "cierre": "Un control prenatal disciplinado no es llenar un carnet: fecha con precisión, previene preeclampsia a tiempo, vacuna y tamiza con oportunidad, y prepara a la mujer para un parto seguro.",
            },
            "tarjetas": [
                card("¿Cuántas consultas prenatales exige como mínimo la NOM-007-SSA2-2016 y cuántos contactos recomienda la OMS 2016?", "La NOM-007 exige un mínimo de 5 consultas (primera antes de 12–14 sdg); la OMS 2016 recomienda al menos 8 contactos para detectar mejor complicaciones tardías."),
                card("¿Qué discrepancia entre FUM y longitud cráneo-caudal (LCC) obliga a redatar la edad gestacional en el primer trimestre?", "Más de 5 días de diferencia antes de las 9.0 sdg, o más de 7 días entre las 9.0 y las 13.6 sdg; una vez fijada por LCC temprana, nunca se redate en trimestres posteriores."),
                card("¿Cuál es la dosis, horario y ventana gestacional estándar de AAS en México para prevenir preeclampsia según GPC-IMSS-028-22?", "150 mg vía oral cada noche desde la semana 12 (siempre antes de la 16) hasta la semana 36, con >=1 factor alto o >=2 moderados (FIGO/ISSHP coinciden; ACOG/USPSTF usa 81 mg)."),
                card("Mencione tres factores de alto riesgo que por sí solos indican AAS 150 mg nocturnos en el embarazo.", "Preeclampsia previa, hipertensión crónica, diabetes pregestacional (1 o 2), enfermedad renal crónica, lupus/SAF o gestación múltiple."),
                card("¿En qué ventana gestacional y con qué frecuencia se aplica la vacuna Tdpa según NOM-036-SSA2-2012 y CENSIA?", "Entre las semanas 20 y 36 (idealmente 27 a 36 para máximo paso transplacentario de IgG) en CADA embarazo, sin importar la fecha de la dosis previa."),
                card("¿Qué vacunas están contraindicadas durante todo el embarazo y cuándo deben aplicarse si la madre es susceptible?", "Las de virus vivos atenuados (SRP, varicela, fiebre amarilla e influenza nasal viva); se difieren al puerperio inmediato antes del alta o en el control posparto."),
                card("¿Cuál es la dosis diaria recomendada de ácido fólico en bajo riesgo frente a alto riesgo de defectos del tubo neural?", "0.4 mg/día (400 mcg) en bajo riesgo; 4 mg/día si antecedente previo de defecto del tubo neural, ciertos anticonvulsivantes o diabetes descontrolada."),
                card("¿Por qué se trata toda bacteriuria asintomática detectada en el urocultivo prenatal?", "Porque sin antibiótico seguro evoluciona frecuentemente a pielonefritis aguda materna y aumenta el riesgo de parto pretérmino y bajo peso al nacer."),
                card("¿En qué semanas se realiza el tamizaje universal de estreptococo del grupo B (SGB) y qué regla rige la profilaxis intraparto?", "Cultivo rectovaginal entre las semanas 35 y 37 (36–37 ACOG 2020); si es positivo indica profilaxis intraparto con penicilina G SIEMPRE, sin importar las horas de ruptura de membranas."),
                card("¿Cuándo se administra la inmunoglobulina anti-D prenatal profiláctica en una gestante Rh negativa?", "300 microgramos IM alrededor de la semana 28 si el Coombs indirecto es negativo, repitiendo en <=72 h posparto si el recién nacido es Rh positivo."),
                card("¿Qué alerta emitió la FDA en 2020 sobre el uso de AINE durante el embarazo y qué ocurre después de la semana 30?", "Evitar AINE desde la semana 20 por disfunción renal fetal y oligohidramnios; después de la semana 30 están contraindicados por cierre prematuro del conducto arterioso."),
                card("¿Qué discordancia entre la altura uterina y la edad gestacional confiable obliga a solicitar ultrasonido de crecimiento?", "Una diferencia mayor o igual a 3 centímetros entre la semana 20 y 36, sospechando restricción del crecimiento fetal, macrosomía o alteraciones del líquido amniótico."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una gestante acude con FUM que calcula 10.2 semanas y un ultrasonido transvaginal de calidad que reporta LCC equivalente a 8.5 semanas (diferencia de 12 días). ¿Cuál es la conducta correcta para fijar la edad gestacional?",
                    [
                        ("Conservar la FUM porque el ultrasonido siempre tiene un margen de error mayor a dos semanas", False, "En el primer trimestre la LCC tiene un error de solo 5 a 7 días y supera ampliamente a la FUM."),
                        ("Redatar la fecha probable de parto usando la LCC de las 8.5 semanas y no modificarla en consultas posteriores", True, "Exacto: ante una diferencia mayor de 7 días entre las 9 y 13.6 semanas (o >5 días antes de las 9), prevalece la LCC temprana como fecha definitiva."),
                        ("Promediar ambas fechas y repetir el ultrasonido a las 34 semanas para fijar la fecha definitiva", False, "La biometría tardía tiene un margen de error de hasta 3 semanas y nunca sirve para redatar."),
                        ("Utilizar la altura del fondo uterino a las 16 semanas como estándar de oro definitivo", False, "La altura uterina es una prueba clínica de tamizaje, no un método de fechado preciso."),
                    ],
                ),
                preg(
                    2,
                    "Una primigesta de 29 años con lupus eritematoso sistémico estable inicia control prenatal a las 11.5 semanas. ¿Cuál estrategia profiláctica reduce de forma demostrada la preeclampsia pretérmino según la GPC-IMSS-028-22?",
                    [
                        ("Iniciar ácido acetilsalicílico 150 mg vía oral por la noche desde la semana 12 hasta la semana 36", True, "Correcto: el lupus es un factor de alto riesgo; iniciar 150 mg nocturnos antes de la semana 16 hasta la 36 se alinea con GPC-IMSS-028-22, FIGO 2019 e ISSHP 2021."),
                        ("Esperar a la semana 24 para iniciar ácido acetilsalicílico 500 mg cada 12 horas si se eleva la presión", False, "Iniciar después de la semana 16 pierde eficacia en remodelación trofoblástica y dosis altas son inseguras."),
                        ("Administrar ibuprofeno 400 mg cada 8 horas durante todo el segundo y tercer trimestre", False, "Los AINE se evitan desde la semana 20 por oligohidramnios y se contraindican tras la 30 por cierre ductal."),
                        ("Indicar únicamente reposo absoluto en cama y restricción estricta de sal", False, "El reposo y la restricción de sodio no previenen la preeclampsia y elevan riesgo tromboembólico."),
                    ],
                ),
                preg(
                    3,
                    "Una embarazada de 28 semanas recibió Tdpa hace apenas dos años en su gestación anterior y hoy acude a control prenatal en noviembre. ¿Qué vacunas le corresponden?",
                    [
                        ("Ninguna vacuna porque la Tdpa protege por diez años y no requiere repetirse en embarazos seguidos", False, "En cada embarazo debe repetirse Tdpa para transferir anticuerpos transplacentarios protectores al recién nacido."),
                        ("Triple viral (SRP) e influenza viva intranasal para reforzar inmunidad materna", False, "Ambas son vacunas vivas atenuadas y están contraindicadas durante la gestación."),
                        ("Tdpa intramuscular en este embarazo más vacuna de influenza inactivada", True, "Exacto: según CENSIA/NOM-036 se aplica Tdpa entre semanas 20–36 en cada gestación e influenza inactivada en cualquier trimestre de la temporada."),
                        ("Esperar al puerperio inmediato tanto para Tdpa como para influenza inactivada", False, "Diferirlas deja desprotegidos al lactante y a la madre durante la etapa de mayor vulnerabilidad."),
                    ],
                ),
                preg(
                    4,
                    "A las 38.4 semanas ingresa una paciente en trabajo de parto activo con membranas rotas de 2 horas de evolución y cultivo rectovaginal positivo para SGB realizado a las 36.1 semanas. No refiere alergias. ¿Qué conducta indica ACOG CO 797 (2020)?",
                    [
                        ("No administrar antibióticos a menos que cumpla 18 horas de ruptura de membranas", False, "La regla de las 18 horas solo aplica cuando el estado de SGB es desconocido; con cultivo positivo se trata siempre."),
                        ("Administrar ceftriaxona oral ambulatoria después del alumbramiento", False, "La profilaxis eficaz es intraparto y por vía intravenosa con penicilina G o ampicilina."),
                        ("Solicitar un nuevo urocultivo y esperar el resultado de 48 horas antes de decidir", False, "Retrasar la profilaxis expone al recién nacido a sepsis neonatal temprana grave."),
                        ("Iniciar profilaxis antibiótica intraparto inmediata con penicilina G intravenosa independientemente de las horas de ruptura", True, "Correcto: un cultivo rectovaginal positivo para SGB obliga a profilaxis intraparto siempre, sin condicionarla a la duración de la ruptura de membranas."),
                    ],
                ),
                preg(
                    5,
                    "Una gestante Rh negativa, con pareja Rh positiva, presenta Coombs indirecto negativo a las 28 semanas de gestación. ¿Cuál es la intervención profiláctica correcta?",
                    [
                        ("Administrar 300 microgramos de inmunoglobulina anti-D intramuscular ahora y repetir dentro de las 72 h posparto si el recién nacido es Rh positivo", True, "Exacto: la profilaxis prenatal a las 28 semanas más la dosis posparto reduce drásticamente el riesgo de aloinmunización anti-D."),
                        ("Suspender cualquier aplicación hasta que aparezca un Coombs indirecto positivo", False, "Cuando el Coombs se positiviza la sensibilización ya ocurrió y la inmunoglobulina deja de ser útil."),
                        ("Realizar transfusión intrauterina preventiva a las 30 semanas", False, "Solo se reserva para anemia fetal severa demostrada en gestaciones aloinmunizadas."),
                        ("Aplicar inmunoglobulina anti-D únicamente si el nacimiento termina en cesárea", False, "Todo parto vaginal o cesárea con feto Rh positivo requiere profilaxis en madre no sensibilizada."),
                    ],
                ),
                preg(
                    6,
                    "Una paciente de 26 semanas consulta por cefalea leve y lumbalgia mecánica tras caminar. ¿Qué fármaco NO debe indicarse por seguridad fetal según la FDA 2020?",
                    [
                        ("Paracetamol 500 mg cada 8 horas por vía oral", False, "El paracetamol sigue siendo el analgésico de elección seguro durante el embarazo."),
                        ("Ibuprofeno 600 mg cada 8 horas durante siete días continuos", True, "Correcto: la FDA advierte evitar AINE desde la semana 20 por riesgo de disfunción renal fetal y oligohidramnios, y contraindicarlos tras la semana 30."),
                        ("Medidas físicas locales y fisioterapia postural", False, "Las intervenciones no farmacológicas son seguras y recomendadas."),
                        ("Revaloración de presión arterial y signos de alarma antes de medicar", False, "Descartar preeclampsia ante cualquier cefalea después de la semana 20 es buena práctica."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuál hallazgo en un urocultivo de rutina de una embarazada asintomática de 14 semanas amerita tratamiento antibiótico inmediato?",
                    [
                        ("Bacteriuria asintomática confirmada (≥10⁵ UFC/mL de un uropatógeno) tratada con esquema seguro como nitrofurantoína o fosfomicina", True, "Exacto: en el embarazo toda bacteriuria asintomática se trata para prevenir pielonefritis aguda y parto pretérmino (evitando nitrofurantoína al final si déficit G6PD o cerca del parto)."),
                        ("Leucocituria aislada sin bacterias ni nitritos sin necesidad de urocultivo", False, "El flujo vaginal fisiológico puede contaminar el EGO; el diagnóstico exige urocultivo."),
                        ("Conducta expectante hasta que presente fiebre o dolor lumbar", False, "Esperar síntomas incrementa de forma importante la progresión a pielonefritis materna."),
                        ("Prescripción de fluoroquinolonas durante diez días", False, "Las fluoroquinolonas se evitan durante la gestación por toxicidad cartilaginosa potencial."),
                    ],
                ),
                preg(
                    8,
                    "¿Qué conjunto de datos clínicos representa signos de alarma obstétrica que exigen valoración urgente durante la segunda mitad del embarazo?",
                    [
                        ("Náusea leve matutina ocasional que cede con alimentación fraccionada", False, "Es un síntoma digestivo frecuente en el primer trimestre y sin criterios de alarma."),
                        ("Calambres leves en pantorrillas al final del día que ceden con estiramiento", False, "Síntoma benigno frecuente no sugestivo de urgencia obstétrica."),
                        ("Cefalea intensa persistente, fosfenos, epigastralgia o disminución súbita de movimientos fetales", True, "Correcto: los síntomas neurovasculares/epigástricos sugieren preeclampsia con criterios de severidad y los menores movimientos obligan a descartar compromiso fetal."),
                        ("Aumento de flujo blanquecino homogéneo sin prurito ni mal olor", False, "Corresponde habitualmente a leucorrea fisiológica por estímulo estrogénico."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Control prenatal de alto riesgo desde la semana 12 hasta las 36 semanas",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Acude una paciente de 36 años, gesta 2 para 1, con antecedente de preeclampsia grave a las 33 semanas en su primer embarazo e IMC de 31 kg/m². Trae un ultrasonido confiable de hoy que marca 12.2 semanas por LCC. Su presión arterial actual es 124/78 mmHg. ¿Qué decisión terapéutica inicias hoy?",
                        "opciones": [
                            {"t": "Posponer toda profilaxis hasta la semana 20 porque hoy la presión está normal", "ok": False, "ir": "n1", "fb": "Retrasar más allá de la semana 16 pierde la ventana crítica de invasión trofoblástica."},
                            {"t": "Iniciar ácido acetilsalicílico 150 mg vía oral por la noche desde hoy hasta la semana 36 y registrar la LCC como fecha definitiva", "ok": True, "ir": "n2", "fb": "Exacto: presenta un factor de alto riesgo (preeclampsia previa) y dos moderados; 150 mg/noche desde sem 12 a 36 sigue GPC-IMSS-028-22 y FIGO 2019."},
                            {"t": "Iniciar antihipertensivo oral aunque la presión sea normal", "ok": False, "ir": "n1", "fb": "No hay indicación de antihipertensivo en una paciente normotensa."},
                        ],
                    },
                    "n2": {
                        "texto": "Regresa a la semana 28.0 en noviembre. Su Coombs indirecto es negativo (madre Rh negativa, pareja Rh positiva), la CTOG resultó normal y se encuentra asintomática. ¿Qué paquete preventivo indicas en esta visita?",
                        "opciones": [
                            {"t": "Tdpa intramuscular, vacuna de influenza inactivada e inmunoglobulina anti-D 300 microgramos IM", "ok": True, "ir": "n3", "fb": "Conducta impecable: protege contra tos ferina neonatal (CENSIA/NOM-036), influenza materna y aloinmunización Rh."},
                            {"t": "Triple viral (SRP) y esperar al posparto para la vacuna anti-D", "ok": False, "ir": "n2", "fb": "SRP está contraindicada en el embarazo y la anti-D profiláctica debe darse a las 28 semanas."},
                            {"t": "Solo hierro oral, porque tuvo Tdpa hace cuatro años en su embarazo previo", "ok": False, "ir": "n2", "fb": "La Tdpa debe repetirse en cada embarazo sin importar cuánto tiempo haya pasado."},
                        ],
                    },
                    "n3": {
                        "texto": "A las 36.2 semanas se toma cultivo rectovaginal para SGB que resulta positivo. Una semana después inicia trabajo de parto espontáneo con membranas rotas de apenas 2 horas y sin alergias. ¿Qué ordenas?",
                        "opciones": [
                            {"t": "Esperar 16 horas más antes de dar antibióticos", "ok": False, "ir": "n3", "fb": "Incorrecto: esperar a las 18 horas aplica solo cuando el estado de SGB es desconocido."},
                            {"t": "Programar cesárea electiva únicamente para evitar transmisión de SGB", "ok": False, "ir": "n3", "fb": "La colonización por SGB no indica cesárea; se resuelve con profilaxis antibiótica intraparto."},
                            {"t": "Iniciar profilaxis antibiótica intraparto inmediata con penicilina G IV independientemente del tiempo de ruptura de membranas", "ok": True, "ir": "fin", "fb": "Perfecto (ACOG CO 797, 2020): con cultivo positivo para SGB se indica profilaxis intraparto siempre."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Dominaste el control prenatal integral: fechado confiable por LCC, profilaxis con AAS 150 mg nocturno sem 12–36, vacunación Tdpa/influenza segura, anti-D y profilaxis universal ante SGB positivo.",
                    },
                },
            },
            "guias": [
                {"nombre": "NOM-007-SSA2-2016 — Atención de la mujer durante el embarazo, parto y puerperio, y de la persona recién nacida (DOF)", "anio": 2016, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5432289&fecha=07/04/2016"},
                {"nombre": "NOM-036-SSA2-2012 — Prevención y control de enfermedades. Aplicación de vacunas, toxoides, faboterápicos e inmunoglobulinas (DOF)", "anio": 2012, "url": "https://dof.gob.mx/nota_detalle.php?codigo=5270868&fecha=28/09/2012"},
                {"nombre": "WHO — Recommendations on Antenatal Care for a Positive Pregnancy Experience", "anio": 2016, "url": "https://iris.who.int/handle/10665/250796"},
                {"nombre": "FIGO — First-Trimester Screening and Prevention of Pre-eclampsia (Aspirin 150 mg Nocte)", "anio": 2019, "url": "https://doi.org/10.1002/ijgo.12802"},
                {"nombre": "ACOG — Committee Opinion No. 797: Prevention of Group B Streptococcal Early-Onset Disease in Newborns", "anio": 2020, "url": "https://doi.org/10.1097/AOG.0000000000003668"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b2-mecanica-trabajo-parto",
            "numero": 2,
            "anio": "R1",
            "bloque": 2,
            "titulo": "Mecánica y fisiología del trabajo de parto",
            "subtitulo": "Fisiología contráctil, estática fetal y maniobras de Leopold, pelvimetría clínica, transición de Friedman a Zhang/ACOG 2024 (fase activa >=6 cm), Labour Care Guide OMS, movimientos cardinales y analgesia obstétrica",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Maniobras de Leopold, pelvimetría y planos, curva de Friedman vs Zhang/ACOG (>=6 cm), Labour Care Guide OMS, 7 movimientos cardinales y analgesia neuroaxial respetuosa",
            "preguntaInicial": "Ingresa una nulípara de término con contracciones regulares cada 4 minutos, 5 cm de dilatación, borramiento de 80 %, presentación cefálica en variedad occipitoanterior izquierda y membranas íntegras; cuatro horas después continúa en 5 cm con bienestar fetal normal: ¿tiene una detención de fase activa que amerite cesárea o cómo interpretas su evolución según Zhang/ACOG 2024 y el Labour Care Guide de la OMS?",
            "resumen": {
                "intro": "Comprender la mecánica y la fisiología del trabajo de parto evita intervenciones precipitadas y cesáreas innecesarias por distocias mal diagnosticadas. En Ginecología y Obstetricia R1, debes correlacionar la actividad uterina, las maniobras de Leopold y la pelvimetría clínica con los siete movimientos cardinales del feto. Más aún, necesitas actualizar el criterio clásico de Friedman al umbral contemporáneo de fase activa a partir de los 6 centímetros propuesto por Zhang, ACOG 2024 y la guía de atención de la OMS.",
                "secciones": [
                    {
                        "titulo": "Fisiología contráctil uterina y valoración de maduración cervical",
                        "rotulos": [
                            "Triple gradiente descendente",
                            "Unidades Montevideo >=200",
                            "Trabajo verdadero vs falso",
                            "Índice cervical de Bishop",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b2-svg-mecanica-parto",
                            "Panorama clínico de estática fetal, umbral contemporáneo de fase activa >=6 cm, siete movimientos cardinales y analgesia obstétrica.",
                        ),
                        "puntos": [
                            "La contracción uterina eficaz obedece al triple gradiente descendente: inicia en los marcapasos cornuales, se propaga hacia el segmento inferior, y es más intensa y duradera en el fondo que en el cuello uterino. Esta coordinación mediada por oxitocina, prostaglandinas y uniones en hendidura (gap junctions) permite que las fibras miometriales se acorten progresivamente (braquistasis) mientras dilatan y borran el cérvix.",
                            "La fuerza contráctil se cuantifica objetivamente cuando se cuenta con tocografía interna mediante unidades Montevideo: se suman las intensidades pico (en milímetros de mercurio sobre el tono basal) de todas las contracciones ocurridas en diez minutos. Una actividad superior a 200 unidades Montevideo define dinámica uterina adecuada para exigir progresión cervical al evaluar una posible detención del trabajo de parto.",
                            "Diferenciar el trabajo de parto verdadero del falso (contracciones de Braxton Hicks) evita ingresos prematuros que multiplican intervenciones: el verdadero se caracteriza por contracciones regulares de intensidad y frecuencia crecientes, dolor progresivo en espalda baja y abdomen que no cede con reposo ni hidratación, y sobre todo modificaciones cervicales progresivas en borramiento y dilatación documentadas en el tiempo.",
                            "Cuando se plantea inducción del parto, el índice de Bishop evalúa cinco parámetros cervicales y fetales: dilatación, borramiento, consistencia, posición del cérvix y altura de la presentación. Un puntaje de ocho o mayor indica un cérvix favorable para oxitocina directa, mientras que seis o menos sugiere maduración cervical previa con prostaglandinas locales o dilatadores mecánicos con balón transcervical.",
                        ],
                    },
                    {
                        "titulo": "Estática fetal, cuatro maniobras de Leopold y planos de descenso",
                        "rotulos": [
                            "Actitud, situación y posición",
                            "Ejecución de Leopold",
                            "Variedades más frecuentes",
                            "Planos de Hodge y DeLee",
                        ],
                        "puntos": [
                            "La estática fetal describe cuatro relaciones espaciales: actitud (postura del feto, normalmente en flexión), situación (relación entre eje mayor fetal y materno: longitudinal, transversa u oblicua), presentación (parte fetal abocada al estrecho superior: cefálica o pélvica) y posición (relación del punto toconómico —el occipucio en vértice— con la mitad derecha o izquierda de la pelvis materna).",
                            "Las cuatro maniobras de Leopold sistematizan la exploración abdominal desde la semana 32 a 34: la primera identifica el polo que ocupa el fondo uterino; la segunda delimita el dorso fetal (superficie lisa y resistente) frente a las pequeñas partes; la tercera evalúa el polo inferior y su movilidad o peloteo sobre la sínfisis púbica; y la cuarta (mirando hacia los pies maternos) precisa el grado de encajamiento cefálico.",
                            "En presentación cefálica de vértice, el diámetro suboccipitobregmático (9.5 centímetros) ofrece la menor resistencia al canal de parto. Las variedades de posición anteriores —especialmente occipitoanterior izquierda (OIA) y occipitoanterior derecha (ODA)— son las más frecuentes y favorables; las variedades occipitoposteriores (OP) suelen asociarse a dolor lumbar intenso, rotación prolongada y mayor tasa de parto instrumentado o desgarro perineal.",
                            "El descenso cefálico se comunica mediante dos equivalencias indispensables en la sala de labor: en estaciones de DeLee, el plano 0 ubica la parte más baja del vértice óseo (no el caput succedaneum) exactamente a la altura de las espinas ciáticas (−5 a +5 cm); en planos de Hodge, el III plano corresponde a las espinas ciáticas (0 de DeLee) y el IV plano al borde inferior del cóccix.",
                        ],
                        "ejercicio": {
                            "pregunta": "A la exploración abdominal encuentras polo blando e irregular en el fondo uterino, dorso liso en el flanco izquierdo, polo duro y redondeado en hipogastrio no desplazable al peloteo; al tacto, la fontanela posterior se palpa hacia el pubis izquierdo a nivel de las espinas ciáticas. ¿Cómo reportas la estática completa?",
                            "respuesta": "Feto único en situación longitudinal, presentación cefálica de vértice, dorso a la izquierda, variedad de posición occipitoanterior izquierda (OIA), encajado en estación 0 de DeLee (tercer plano de Hodge).",
                        },
                    },
                    {
                        "titulo": "Pelvimetría clínica y anatomía funcional del canal de parto",
                        "rotulos": [
                            "Estrecho superior y conjugados",
                            "Estrecho medio y espinas",
                            "Estrecho inferior y ángulo",
                            "Clasificación de Caldwell-Moloy",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-obstetricia-preeclampsia-hellp",
                            "Correlación clínica entre anatomía pélvica, vigilancia materna intraparto y detección temprana de complicaciones mecánicas o sistémicas.",
                        ),
                        "puntos": [
                            "La pelvimetría clínica valora tres planos funcionales: en el estrecho superior el diámetro anteroposterior crítico es el conjugado obstétrico (mínimo 10 a 10.5 centímetros), estimado restando 1.5 a 2 centímetros al conjugado diagonal medido al tacto desde el borde inferior de la sínfisis púbica hasta el promontorio sacro. Un promontorio inaccesible suele sugerir capacidad anteroposterior adecuada.",
                            "En el estrecho medio —donde suele ocurrir el encajamiento real y la detención transversa profunda— la referencia clave son las espinas ciáticas y su diámetro interespinoso (habitualmente mayor o igual a 10 centímetros). Espinas romas y poco prominentes con paredes pélvicas paralelas facilitan la rotación interna, mientras que espinas muy convergentes estrechan el plano y dificultan el descenso fetal.",
                            "En el estrecho inferior se palpa el ángulo subpúbico (normalmente mayor o igual a 90 grados, acomodando al menos dos dedos) y se estima el diámetro biisquiático (8 centímetros o más). Aunque la pelvimetría aislada fuera de labor predice pobremente el parto vaginal, integrarla al tacto dinámico intraparto permite identificar moldeamiento severo, asinclitismo fijo o edema cervical progresivo sugestivos de desproporción cefalopélvica.",
                            "La clasificación de Caldwell-Moloy distingue cuatro morfologías básicas: pelvis ginecoide (redondeada, la más favorable para el parto vaginal), antropoide (diámetro anteroposterior largo, favoreciendo posiciones anteriores u posteriores directas), androide (en cuña con paredes convergentes y ángulo subpúbico agudo, asociada a mayor detención de rotación) y platipeloide (aplanada anteroposteriormente, con dificultad en el encajamiento).",
                        ],
                    },
                    {
                        "titulo": "De Friedman a Zhang/ACOG 2024 y Labour Care Guide de la OMS",
                        "rotulos": [
                            "Fase activa desde >=6 cm",
                            "Detención de primer periodo",
                            "Límites del segundo periodo",
                            "Labour Care Guide OMS 2020",
                        ],
                        "puntos": [
                            "La curva histórica de Friedman (1955) situaba el inicio de la fase activa en 3 a 4 centímetros y exigía velocidades mínimas lineales de 1.2 cm/h en nulíparas. En contraste, el análisis moderno de Zhang y el Consortium on Safe Labor —adoptado por la guía clínica ACOG No. 8 de 2024— demostró que la aceleración verdadera de la dilatación ocurre habitualmente a partir de los 6 centímetros y que entre 4 y 6 centímetros el avance fisiológico puede ser mucho más lento.",
                            "Con estos parámetros contemporáneos, no debe diagnosticarse detención de fase activa antes de alcanzar 6 centímetros de dilatación. Una vez en 6 centímetros o más con membranas rotas, se diagnostica detención de primer periodo únicamente si no hay progreso cervical tras al menos cuatro horas de actividad uterina adecuada (>200 unidades Montevideo) o seis horas de estimulación con oxitocina con contracciones insuficientes.",
                            "En el segundo periodo (dilatación completa de 10 centímetros hasta expulsión), siempre que exista bienestar fetal y materno, se toleran duraciones más prolongadas antes de intervenir: en nulíparas al menos tres horas sin analgesia neuroaxial o cuatro horas con epidural; en multíparas al menos dos horas sin analgesia o tres horas con epidural. Una evaluación individualizada evita cesáreas o instrumentaciones innecesarias.",
                            "El Labour Care Guide de la OMS (2020) reemplazó el partograma clásico con sus líneas rígidas de alerta y acción de 1 cm/h. En su lugar registra siete secciones —incluidos cuidados de apoyo como acompañante, analgesia y posición— e introduce umbrales de tiempo por cada centímetro (por ejemplo, hasta 6 horas en 5 cm, 5 horas en 6 cm y 3 horas en 7 cm) que activan reevaluación clínica en lugar de cesárea automática.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una nulípara con analgesia epidural y trazo fetal Categoría I cumple 4.5 horas sin cambio cervical en 5 cm, con membranas rotas y dinámica cada 3 minutos. ¿Cumple criterio de detención de fase activa según ACOG 2024?",
                            "respuesta": "No. Antes de los 6 centímetros permanece en fase latente según Zhang y ACOG 2024; no cumple criterios de detención de fase activa. Se continúa vigilancia respetuosa, apoyo, hidratación, revisión de la intensidad contráctil y ajuste de oxitocina si existe hipodinamia, evitando una cesárea prematura.",
                        },
                    },
                    {
                        "titulo": "Los siete movimientos cardinales del mecanismo del parto cefálico",
                        "rotulos": [
                            "Encajamiento y descenso",
                            "Flexión y rotación interna",
                            "Extensión bajo la sínfisis",
                            "Rotación externa y expulsión",
                        ],
                        "puntos": [
                            "Aunque didácticamente se enumeran por separado, los siete movimientos cardinales suceden de manera continua y superpuesta. El encajamiento ocurre cuando el diámetro biparietal atraviesa el plano del estrecho superior; con frecuencia ingresa ligeramente asinclítico (presentación parietal anterior de Naegele o posterior de Litzmann). El descenso es continuo, impulsado por la presión del líquido amniótico, las contracciones, el pujo materno y la extensión del cuerpo fetal.",
                            "Al encontrar la resistencia del piso pélvico y las paredes vaginales, la cabeza fetal experimenta flexión hasta apoyar el mentón sobre el tórax, sustituyendo el diámetro occipitofrontal (11.5 cm) por el suboccipitobregmático (9.5 cm). Simultáneamente ocurre la rotación interna, mediante la cual el occipucio gira hacia la sínfisis del pubis (de variedad transversa u oblicua a occipitoanterior) guiado por la forma del músculo elevador del ano.",
                            "Una vez que el occipucio se apoya bajo el borde inferior del pubis como punto de apoyo o hipomoclion, la fuerza uterina combinada con la resistencia del periné provoca la extensión o deflexión cefálica: emergen secuencialmente el bregma, la frente, la nariz, la boca y el mentón. Esta fase exige control suave con la mano del obstetra para reducir el riesgo de desgarro perineal severo.",
                            "Tras el nacimiento de la cabeza tiene lugar la rotación externa: primero ocurre la restitución espontánea de unos 45 grados para realinear el occipucio con el dorso fetal, seguida de un giro adicional cuando los hombros rotan al diámetro anteroposterior de la salida pélvica. Finalmente se produce la expulsión con tracción suave hacia abajo para desprender el hombro anterior bajo el pubis, luego hacia arriba para el posterior y finalmente el tronco.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el trabajo de parto de una paciente en 9 cm, la cabeza no progresa en flexión y la fontanela anterior es muy fácil de palpar hacia el centro pélvico. ¿Qué alteración del mecanismo sospechas y qué consecuencia tiene sobre los diámetros?",
                            "respuesta": "Sospechas deflexión parcial o variedad occipitoposterior persistente con mala flexión. Esto expone un diámetro cefálico mayor (occipitofrontal de 11.5 cm en lugar del suboccipitobregmático de 9.5 cm), prolongando el descenso y la rotación interna; los cambios de posición materna y el tiempo adecuado suelen favorecer la rotación espontánea si el feto está bien.",
                        },
                    },
                    {
                        "titulo": "Atención respetuosa del parto y analgesia obstétrica basada en evidencia",
                        "rotulos": [
                            "Acompañamiento continuo",
                            "Movilidad y líquidos claros",
                            "Opciones no farmacológicas",
                            "Analgesia neuroaxial segura",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "Evaluación integral de seguridad pre-procedimiento para analgesia neuroaxial, lista de verificación materna y vigilancia hemodinámica en sala de labor.",
                        ),
                        "puntos": [
                            "La guía de cuidados intraparto OMS 2018 y la NOM-007 destacan que el acompañamiento continuo por una persona elegida por la mujer reduce la duración del parto, la necesidad de analgesia farmacológica, el riesgo de cesárea y las experiencias traumáticas. Asimismo, se desaconseja el rasurado perineal, el enema rutinario, la amniotomía sistemática y la restricción estricta en cama cuando no existe indicación médica.",
                            "En embarazos de bajo riesgo se recomienda fomentar la libertad de movimiento y las posiciones verticales o laterales durante el primer periodo, así como permitir la ingesta de líquidos claros y alimentos ligeros en mujeres sin riesgo elevado de anestesia general inmediata. Estas medidas mejoran el confort materno, reducen la fatiga y favorecen la rotación fisiológica fetal hacia variedades anteriores.",
                            "El alivio del dolor comienza con estrategias no farmacológicas —inmersión o ducha tibia, masaje lumbar, pelota de parto, técnicas de respiración y apoyo emocional constante— y se complementa según preferencias con opciones farmacológicas. Los opioides sistémicos brindan alivio modesto con riesgo de sedación materna y depresión respiratoria neonatal si se administran muy cerca del nacimiento.",
                            "La analgesia neuroaxial (epidural lumbar o combinada espinal-epidural) es el método más eficaz para controlar el dolor del parto y puede ofrecerse por solicitud materna en cualquier fase, sin esperar a alcanzar cuatro o cinco centímetros de dilatación. Aunque prolonga levemente el segundo periodo y requiere vigilar hipotensión materna, fiebre intraparto y bloqueo motor, no incrementa la tasa de cesárea cuando se maneja adecuadamente.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparación operativa: curva de Friedman vs. criterios Zhang / ACOG 2024",
                    "columnas": ["Parámetro", "Modelo clásico (Friedman)", "Estándar actual (Zhang / ACOG 2024)", "Impacto clínico"],
                    "filas": [
                        ["Inicio de fase activa", "3 a 4 cm de dilatación", "6 cm de dilatación", "Evita cesáreas prematuras en fase latente"],
                        ["Avance entre 4 y 6 cm", "Esperaba ≥1.2 cm/h en nulíparas", "Progresión naturalmente más lenta", "Mayor paciencia con bienestar fetal"],
                        ["Detención 1.er periodo", "≥2 h sin cambio desde 4 cm", "≥6 cm + MR: 4 h adecuada o 6 h oxitocina", "Reduce distocia falsamente diagnosticada"],
                        ["Límite 2.º periodo nulípara", "2 h sin / 3 h con epidural", "3 h sin / 4 h con analgesia neuroaxial", "Más partos vaginales seguros"],
                        ["Herramienta de registro", "Partograma lineal alerta/acción", "OMS Labour Care Guide (2020)", "Integra apoyo, posición y umbrales por cm"],
                    ],
                },
                "banderas_rojas": [
                    "Diagnosticar detención de fase activa e indicar cesárea antes de alcanzar 6 centímetros de dilatación con feto y madre estables.",
                    "Confundir el edema del cuero cabelludo (caput succedaneum) con el vértice óseo al estimar la altura de presentación y encajamiento.",
                    "Omitir la evaluación de unidades Montevideo o la corrección de hipodinamia uterina antes de atribuir una detención a desproporción cefalopélvica.",
                    "Negar la analgesia neuroaxial a una paciente con dolor intenso bajo el mito de que debe alcanzar 4 a 5 centímetros primero.",
                    "Imponer ayuno prolongado, decúbito supino obligatorio o enema/rasurado rutinario en pacientes en trabajo de parto de bajo riesgo.",
                ],
                "perlas": [
                    "Las contracciones eficaces siguen el triple gradiente descendente y superan las 200 unidades Montevideo en dinámica adecuada.",
                    "La estación 0 de DeLee y el III plano de Hodge se ubican exactamente a la altura de las espinas ciáticas maternas.",
                    "La flexión sustituye el diámetro occipitofrontal (11.5 cm) por el suboccipitobregmático (9.5 cm), el más favorable del parto cefálico.",
                    "Según Zhang y ACOG 2024, la fase activa inicia a los 6 cm; antes de 6 cm no se diagnostica detención de fase activa.",
                    "El Labour Care Guide de la OMS (2020) reemplaza las líneas rígidas por umbrales por centímetro e incorpora el cuidado respetuoso.",
                    "La analgesia neuroaxial puede solicitarse en cualquier momento del trabajo de parto activo y no aumenta el riesgo de cesárea.",
                ],
            },
            "guion": {
                "entrada": "En este segundo tema analizamos cómo progresa realmente el nacimiento: la mecánica y la fisiología del trabajo de parto. Unirás las maniobras de Leopold y la pelvimetría con los siete movimientos cardinales y la transición crucial de la curva de Friedman a los criterios de Zhang, ACOG 2024 y el Labour Care Guide de la OMS.",
                "puentes": [
                    "Comencemos por la base fisiológica: cómo coordina el útero el triple gradiente descendente y cómo medimos dinámica adecuada en unidades Montevideo.",
                    "Revisemos las cuatro maniobras de Leopold, la estática fetal y la equivalencia exacta entre planos de Hodge y estaciones de DeLee.",
                    "Exploremos los tres estrechos pélvicos y las morfologías de Caldwell-Moloy que condicionan el encajamiento y la rotación.",
                    "Hagamos el salto conceptual más importante del R1: por qué la fase activa empieza en seis centímetros y qué exige el Labour Care Guide de la OMS.",
                    "Recorramos paso a paso los siete movimientos cardinales del parto cefálico, desde el encajamiento hasta la expulsión del hombro posterior.",
                    "Cerremos con el acompañamiento continuo, la movilidad y el uso oportuno de la analgesia neuroaxial sin barreras arbitrarias.",
                ],
                "cierre": "Respetar la fisiología del parto exige precisión anatómica y paciencia basada en evidencia: evalúa bien la estática, espera a los seis centímetros antes de hablar de detención y acompaña activamente a cada mujer.",
            },
            "tarjetas": [
                card("¿Qué define el triple gradiente descendente de la contracción uterina eficaz?", "Que la contracción inicia en el fondo/cuernos, se propaga hacia el cérvix y tiene mayor intensidad y duración en el fondo que en el segmento inferior."),
                card("¿Cuántas unidades Montevideo definen una actividad uterina adecuada para evaluar detención del trabajo de parto?", "Más de 200 unidades Montevideo (suma de intensidades pico sobre el basal, en mmHg, de todas las contracciones ocurridas en 10 minutos)."),
                card("¿Qué valora el índice de Bishop y qué puntaje predice buena respuesta a la inducción directa?", "Dilatación, borramiento, consistencia, posición cervical y altura de presentación; un puntaje >=8 es favorable (<=6 sugiere maduración previa)."),
                card("¿Qué evalúa cada una de las cuatro maniobras de Leopold?", "1.ª: polo en fondo uterino; 2.ª: dorso fetal vs partes pequeñas; 3.ª: polo inferior y peloteo/movilidad; 4.ª: grado de encajamiento mirando hacia los pies maternos."),
                card("¿Cuál es la referencia anatómica de la estación 0 de DeLee y a qué plano de Hodge equivale?", "Las espinas ciáticas maternas (evaluando el vértice óseo, nunca el caput), equivalentes al III plano de Hodge."),
                card("¿Cuánto mide el diámetro suboccipitobregmático frente al occipitofrontal y qué movimiento cardinal lo logra?", "El suboccipitobregmático mide 9.5 cm frente a 11.5 cm del occipitofrontal; se expone gracias a la flexión cefálica."),
                card("¿A partir de qué dilatación inicia la fase activa según Zhang / ACOG CPG No. 8 (2024)?", "A partir de los 6 centímetros de dilatación, reconociendo que entre 4 y 6 cm el progreso fisiológico puede ser más lento."),
                card("¿Cuáles son los criterios ACOG 2024 para diagnosticar detención de primer periodo?", "Al menos 6 cm con membranas rotas más >=4 h sin cambio cervical con dinámica adecuada (>200 UM), o >=6 h con oxitocina sin actividad adecuada."),
                card("¿Qué límites de duración del segundo periodo tolera ACOG 2024 en nulíparas y multíparas antes de intervenir?", "Nulípara: >=3 h sin analgesia o >=4 h con neuroaxial. Multípara: >=2 h sin analgesia o >=3 h con neuroaxial (si hay bienestar fetal y materno)."),
                card("Enumere en orden los siete movimientos cardinales del mecanismo del parto cefálico.", "Encajamiento, descenso, flexión, rotación interna, extensión, rotación externa (restitución y giro de hombros) y expulsión."),
                card("¿Qué sustituyó el Labour Care Guide de la OMS (2020) respecto al partograma clásico?", "Sustituyó las líneas rígidas de alerta y acción de 1 cm/h por umbrales por cada centímetro e integró vigilancia de cuidados de apoyo respetuosos."),
                card("¿Cuándo puede ofrecerse analgesia neuroaxial (epidural) en el trabajo de parto y eleva la tasa de cesáreas?", "En cualquier momento por solicitud materna sin esperar a 4–5 cm; no aumenta la tasa de cesárea si se gestiona adecuadamente la dinámica y el segundo periodo."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una nulípara de 39 semanas con trazo fetal Categoría I lleva 4 horas en 5 cm con membranas íntegras y contracciones cada 4 minutos. Un compañero propone cesárea por detención de fase activa. Según ACOG 2024, ¿cuál es la respuesta correcta?",
                    [
                        ("Proceder a cesárea urgente porque la curva de Friedman exige al menos 1.2 cm/h desde 3 cm", False, "La curva de Friedman ha sido sustituida por evidencia moderna de Zhang/ACOG 2024 que evita cesáreas prematuras."),
                        ("No cumple detención de fase activa porque aún no alcanza 6 cm; se mantiene vigilancia respetuosa, evaluación contráctil y apoyo", True, "Exacto: antes de los 6 cm no existe fase activa ni se diagnostica detención de primer periodo según ACOG CPG No. 8 (2024)."),
                        ("Aplicar fórceps rotacionales en 5 cm para completar el descenso", False, "Los instrumentos solo se emplean en dilatación completa (10 cm) y con criterios estrictos."),
                        ("Administrar oxitocina en bolo IV rápido para dilatar en 30 minutos", False, "El bolo rápido de oxitocina produce hiperestimulación, hipoxia fetal e hipotensión materna."),
                    ],
                ),
                preg(
                    2,
                    "Durante la cuarta maniobra de Leopold te colocas mirando hacia los pies de la madre y colocas ambas manos sobre los lados de la sínfisis púbica. ¿Qué estás evaluando específicamente?",
                    [
                        ("La localización del dorso fetal para colocar el transductor de FCF", False, "La identificación del dorso corresponde a la segunda maniobra."),
                        ("La altura del fondo uterino y la presencia de polo pélvico", False, "Eso corresponde a la primera maniobra de Leopold."),
                        ("El grado de encajamiento del polo cefálico en la pelvis materna", True, "Correcto: la cuarta maniobra verifica si la presentación penetra en el estrecho superior o aún permanece libre y convergente."),
                        ("El diámetro biisquiático del estrecho inferior", False, "El diámetro biisquiático se estima en la pelvimetría clínica perineal, no con Leopold."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál de los siguientes diámetros cefálicos se presenta cuando el feto realiza una flexión completa durante el trabajo de parto de vértice?",
                    [
                        ("Suboccipitobregmático (aproximadamente 9.5 cm)", True, "Exacto: es el diámetro anteroposterior más pequeño de la cabeza fetal a término y el que ofrece mejor mecánica vaginal."),
                        ("Occipitofrontal (aproximadamente 11.5 cm)", False, "Corresponde a una cabeza parcialmente deflexionada (actitud militar)."),
                        ("Occipitomentoniano (aproximadamente 13.5 cm)", False, "Corresponde a presentación de frente, incompatible con parto vaginal a término en la mayoría de los casos."),
                        ("Bitemporal (aproximadamente 8.0 cm)", False, "Es un diámetro transverso secundario, no el anteroposterior de flexión."),
                    ],
                ),
                preg(
                    4,
                    "En una pelvimetría clínica realizas el tacto buscando el promontorio sacro y mides el conjugado diagonal en 11.5 cm. ¿Cuál es el conjugado obstétrico estimado y cómo lo interpretas?",
                    [
                        ("13.5 cm; pelvis francamente gigante", False, "El conjugado obstétrico es siempre menor que el diagonal porque el grosor del pubis resta longitud."),
                        ("11.5 cm exactos; equivale exactamente al diagonal", False, "No son idénticos; hay que restar 1.5 a 2 cm por la altura e inclinación de la sínfisis púbica."),
                        ("Entre 9.5 y 10.0 cm; estrecho superior limítrofe que exige vigilancia estrecha del encajamiento", True, "Correcto: el conjugado obstétrico se calcula restando 1.5 a 2 cm al conjugado diagonal (mínimo habitual ~10–10.5 cm)."),
                        ("6.0 cm; imposibilidad absoluta de trabajo de parto", False, "Corresponde a un cálculo erróneo sin relación anatómica con un diagonal de 11.5 cm."),
                    ],
                ),
                preg(
                    5,
                    "Una multípara de 39 semanas con dilatación completa (10 cm), sin analgesia neuroaxial, lleva 1.5 horas en segundo periodo con feto en estación +1 y trazo Categoría I. ¿Qué conducta corresponde?",
                    [
                        ("Realizar cesárea de inmediato por superar 60 minutos de expulsivo", False, "Supera los tiempos antiguos de pujo pero está lejos del límite actual de ACOG 2024."),
                        ("Continuar vigilancia, posición favorable y acompañamiento hasta tolerar al menos 2 horas sin analgesia (3 h con epidural) si todo permanece normal", True, "Exacto: ACOG 2024 permite hasta 2 h en multípara sin epidural (3 h con epidural) si hay progreso y bienestar fetal."),
                        ("Ejercer presión fúndica manual (maniobra de Kristeller) en cada contracción", False, "La maniobra de Kristeller está proscrita por riesgo de ruptura uterina, hipoxia y lesiones materno-fetales."),
                        ("Suspender el monitoreo fetal durante los siguientes 90 minutos", False, "En el segundo periodo la auscultación intermitente debe ser más frecuente (cada 5 min) o CTG continua."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál característica distingue con mayor precisión a una pelvis de tipo androide según Caldwell-Moloy?",
                    [
                        ("Estrecho superior redondeado, espinas romas y ángulo subpúbico amplio", False, "Esa es la pelvis ginecoide, la más favorable para el parto vaginal."),
                        ("Diámetro anteroposterior mucho mayor que el transverso", False, "Esa morfología define la pelvis antropoide."),
                        ("Estrecho superior triangular/en cuña, paredes convergentes, espinas prominentes y ángulo subpúbico estrecho", True, "Correcto: la pelvis androide incrementa el riesgo de detención en transversa profunda y parto vaginal dificultoso."),
                        ("Aplanamiento anteroposterior extremo con diámetro transverso muy amplio", False, "Esa corresponde a la pelvis platipeloide."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuál afirmación refleja adecuadamente la filosofía del Labour Care Guide de la OMS (2020)?",
                    [
                        ("Obliga a realizar cesárea si la paciente no avanza exactamente 1 cm por hora entre 4 y 10 cm", False, "Elimina precisamente las líneas rígidas de alerta y acción que disparaban cesáreas innecesarias."),
                        ("Incorpora parámetros de cuidados respetuosos (acompañante, analgesia, posición y líquidos) y fija umbrales de tiempo por cada centímetro", True, "Exacto: promueve atención centrada en la mujer con alertas clínicas individualizadas a partir de los 5 cm."),
                        ("Elimina completamente el registro de frecuencia cardiaca fetal intraparto", False, "Mantiene y refuerza la vigilancia periódica de FCF y bienestar materno."),
                        ("Sustituye todas las evaluaciones clínicas por monitorización invasiva obligatoria", False, "Está diseñado específicamente para ser práctico, claro y aplicable incluso en entornos sin tecnología invasiva."),
                    ],
                ),
                preg(
                    8,
                    "¿En qué momento del trabajo de parto una mujer de bajo riesgo sin contraindicaciones médicas puede recibir analgesia neuroaxial epidural?",
                    [
                        ("Únicamente tras alcanzar 6 cm de dilatación y rotura espontánea de membranas", False, "Esperar a 6 cm prolonga sufrimiento innecesario sin mejorar el pronóstico obstétrico."),
                        ("Solo si demuestra fracaso con tres dosis previas de opioide intravenoso", False, "No se exige fracaso con opioides sistémicos para acceder a analgesia epidural."),
                        ("En ningún momento porque duplica la probabilidad de cesárea", False, "La evidencia demuestra que la analgesia neuroaxial no incrementa la tasa de cesáreas."),
                        ("En cualquier momento en que solicite alivio del dolor y se encuentre en trabajo de parto", True, "Correcto: la solicitud materna por sí sola es indicación suficiente para analgesia neuroaxial tras descartar contraindicaciones."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Seguimiento intraparto de nulípara según ACOG 2024 y Labour Care Guide",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Ingresa una nulípara de 26 años a las 39.5 semanas con contracciones regulares cada 4 min. Leopold: longitudinal, cefálica, dorso izquierdo, encajado. Tacto: 4 cm, 80 % borramiento, occipitoanterior izquierda, estación −1. Trazo fetal Categoría I. ¿Cuál es tu diagnóstico y manejo inicial?",
                        "opciones": [
                            {"t": "Ingresar como fase activa y solicitar cesárea si no llega a 6 cm en dos horas", "ok": False, "ir": "n1", "fb": "Error: antes de 6 cm no se define fase activa ni se exige 1 cm/h."},
                            {"t": "Fase latente avanzada con estática favorable (OIA); brindar acompañamiento, libertad de posición, líquidos claros y valorar analgesia según su solicitud", "ok": True, "ir": "n2", "fb": "Alineado con OMS 2018/2020 y ACOG 2024: respeto a la fisiología sin intervenciones apresuradas."},
                            {"t": "Realizar amniotomía inmediata y colocar oxitocina a dosis máxima", "ok": False, "ir": "n1", "fb": "Sin indicación médica ni hipodinamia, acelerar rutinariamente incrementa hiperestimulación."},
                        ],
                    },
                    "n2": {
                        "texto": "Seis horas después ya alcanza 7 cm con membranas rotas espontáneamente y recibe analgesia epidural a solicitud. Cuatro horas más tarde continúa en 7 cm pese a dinámica intensa documentada en 230 unidades Montevideo y bienestar fetal normal. ¿Cómo clasificas este hallazgo?",
                        "opciones": [
                            {"t": "Detención del primer periodo (fase activa >=6 cm, membranas rotas y >=4 h con >200 UM sin cambio cervical); reevaluar pelvimetría/posición y valorar cesárea", "ok": True, "ir": "n3", "fb": "Exacto: ahora sí cumple todos los criterios ACOG 2024 para detención de fase activa."},
                            {"t": "Fase latente prolongada que aún permite esperar otras doce horas sin evaluación", "ok": False, "ir": "n2", "fb": "Con 7 cm ya está en fase activa y lleva 4 h con >200 UM sin progreso."},
                            {"t": "Descenso normal que solo requiere aplicar maniobra de Kristeller", "ok": False, "ir": "n2", "fb": "La maniobra de Kristeller está proscrita y no resuelve una detención de fase activa."},
                        ],
                    },
                    "n3": {
                        "texto": "Antes de pasar a quirófano verificas un último tacto y confirmas que ahora está en 9 cm tras cambio de postura a decúbito lateral, con descenso a estación +1 y FCF Categoría I. ¿Qué decisión es más acertada?",
                        "opciones": [
                            {"t": "Operar igualmente porque ya se había firmado el pase", "ok": False, "ir": "n3", "fb": "Cambiar de conducta cuando la clínica demuestra progreso evita una cesárea innecesaria."},
                            {"t": "Aplicar fórceps inmediatamente en 9 cm", "ok": False, "ir": "n3", "fb": "Los fórceps están contraindicados antes de completar los 10 cm."},
                            {"t": "Reconsiderar la cesárea y continuar vigilancia estrecha en el Labour Care Guide apoyando la flexión y rotación espontánea hacia el expulsivo", "ok": True, "ir": "fin", "fb": "Excelente juicio obstétrico: el progreso real con feto sano invalida la detención previa."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la mecánica y fisiología del parto normal: maniobras de Leopold, planos pélvicos, criterios modernos >=6 cm, movimientos cardinales y analgesia segura.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG — Clinical Practice Guideline No. 8: First and Second Stage Labor Management", "anio": 2024, "url": "https://doi.org/10.1097/AOG.0000000000005447"},
                {"nombre": "WHO — Labour Care Guide: User's Manual", "anio": 2020, "url": "https://iris.who.int/handle/10665/337693"},
                {"nombre": "WHO — Recommendations: Intrapartum Care for a Positive Childbirth Experience", "anio": 2018, "url": "https://www.who.int/publications/i/item/9789241550215"},
                {"nombre": "NOM-007-SSA2-2016 — Atención de la mujer durante el embarazo, parto y puerperio, y de la persona recién nacida (DOF)", "anio": 2016, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5432289&fecha=07/04/2016"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b2-parto-eutocico-alumbramiento",
            "numero": 3,
            "anio": "R1",
            "bloque": 2,
            "titulo": "Atención del parto eutócico y alumbramiento activo",
            "subtitulo": "Protección perineal y episiotomía restrictiva, pinzamiento tardío del cordón, manejo activo del tercer periodo con oxitocina 10 UI IM (nunca bolo rápido), definición HPP OMS/FIGO/ICM 2025 y reparación de desgarros I–II",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Expulsivo sin Kristeller, episiotomía mediolateral restrictiva, pinzamiento tardío >=60 s, oxitocina 10 UI IM/Brandt-Andrews, HPP >=300 mL+inestabilidad o >=500 mL y sutura grados I–II",
            "preguntaInicial": "Atiendes el parto eutócico de una secundigesta con periné elástico y trazo fetal Categoría I; tras el nacimiento colocas al recién nacido piel con piel y en el alumbramiento observas un sangrado medido en campo calibrado de 340 mL acompañado de pulso materno de 112 lpm y presión arterial de 94/58 mmHg: ¿qué fármaco y vía usas de rutina en el tercer periodo, y esta paciente ya cumple definición actual de hemorragia posparto?",
            "resumen": {
                "intro": "Atender un parto eutócico exige combinar destreza técnica delicada, respeto a la autonomía de la mujer y vigilancia rigurosa del sangrado para prevenir la principal causa evitable de mortalidad materna: la hemorragia posparto. En este tema revisamos la protección perineal basada en evidencia, la episiotomía restrictiva, el pinzamiento tardío del cordón, el manejo activo del alumbramiento con oxitocina segura, el criterio diagnóstico actualizado OMS/FIGO/ICM 2025 y la reparación correcta de los desgarros perineales.",
                "secciones": [
                    {
                        "titulo": "Preparación segura de sala de expulsión y respeto al expulsivo",
                        "rotulos": [
                            "Verificación de equipo dual",
                            "Asepsia suave y privacidad",
                            "Posición materna elegida",
                            "Proscripción de Kristeller",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b2-svg-parto-eutocico",
                            "Secuencia clínica de expulsivo protegido, pinzamiento tardío, manejo activo del tercer periodo, umbral HPP 2025 y reparación perineal.",
                        ),
                        "puntos": [
                            "Antes de iniciar el periodo expulsivo se verifica simultáneamente el equipo materno y neonatal: disponibilidad de campos estériles y bolsa o paño calibrado para cuantificación objetiva de pérdida sanguínea, uterotónicos de primera línea cargados o listos (oxitocina), sutura absorbible sintética, acceso venoso funcional si hay factores de riesgo, y cuna térmica con equipo básico de reanimación neonatal comprobado.",
                            "La preparación perineal requiere lavado suave con antiséptico compatible (como clorhexidina acuosa o solución salina según protocolo hospitalario) evitando soluciones irritantes en mucosas y preservando la intimidad y comunicación continua. No existe beneficio en colocar campos cerrados invasivos innecesarios ni en atar las piernas en estribos forzados cuando no se planea un procedimiento instrumentado o quirúrgico.",
                            "De acuerdo con la OMS 2018 y la NOM-007-SSA2-2016, las mujeres sin analgesia epidural que así lo deseen deben poder adoptar la posición que les resulte más cómoda para pujar (semisentada, lateral, en cuatro apoyos o cuclillas). Estas posturas mejoran los diámetros pélvicos del estrecho inferior, favorecen el aprovechamiento de la gravedad y reducen la sensación de descontrol durante el expulsivo.",
                            "La maniobra de Kristeller —presión fúndica manual aplicada sobre el abdomen materno para acelerar el nacimiento— está terminantemente proscrita por guías nacionales e internacionales. No existe evidencia de beneficio clínico y en cambio multiplica el riesgo de ruptura uterina, desgarros perineales graves, fracturas costales, hematoma hepático, desprendimiento placentario y traumatismo o hipoxia neonatal.",
                        ],
                    },
                    {
                        "titulo": "Protección perineal, episiotomía restrictiva y extracción de hombros",
                        "rotulos": [
                            "Pujo espontáneo y compresas",
                            "Episiotomía solo restrictiva",
                            "Mediolateral a 60 grados",
                            "Desprendimiento de hombros",
                        ],
                        "puntos": [
                            "Durante la coronación cefálica se alienta un pujo espontáneo controlado —incluso respiraciones jadeantes suaves al salir los parietales— para permitir la distensión gradual de la horquilla vulvar. La aplicación de compresas tibias sobre el periné durante el expulsivo reduce significativamente los desgarros de tercer y cuarto grado, complementada con soporte manual suave del periné posterior y control de la deflexión (maniobra de Ritgen modificada).",
                            "La episiotomía rutinaria está contraindicada porque incrementa el sangrado, el dolor posparto, la dispareunia y el riesgo de lesiones del esfínter anal sin proteger el piso pélvico. Solo se considera una episiotomía restrictiva ante indicaciones específicas como sospecha de compromiso fetal agudo que exija abreviar el expulsivo, parto vaginal instrumentado selectivo o riesgo inminente de desgarro grave en cicatriz previa.",
                            "Cuando resulta indispensable realizar una episiotomía, se infiltra previamente anestesia local (lidocaína al 1 o 2 %) y se ejecuta de preferencia la técnica mediolateral partiendo de la horquilla vulvar con un ángulo de 60 grados respecto a la línea media vertical (tras la distensión perineal se aproxima a 45 grados al relajarse el tejido). La episiotomía media aumenta de forma notable el riesgo de extensión hacia el esfínter anal y recto.",
                            "Al salir la cabeza se limpia suavemente la boca solo si hay secreciones abundantes (sin aspiración rutinaria en feto vigoroso) y se palpa el cuello con delicadeza para descartar circular de cordón; si está laxa se desliza sobre la cabeza y si está muy apretada puede pinzarse y cortarse. Luego se espera la restitución espontánea, guiando con tracción axial suave hacia abajo para el hombro anterior y hacia arriba para el posterior.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una primigesta sin analgesia neuroaxial tiene un expulsivo tranquilo, periné tibio bien distensible y trazo fetal Categoría I al momento de coronar. ¿Indicas episiotomía para prevenir un desgarro espontáneo?",
                            "respuesta": "No. La episiotomía rutinaria está contraindicada por la OMS y ACOG porque no previene desgarros graves y aumenta dolor y sangrado. Se mantienen compresas tibias, control suave de la salida cefálica y pujo progresivo para proteger el esfínter anal.",
                        },
                    },
                    {
                        "titulo": "Contacto piel con piel, pinzamiento tardío del cordón y atención neonatal inicial",
                        "rotulos": [
                            "Valoración inicial vigoroso",
                            "Pinzamiento tardío >=60 s",
                            "Apego e inicio de lactancia",
                            "Profilaxis sin interrumpir",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Organización estéril y bioseguridad durante el periodo expulsivo, manejo del cordón umbilical y cuidado inmediato del binomio madre-recién nacido.",
                        ),
                        "puntos": [
                            "Inmediatamente tras la expulsión, todo recién nacido de término que respira o llora con buen tono muscular se coloca sobre el abdomen o tórax desnudo de la madre para secado vigoroso suave, remoción de paños húmedos y cubierta tibia que evite hipotermia. En caso de apnea, boqueo o hipotonía manifiesta no se demora el traslado a la cuna radiante para iniciar los pasos iniciales de reanimación neonatal.",
                            "El pinzamiento tardío del cordón umbilical —esperar al menos 60 segundos e idealmente uno a tres minutos o hasta que deje de latir en el recién nacido vigoroso— permite una transfusión placentaria fisiológica aproximada de 80 a 100 mililitros. Esto eleva la hemoglobina neonatal inicial, duplica las reservas de hierro durante los primeros seis meses y mejora la transición cardiorrespiratoria sin incrementar hemorragia materna.",
                            "El contacto piel con piel ininterrumpido durante la primera hora de vida estabiliza la glucemia, frecuencia cardiaca y temperatura del neonato, reduce el llanto y favorece la colonización por flora materna benéfica. Durante este intervalo el recién nacido suele buscar espontáneamente el pecho materno, permitiendo iniciar la lactancia en la primera hora de oro con mejor tasa de éxito exclusivo a largo plazo.",
                            "Los procedimientos rutinarios como la antropometría, colocación de pulseras de identificación, aplicación de profilaxis oftálmica y vitamina K intramuscular para prevenir enfermedad hemorrágica del recién nacido pueden diferirse de forma segura hasta después de completada la primera hora de contacto piel con piel y la primera toma de pecho, o bien realizarse sobre el tórax materno sin separar al binomio.",
                        ],
                    },
                    {
                        "titulo": "Manejo activo del tercer periodo del parto (alumbramiento activo)",
                        "rotulos": [
                            "Tres pasos del manejo activo",
                            "Oxitocina 10 UI IM segura",
                            "Signos de desprendimiento",
                            "Alternativas uterotónicas",
                        ],
                        "puntos": [
                            "El manejo activo del tercer periodo del parto disminuye en más del 60 % la incidencia de hemorragia posparto por atonía uterina y se integra por tres intervenciones: administración de un uterotónico profiláctico inmediatamente tras el nacimiento del feto (descartando embarazo gemelar no diagnosticado), tracción controlada del cordón con contratracción suprapúbica firme, y vigilancia frecuente del tono uterino cada quince minutos durante las primeras dos horas.",
                            "El fármaco de primera línea es la oxitocina profiláctica: 10 UI por vía intramuscular (o bien en infusión intravenosa diluida y controlada si ya existe acceso venoso permeable). Queda terminantemente prohibido administrar oxitocina en bolo intravenoso rápido sin diluir, ya que induce vasodilatación periférica abrupta, hipotensión grave, taquicardia refleja e isquemia miocárdica en pacientes susceptibles.",
                            "La tracción controlada del cordón (maniobra de Brandt-Andrews) jamás se ejecuta tirando del cordón con el útero flácido o antes de observar signos de desprendimiento placentario (elevación del fondo uterino redondeado y firme, salida súbita de sangre oscura, descenso de la pinza en el cordón y signo de Küstner negativo). Siempre debe acompañarse de contratracción suprapúbica que eleve el útero hacia el ombligo para prevenir la inversión uterina.",
                            "Cuando no se dispone de oxitocina refrigerada o confiable pueden emplearse alternativas recomendadas por la OMS: carbetocina termoestable 100 mcg IM/IV lenta, misoprostol 600 mcg por vía oral o sublingual, o metilergometrina 0.2 mg IM (estrictamente contraindicada en hipertensión arterial, preeclampsia o cardiopatía). El masaje uterino vigoroso profiláctico continuo ya no se recomienda si el útero está bien contraído; sí es clave evaluar su tono periódicamente.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el alumbramiento de una paciente primigesta, el útero aún se palpa blando y no hay descenso placentario, mientras un asistente sugiere tirar con firmeza del cordón umbilical y aplicar 10 UI de oxitocina IV directa en 5 segundos. ¿Qué dos complicaciones graves provocas si sigues esas indicaciones?",
                            "respuesta": "Traccionar con el útero flácido sin contratracción suprapúbica ni signos de desprendimiento provoca inversión uterina aguda con choque neurogénico y hemorragia masiva (o avulsión del cordón). Además, el bolo IV rápido de oxitocina causa hipotensión severa y riesgo de colapso cardiovascular.",
                        },
                    },
                    {
                        "titulo": "Cuantificación objetiva del sangrado y criterio HPP OMS/FIGO/ICM 2025",
                        "rotulos": [
                            "Medición con campos calibrados",
                            "Criterio OMS/FIGO/ICM 2025",
                            "Paquete inicial y 4 T",
                            "Oxitocina terapéutica IV",
                        ],
                        "puntos": [
                            "La estimación visual de la pérdida sanguínea posparto subestima de forma sistemática entre 30 y 50 % del sangrado real, retrasando el reconocimiento de la hemorragia hasta que aparecen signos tardíos de choque. Por ello la norma internacional exige cuantificación objetiva desde el nacimiento empleando bolsas colectoras o campos calibrados graduados y el pesaje sistemático de gasas y compresas húmedas (1 gramo adicional equivale a 1 mililitro).",
                            "Las guías consolidadas OMS/FIGO/ICM 2025 revolucionaron el diagnóstico al sustituir el umbral aislado de 500 mL por un criterio dual más sensible que prioriza la fisiología materna: se diagnostica hemorragia posparto ante una pérdida igual o mayor a 300 mL acompañada de cualquier signo de inestabilidad hemodinámica (pulso >100 lpm, PAS <100 mmHg, PAD <60 mmHg o índice de choque >1), O BIEN igual o mayor a 500 mL en las primeras 24 horas, lo que ocurra primero.",
                            "Una vez activado el criterio diagnóstico se inicia de inmediato el paquete de respuesta temprana buscando simultáneamente la etiología mediante la regla de las 4 T: Tono (atonía uterina, la más frecuente), Trauma (desgarros cervicales/vaginales, hematomas o ruptura), Tejido (retención de restos placentarios) y Trombina (coagulopatía). Además, se canalizan dos accesos venosos gruesos, se solicitan estudios y se activa ácido tranexámico 1 g IV temprano dentro de las primeras tres horas.",
                            "Respecto a la oxitocina terapéutica para hemorragia posparto establecida —a diferencia de la dosis profiláctica única de 10 UI IM—, la pauta canónica consiste en diluir 20 a 40 UI en 1,000 mililitros de solución cristaloide en infusión intravenosa controlada, nunca en bolo intravenoso rápido. En paralelo se vigilan signos vitales, uresis y índice de choque para escalar oportunamente a uterotónicos de segunda línea o taponamiento intrauterino.",
                        ],
                        "ejercicio": {
                            "pregunta": "Diez minutos después del alumbramiento, el campo calibrado marca 350 mL de sangre. La paciente luce pálida, refiere mareo y presenta frecuencia cardiaca de 116 lpm con presión arterial de 92/56 mmHg (índice de choque de 1.26). ¿Cumple diagnóstico de HPP según OMS/FIGO/ICM 2025?",
                            "respuesta": "Sí cumple diagnóstico de hemorragia posparto porque supera los 300 mL medidos objetivamente y presenta inestabilidad hemodinámica clara (taquicardia, hipotensión e índice de choque >1). Debe activarse de inmediato el paquete terapéutico: evaluar 4 T, oxitocina 20–40 UI en 1,000 mL IV en infusión lenta, ácido tranexámico 1 g IV y reanimación dirigida.",
                        },
                    },
                    {
                        "titulo": "Revisión del canal y reparación de desgarros perineales grados I y II",
                        "rotulos": [
                            "Clasificación grados I a IV",
                            "Tacto rectal obligatorio",
                            "Técnica continua absorbible",
                            "Tamizaje y referencia III–IV",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Principios de afrontamiento anatómico, sutura continua absorbible sin tensión y hemostasia cuidada en la reparación de desgarros perineales.",
                        ),
                        "puntos": [
                            "Tras el alumbramiento se inspeccionan la placenta y sus membranas para confirmar integridad y se revisa el canal de parto bajo iluminación adecuada con analgesia suficiente; la revisión manual sistemática de la cavidad uterina está desaconsejada cuando el alumbramiento fue completo y no existe sangrado. Los desgarros perineales se clasifican en grado I (solo mucosa vaginal o piel), grado II (cuerpo perineal y músculos sin esfínter anal), grado III (esfínter anal externo o interno: IIIa, IIIb, IIIc) y grado IV (mucosa rectal).",
                            "En todo parto con desgarro aparente de grado II o mayor, o tras parto instrumentado, es obligatorio realizar un tacto rectal delicado con guante limpio antes de iniciar la reparación para identificar lesiones ocultas en botón de ojal del esfínter anal o de la mucosa rectal. Omitir este paso condiciona fístulas rectovaginales e incontinencia fecal devastadora a largo plazo; ante sospecha de grado III o IV se refiere a quirófano para reparación especializada.",
                            "La reparación de un desgarro grado II utiliza sutura sintética absorbible trenzada de reabsorción rápida (poliglactina 910 rápida 2-0 o 3-0) en técnica continua no cruzada, que causa menos dolor, requiere menos material y ofrece mejor cicatrización que los puntos separados con catgut crómico. Se inicia un centímetro por arriba del ápice vaginal para controlar vasos retraídos, se afronta el músculo perineal (bulbocavernoso y transverso superficial) y se cierra la piel con punto subcuticular.",
                            "Al finalizar la sutura se realiza un segundo tacto rectal para confirmar que ningún punto haya atravesado accidentalmente la mucosa rectal y se comprueba hemostasia y simetría del cuerpo perineal. Si existen dudas sobre la profundidad anatómica, sangrado pulsátil persistente o formación de hematoma vulvovaginal creciente, se detiene el procedimiento ambulatorio y se traslada a sala de operaciones para exploración bajo anestesia regional.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Clasificación de desgarros perineales y conducta quirúrgica inicial",
                    "columnas": ["Grado", "Estructuras comprometidas", "Conducta / técnica de reparación", "Observación crítica"],
                    "filas": [
                        ["Grado I", "Piel perineal y/o mucosa vaginal", "Si no sangra y está afrontado puede no suturarse", "Confirmar ausencia de lesión muscular"],
                        ["Grado II", "Músculos del cuerpo perineal (sin EAE)", "Poliglactina 910 rápida 2-0/3-0 continua no cruzada", "Tacto rectal previo y posterior obligatorio"],
                        ["Grado IIIa / IIIb / IIIc", "Esfínter anal externo (<50 %, >50 %) / interno", "Quirófano por operador entrenado + profilaxis ATB", "Evita incontinencia fecal crónica"],
                        ["Grado IV", "Esfínter anal completo + mucosa rectal", "Quirófano, reparación por planos + ablandadores", "Alto riesgo de fístula si no se reconoce"],
                        ["HPP OMS/FIGO/ICM 2025", "≥300 mL + inestabilidad o ≥500 mL en 24 h", "Paquete HPP, 4 T, oxitocina 20–40 UI/1 L IV, TXA", "Medición objetiva con campos calibrados"],
                    ],
                },
                "banderas_rojas": [
                    "Aplicar presión fúndica manual (maniobra de Kristeller) durante el expulsivo o ejecutar episiotomía de rutina sin indicación clínica.",
                    "Administrar oxitocina en bolo intravenoso rápido sin diluir durante el alumbramiento o el manejo de la hemorragia posparto.",
                    "Traccionar el cordón umbilical sin contratracción suprapúbica ni signos de desprendimiento con el útero flácido (riesgo de inversión uterina).",
                    "Confiar únicamente en estimación visual del sangrado y esperar a 500 mL para actuar en una paciente taquicárdica o hipotensa con ≥300 mL.",
                    "Suturar un desgarro perineal de segundo grado o mayor sin realizar tacto rectal previo y posterior para descartar lesión esfinteriana o rectal.",
                ],
                "perlas": [
                    "Las compresas tibias perineales y la protección manual suave reducen significativamente los desgarros de tercer y cuarto grado.",
                    "Cuando se indica una episiotomía restrictiva, la técnica mediolateral a 60 grados protege mucho mejor al esfínter anal que la media.",
                    "El pinzamiento tardío del cordón (>=60 segundos) duplica reservas de hierro durante seis meses sin aumentar hemorragia materna.",
                    "En el alumbramiento activo la oxitocina profiláctica es 10 UI IM (o infusión IV controlada lenta), nunca en bolo intravenoso rápido.",
                    "OMS/FIGO/ICM 2025 diagnostican HPP con >=300 mL más inestabilidad hemodinámica o >=500 mL en las primeras 24 horas.",
                    "La sutura continua no cruzada con poliglactina 910 rápida produce menos dolor posparto y requiere menos analgesia que los puntos separados.",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al tercer tema del bloque: la atención segura del parto eutócico y el manejo activo del alumbramiento. Aquí se consolidan hábitos que salvan vidas todos los días: proteger el periné sin rutinas dañinas, aplicar oxitocina de forma segura y detectar la hemorragia posparto con los nuevos criterios 2025.",
                "puentes": [
                    "Empecemos preparando la sala de expulsión, garantizando equipo materno-neonatal completo y recordando por qué Kristeller está proscrito.",
                    "Veamos cómo proteger el periné con compresas tibias y cuándo una episiotomía mediolateral restrictiva sí está justificada.",
                    "Revisemos la primera hora de oro: valoración del recién nacido vigoroso, contacto piel con piel y pinzamiento tardío del cordón.",
                    "Pasemos al corazón de la prevención hemorrágica: los tres pasos del alumbramiento activo y el uso seguro de oxitocina 10 unidades intramuscular.",
                    "Actualicemos el criterio diagnóstico de hemorragia posparto OMS/FIGO/ICM 2025 con campos calibrados y el inicio temprano del paquete terapéutico.",
                    "Cerremos con la clasificación de desgarros perineales, el tacto rectal obligatorio y la reparación continua absorbible en grados uno y dos.",
                ],
                "cierre": "Un gran obstetra cuida el detalle fino: protege el periné con paciencia, cuantifica cada mililitro de sangre y actúa con velocidad frente a los primeros signos de hipovolemia.",
            },
            "tarjetas": [
                card("¿Por qué está proscrita la maniobra de Kristeller durante el periodo expulsivo?", "No tiene evidencia de beneficio y eleva el riesgo de ruptura uterina, desgarros perineales graves, desprendimiento placentario, fracturas costales e hipoxia neonatal."),
                card("¿Cuál es el ángulo recomendado y la técnica preferida cuando es indispensable realizar una episiotomía restrictiva?", "Técnica mediolateral partiendo de la horquilla vulvar a 60 grados respecto a la línea media vertical (se aproxima a 45 grados tras relajarse el periné)."),
                card("¿Cuánto tiempo se recomienda esperar para el pinzamiento tardío del cordón umbilical en un recién nacido vigoroso y qué beneficio aporta?", "Al menos 60 segundos (ideal 1 a 3 minutos); aporta ~80–100 mL de sangre placentaria y duplica las reservas de hierro hasta los 6 meses."),
                card("¿Cuáles son los tres componentes del manejo activo del tercer periodo del parto?", "Uterotónico profiláctico inmediato tras el nacimiento, tracción controlada del cordón con contratracción suprapúbica (Brandt-Andrews) y vigilancia periódica del tono uterino."),
                card("¿Qué dosis y vía de oxitocina profiláctica se emplea en el alumbramiento activo y qué error está prohibido?", "10 UI IM (o infusión IV diluida lenta); está prohibido el bolo IV rápido por riesgo de hipotensión grave e isquemia miocárdica."),
                card("¿Qué complicación catastrófica ocurre si se tracciona el cordón umbilical con el útero flácido y sin contratracción suprapúbica?", "Inversión uterina aguda acompañada de hemorragia masiva y choque neurogénico."),
                card("¿Cuál es la definición diagnóstica actualizada de hemorragia posparto según OMS/FIGO/ICM 2025?", "Pérdida objetiva >=300 mL con cualquier signo de inestabilidad hemodinámica (FC >100, PAS <100, PAD <60 o índice de choque >1), O BIEN >=500 mL en las primeras 24 horas."),
                card("¿Qué dosis de oxitocina intravenosa corresponde al tratamiento de la hemorragia posparto establecida?", "20 a 40 UI diluidas en 1,000 mL de solución cristaloide en infusión IV controlada (nunca en bolo IV rápido), junto con ácido tranexámico 1 g IV temprano."),
                card("¿Qué significan las 4 T en la búsqueda etiológica de la hemorragia posparto?", "Tono (atonía uterina), Trauma (desgarros o hematomas), Tejido (retención de restos placentarios) y Trombina (coagulopatía)."),
                card("¿Qué diferencia anatómica separa un desgarro perineal de grado II de uno de grado III?", "El grado II lesiona músculos del cuerpo perineal respetando el esfínter anal; el grado III compromete parcial o totalmente el esfínter anal externo o interno."),
                card("¿Por qué es obligatorio realizar tacto rectal antes y después de suturar un desgarro perineal >=grado II?", "Antes, para detectar lesiones ocultas del esfínter o mucosa rectal; después, para asegurar que ningún punto atravesó accidentalmente la mucosa rectal."),
                card("¿Qué material y técnica de sutura ofrecen mejor resultado al reparar un desgarro grado II?", "Poliglactina 910 de absorción rápida (2-0 o 3-0) en sutura continua no cruzada, que reduce dolor posparto y riesgo de dehiscencia."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Atiendes a una paciente en expulsivo que solicita pujar semisentada y cuenta con periné intacto y trazo fetal normal. ¿Cuál es la conducta basada en evidencia?",
                    [
                        ("Forzar posición de litotomía estricta y realizar episiotomía media preventiva", False, "La posición forzada y la episiotomía media rutinaria aumentan lesiones del esfínter anal sin beneficio."),
                        ("Respetar su posición elegida, aplicar compresas tibias perineales y realizar protección manual suave sin episiotomía", True, "Exacto: sigue las recomendaciones de OMS 2018 y NOM-007 para reducir desgarros graves y mejorar la experiencia del parto."),
                        ("Pedir al asistente presión fúndica con el antebrazo para acortar el expulsivo", False, "La maniobra de Kristeller está absolutamente proscrita por riesgo de ruptura uterina y daño fetal."),
                        ("Administrar 20 UI de oxitocina en bolo IV antes de la salida de los hombros", False, "Es sumamente peligroso: precipita retención fetal, hipotensión e isquemia."),
                    ],
                ),
                preg(
                    2,
                    "Nace un recién nacido de término vigoroso, con buen tono y llanto vigoroso. ¿Qué conducta inicial en el primer minuto maximiza su salud hematológica y térmica?",
                    [
                        ("Pinzar y cortar el cordón en menos de 10 segundos y separarlo para pesarlo en otra sala", False, "El pinzamiento inmediato priva al neonato de transfusión placentaria benéfica e interrumpe el apego."),
                        ("Colocarlo piel con piel sobre la madre secándolo y realizar pinzamiento tardío del cordón (>=60 s)", True, "Correcto: favorece la transición cardiorrespiratoria, duplica reservas de hierro a los 6 meses y consolida la lactancia temprana."),
                        ("Aspirar profundamente tráquea y estómago con sonda antes de secarlo", False, "La aspiración profunda rutinaria en un RN vigoroso puede causar bradicardia vagal y lesión mucosa."),
                        ("Diferir el secado durante diez minutos hasta que salga la placenta", False, "Dejar al RN mojado produce hipotermia grave rápidamente."),
                    ],
                ),
                preg(
                    3,
                    "Para prevenir atonía uterina durante el manejo activo del tercer periodo en una mujer con parto eutócico y presión normal, ¿cuál esquema de oxitocina es correcto?",
                    [
                        ("10 UI de oxitocina en bolo intravenoso directo en 3 segundos", False, "Prohibido: el bolo rápido ocasiona hipotensión arterial severa, taquicardia e isquemia coronaria."),
                        ("10 UI de oxitocina por vía intramuscular (o infusión IV controlada diluida) tras nacer el feto", True, "Exacto: constituye el estándar profiláctico de primera línea recomendado por la OMS y FIGO."),
                        ("Ergometrina 0.2 mg IM combinada con bolo rápido de oxitocina en todas las pacientes", False, "La combinación rutinaria incrementa náusea e hipertensión sin necesidad en bajo riesgo."),
                        ("No administrar uterotónico salvo que supere 1,000 mL de pérdida sanguínea", False, "Omitir la profilaxis más que duplica la incidencia de hemorragia posparto."),
                    ],
                ),
                preg(
                    4,
                    "Una paciente con preeclampsia leve requiere uterotónico profiláctico en el alumbramiento y se encuentra temporalmente sin oxitocina refrigerada. ¿Qué fármaco está estrictamente CONTRAINDICADO?",
                    [
                        ("Carbetocina termoestable 100 mcg intramuscular", False, "Es una alternativa segura y termoestable sin efecto hipertensivo grave."),
                        ("Misoprostol 600 mcg por vía oral", False, "Es una opción de segunda línea aceptable en hipertensión cuando faltan inyectables."),
                        ("Metilergometrina (ergometrina) 0.2 mg intramuscular", True, "Correcto: los alcaloides del cornezuelo de centeno provocan vasoconstricción grave y crisis hipertensiva/EVC en preeclampsia."),
                        ("Tracción controlada del cordón únicamente tras confirmar desprendimiento", False, "Sigue siendo parte del manejo activo mientras el útero esté firme."),
                    ],
                ),
                preg(
                    5,
                    "Quince minutos posparto el campo calibrado recolecta 320 mL de sangre. La paciente tiene pulso de 108 lpm, TA 96/58 mmHg y frialdad distal. Según las guías consolidadas OMS/FIGO/ICM 2025, ¿cuál es el diagnóstico?",
                    [
                        ("Sangrado normal; esperar hasta 500 mL antes de iniciar tratamiento", False, "Con signos de inestabilidad hemodinámica el umbral 2025 desciende a >=300 mL."),
                        ("Hemorragia posparto confirmada (>=300 mL con inestabilidad hemodinámica); activar paquete terapéutico inmediato", True, "Exacto: OMS/FIGO/ICM 2025 definen HPP como >=300 mL con inestabilidad o >=500 mL en 24 h para actuar antes del choque."),
                        ("Solo deshidratación materna leve que se maneja con líquidos orales", False, "Minimizar taquicardia e hipotensión con sangrado activo retrasa el rescate vital."),
                        ("Se espera automáticamente hasta superar 1,000 mL como en cesárea antigua", False, "Ese corte no aplica a parto vaginal ni al criterio fisiológico 2025."),
                    ],
                ),
                preg(
                    6,
                    "En una mujer con atonía uterina confirmada tras HPP establecida, ¿cómo se administra correctamente la oxitocina terapéutica IV?",
                    [
                        ("20 a 40 UI diluidas en 1,000 mL de cristaloide en infusión IV controlada", True, "Correcto: permite efecto uterotónico sostenido evitando el colapso hemodinámico de los bolos rápidos."),
                        ("40 UI puras en bolo intravenoso directo en 10 segundos", False, "Puede precipitar hipotensión extrema, arritmia y paro cardiaco."),
                        ("Únicamente 2 UI subcutáneas una sola vez", False, "No alcanza dosis terapéutica ni rapidez necesaria en atonía aguda."),
                        ("Sustituir líquidos IV por sedación profunda sin masaje uterino", False, "Omitir reanimación y compresión/uterotónicos agrava la hemorragia."),
                    ],
                ),
                preg(
                    7,
                    "Tras un parto con desgarro perineal que involucra el músculo bulbocavernoso sin lesionar visualmente el esfínter anal, ¿qué paso diagnóstico es indispensable ANTES de comenzar a suturar?",
                    [
                        ("Aplicar antibiótico profiláctico de amplio espectro durante diez días", False, "No está indicado de rutina en grados I–II (sí en grados III–IV)."),
                        ("Realizar tacto rectal suave para descartar lesión oculta del esfínter anal o mucosa rectal", True, "Exacto: las lesiones en botón de ojal pasan inadvertidas si no se palpa el anillo esfinteriano y la pared anterior del recto."),
                        ("Suturar de inmediato con catgut crómico usando puntos separados muy tensos", False, "Catgut crómico y puntos tensos incrementan dolor e infección frente a sutura continua absorbible sintética."),
                        ("Indicar legrado uterino instrumentado profiláctico", False, "La revisión instrumental rutinaria no corresponde a un desgarro grado II."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál hallazgo al alumbrar indica desprendimiento placentario y permite ejecutar tracción controlada del cordón con contratracción suprapúbica?",
                    [
                        ("Útero blando y ancho a la altura de los rebordes costales sin sangrado", False, "Indica atonía y placenta aún adherida; traccionar provoca inversión uterina."),
                        ("Falta de descenso de la pinza en el cordón al elevar el útero hacia arriba (Küstner positivo)", False, "Si el cordón asciende con el útero, la placenta sigue adherida."),
                        ("Ausencia absoluta de cualquier sangre durante toda la observación", False, "Habitualmente aparece un chorro súbito oscuro al formarse el hematoma retroplacentario."),
                        ("Útero globular y firme, descenso espontáneo del cordón y chorro de sangre oscura con signo de Küstner negativo", True, "Correcto: los signos clásicos confirman desprendimiento y permiten maniobra segura de Brandt-Andrews."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Parto eutócico con detección precoz de HPP 2025 y reparación grado II",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes el parto espontáneo de una primigesta sin complicaciones. El neonato nace vigoroso con llanto fuerte y buen tono. Ya colocaste al bebé piel con piel. ¿Cuál es tu acción inmediata para prevenir hemorragia y favorecer la transición neonatal?",
                        "opciones": [
                            {"t": "Pinzar inmediatamente el cordón en 5 segundos y aplicar 10 UI de oxitocina en bolo IV rápido", "ok": False, "ir": "n1", "fb": "Doble error: quita el beneficio del pinzamiento tardío y expone a hipotensión grave por bolo rápido."},
                            {"t": "Pinzamiento tardío (>=60 s), oxitocina 10 UI IM (o infusión IV diluida lenta) y vigilancia del desprendimiento placentario con campo calibrado", "ok": True, "ir": "n2", "fb": "Excelente ejecución de la norma internacional y manejo activo seguro."},
                            {"t": "Hacer tracción fuerte del cordón mientras el útero aún está flácido", "ok": False, "ir": "n1", "fb": "Peligro de inversión uterina aguda."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras el alumbramiento completo, la bolsa calibrada marca 340 mL, pero la paciente refiere mareo y el monitor muestra FC 114 lpm y TA 90/56 mmHg. Al palpar el abdomen notas un útero blando subinvolucionado. ¿Qué activas?",
                        "opciones": [
                            {"t": "Observar una hora porque todavía no llega a 500 mL", "ok": False, "ir": "n2", "fb": "Según OMS/FIGO/ICM 2025, >=300 mL con inestabilidad hemodinámica YA es hemorragia posparto."},
                            {"t": "Activar paquete HPP por criterio OMS/FIGO/ICM 2025: masaje uterino bimanual, oxitocina 20–40 UI en 1,000 mL IV en infusión lenta, ácido tranexámico 1 g IV y revisión de 4 T", "ok": True, "ir": "n3", "fb": "Rescate oportuno perfecto: evita evolución a choque hipovolémico severo."},
                            {"t": "Aplicar metilergometrina a toda paciente aunque no hayas revisado su TA previa", "ok": False, "ir": "n2", "fb": "Siempre se revisa primero la ausencia de hipertensión antes de elegir ergometrina; la primera línea es oxitocina en infusión IV."},
                        ],
                    },
                    "n3": {
                        "texto": "El útero recupera tono firme y cede el sangrado. Revisas el periné y observas un desgarro del músculo bulbocavernoso sin afección evidente de esfínter anal. ¿Cómo aseguras una reparación de excelencia?",
                        "opciones": [
                            {"t": "Tacto rectal previo, reparación continua no cruzada con poliglactina 910 rápida 2-0/3-0 y tacto rectal final de control", "ok": True, "ir": "fin", "fb": "Reparación anatómica impecable que previene lesiones ocultas del esfínter y fístulas rectovaginales."},
                            {"t": "Cerrar la piel con puntos separados de nailon omitiendo el músculo y el tacto rectal", "ok": False, "ir": "n3", "fb": "Dejar espacio muerto muscular favorece hematomas y dehiscencia, y omitir tacto arriesga pasar por alto un grado III."},
                            {"t": "Dejar sin suturar todo desgarro grado II sangrante", "ok": False, "ir": "n3", "fb": "Los desgarros musculares requieren reconstrucción anatómica y hemostasia."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Dominaste el parto eutócico seguro: expulsivo respetuoso sin Kristeller, pinzamiento tardío, oxitocina 10 UI IM, criterio HPP OMS/FIGO/ICM 2025 y reparación grado II con tacto rectal.",
                    },
                },
            },
            "guias": [
                {"nombre": "WHO, FIGO, ICM — Consolidated Guidelines for Prevention, Diagnosis and Treatment of Postpartum Haemorrhage", "anio": 2025, "url": "https://iris.who.int/server/api/core/bitstreams/fc8950ba-375e-4c63-a3e3-988b31c3c1ea/content"},
                {"nombre": "The Lancet — WHO Individual Participant Data Meta-analysis on Postpartum Bleeding Markers", "anio": 2025, "url": "https://doi.org/10.1016/S0140-6736(25)01639-3"},
                {"nombre": "ACOG — Practice Bulletin No. 198: Prevention and Management of Obstetric Lacerations at Vaginal Delivery", "anio": 2018, "url": "https://doi.org/10.1097/AOG.0000000000002841"},
                {"nombre": "WHO — Recommendations: Intrapartum Care for a Positive Childbirth Experience", "anio": 2018, "url": "https://www.who.int/publications/i/item/9789241550215"},
                {"nombre": "NOM-007-SSA2-2016 — Atención de la mujer durante el embarazo, parto y puerperio, y de la persona recién nacida (DOF)", "anio": 2016, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5432289&fecha=07/04/2016"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b2-monitoreo-fetal-ctg",
            "numero": 4,
            "anio": "R1",
            "bloque": 2,
            "titulo": "Monitoreo fetal intraparto (cardiotocografía)",
            "subtitulo": "Auscultación intermitente vs. CTG continua, nomenclatura NICHD/ACOG (basal 110–160, variabilidad 6–25, aceleraciones 15×15 y 10×10), desaceleraciones tempranas/variables/tardías, Categorías I–III y reanimación intrauterina",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Basal 110–160 lpm, variabilidad moderada 6–25, aceleraciones, desaceleraciones tempranas/variables/tardías/prolongadas, Categorías NICHD I/II/III y reanimación intrauterina",
            "preguntaInicial": "Atiendes a una nulípara de 39 semanas en conducción con oxitocina y 7 cm de dilatación; en los últimos 20 minutos observas FCF basal de 135 lpm, variabilidad AUSENTE y desaceleraciones graduales simétricas cuyo nadir ocurre 20 segundos después del pico de seis contracciones en diez minutos: ¿qué categoría NICHD asignas, qué fisiopatología explica el trazo y qué haces en los próximos minutos?",
            "resumen": {
                "intro": "La cardiotocografía (CTG) intraparto nació para detectar de forma precoz la hipoxemia fetal evolutiva antes de que aparezca lesión cerebral irreversible por acidemia metabólica. Sin embargo, su valor predictivo positivo es limitado cuando se interpreta sin rigor terminológico. Por ello el residente de Ginecología y Obstetricia debe dominar la nomenclatura estandarizada NICHD/ACOG/FIGO, distinguir trazos reactivos normales de patrones anormales y ejecutar reanimación intrauterina dirigida en lugar de cesáreas reflejas o retrasos peligrosos.",
                "secciones": [
                    {
                        "titulo": "Auscultación intermitente frente a CTG continua y lectura sistemática",
                        "rotulos": [
                            "Bajo riesgo: auscultación",
                            "Indicaciones de CTG continua",
                            "Velocidad y papel calibrado",
                            "Cinco elementos de lectura",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b2-svg-monitoreo-ctg",
                            "Esquema de nomenclatura NICHD/ACOG: basal, variabilidad, tipos de desaceleraciones, categorías I–III y maniobras de reanimación intrauterina.",
                        ),
                        "puntos": [
                            "En embarazos de bajo riesgo sin factores complicantes, tanto la OMS como ACOG respaldan la auscultación intermitente estructurada con Doppler portátil o estetoscopio de Pinard (cada 15 a 30 minutos en el primer periodo y cada 5 minutos en el expulsivo, contando al menos 60 segundos tras una contracción). Comparada con la CTG continua en bajo riesgo, la auscultación intermitente ofrece resultados neonatales comparables con menos cesáreas y partos instrumentados.",
                            "La monitorización electrónica continua está indicada ante cualquier factor de riesgo materno, fetal o intraparto: inducción o conducción con oxitocina, preeclampsia o hipertensión crónica, hemorragia vaginal, sospecha de restricción del crecimiento fetal, oligohidramnios, meconio espeso, fiebre materna, embarazo múltiple, cesárea previa en prueba de parto, prematuridad o analgesia neuroaxial en fase de ajuste.",
                            "Antes de interpretar un registro conviene verificar la velocidad del papel para evitar errores visuales graves: en México y Estados Unidos el estándar es de 3 centímetros por minuto (donde cada cuadro pequeño horizontal equivale a 10 segundos y cada cuadro grande de 3 cm a 1 minuto), mientras que Europa utiliza 1 cm/min. También debe confirmarse que el transductor capte realmente la frecuencia fetal y no el pulso materno (colocar pulsioxímetro materno en caso de duda).",
                            "Toda lectura estructurada sigue invariablemente cinco pasos secuenciales dentro de la nota médica: primero las contracciones uterinas (frecuencia en 10 minutos y presencia de taquisistolia), segundo la línea basal de frecuencia cardiaca fetal, tercero la variabilidad basal, cuarto la presencia o ausencia de aceleraciones y quinto la presencia, tipo y recurrencia de desaceleraciones para asignar finalmente una categoría NICHD.",
                        ],
                    },
                    {
                        "titulo": "Línea basal, dinámica uterina (taquisistolia) y variabilidad fetal",
                        "rotulos": [
                            "Basal normal 110–160 lpm",
                            "Taquicardia y bradicardia",
                            "Cuatro rangos de variabilidad",
                            "Taquisistolia >=6 en 10 min",
                        ],
                        "puntos": [
                            "La línea basal corresponde al promedio aproximado (redondeado a incrementos de 5 lpm) durante un segmento de diez minutos, excluyendo aceleraciones, desaceleraciones y periodos de variabilidad marcada; requiere al menos dos minutos de trazo interpretable. El rango normal se ubica entre 110 y 160 lpm. Una modificación sostenida del nivel previo debe durar diez minutos o más para considerarse cambio de línea basal.",
                            "La bradicardia basal (<110 lpm durante >=10 minutos) obliga a descartar inmediatamente causas agudas como prolapso de cordón, desprendimiento placentario, ruptura uterina, hipotensión materna grave, taquisistolia o hipoxemia avanzada; rara vez traduce bloqueo cardiaco congénito. La taquicardia (>160 lpm durante >=10 minutos) suele reflejar fiebre o corioamnionitis, deshidratación materna, fármacos betaagonistas, hipertiroidismo o fase temprana de estrés hipóxico fetal.",
                            "La variabilidad basal —fluctuación irregular en amplitud y frecuencia del trazo— es el indicador más fiel de la integridad autonómica y oxigenación del sistema nervioso central fetal. Se clasifica en cuatro niveles: ausente (amplitud indetectable), mínima (<=5 lpm), moderada (6 a 25 lpm) y marcada (>25 lpm). La variabilidad moderada predice con excelente certeza ausencia de acidemia metabólica en ese momento.",
                            "La actividad uterina normal oscila hasta cinco contracciones en diez minutos promediadas en una ventana de treinta minutos. La presencia de más de cinco contracciones en diez minutos define taquisistolia —término que reemplaza al ambiguo «hiperestimulación»— y siempre debe reportarse indicando si se acompaña o no de desaceleraciones fetales, pues acorta la reperfusión intervellosa y desencadena hipoxemia si persiste.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el trabajo de parto de una paciente con temperatura de 38.7 °C y dolor uterino difuso, el trazo muestra basal de 174 lpm, variabilidad moderada y ausencia de desaceleraciones. ¿Cómo clasificas y qué sospechas?",
                            "respuesta": "Se clasifica como Categoría II por taquicardia fetal (>160 lpm durante >=10 min) con variabilidad moderada conservada. La variabilidad moderada tranquiliza respecto a acidemia aguda inmediata, pero la fiebre materna más taquicardia fetal obligan a sospechar corioamnionitis (infección intraamniótica) e iniciar evaluación y tratamiento antibiótico/antitérmico urgente.",
                        },
                    },
                    {
                        "titulo": "Aceleraciones, estimulación fetal y patrón sinusoidal verdadero",
                        "rotulos": [
                            "Regla 15×15 y 10×10",
                            "Aceleraciones prolongadas",
                            "Estímulo cefálico digital",
                            "Patrón sinusoidal verdadero",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-ecg-lab",
                            "Análisis riguroso de morfología de ondas, línea basal, variabilidad e interpretación fisiológica de trazados continuos en vigilancia clínica.",
                        ),
                        "puntos": [
                            "Las aceleraciones son ascensos abruptos (menos de 30 segundos del inicio al pico) de la frecuencia cardiaca fetal por encima de la basal. A partir de las 32 semanas de gestación deben alcanzar un pico mayor o igual a 15 lpm durante al menos 15 segundos y menos de 2 minutos (regla 15×15). Antes de las 32 semanas basta un ascenso de 10 lpm durante 10 segundos (regla 10×10).",
                            "Cuando una aceleración dura entre dos y diez minutos se cataloga como aceleración prolongada; si permanece diez minutos o más ya constituye un cambio de línea basal. La presencia de aceleraciones espontáneas o inducidas —al igual que la variabilidad moderada— demuestra un sistema nervioso fetal bien oxigenado y excluye casi por completo la acidemia metabólica en el momento del registro.",
                            "En un feto con variabilidad mínima sin desaceleraciones graves (por ejemplo, sospecha de sueño fetal fisiológico, que dura típicamente 20 a 40 minutos), puede efectuarse estimulación vibroacústica o estimulación digital suave del cuero cabelludo durante un tacto vaginal (nunca durante una desaceleración activa). Si induce una aceleración, el pH fetal suele ser mayor a 7.20 y se evita una intervención innecesaria.",
                            "El patrón sinusoidal verdadero es un hallazgo infrecuente pero crítico definido por una onda regular, lisa y ondulante de amplitud entre 5 y 15 lpm y frecuencia de 3 a 5 ciclos por minuto durante al menos 20 minutos, con ausencia de variabilidad superpuesta. Se asocia clásicamente a anemia fetal severa (aloinmunización Rh, parvovirus B19, hemorragia fetomaterna o vasa previa) e indica resolución expedita.",
                        ],
                    },
                    {
                        "titulo": "Fisiopatología y morfología de las desaceleraciones intraparto",
                        "rotulos": [
                            "Tempranas: compresión cefálica",
                            "Variables: cordón umbilical",
                            "Tardías: uteroplacentaria",
                            "Prolongadas y recurrencia",
                        ],
                        "puntos": [
                            "Las desaceleraciones tempranas muestran descenso y recuperación graduales (tiempo desde el inicio hasta el nadir igual o mayor a 30 segundos) y son imágenes especulares simétricas de la contracción uterina: su inicio, nadir y final coinciden respectivamente con el inicio, pico y término de la contracción. Reflejan compresión cefálica fetal con reflejo vagal fisiológico y se consideran benignas.",
                            "Las desaceleraciones variables tienen inicio abrupto (menos de 30 segundos del inicio al nadir), caída de al menos 15 lpm que dura entre 15 segundos y menos de 2 minutos, y morfología cambiante en V, U o W que no guarda relación temporal fija con las contracciones. Ocurren por compresión intermitente del cordón umbilical (oligohidramnios, circular o nudo); suelen preocupar cuando se vuelven profundas, repetitivas o pierden variabilidad.",
                            "Las desaceleraciones tardías presentan descenso gradual simétrico (igual o mayor a 30 segundos hasta el nadir), pero están retrasadas respecto a la contracción: su inicio, nadir y recuperación ocurren después del inicio, pico y final de la contracción uterina. Traducen insuficiencia uteroplacentaria con hipoxemia transitoria en el pico de presión intrauterina; si se asocian a variabilidad ausente reflejan alto riesgo de acidemia metabólica.",
                            "Se define desaceleración prolongada como cualquier descenso mayor o igual a 15 lpm que dura entre dos y diez minutos (si dura diez minutos o más se convierte en cambio de línea basal). Además, cualquier desaceleración temprana, variable o tardía se denomina recurrente cuando aparece en el 50 % o más de las contracciones uterinas durante una ventana de veinte minutos, aumentando su peso clínico.",
                        ],
                        "ejercicio": {
                            "pregunta": "En un trazo a 3 cm/min observas caídas de 40 lpm que tardan 10 segundos en llegar al nadir, duran 45 segundos y varían de forma entre una contracción y la siguiente en una paciente con oligohidramnios. ¿Qué tipo son y qué causa sospechas?",
                            "respuesta": "Son desaceleraciones variables (inicio abrupto <30 s, caída >=15 lpm, duración 15 s a <2 min y morfología variable sin sincronía constante). Su mecanismo fisiopatológico es la compresión del cordón umbilical, favorecida aquí por el oligohidramnios.",
                        },
                    },
                    {
                        "titulo": "Sistema NICHD de tres categorías (I, II y III) y toma de decisiones",
                        "rotulos": [
                            "Categoría I: trazo normal",
                            "Categoría II: indeterminada",
                            "Categoría III: trazo anormal",
                            "Evolución y contexto clínico",
                        ],
                        "puntos": [
                            "La Categoría I (normal) exige simultáneamente cinco criterios: línea basal entre 110 y 160 lpm, variabilidad moderada (6 a 25 lpm), ausencia de desaceleraciones tardías o variables, presencia o ausencia de desaceleraciones tempranas, y presencia o ausencia de aceleraciones. Este trazo predice de manera robusta un equilibrio ácido-base fetal normal y permite continuar con manejo obstétrico habitual sin intervenciones adicionales.",
                            "La Categoría II (indeterminada) agrupa cualquier registro que no cumple íntegramente Categoría I ni Categoría III: abarca bradicardia sin variabilidad ausente, taquicardia, variabilidad mínima, variabilidad marcada, variabilidad ausente sin desaceleraciones recurrentes, ausencia de aceleraciones tras estímulo, desaceleraciones variables o tardías recurrentes con variabilidad moderada o mínima, y desaceleraciones prolongadas. Exige vigilancia estrecha, búsqueda de causa y reevaluación continua.",
                            "La Categoría III (anormal) predice riesgo elevado de acidemia metabólica fetal en ese momento e incluye únicamente dos escenarios: 1) variabilidad basal AUSENTE acompañada de desaceleraciones tardías recurrentes, O desaceleraciones variables recurrentes, O bradicardia sostenida; o 2) un patrón sinusoidal verdadero. Esta categoría amerita evaluación médica inmediata, maniobras simultáneas de resucitación intrauterina y preparación para interrupción expedita del embarazo.",
                            "El juicio clínico real exige valorar la trayectoria en el tiempo (por ejemplo, un trazo Categoría II con variabilidad moderada conservada tolera observación y medidas correctivas, mientras que la pérdida progresiva de variabilidad sugiere descompensación inminente), además de integrar el contexto obstétrico: dilatación alcanzada, velocidad de progreso, fiebre materna, sangrado o meconio. La variabilidad moderada sigue siendo el mejor freno contra cesáreas precipitadas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 40 semanas en 5 cm con oxitocina muestra FCF basal de 130 lpm, variabilidad AUSENTE y desaceleraciones tardías en el 70 % de las contracciones durante 20 minutos. ¿Qué categoría asignas y qué acción exige?",
                            "respuesta": "Categoría III (anormal): variabilidad ausente más desaceleraciones tardías recurrentes. Exige acción inmediata: suspender oxitocina, colocar en decúbito lateral, hidratar si hipotensión, tacto vaginal para descartar prolapso/sangrado y preparar nacimiento expedito (cesárea o instrumentado si está en condiciones) mientras se realizan maniobras de resucitación.",
                        },
                    },
                    {
                        "titulo": "Reanimación intrauterina dirigida y rescate obstétrico oportuno",
                        "rotulos": [
                            "Posición lateral y cordón",
                            "Suspender oxitocina/tocolisis",
                            "Líquidos IV si hipotensión",
                            "Evitar hiperoxia rutinaria",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-obstetricia-preeclampsia-hellp",
                            "Integración del monitoreo materno-fetal intraparto para priorizar resucitación intrauterina dirigida, estabilidad hemodinámica y decisión oportuna de resolución.",
                        ),
                        "puntos": [
                            "Ante un trazo Categoría II persistente con desaceleraciones recurrentes o una Categoría III mientras se prepara el parto, la reanimación intrauterina actúa directamente sobre la fisiopatología. El primer paso es cambiar a la paciente a decúbito lateral izquierdo o derecho (o incluso posición genupectoral si persisten variables severas) para aliviar la compresión aortocava y descomprimir el cordón umbilical.",
                            "Si se está administrando oxitocina debe reducirse o suspenderse temporalmente, especialmente si existe taquisistolia (>5 contracciones en 10 minutos). Cuando la taquisistolia con desaceleraciones persiste pese a suspender la infusión, puede considerarse un tocolítico agudo de rescate —como terbutalina 0.25 mg subcutánea— para restablecer rápidamente la perfusión placentaria entre contracciones.",
                            "Resulta obligatorio realizar un tacto vaginal inmediato para descartar prolapso de cordón umbilical (emergencia extrema que exige elevación manual de la presentación y cesárea inmediata), dilatación completa que permita un expulsivo rápido o signos de desprendimiento placentario/ruptura uterina. En paralelo, si se documenta hipotensión materna (frecuente tras analgesia epidural), se administra un bolo de 500 a 1,000 mL de cristaloide balanceado intravenoso.",
                            "Respecto al oxígeno suplementario materno, la evidencia contemporánea de ensayos aleatorizados y recomendaciones actualizadas cuestiona su administración rutinaria con mascarilla a alto flujo en mujeres normoxémicas (saturación >=95 %), ya que no mejora el pH de cordón ni los desenlaces neonatales y puede inducir estrés oxidativo. Se reserva el oxígeno exclusivamente para pacientes con hipoxemia materna demostrada o dificultad respiratoria.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Clasificación NICHD/ACOG de tres categorías para CTG intraparto",
                    "columnas": ["Categoría", "Criterios obligatorios", "Interpretación ácido-base", "Conducta inmediata"],
                    "filas": [
                        ["Categoría I (normal)", "Basal 110–160 + var. moderada + sin variables ni tardías", "Muy predictiva de pH normal", "Manejo habitual y vigilancia continua"],
                        ["Categoría II (indeterminada)", "Todo trazo que no cumple criterios de I ni III", "No predice acidemia por sí sola", "Buscar causa, resucitación dirigida y reevaluar"],
                        ["Categoría III (anormal)", "Var. AUSENTE + (tardías/var. recurrentes o bradicardia) o sinusoidal", "Alto riesgo de acidemia metabólica", "Resucitación inmediata y parto expedito"],
                        ["Aceleraciones 15×15 / 10×10", "≥15 lpm × ≥15 s (≥32 sdg) · ≥10 × ≥10 (<32 sdg)", "Excluye casi toda acidemia aguda", "Dato tranquilizador mayor"],
                        ["Taquisistolia", ">5 contracciones en 10 min (media 30 min)", "Reduce oxigenación intervellosa", "Reducir/suspender oxitocina ± tocolisis"],
                    ],
                },
                "banderas_rojas": [
                    "Confundir la frecuencia cardiaca materna con la fetal ante un registro inesperado y omitir el uso de pulsioxímetro materno para diferenciarlas.",
                    "Mantener infusión activa de oxitocina en presencia de taquisistolia acompañada de desaceleraciones variables o tardías recurrentes.",
                    "Catalogar como Categoría III un trazo con desaceleraciones tardías pero variabilidad moderada conservada (en realidad es Categoría II) o ignorar variabilidad ausente.",
                    "Omitir el tacto vaginal inmediato ante una desaceleración prolongada o bradicardia súbita (riesgo de pasar por alto un prolapso de cordón).",
                    "Administrar oxígeno suplementario a alto flujo de rutina en mujeres normoxémicas confiando en que sustituye suspender oxitocina o corregir hipotensión.",
                ],
                "perlas": [
                    "En bajo riesgo obstétrico la auscultación intermitente ofrece seguridad neonatal equivalente a la CTG continua con menos cesáreas innecesarias.",
                    "La variabilidad moderada (6 a 25 lpm) es el predictor más confiable de ausencia de acidemia metabólica fetal en ese instante.",
                    "Las aceleraciones exigen 15×15 a partir de las 32 semanas y 10×10 antes de las 32 semanas de gestación.",
                    "Diferencia clave por tiempo al nadir: abrupta (<30 s) suele ser variable por cordón; gradual retrasada (>=30 s) es tardía por placenta.",
                    "Categoría III equivale únicamente a variabilidad AUSENTE con tardías/variables recurrentes o bradicardia, o bien patrón sinusoidal verdadero.",
                    "Ante taquisistolia con desaceleraciones, suspender oxitocina y reposicionar en decúbito lateral logra la mayor recuperación placentaria inmediata.",
                ],
            },
            "guion": {
                "entrada": "En este cuarto tema dominamos el idioma universal de la sala de labor: la cardiotocografía intraparto. Repasaremos cuándo basta la auscultación intermitente, los cinco elementos NICHD, los cuatro tipos de desaceleraciones y la conducta precisa ante Categorías uno, dos y tres.",
                "puentes": [
                    "Comencemos distinguiendo cuándo se indica auscultación intermitente frente a CTG continua y cómo evitar leer a velocidad incorrecta o confundir pulso materno.",
                    "Revisemos la línea basal de 110 a 160, el concepto de taquisistolia y por qué la variabilidad moderada es nuestro mejor indicador de bienestar.",
                    "Analicemos las aceleraciones 15 por 15 y 10 por 10, la utilidad del estímulo cefálico y el riesgo del patrón sinusoidal verdadero.",
                    "Comparemos con precisión visual y fisiopatológica las desaceleraciones tempranas, variables, tardías y prolongadas.",
                    "Apliquemos ahora el sistema NICHD de tres categorías para separar la normalidad de la emergencia real de Categoría tres.",
                    "Cerremos con las maniobras de reanimación intrauterina dirigidas a la causa y por qué ya no se indica oxígeno rutinario en mujeres normoxémicas.",
                ],
                "cierre": "Interpretar una CTG es razonar fisiología en tiempo real: evalúa variabilidad antes que nada, corrige taquisistolia e hipotensión y actúa sin demora cuando aparece Categoría tres.",
            },
            "tarjetas": [
                card("¿Con qué frecuencia se realiza la auscultación intermitente en una paciente de bajo riesgo según ACOG/OMS?", "Cada 15 a 30 minutos durante el primer periodo y cada 5 minutos en el segundo periodo (expulsivo), auscultando al menos 60 segundos tras una contracción."),
                card("¿Cuál es la velocidad estándar del papel de cardiotocografía en México y Estados Unidos frente a Europa?", "3 cm/min en México y Estados Unidos (1 cuadro pequeño = 10 segundos; 1 cm = 20 s) frente a 1 cm/min en Europa."),
                card("¿Qué rango define la línea basal normal de FCF y cuánto tiempo debe durar para considerarse un cambio de basal?", "Entre 110 y 160 lpm (promedio redondeado a 5 lpm en 10 min); cualquier cambio requiere >=10 minutos sostenidos."),
                card("Enumere los cuatro rangos de amplitud de la variabilidad basal de la FCF según NICHD.", "Ausente (indetectable), mínima (<=5 lpm), moderada (6 a 25 lpm) y marcada (>25 lpm)."),
                card("¿Qué define taquisistolia uterina y por qué se prefiere este término sobre hiperestimulación?", "Más de 5 contracciones en 10 minutos promediadas en 30 min; se reporta siempre con o sin desaceleraciones fetales para mayor objetividad."),
                card("¿Qué criterio define una aceleración fetal antes y después de las 32 semanas de gestación?", ">=32 sdg: ascenso >=15 lpm por >=15 segundos (<2 min). <32 sdg: ascenso >=10 lpm por >=10 segundos (<2 min)."),
                card("¿Qué hallazgo define un patrón sinusoidal verdadero y con qué patología se asocia clásicamente?", "Onda lisa regular de 3 a 5 ciclos/min (amplitud 5–15 lpm) por >=20 min sin variabilidad; sugiere anemia fetal severa o hemorragia fetomaterna."),
                card("¿Cómo se distingue visualmente y fisiopatológicamente una desaceleración temprana de una tardía?", "Ambas son graduales (>=30 s al nadir); en la temprana el nadir coincide con el pico contráctil (compresión cefálica) y en la tardía va retrasado tras el pico (insuficiencia uteroplacentaria)."),
                card("¿Qué características definen una desaceleración variable y qué la produce?", "Descenso abrupto (<30 s al nadir), >=15 lpm de profundidad, duración de 15 s a <2 min y morfología cambiante en V/U/W; se debe a compresión del cordón umbilical."),
                card("¿Qué condiciones estrictas clasifican un trazo como NICHD Categoría III (anormal)?", "Variabilidad basal AUSENTE acompañada de desaceleraciones tardías recurrentes, O variables recurrentes, O bradicardia sostenida; o bien patrón sinusoidal verdadero."),
                card("¿Cuándo se denomina «recurrente» a una desaceleración intraparto?", "Cuando aparece en el 50 % o más de las contracciones uterinas durante cualquier ventana de 20 minutos."),
                card("¿Qué papel tiene hoy el oxígeno suplementario materno de alto flujo en la reanimación intrauterina de una madre normoxémica?", "No se recomienda de rutina (no mejora pH neonatal y genera estrés oxidativo); se reserva para hipoxemia materna demostrada."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una gestante de 38 semanas con conducción por oxitocina muestra FCF basal de 140 lpm, variabilidad de 12 lpm, aceleraciones de 20 lpm × 25 segundos y cero desaceleraciones variables o tardías. ¿Qué categoría NICHD corresponde?",
                    [
                        ("Categoría I (normal), ya que cumple todos los criterios de bienestar ácido-base", True, "Exacto: basal 110–160, variabilidad moderada 6–25 lpm y ausencia de desaceleraciones variables o tardías."),
                        ("Categoría II porque tiene aceleraciones mayores de 15 lpm", False, "Las aceleraciones son un signo altamente tranquilizador y compatibles con Categoría I."),
                        ("Categoría III porque está recibiendo oxitocina", False, "La categoría depende del trazo fetal, no del uso de oxitocina."),
                        ("Patrón sinusoidal por presentar oscilaciones de 12 lpm", False, "Una variabilidad normal irregular de 12 lpm no es un patrón sinusoidal liso y regular."),
                    ],
                ),
                preg(
                    2,
                    "En una paciente con 30 semanas de gestación en amenaza de parto pretérmino, ¿qué criterio mínimo confirma una aceleración fetal reactiva?",
                    [
                        ("Ascenso >=20 lpm por al menos 30 segundos", False, "Supera innecesariamente el criterio exigido tanto antes como después de las 32 semanas."),
                        ("Ascenso >=15 lpm por al menos 15 segundos", False, "Esa regla (15×15) aplica a partir de las 32 semanas cumplidas."),
                        ("Ascenso >=10 lpm por al menos 10 segundos", True, "Correcto: antes de las 32 sdg la inmadurez autonómica normal valida el umbral 10×10."),
                        ("Ascenso >=5 lpm por 3 minutos continuos", False, "No alcanza la amplitud de aceleración y 3 minutos correspondería a duración prolongada."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál de los siguientes trazos se clasifica correctamente como NICHD Categoría III (anormal)?",
                    [
                        ("Basal 172 lpm con variabilidad moderada y aceleraciones ocasionales", False, "Es Categoría II (taquicardia aislada con buena variabilidad)."),
                        ("Basal 135 lpm con variabilidad moderada y desaceleraciones variables recurrentes", False, "La presencia de variabilidad moderada excluye Categoría III; corresponde a Categoría II."),
                        ("Basal 145 lpm con variabilidad mínima aislada sin desaceleraciones", False, "Es Categoría II; requiere vigilancia y estímulo, no cumple Categoría III."),
                        ("Basal 128 lpm con variabilidad AUSENTE y desaceleraciones tardías en el 60 % de las contracciones", True, "Exacto: variabilidad ausente combinada con desaceleraciones tardías recurrentes define Categoría III y riesgo elevado de acidemia."),
                    ],
                ),
                preg(
                    4,
                    "Una paciente con analgesia epidural recién colocada desarrolla TA de 82/48 mmHg y enseguida aparece una desaceleración prolongada de 4 minutos hasta 85 lpm. ¿Qué medidas inmediatas son prioritarias?",
                    [
                        ("Indicar oxígeno al 100 % sin revisar presión arterial ni suspender oxitocina", False, "Ignora la causa real (hipotensión materna pos-epidural)."),
                        ("Cambiar a decúbito lateral, administrar bolo IV de cristaloide (y vasopresor si aplica), pausar oxitocina y hacer tacto vaginal para descartar prolapso", True, "Correcto: trata la hipoperfusión placentaria por hipotensión y descarta prolapso de cordón de inmediato."),
                        ("Aumentar la velocidad de infusión de oxitocina para acelerar el expulsivo", False, "Agravaría la hipoxemia fetal al reducir aún más el intervalo de reperfusión placentaria."),
                        ("Esperar 30 minutos sentado con la paciente en decúbito supino", False, "El decúbito supino acentúa la compresión aortocava e hipotensión."),
                    ],
                ),
                preg(
                    5,
                    "¿Cuál es la fisiopatología principal que explica una desaceleración tardía recurrente en el registro cardiotocográfico?",
                    [
                        ("Insuficiencia uteroplacentaria con hipoxemia fetal transitoria durante la contracción", True, "Exacto: el retraso del nadir respecto al pico contráctil refleja caída de reserva de oxígeno placentario."),
                        ("Compresión benigna de la fontanela fetal contra el cérvix", False, "Eso genera desaceleraciones tempranas simétricas y simultáneas con la contracción."),
                        ("Bloqueo auriculoventricular fetal secundario a anticuerpos anti-Ro", False, "El bloqueo cardiaco causa bradicardia basal fija, no desaceleraciones tardías recurrentes."),
                        ("Hipertermia materna leve por sobreabrigo", False, "La fiebre produce taquicardia fetal basal, no desaceleraciones tardías."),
                    ],
                ),
                preg(
                    6,
                    "Durante una inducción con oxitocina registras 7 contracciones en 10 minutos (promedio en 30 minutos) acompañadas de desaceleraciones variables repetitivas. ¿Cómo se nombra este patrón y qué conducta inicial corresponde?",
                    [
                        ("Hipertonía benigna fisiológica; mantener misma dosis de oxitocina", False, "Excede el límite normal de 5 contracciones en 10 minutos con repercusión fetal."),
                        ("Taquisistolia con desaceleraciones fetales; reducir o suspender oxitocina y considerar tocolítico de rescate (p. ej. terbutalina) si no cede", True, "Correcto: el término correcto es taquisistolia y exige pausar oxitocina para recuperar reperfusión intervellosa."),
                        ("Inercia uterina; duplicar la dosis de oxitocina inmediatamente", False, "Duplicar la oxitocina agrava la hipoxemia y arriesga ruptura uterina."),
                        ("Desaceleraciones tempranas normales que no requieren intervención", False, "Son variables con taquisistolia activa y sí exigen acción."),
                    ],
                ),
                preg(
                    7,
                    "¿Qué hallazgo en la lectura de una CTG con variabilidad moderada resulta ser el mejor predictor individual de ausencia de acidemia metabólica fetal?",
                    [
                        ("Presencia de contracciones cada 5 minutos exactamente", False, "La frecuencia contráctil por sí sola no excluye acidemia fetal."),
                        ("Una basal de exactamente 165 lpm", False, "165 lpm corresponde a taquicardia basal, no a tranquilidad metabólica."),
                        ("La propia variabilidad moderada (6 a 25 lpm)", True, "Exacto: un sistema nervioso autónomo íntegro con variabilidad moderada tiene valor predictivo negativo muy alto para acidemia metabólica."),
                        ("Ausencia de registro tocográfico materno", False, "Sin tocografía no puede interpretarse correctamente la relación temporal de desaceleraciones."),
                    ],
                ),
                preg(
                    8,
                    "Un trazo intraparto muestra una onda perfectamente lisa, regular y ondulante de 4 ciclos por minuto con amplitud de 10 lpm durante 25 minutos, sin variabilidad superpuesta, en una gestante Rh negativa sensibilizada. ¿Qué sospechas y qué categoría es?",
                    [
                        ("Ciclo normal de sueño fetal Categoría I", False, "El sueño fetal produce variabilidad mínima temporal, nunca un patrón sinusoidal liso regular de 25 min."),
                        ("Taquicardia leve por ansiedad materna", False, "No produce morfología sinusoidal uniforme sin variabilidad."),
                        ("Desaceleraciones tempranas encadenadas", False, "Las tempranas coinciden con contracciones uterinas y conservan variabilidad."),
                        ("Patrón sinusoidal verdadero (Categoría III), sospecha de anemia fetal severa que exige resolución urgente", True, "Correcto: el patrón sinusoidal verdadero en una paciente aloinmunizada apunta fuertemente a anemia fetal grave y requiere atención inmediata."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Evolución intraparto de Categoría II por taquisistolia a rescate o Categoría III",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una paciente en inducción con oxitocina a las 39.2 semanas, 6 cm de dilatación. En los últimos 30 minutos registra 7 contracciones en 10 min. La FCF basal es de 140 lpm, variabilidad moderada (10 lpm) y aparecen desaceleraciones variables en 60 % de contracciones. ¿Cómo clasificas el trazo y qué haces primero?",
                        "opciones": [
                            {"t": "Categoría III; pasar a cesárea sin suspender la oxitocina ni recolocar a la paciente", "ok": False, "ir": "n1", "fb": "Con variabilidad moderada es Categoría II; además siempre se detiene oxitocina y se resucita primero."},
                            {"t": "Categoría II con taquisistolia; suspender oxitocina, colocar en decúbito lateral y realizar tacto vaginal para descartar prolapso o dilatación avanzada", "ok": True, "ir": "n2", "fb": "Manejo fisiológico exacto: detiene la causa desencadenante y evalúa progresión."},
                            {"t": "Categoría I; aumentar la oxitocina porque hay variabilidad moderada", "ok": False, "ir": "n1", "fb": "Taquisistolia con variables recurrentes no es Categoría I y prohibe subir oxitocina."},
                        ],
                    },
                    "n2": {
                        "texto": "Al tacto confirmas 7 cm sin prolapso de cordón, pero las contracciones continúan cada 1.5 minutos y 15 minutos después la variabilidad se ha vuelto mínima (3 lpm). Su SpO2 materna es 98 % y su TA 106/68 mmHg. ¿Qué intervención dirigida consideras?",
                        "opciones": [
                            {"t": "Tocolítico agudo de rescate (p. ej. terbutalina 0.25 mg SC) para frenar la taquisistolia refractaria y vigilar recuperación en minutos", "ok": True, "ir": "n3", "fb": "Acertado: la paciente está normotensa y normoxémica; la tocolisis resuelve la taquisistolia persistente."},
                            {"t": "Solo mascarilla de oxígeno a 15 L/min manteniendo decúbito supino", "ok": False, "ir": "n2", "fb": "En mujer normoxémica el oxígeno rutinario no resuelve la taquisistolia ni mejora el pH fetal."},
                            {"t": "Reiniciar la oxitocina a dosis doble", "ok": False, "ir": "n2", "fb": "Peligro extremo de hipoxia fetal severa y ruptura uterina."},
                        ],
                    },
                    "n3": {
                        "texto": "Diez minutos después cede la taquisistolia, pero pese a las maniobras la variabilidad cae a AUSENTE y surgen desaceleraciones tardías en 4 de 5 contracciones (80 %). ¿Cuál es la clasificación y conducta definitiva?",
                        "opciones": [
                            {"t": "Mantener conducta expectante dos horas más porque antes había variabilidad moderada", "ok": False, "ir": "n3", "fb": "La tendencia hacia deterioro exige acción inmediata; ya no existe variabilidad moderada."},
                            {"t": "Realizar otra hora de estimulación vibroacústica repetida", "ok": False, "ir": "n3", "fb": "Está contraindicado perder tiempo estimulando un trazo Categoría III activo."},
                            {"t": "Categoría III (anormal); activar equipo quirúrgico/neonatal para nacimiento expedito inmediato manteniendo decúbito lateral y vigilancia continua", "ok": True, "ir": "fin", "fb": "Decisión obstétrica precisa que protege al feto antes de la acidemia metabólica irreversible."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Dominaste el monitoreo fetal intraparto: terminología NICHD, detección de taquisistolia, reanimación intrauterina dirigida y resolución oportuna de Categoría III.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG — Practice Bulletin No. 106: Intrapartum Fetal Heart Rate Monitoring", "anio": 2009, "url": "https://doi.org/10.1097/AOG.0b013e3181aef106"},
                {"nombre": "ACOG — Practice Bulletin No. 116: Management of Intrapartum Fetal Heart Rate Tracings", "anio": 2010, "url": "https://doi.org/10.1097/AOG.0b013e3182004fa9"},
                {"nombre": "FIGO — Consensus Guidelines on Intrapartum Fetal Monitoring: Cardiotocography", "anio": 2015, "url": "https://doi.org/10.1016/j.ijgo.2015.06.020"},
                {"nombre": "NOM-007-SSA2-2016 — Atención de la mujer durante el embarazo, parto y puerperio, y de la persona recién nacida (DOF)", "anio": 2016, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5432289&fecha=07/04/2016"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b2-puerperio-lactancia",
            "numero": 5,
            "anio": "R1",
            "bloque": 2,
            "titulo": "Puerperio fisiológico y lactancia materna",
            "subtitulo": "Vigilancia inmediata y cuarto trimestre (ACOG CO 736), involución uterina y loquios, lactancia materna exclusiva, espectro de la mastitis (ABM #36), contraindicación de tramadol (FDA 2017) y anticoncepción posparto (OMS MEC)",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Puerperio inmediato/mediato/tardío, involución y loquios, buen agarre y lactancia exclusiva, mastitis ABM #36, alerta FDA 2017 tramadol y APEO posparto",
            "preguntaInicial": "A los diez días posparto acude una mujer que amamanta exclusivamente refiriendo fiebre de 38.6 °C, eritema en cuña doloroso en la mama derecha y malestar general; pide que le recetes tramadol para el dolor porque el paracetamol solo no le basta y pregunta si debe suspender la lactancia y reiniciar pastillas anticonceptivas combinadas: ¿qué antibiótico y analgésico eliges, por qué evitas tramadol y qué anticoncepción indicas?",
            "resumen": {
                "intro": "El nacimiento no concluye la responsabilidad obstétrica: el puerperio concentra una proporción sustancial de muertes maternas prevenibles por hemorragia tardía, sepsis, trastornos hipertensivos, tromboembolismo y suicidio perinatal. Acompañar eficazmente este «cuarto trimestre» implica vigilar la involución uterina y los loquios, impulsar la lactancia materna exclusiva, manejar con evidencia el espectro de la mastitis evitando fármacos riesgosos como tramadol, e iniciar anticoncepción posparto respetuosa antes del egreso hospitalario.",
                "secciones": [
                    {
                        "titulo": "Etapas del puerperio, vigilancia inmediata y el cuarto trimestre",
                        "rotulos": [
                            "Inmediato, mediato y tardío",
                            "Vigilancia primeras 2 horas",
                            "Cuarto trimestre ACOG CO 736",
                            "Citas posparto NOM-007",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b2-svg-puerperio-lactancia",
                            "Eje integral del puerperio: involución y loquios, apoyo a la lactancia, espectro de mastitis ABM #36 sin tramadol y anticoncepción posparto segura.",
                        ),
                        "puntos": [
                            "Clásicamente el puerperio abarca seis semanas (42 días) tras el parto y se divide en tres fases clínicas: inmediato (primeras 24 horas, etapa de mayor riesgo hemorrágico y colapso hemodinámico), mediato (días 2 a 7, donde emergen infecciones, ingurgitación mamaria y tristeza posparto) y tardío (días 8 a 42, enfocado en recuperación funcional, lactancia sostenida y anticoncepción definitiva o reversible).",
                            "Durante las dos primeras horas posteriores al parto se realiza vigilancia estrecha cada quince minutos verificando signos vitales (presión arterial, pulso, temperatura y frecuencia respiratoria), estado de alerta, firmeza uterina (globo de seguridad de Pinard debajo del ombligo), cuantificación acumulada de loquios y ausencia de hematomas perineales o retención urinaria aguda que desplace lateralmente el útero y favorezca atonía.",
                            "La opinión del comité ACOG No. 736 (2018) replanteó el cuidado tradicional de una sola cita aislada a las seis semanas, proponiendo un proceso continuo conocido como «cuarto trimestre»: toda mujer debe tener un primer contacto clínico dentro de las primeras tres semanas posparto (antes si tuvo preeclampsia o comorbilidades), seguimiento personalizado según sus necesidades y una evaluación integral completa a más tardar a las doce semanas.",
                            "En el sistema de salud mexicano la NOM-007-SSA2-2016 establece como mínimo dos controles posparto (habitualmente entre los días 7 y 14 y nuevamente entre los días 28 y 42), reforzando además la atención domiciliaria o comunitaria en zonas vulnerables. Antes del alta hospitalaria se verifican vacunas pendientes (como SRP o varicela en susceptibles y Tdpa si no la recibió prenatalmente) y anti-D en madres Rh negativas no sensibilizadas.",
                        ],
                    },
                    {
                        "titulo": "Involución uterina, evolución de los loquios y cambios fisiológicos",
                        "rotulos": [
                            "Descenso 1–2 cm por día",
                            "Rubra, serosa y alba",
                            "Entuertos y diuresis",
                            "Riesgo tromboembólico",
                        ],
                        "puntos": [
                            "Tras el alumbramiento el útero pesa cerca de un kilogramo y su fondo se palpa a nivel umbilical o ligeramente por debajo; gracias a la retracción miometrial sostenida y a la autofagia celular desciende alrededor de 1 a 2 centímetros diarios. Al final de la primera semana se encuentra cerca de la sínfisis púbica, hacia la segunda semana se torna estrictamente intrapélvico y recupera su tamaño basal entre la quinta y sexta semanas.",
                            "Los loquios reflejan la descamación y regeneración endometrial en tres fases esperables: loquios rubra (días 1 a 3–4, rojo brillante con pequeños coágulos escasos), loquios serosa (días 4 a 10, rosados o parduzcos y menos abundantes) y loquios alba (días 10 hasta las 3 a 6 semanas, blanquecinos o amarillentos). Nunca deben tener olor fétido ni acompañarse de fiebre, taquicardia o reaparición súbita de sangrado rojo profuso.",
                            "Los entuertos son cólicos intermitentes ocasionados por contracciones uterinas reflejas —más intensos en multíparas y durante cada toma de pecho por liberación endógena de oxitocina— que se alivian con analgésicos seguros como ibuprofeno o paracetamol. En paralelo ocurre una marcada diuresis fisiológica durante la primera semana para eliminar el exceso hídrico del embarazo, acompañada de sudoración nocturna benigna que no debe confundirse con sepsis.",
                            "El estado protrombótico del embarazo alcanza su pico máximo durante las primeras tres a seis semanas posparto (riesgo particularmente elevado tras cesárea, hemorragia, infección, obesidad o preeclampsia). La deambulación temprana y la hidratación son obligatorias desde las primeras horas; ante edema asimétrico de miembro inferior, dolor en pantorrilla, disnea súbita o dolor torácico pleurítico debe descartarse de inmediato trombosis venosa profunda o embolia pulmonar.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer en su octavo día posparto consulta por fiebre de 38.4 °C, útero doloroso palpado 2 cm por debajo del ombligo y loquios oscuros de olor fétido. ¿Es una evolución fisiológica esperada?",
                            "respuesta": "No. Al día ocho el fondo uterino debería estar cerca de la sínfisis púbica y los loquios serosa no deben ser fétidos ni acompañarse de fiebre. El cuadro de subinvolución, hipersensibilidad uterina, fiebre y fetidez integra endometritis posparto y requiere antibióticos IV combinados (clindamicina más gentamicina o esquema equivalente).",
                        },
                    },
                    {
                        "titulo": "Apoyo a la lactancia materna exclusiva y fisiología del agarre",
                        "rotulos": [
                            "Meta OMS: 6 meses exclusiva",
                            "Prolactina y oxitocina",
                            "Signos de buen agarre",
                            "Transferencia adecuada",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-preventiva-vacunas-determinantes",
                            "Promoción de la lactancia materna exclusiva, inmunización posparto de la madre y acompañamiento educativo preventivo del binomio.",
                        ),
                        "puntos": [
                            "La Organización Mundial de la Salud, la Academia Mexicana de Pediatría y la NOM-007 promueven lactancia materna exclusiva durante los primeros seis meses de vida —sin agua, tés ni sucedáneos salvo indicación médica estricta— seguida de alimentación complementaria manteniendo la lactancia hasta los dos años o más. El calostro inicial aporta concentraciones elevadas de inmunoglobulina A secretora, factores de crecimiento y protección mucosal contra infecciones.",
                            "La producción láctea depende de dos reflejos neuroendocrinos coordinados: la prolactina (estimulada por la succión frecuente y especialmente elevada durante la noche) gobierna la síntesis alveolar de leche bajo principio de oferta y demanda, mientras que la oxitocina desencadena el reflejo de eyección al contraer las células mioepiteliales. El estrés intenso, el dolor severo o el vaciamiento infrecuente frenan temporalmente la bajada de la leche.",
                            "La prevención de grietas del pezón, dolor y mastitis comienza con una técnica correcta de agarre profundo: el recién nacido orienta el abdomen contra la madre, abre ampliamente la boca, everte ambos labios (especialmente el inferior), apoya el mentón contra la mama y deja visible más areola por encima del labio superior que por debajo. El chasquido audible, el pezón aplanado al soltar o el dolor persistente exigen corregir la postura inmediatamente.",
                            "Los padres necesitan indicadores objetivos de transferencia láctea suficiente para evitar ansiedad o fórmulas innecesarias: tomas frecuentes a libre demanda (8 a 12 veces en 24 horas), deglución audible regular, ablandamiento mamario tras la toma, al menos seis pañales bien húmedos de orina clara diarios a partir del quinto día, y una pérdida ponderal neonatal menor al 7 a 10 % que se recupera completamente entre los días diez y catorce.",
                        ],
                    },
                    {
                        "titulo": "Espectro de la mastitis (ABM #36, 2022) y seguridad analgésica (no tramadol)",
                        "rotulos": [
                            "Estasis y mastitis inflamatoria",
                            "Mastitis bacteriana y absceso",
                            "Continuar siempre la lactancia",
                            "FDA 2017: evitar tramadol",
                        ],
                        "puntos": [
                            "El protocolo clínico revisado #36 de la Academy of Breastfeeding Medicine (ABM 2022) abandonó el concepto antiguo de «conductos tapados» mecánicos para describir un espectro continuo: ingurgitación e hiperemia ductal, mastitis inflamatoria (edema intersticial con estrechamiento luminal) y mastitis bacteriana. En la fase inflamatoria sin criterios sistémicos se prioriza vaciamiento fisiológico frecuente sin sobrebombeo, frío local, sostén cómodo y antiinflamatorios no esteroideos; se proscriben los masajes profundos agresivos.",
                            "Cuando persisten síntomas sistémicos —fiebre igual o mayor a 38.5 °C, escalofríos, eritema en cuña segmentario, malestar general marcado— o no hay mejoría tras 24 a 48 horas de manejo conservador, se sospecha mastitis bacteriana (principalmente por Staphylococcus aureus). El tratamiento empírico oral de primera línea es dicloxacilina 500 mg cada 6 horas o cefalexina 500 mg cada 6 horas (clindamicina si alergia a betalactámicos) durante 10 a 14 días; ante masa fluctuante se realiza ultrasonido y aspiración guiada.",
                            "En toda fase de ingurgitación, mastitis inflamatoria o mastitis bacteriana debe mantenerse la lactancia materna frecuente o el vaciamiento suave de la mama afectada: suspender las tomas empeora la estasis láctea, dispara el riesgo de absceso mamario y no protege al neonato (quien suele tolerar sin riesgo la leche y los antibióticos de primera línea compatibles). Si existe absceso pequeño, incluso puede continuarse la lactancia con el pezón libre de drenaje.",
                            "Para controlar el dolor posparto o de mastitis en la mujer que lacta son seguros paracetamol e ibuprofeno (y compatible dicloxacilina/cefalexina). En contraste, la comunicación de seguridad de la FDA de 2017 recomienda EVITAR estrictamente tramadol (al igual que codeína) durante la lactancia materna, porque las madres metabolizadoras ultrarrápidas (CYP2D6) convierten el fármaco en niveles excesivos del metabolito activo que pasan a la leche y pueden causar sedación extrema, depresión respiratoria y muerte neonatal.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una madre lactante de 11 días presenta fiebre de 38.8 °C, escalofríos y un área eritematosa dura en el cuadrante superoexterno izquierdo sin fluctuación; solicita un analgésico potente y pregunta si debe suspender el pecho. ¿Cuál es tu prescripción exacta?",
                            "respuesta": "Mantener la lactancia frecuente empezando por comodidad en el lado afectado, frío local tras las tomas, dicloxacilina 500 mg VO cada 6 h (o cefalexina) por sospecha de mastitis bacteriana, e ibuprofeno más paracetamol como analgesia segura. Queda estrictamente prohibido indicar tramadol o codeína por riesgo neonatal fatal (FDA 2017) y nunca se recomienda destete brusco.",
                        },
                    },
                    {
                        "titulo": "Salud mental perinatal, cuidado perineal y complicaciones tardías",
                        "rotulos": [
                            "Baby blues vs depresión",
                            "Psicosis posparto urgente",
                            "Cuidado de episiorrafia",
                            "Preeclampsia tardía posparto",
                        ],
                        "puntos": [
                            "Entre el 50 y el 80 % de las puérperas experimenta tristeza posparto (baby blues) con labilidad emocional, llanto fácil e irritabilidad que inicia hacia el día dos o tres, alcanza su pico en el día cuatro o cinco y se autolimita antes de las dos semanas sin deterioro funcional grave. En contraste, la depresión posparto dura más de dos semanas, interfiere con el autocuidado o vínculo y se tamiza formalmente con la escala de Edimburgo (EPDS >=10 a 13 puntos).",
                            "Cualquier respuesta positiva a ideación autolesiva en el tamizaje o la aparición aguda de alucinaciones, delirios, desorganización del pensamiento o insomnio severo en las primeras semanas (psicosis posparto) constituye una emergencia psiquiátrica y obstétrica absoluta que exige valoración inmediata, protección del binomio madre-hijo e interconsulta urgente a psiquiatría.",
                            "La higiene del periné o de la episiorrafia consiste en lavado suave con agua tibia después de orinar o defecar, secado delicado por presión sin frotar, recambio frecuente de toallas y analgesia oral segura con hielo local intermitente las primeras 24 a 48 horas. Debe educarse a la paciente a acudir ante dolor creciente desproporcionado (sospecha de hematoma), secreción purulenta, fiebre o apertura evidente de los bordes.",
                            "Las urgencias obstétricas no terminan al nacer el bebé: hasta seis semanas posparto puede presentarse preeclampsia de inicio tardío o eclampsia de novo. Toda puérpera debe recibir signos de alarma claros al egreso: cefalea refractaria, fosfenos, epigastralgia, cifras tensionales >=140/90 (urgencia >=160/110), sangrado vaginal abundante (empapar más de una toalla por hora), fiebre >=38 °C, disnea o hinchazón unilateral dolorosa de una pierna.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer al cuarto día posparto llora con facilidad cuando su bebé tarda en dormir, pero disfruta cuidarlo, duerme por tramos, niega desesperanza y no tiene ideas de daño. ¿Cómo orientas el cuadro frente a una depresión posparto?",
                            "respuesta": "Se trata de tristeza posparto fisiológica (baby blues), benigna y autolimitada en menos de dos semanas. Se ofrece validación emocional, apoyo familiar práctico para descanso y reevaluación en la visita temprana (<=3 semanas) con escala de Edimburgo si los síntomas persisten más allá de 14 días o se intensifican.",
                        },
                    },
                    {
                        "titulo": "Anticoncepción posevento obstétrico (APEO) y criterios OMS MEC",
                        "rotulos": [
                            "Consejería antes del alta",
                            "MELA: tres requisitos estrictos",
                            "DIU, implante y progestágenos",
                            "Restricción de estrógenos",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-infecciones-foco",
                            "Vigilancia posparto de focos infecciosos (endometritis, mastitis, herida), signos de alarma y consejería segura en planificación familiar.",
                        ),
                        "puntos": [
                            "La anticoncepción posevento obstétrico (APEO), regulada en México por la NOM-005-SSA2-1993 y la NOM-007, debe ofrecerse y decidirse de forma informada y respetuosa antes del egreso hospitalario (idealmente desde el tercer trimestre del control prenatal). Iniciar un método seguro antes de salir reduce embarazos no planeados e intervalos intergenésicos cortos menores de 18 meses, disminuyendo morbimortalidad materna y neonatal futura.",
                            "El método de amenorrea de la lactancia (MELA) alcanza una eficacia cercana al 98 % únicamente cuando se cumplen simultáneamente tres condiciones estrictas: lactancia materna exclusiva día y noche sin intervalos largos ni fórmulas, amenorrea persistente y edad del lactante menor de seis meses. En cuanto falla cualquiera de los tres criterios —incluso con un solo manchado menstrual— debe iniciarse de inmediato otro método anticonceptivo eficaz.",
                            "Los métodos reversibles de larga duración compatibles con lactancia materna incluyen el dispositivo intrauterino (DIU) de cobre o liberador de levonorgestrel —colocado posplacenta en los primeros diez minutos o hasta las 48 horas posparto (de lo contrario se difiere hasta completar >=4 semanas para evitar perforación)— y el implante subdérmico de etonogestrel antes del egreso. La minipíldora de progestágeno solo es igualmente segura; la oclusión tubaria bilateral exige consentimiento previo sin coacción.",
                            "Según los criterios médicos de elegibilidad de la OMS (MEC 5.ª edición), los anticonceptivos hormonales combinados (estrógeno más progestágeno) están absolutamente contraindicados (Categoría 4) en las primeras seis semanas posparto en mujeres que amamantan y desaconsejados (Categoría 3) entre seis semanas y seis meses por riesgo tromboembólico y disminución de la producción láctea. En mujeres sin lactancia también se evitan las primeras tres semanas (o seis semanas si hay factores de riesgo de trombosis).",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen de fármacos y anticoncepción compatibles durante lactancia materna",
                    "columnas": ["Recurso", "Seguridad en lactancia", "Recomendación operativa", "Precaución / fuente"],
                    "filas": [
                        ["Paracetamol / Ibuprofeno", "Seguros (primera línea)", "Analgesia para entuertos, periné y mastitis", "Mínimo paso lácteo"],
                        ["Tramadol / Codeína", "EVITAR (contraindicado)", "No prescribir durante la lactancia", "FDA 2017: apnea/muerte neonatal"],
                        ["Dicloxacilina / Cefalexina", "Seguros (primera línea)", "Mastitis bacteriana 10–14 días sin destetar", "Clindamicina si alergia grave"],
                        ["DIU cobre / LNG · Implante", "Seguros (APEO ideal)", "DIU <=48 h o >=4 sem; implante inmediato", "OMS MEC / NOM-005"],
                        ["Combinados (estrógenos)", "NO <6 sem (MEC 4)", "Evitar en lactancia <6 sem (y <6 m MEC 3)", "Tromboembolismo y baja leche"],
                    ],
                },
                "banderas_rojas": [
                    "Prescribir tramadol o codeína para dolor posparto o de mastitis en una madre lactante (alerta FDA 2017 por depresión respiratoria neonatal).",
                    "Ordenar suspender la lactancia materna ante una mastitis inflamatoria o bacteriana no complicada, lo que precipita abscesos mamarios.",
                    "Iniciar anticonceptivos hormonales combinados con estrógenos antes de las seis semanas posparto en una mujer que amamanta (MEC Categoría 4).",
                    "Atribuir fiebre >=38 °C, loquios fétidos y subinvolución uterina a una evolución normal, retrasando el diagnóstico de endometritis posparto.",
                    "Descartar como «baby blues» una sintomatología depresiva mayor de 14 días, ideas autolesivas o síntomas psicóticos posparto agudos.",
                ],
                "perlas": [
                    "ACOG CO 736 sustituye la cita única de seis semanas por el «cuarto trimestre»: contacto <=3 semanas y visita integral <=12 semanas.",
                    "Los loquios progresan de rubra (días 1–3/4) a serosa (4–10) y alba (10–42); nunca deben oler fétido ni acompañarse de fiebre.",
                    "Un buen agarre implica boca muy abierta, labio inferior evertido, mentón pegado al pecho y >=6 pañales húmedos tras el día cinco.",
                    "Según ABM #36 (2022), la mastitis inflamatoria se trata con vaciamiento fisiológico, frío local y AINE, evitando masajes profundos agresivos.",
                    "FDA 2017 desaconseja tramadol y codeína durante la lactancia por riesgo letal de sobredosis en neonatos de madres metabolizadoras ultrarrápidas.",
                    "El MELA solo es confiable cuando coinciden simultáneamente tres reglas: lactancia exclusiva, amenorrea y bebé menor de seis meses.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el Bloque 2 de Ginecología y Obstetricia R1 con el puerperio fisiológico y la lactancia materna. Revisaremos el concepto moderno del cuarto trimestre, los loquios normales, el espectro de la mastitis según ABM 36, la seguridad farmacológica sin tramadol y la anticoncepción posparto.",
                "puentes": [
                    "Empecemos por las tres fases del puerperio, la vigilancia crítica de las primeras dos horas y el seguimiento temprano que propone ACOG 736.",
                    "Sigamos la involución uterina diaria, el cambio esperado de loquios rubra a alba y las alertas de endometritis o tromboembolismo.",
                    "Repasemos los fundamentos de la lactancia materna exclusiva, el reflejo de prolactina y oxitocina y los signos de un buen agarre.",
                    "Abordemos el manejo moderno de la mastitis sin destetar y por qué tramadol y codeína quedan prohibidos durante la lactancia según la FDA 2017.",
                    "Distingamos la tristeza posparto de la depresión o psicosis, cuidemos la episiorrafia y no olvidemos la preeclampsia tardía.",
                    "Concluyamos con anticoncepción posevento obstétrico: el método MELA, el DIU posplacenta y por qué los estrógenos se retrasan.",
                ],
                "cierre": "El cuidado del cuarto trimestre corona todo el esfuerzo prenatal y del parto: protege a la madre con vigilancia real, defiende la lactancia con ciencia y acompaña decisiones reproductivas libres y seguras.",
            },
            "tarjetas": [
                card("¿Cómo redefine ACOG Committee Opinion No. 736 (2018) el seguimiento del puerperio («cuarto trimestre»)?", "Sustituye la cita única de las 6 semanas por un contacto inicial en las primeras 3 semanas y una visita integral completa a más tardar a las 12 semanas posparto."),
                card("¿A qué ritmo involuciona normalmente el útero posparto y cuándo se vuelve intrapélvico?", "Desciende ~1 a 2 cm diarios; se vuelve intrapélvico hacia las 2 semanas y recupera su tamaño basal entre las 5 y 6 semanas."),
                card("Enumere la secuencia temporal normal de los loquios posparto.", "Rubra (días 1–3/4, rojo), serosa (días 4–10, rosado-parduzco) y alba (días 10 hasta 3–6 semanas, blanquecino-amarillento), nunca fétidos."),
                card("¿Qué tres hallazgos clínicos integran la sospecha clásica de endometritis posparto?", "Fiebre (>=38 °C), hipersensibilidad o subinvolución uterina y loquios malolientes/fétidos o purulentos."),
                card("¿Qué signos objetivos confirman un buen agarre al pecho y transferencia láctea adecuada tras el día cinco?", "Boca bien abierta, labio inferior evertido, mentón en mama y más areola visible arriba que abajo; >=6 pañales húmedos diarios y recuperación ponderal hacia el día 10–14."),
                card("¿Cómo recomienda manejar ABM Clinical Protocol #36 (2022) la mastitis inflamatoria sin criterios sistémicos?", "Vaciamiento fisiológico sin sobreestimular, frío local, sostén cómodo sin compresión y AINE antiinflamatorios, evitando masaje profundo agresivo y antibióticos de rutina inmediatos."),
                card("¿Cuál es el antibiótico oral empírico de primera línea en mastitis bacteriana y qué se hace con la lactancia?", "Dicloxacilina 500 mg c/6 h o cefalexina 500 mg c/6 h (clindamicina si alergia) durante 10–14 días; NO se suspende la lactancia materna."),
                card("¿Por qué la FDA (2017) contraindica o desaconseja estrictamente tramadol y codeína en mujeres que lactan?", "Porque las metabolizadoras ultrarrápidas (CYP2D6) generan niveles altos de opioide activo en leche materna con riesgo de sedación grave, apnea y muerte neonatal."),
                card("¿Qué diferencia la tristeza posparto (baby blues) de la depresión posparto y qué herramienta la tamiza?", "Baby blues inicia días 2–5 y cede <14 días sin deterioro grave; la depresión persiste >=2 semanas y se tamiza con la escala de Edimburgo (EPDS >=10–13)."),
                card("¿Qué tres requisitos deben cumplirse simultáneamente para confiar en el método de amenorrea de la lactancia (MELA)?", "Lactancia materna exclusiva día y noche, amenorrea persistente y edad del bebé menor de 6 meses."),
                card("¿Cuál es la ventana correcta para colocar un DIU de cobre o LNG posparto evitando mayor riesgo de perforación?", "Posplacenta inmediato (<=10 min) o dentro de las primeras 48 horas; fuera de esa ventana debe esperarse a cumplir >=4 semanas posparto."),
                card("¿Qué categoría OMS MEC tienen los anticonceptivos hormonales combinados con estrógenos en las primeras 6 semanas si la madre amamanta?", "Categoría 4 (contraindicados <6 semanas; Categoría 3 entre 6 semanas y 6 meses) por mayor riesgo tromboembólico y disminución de la producción láctea."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer en día 10 posparto con lactancia exclusiva acude por fiebre de 38.7 °C, eritema doloroso en cuña en la mama derecha sin fluctuación palpable y mialgias. No es alérgica a penicilinas. ¿Cuál es el manejo correcto?",
                    [
                        ("Suspender definitivamente la lactancia y prescribir cabergolina más tramadol", False, "El destete agrava la estasis y favorece absceso; tramadol está desaconsejado en lactancia (FDA 2017)."),
                        ("Dicloxacilina 500 mg VO c/6 h, ibuprofeno/paracetamol seguros, frío local y continuar lactando con vaciamiento frecuente", True, "Exacto: cubre Staphylococcus aureus sin exponer al neonato a opioides riesgosos ni suspender la lactancia."),
                        ("Masaje profundo vigoroso con calor extremo y codeína cada 6 horas", False, "El masaje vigoroso aumenta edema/daño tisular (ABM #36) y la codeína también conlleva riesgo neonatal grave (FDA 2017)."),
                        ("Observación pasiva una semana sin analgesia ni antibióticos", False, "Con fiebre elevada y síntomas sistémicos requiere cobertura antibiótica y seguimiento estrecho."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál es la recomendación de la FDA (2017) respecto al uso de tramadol para controlar entuertos o dolor perineal en una mujer que amamanta a su recién nacido?",
                    [
                        ("Usarlo de primera línea a dosis máximas de 400 mg/día antes del ibuprofeno", False, "Paracetamol e ibuprofeno son primera línea; tramadol nunca es primera línea en lactancia."),
                        ("Prescribirlo libremente porque no atraviesa la barrera hemato-mamaria", False, "Tanto tramadol como su metabolito activo pasan a la leche materna en cantidades variables."),
                        ("Evitar su uso durante la lactancia por riesgo de sedación extrema y depresión respiratoria neonatal en metabolizadores ultrarrápidos", True, "Correcto: en abril de 2017 la FDA desaconsejó tanto codeína como tramadol en madres lactantes por casos graves y fatales."),
                        ("Sustituir tramadol por codeína oral de acción prolongada", False, "La codeína comparte exactamente la misma alerta y riesgo CYP2D6."),
                    ],
                ),
                preg(
                    3,
                    "Una paciente en puerperio inmediato solicita un anticonceptivo de larga duración antes de salir del hospital y planea lactancia materna exclusiva. ¿Qué opción es segura y eficaz desde las primeras 48 horas?",
                    [
                        ("Anticonceptivo oral combinado con etinilestradiol 30 mcg", False, "Es Categoría 4 OMS MEC en <6 semanas con lactancia por riesgo trombótico y caída de leche."),
                        ("Anillo vaginal combinado de estrógeno y progestágeno", False, "Igualmente contraindicado antes de las 6 semanas posparto en lactancia."),
                        ("Esperar obligatoriamente a que regrese la menstruación para iniciar cualquier método", False, "La ovulación precede a la primera menstruación; esperar expone a embarazo no planeado."),
                        ("Implante subdérmico de etonogestrel o DIU de cobre posplacenta (<=48 h)", True, "Exacto: ambos son seguros durante la lactancia, altamente eficaces y se alinean con APEO/NOM-005."),
                    ],
                ),
                preg(
                    4,
                    "Al revisar a una paciente en su día 12 posparto esperas encontrar los loquios y la altura uterina en qué estado fisiológico normal?",
                    [
                        ("Útero intrapélvico no palpable en abdomen y loquios alba escasos sin mal olor", True, "Correcto: hacia las 2 semanas el útero ya desciende a la pelvis verdadera y los loquios viran a alba."),
                        ("Fondo uterino dos centímetros arriba del ombligo con loquios rubra abundantes y fétidos", False, "Indica subinvolución uterina, restos placentarios o endometritis posparto."),
                        ("Aumento de dos kilos diarios y cefalea pulsátil con fosfenos", False, "Datos de alarma sugestivos de preeclampsia tardía posparto."),
                        ("Útero blando y lateralizado con retención urinaria aguda", False, "Es patológico y exige vaciamiento vesical y descartar atonía."),
                    ],
                ),
                preg(
                    5,
                    "Una puérpera al mes de nacida su hija afirma confiar en el método de amenorrea de la lactancia (MELA), pero refiere que por trabajo le ofrece tres biberones de fórmula diarios y ya presentó un sangrado menstrual leve. ¿Cuál es tu consejo?",
                    [
                        ("El MELA sigue teniendo 98 % de eficacia hasta los 12 meses aunque menstrúe", False, "Falso: la eficacia se pierde al reaparecer el sangrado o perder exclusividad."),
                        ("Ya perdió los criterios de MELA; debe iniciar de inmediato otro método anticonceptivo eficaz compatible con lactancia", True, "Exacto: basta fallar una de las tres reglas (exclusividad, amenorrea o <6 meses) para requerir respaldo anticonceptivo inmediato."),
                        ("Iniciar pastillas combinadas con estrógenos hoy mismo sin valorar riesgos", False, "A las 4 semanas sigue en Categoría 4 OMS MEC por lactancia y riesgo tromboembólico (<6 semanas)."),
                        ("Recomendar únicamente abstinencia absoluta por dos años", False, "No respeta autonomía ni provee anticoncepción realista basada en evidencia."),
                    ],
                ),
                preg(
                    6,
                    "Una mujer en su día cinco posparto presenta llanto intermitente pero cuida bien a su bebé y duerme entre tomas. En cambio, otra mujer en su cuarta semana presenta insomnio severo, anhedonia, culpa excesiva y puntaje de 15 en la escala de Edimburgo. ¿Cómo las clasificas?",
                    [
                        ("Ambas tienen depresión psicótica que amerita hospitalización inmediata", False, "La primera presenta tristeza posparto leve autolimitada sin psicosis."),
                        ("Ambas representan baby blues normal sin necesidad de seguimiento", False, "Un EPDS de 15 a las cuatro semanas exige diagnóstico y tratamiento de depresión posparto."),
                        ("La primera presenta baby blues fisiológico; la segunda tiene tamizaje positivo de depresión posparto que requiere evaluación diagnóstica y plan terapéutico", True, "Correcto: la persistencia más allá de 14 días y EPDS >=10–13 diferencian depresión posparto del baby blues."),
                        ("La primera requiere antipsicótico urgente y la segunda no requiere intervención", False, "Invierte completamente la severidad clínica de ambos casos."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuál hallazgo durante la observación de una toma de pecho en una madre con grietas dolorosas sugiere mal agarre que debe corregirse de inmediato?",
                    [
                        ("Boca muy abierta abarcando gran parte de la areola inferior", False, "Es un signo clásico de agarre profundo correcto."),
                        ("Labio inferior metido hacia adentro, mejillas hundidas y sonido de chasquido con dolor agudo", True, "Exacto: indica succión superficial solo del pezón, principal causa de grietas, dolor y transferencia deficiente."),
                        ("Mentón del bebé apoyado suavemente contra el pecho materno", False, "Es característico de una buena posición y alineación."),
                        ("Deglución tranquila y relajación paulatina del lactante", False, "Señala transferencia efectiva de leche materna."),
                    ],
                ),
                preg(
                    8,
                    "Según la opinión del comité ACOG No. 736 (2018), ¿cuál es el esquema recomendado de seguimiento durante el cuarto trimestre posparto?",
                    [
                        ("Una sola llamada telefónica al año después del nacimiento", False, "Omite la ventana de mayor mortalidad y morbilidad materna tardía."),
                        ("Alta definitiva al egreso hospitalario si el parto fue eutócico", False, "Excluye tamizaje de preeclampsia tardía, depresión, sepsis y APEO."),
                        ("Evitar toda consulta antes de las diez semanas para no molestar la lactancia", False, "Al contrario, los problemas tempranos de lactancia requieren contacto precoz."),
                        ("Contacto inicial dentro de las primeras 3 semanas y evaluación integral completa a más tardar a las 12 semanas", True, "Correcto: transforma el cuidado posparto en un proceso continuo adaptado al riesgo de cada paciente."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Puerperio en casa: mastitis bacteriana, analgesia segura y anticoncepción APEO",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Durante la visita temprana (día 12 posparto), una mujer de 27 años que lacta exclusivamente refiere fiebre de 38.6 °C desde ayer, escalofríos y enrojecimiento firme y doloroso en la mama izquierda. No palpas fluctuación. Pide un medicamento fuerte porque «antes usaba tramadol para el dolor». ¿Cuál es tu conducta inicial?",
                        "opciones": [
                            {"t": "Recetar tramadol 50 mg c/6 h y suspender la lactancia hasta terminar antibióticos", "ok": False, "ir": "n1", "fb": "Error doble: tramadol está desaconsejado en lactancia (FDA 2017) y suspender el pecho precipita absceso."},
                            {"t": "Indicar dicloxacilina 500 mg VO c/6 h (o cefalexina), ibuprofeno más paracetamol seguros, frío local y continuar la lactancia frecuente", "ok": True, "ir": "n2", "fb": "Excelente manejo ABM #36 + FDA 2017: trata la infección bacteriana protegiendo al lactante."},
                            {"t": "Prescribir únicamente masaje profundo caliente muy fuerte sin analgésicos", "ok": False, "ir": "n1", "fb": "El masaje vigoroso daña el tejido inflamado y retrasa el antibiótico ante fiebre sistémica."},
                        ],
                    },
                    "n2": {
                        "texto": "La paciente pregunta si ya puede retomar las pastillas anticonceptivas combinadas de estrógeno más progestágeno que usaba antes del embarazo. Apenas tiene 12 días posparto y lacta exclusivamente. ¿Qué le explicas?",
                        "opciones": [
                            {"t": "Que los combinados con estrógenos están contraindicados antes de las 6 semanas en lactancia (MEC 4); ofrecer opciones seguras como implante subdérmico o minipíldora (o DIU al cumplir >=4 semanas si ya pasó de 48 h)", "ok": True, "ir": "n3", "fb": "Preciso: protege contra tromboembolismo, preserva la producción láctea y respeta la ventana del DIU."},
                            {"t": "Que las reinicie hoy mismo porque ya pasaron 48 horas del parto", "ok": False, "ir": "n2", "fb": "En mujeres que amamantan, los estrógenos están contraindicados hasta las 6 semanas (y desaconsejados 6 sem–6 meses)."},
                            {"t": "Que coloque un DIU de cobre hoy mismo en el consultorio en el día 12", "ok": False, "ir": "n2", "fb": "Entre 48 h y 4 semanas posparto se evita insertar DIU por mayor riesgo de perforación y expulsión."},
                        ],
                    },
                    "n3": {
                        "texto": "A las 48 horas te llama: cedió la fiebre y el dolor disminuyó notablemente. Al revisar tamizaje emocional notas ánimo estable, buena red de apoyo y EPDS de 4. ¿Cuándo programas su siguiente cita integral según ACOG CO 736?",
                        "opciones": [
                            {"t": "Darla de alta definitiva sin cita adicional ni signos de alarma", "ok": False, "ir": "n3", "fb": "Se requiere evaluación integral de cierre del cuarto trimestre y seguimiento de anticoncepción."},
                            {"t": "Posponer la revisión hasta los dos años del niño", "ok": False, "ir": "n3", "fb": "Demora innecesariamente el control integral posparto y reproductivo."},
                            {"t": "Completar el antibiótico, reforzar signos de alarma (absceso mamario, preeclampsia tardía, trombosis, depresión) y realizar visita integral antes de las 12 semanas", "ok": True, "ir": "fin", "fb": "Cierre ejemplar del cuarto trimestre y del Bloque 2 de Ginecología y Obstetricia R1."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste todo el Bloque 2 de GyO R1: control prenatal NOM-007, mecánica del parto, parto eutócico/HPP 2025, cardiotocografía NICHD y puerperio seguro con lactancia materna.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG — Committee Opinion No. 736: Optimizing Postpartum Care", "anio": 2018, "url": "https://journals.lww.com/greenjournal/Fulltext/2018/05000/ACOG_Committee_Opinion_No__736__Optimizing.42.aspx"},
                {"nombre": "ABM — Clinical Protocol #36: The Mastitis Spectrum (Revised 2022)", "anio": 2022, "url": "https://doi.org/10.1089/bfm.2022.29207.kbm"},
                {"nombre": "FDA — Drug Safety Communication: Codeine and Tramadol Use in Breastfeeding Women", "anio": 2017, "url": "https://www.fda.gov/drugs/postmarket-drug-safety-information-patients-and-providers/codeine-information"},
                {"nombre": "WHO — Medical Eligibility Criteria for Contraceptive Use (5th Edition)", "anio": 2015, "url": "https://www.who.int/publications/i/item/9789241549158"},
                {"nombre": "NOM-007-SSA2-2016 — Atención de la mujer durante el embarazo, parto y puerperio, y de la persona recién nacida (DOF)", "anio": 2016, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5432289&fecha=07/04/2016"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_gyo_block(2, build_lessons(), anio="R1")
