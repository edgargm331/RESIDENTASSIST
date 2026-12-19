"""Generador de Cirugía General R1 Bloque 6: Patología Anorrectal, Cabeza/Cuello y Vascular Básica.
Produce apps/study/galeria/cx-r1-b6.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,860–2,080 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r1-b6-svg-anorrectal",
        "Patología anorrectal benigna: hemorroides, fisura, absceso y fístula",
        "Línea pectínea · Goligher I–IV · Fisura aguda vs crónica · Drenaje urgente · Regla de Goodsall",
        [
            (
                "Hemorroides I–IV",
                "Internas (sobre línea pectínea, indoloras): I sangrado · II prolapso autorreducible · III reducible manual · IV irreductible",
                "Externas (bajo línea pectínea, dolor intenso si trombosan): escisión en <48–72 h si dolor severo; conservador después.",
            ),
            (
                "Fisura Anal",
                "90 % línea media posterior; atípica (lateral/múltiple) obliga a descartar Crohn, VIH, sífilis, tuberculosis o neoplasia",
                "Crónica (>6–8 sem): úlcera + papila hipertrófica + plicoma centinela; 1.ª línea: fibra, baños de asiento y diltiazem/nitroglicerina tópica.",
            ),
            (
                "Absceso Perianal",
                "Origen criptoglandular: perianal > isquiorrectal > interesfintérico > supraelevador · El antibiótico solo NO sustituye el drenaje",
                "Incisión y drenaje urgente lo más cerca posible del borde anal (acorta eventual fístula); vigilar signos de Fournier o sepsis.",
            ),
            (
                "Fístula y Goodsall",
                "30–40 % de abscesos evolucionan a fístula · Anterior: trayecto radial recto · Posterior: trayecto curvo hacia línea media posterior",
                "Regla práctica: la excepción anterior ocurre si el orificio externo está >3 cm del margen anal; nunca forzar el estilete.",
            ),
        ],
        nota="Todo dolor anal severo sin lesión visible exige exploración cuidadosa bajo anestesia para descartar absceso interesfintérico o sepsis perianal oculta.",
    )
    write_clinical_svg(
        "cx-r1-b6-svg-mama-tiroides",
        "Nódulo mamario, mastitis/absceso y abordaje inicial del nódulo tiroideo",
        "Triple evaluación · ACR BI-RADS · Mastitis vs absceso · TSH, US ACR TI-RADS y Bethesda",
        [
            (
                "Triple Evaluación",
                "1) Clínica (edad, fijación, piel, ganglios axilares) · 2) Imagen (US <30–40 a; mastografía >=40 a) · 3) Biopsia (Tru-Cut)",
                "Discordancia clínica-imagen-patología obliga a repetir o escalar el estudio; una mastografía normal NO excluye cáncer ante masa palpable.",
            ),
            (
                "ACR BI-RADS",
                "0 incompleto · 1–2 benigno · 3 probablemente benigno (<2 %, control 6 m) · 4 sospechoso (A/B/C) · 5 altamente sugestivo (>95 %)",
                "Toda lesión BI-RADS 4 o 5 requiere confirmación histológica con biopsia con aguja de corte (Tru-Cut), preferible a BAAF para receptores.",
            ),
            (
                "Mastitis y Absceso",
                "Mastitis lactacional: continuar lactancia/extracción + frío local + antibiótico antiestafilocócico si fiebre o >24–48 h sin mejoría",
                "Absceso mamario: aspiración guiada por US seriada o incisión/drenaje si >3–5 cm, multitabicado o piel necrosada; descartar carcinoma inflamatorio.",
            ),
            (
                "Nódulo Tiroideo",
                "Paso 1: TSH + ultrasonido cervical · TSH baja -> gammagrama (descartar nódulo tóxico) · TSH normal/alta -> estratificar ACR TI-RADS",
                "BAAF guiada por US según puntaje TI-RADS y tamaño (TR3 >=2.5 cm, TR4 >=1.5 cm, TR5 >=1.0 cm) y clasificar con sistema Bethesda I–VI.",
            ),
        ],
        nota="Nunca extirpes quirúrgicamente una masa mamaria sospechosa sin biopsia previa ni omitas la TSH antes de indicar punción de un nódulo tiroideo.",
    )
    write_clinical_svg(
        "cx-r1-b6-svg-vascular",
        "Patología vascular periférica: IVC, TVP, isquemia aguda y pie diabético",
        "CEAP y compresión · Wells y anticoagulación · Las 6 P (Rutherford) · IWGDF/PEDIS",
        [
            (
                "IVC (CEAP C0–C6)",
                "C1 telangiectasias · C2 várices · C3 edema · C4 cambios cutáneos · C5 úlcera cicatrizada · C6 úlcera venosa activa (maléolo medial)",
                "Antes de indicar terapia compresiva (30–40 mmHg), descarta enfermedad arterial periférica midiendo el índice tobillo-brazo (ITB).",
            ),
            (
                "TVP y Wells",
                "Wells <2 (improbable): dímero D · Wells >=2 (probable) o dímero D positivo: ultrasonido Doppler venoso con prueba de compresión",
                "Anticoagulación inmediata si alta sospecha y sin contraindicación; ACOD (apixabán/rivaroxabán) de 1.ª línea en la mayoría sin cáncer/SAF.",
            ),
            (
                "Isquemia Aguda (6 P)",
                "Pain (dolor) · Pallor (palidez) · Pulselessness (sin pulso) · Paresthesias · Paralysis · Poikilothermia (frialdad)",
                "Heparina IV no fraccionada inmediata + valorar Rutherford (I viable, IIa amenazada marginal, IIb inmediata, III irreversible = amputación).",
            ),
            (
                "Pie Diabético",
                "Evaluar perfusión (pulsos/ITB), neuropatía, profundidad/hueso (probe-to-bone) e infección (IDSA/IWGDF leve, moderada o severa)",
                "Infección grave, crepitación, gas en RX, absceso profundo o necrosis húmeda exigen desbridamiento quirúrgico urgente + antibiótico IV.",
            ),
        ],
        nota="La parálisis y las parestesias son los signos que definen urgencia de revascularización en isquemia aguda: el músculo esquelético tolera solo 4–6 h.",
    )
    write_clinical_svg(
        "cx-r1-b6-svg-cvc-drenajes",
        "Accesos vasculares ecoguiados, drenajes quirúrgicos y estomas básicos",
        "CVC en tiempo real · Línea arterial (Allen) · Activos vs pasivos · Vigilancia del estoma",
        [
            (
                "CVC Ecoguiado",
                "Máxima barrera estéril + clorhexidina 2 % + punción con US en tiempo real (eje corto o largo); yugular interna derecha de elección inicial",
                "Confirmar punta en unión cavoatrial (RX o ECG intracavitario) y descartar neumotórax o hematoma expansivo antes de infundir fármacos.",
            ),
            (
                "Línea Arterial",
                "Arteria radial de elección (alternativas: femoral, braquial, pedia); verificar perfusión colateral y usar US en choque o edema",
                "Calibrar transductor en eje flebostático (4.º espacio intercostal, línea axilar media) para PAM confiable y gasometrías seriadas.",
            ),
            (
                "Drenajes Quirúrgicos",
                "Pasivos (Penrose: capilaridad/gravedad, sistema abierto) vs Activos cerrados (Jackson-Pratt/Hemovac: succión negativa, menor infección)",
                "Vigilar cantidad, aspecto (seroso, hemático, bilioso, purulento, entérico) y permeabilidad; retirar tan pronto cese su utilidad clínica.",
            ),
            (
                "Estomas Básicos",
                "Ileostomía (CID, evertida 2–3 cm, gasto líquido 500–1,000 mL/d) vs Colostomía (CII, más plana, heces semisólidas/formadas)",
                "Normal: mucosa rosada/roja húmeda · Alarma: necrosis oscura, retracción, prolapso, dermatitis química o gasto alto >1,500 mL/d.",
            ),
        ],
        nota="Un drenaje quirúrgico jamás compensa una hemostasia deficiente ni sustituye una anastomosis segura; documenta siempre débito y calidad por turno.",
    )
    write_clinical_svg(
        "cx-r1-b6-svg-ambulatoria",
        "Cirugía ambulatoria y procedimientos menores seguros para el R1",
        "Lipomas y alertas de sarcoma · Quiste epidérmico · Ganglio linfático · Absceso · Circuncisión",
        [
            (
                "Lipoma vs Sarcoma",
                "Lipoma típico: subcutáneo, blando, móvil, <5 cm; enuclear/escindir con cápsula en líneas de tensión cutánea de Langer",
                "Alertas de sarcoma -> NO escindir sin RM y biopsia: tamaño >5 cm, localización subfascial/profunda, crecimiento rápido o doloroso.",
            ),
            (
                "Quiste Epidérmico",
                "Llamado 'quiste sebáceo': lesión intradérmica con poro central; en frío se extirpa en bloque incluyendo toda la cápsula y el poro",
                "Si está infectado o abscedado: solo incisión, drenaje y lavado (no sutura primaria ni resección forzada de pared friable); diferir escisión.",
            ),
            (
                "Biopsia Ganglionar",
                "Excisional (ganglio entero intacto en fresco para linfoma/patología) cuando persiste >4 sem, >1.5–2 cm, supraclavicular o duro",
                "En cabeza y cuello vigilar nervio espinal accesorio (triángulo posterior) y rama marginal mandibular; hemostasia prolija y envío adecuado.",
            ),
            (
                "Absceso / Circuncisión",
                "Absceso cutáneo: incisión suficiente, romper tabiques, lavado y empaquetamiento/cierre secundario; antibiótico solo si celulitis/sepsis",
                "Circuncisión: indicación médica (fimosis, balanitis recurrente, parafimosis); técnica de manguito/dorsal slit, frenillo hemostático y analgesia.",
            ),
        ],
        nota="La cirugía menor exige el mismo rigor que la cirugía mayor: consentimiento informado, asepsia, dosis máxima de anestésico local y envío a patología.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b6-patologia-anorrectal-benigna",
            "numero": 1,
            "anio": "R1",
            "bloque": 6,
            "titulo": "Patología anorrectal benigna frecuente",
            "subtitulo": "Enfermedad hemorroidal (grados I–IV), fisura anal aguda y crónica, abscesos perianales de drenaje urgente y fístula anal básica",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Anatomía del conducto anal, clasificación Goligher I–IV, tríada de fisura crónica, espacios de absceso perianal y regla de Goodsall",
            "preguntaInicial": "Un varón de 36 años acude a urgencias por dolor anal pulsátil progresivo de cuatro días, fiebre de 38.6 °C y aumento de volumen perianal indurado y eritematoso: ¿por qué los antibióticos solos fracasan, dónde colocas la incisión de drenaje y cuándo sospechas una complicación necrotizante?",
            "resumen": {
                "intro": "La patología anorrectal benigna representa una de las consultas más frecuentes en urgencias y consulta externa de Cirugía General, y exige una evaluación ordenada porque un error diagnóstico retrasa el drenaje de una sepsis perianal o enmascara una neoplasia colorrectal. Para el residente de primer año resulta indispensable dominar la anatomía de la línea pectínea, distinguir las cuatro presentaciones cardinales —enfermedad hemorroidal, fisura anal, absceso perianal y fístula anal— y ejecutar con seguridad el manejo conservador, el drenaje de urgencia y la referencia oportuna a coloproctología.",
                "secciones": [
                    {
                        "titulo": "Anatomía quirúrgica del conducto anal y exploración proctológica segura",
                        "rotulos": [
                            "Línea pectínea como frontera clave",
                            "Irrigación y drenaje venoso diferencial",
                            "Esfínter interno, externo y puborrectal",
                            "Evaluación proctológica y exclusión tumoral",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b6-svg-anorrectal",
                            "Esquema de patología anorrectal benigna: hemorroides Goligher I–IV, fisura anal, drenaje de absceso y regla de Goodsall.",
                        ),
                        "puntos": [
                            "La línea pectínea (dentada) marca la transición embriológica entre el endodermo rectal superior y el ectodermo del anodermo inferior. Por encima existe inervación autonómica visceral insensible al dolor agudo y epitelio columnar; por debajo hay inervación somática mediante ramas del nervio pudendo con alta sensibilidad dolorosa, lo que explica el cuadro clínico distinto entre lesiones internas y externas.",
                            "El drenaje venoso sigue la misma frontera: los plexos hemorroidales internos drenan hacia la vena rectal superior y el sistema porta, mientras los externos drenan por las venas rectales medias e inferiores hacia la cava inferior. De igual forma, el drenaje linfático proximal se dirige a ganglios mesentéricos inferiores y el distal a los ganglios inguinales superficiales, un dato esencial ante sospecha neoplásica.",
                            "El aparato esfinteriano comprende el esfínter anal interno (continuación del músculo liso circular rectal, involuntario, responsable del tono en reposo) y el esfínter externo (músculo estriado voluntario integrado con el puborrectal para formar el anillo anorrectal). Proteger la integridad muscular durante incisiones y drenajes evita la incontinencia fecal irreversible, una de las complicaciones más graves de la cirugía proctológica.",
                            "Toda valoración anorrectal inicia con historia dirigida (sangrado, prolapso, dolor con la defecación, secreción, hábitos intestinales, pérdida de peso, embarazo e inmunosupresión), seguida de inspección en posición de Sims o genu-pectoral, tacto rectal si el dolor lo permite y anoscopía. En pacientes mayores de cuarenta y cinco años, con anemia, pérdida ponderal o antecedentes familiares, se exige colonoscopía para excluir neoplasia colorrectal.",
                        ],
                    },
                    {
                        "titulo": "Enfermedad hemorroidal: clasificación de Goligher y manejo escalonado",
                        "rotulos": [
                            "Clasificación interna grados I a IV",
                            "Trombosis hemorroidal externa aguda",
                            "Tratamiento médico y procedimientos en consultorio",
                            "Indicaciones de hemorroidectomía quirúrgica",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-hemorragia-gi",
                            "Evaluación clínica de la hemorragia digestiva baja y diferenciación del sangrado rojo brillante de origen anorrectal benigno.",
                        ),
                        "puntos": [
                            "Las hemorroides son cojinetes vasculares fisiológicos ubicados típicamente en las posiciones anatómicas lateral izquierda, anterior derecha y posterior derecha que participan en la continencia fina. La enfermedad hemorroidal interna se clasifica según Goligher en grado I (sangrado rojo brillante sin prolapso), grado II (prolapso con la defecación que reduce espontáneamente), grado III (requiere reducción manual) y grado IV (prolapso permanente e irreductible).",
                            "Las hemorroides internas no complicadas causan rectorragia indolora sobre el papel o en el inodoro, sensación de cuerpo extraño y prurito por humedad mucosa; rara vez generan dolor agudo salvo estrangulamiento o trombosis. En contraste, la hemorroide externa trombosada produce dolor intenso de inicio súbito con nódulo azulado firme bajo la línea pectínea; si lleva menos de setenta y dos horas con dolor severo se indica escisión ambulatoria bajo anestesia local.",
                            "La primera línea para todos los grados según la guía ASCRS consiste en medidas dietéticas y de estilo de vida: fibra soluble de veinticinco a treinta y cinco gramos diarios, hidratación abundante, evitar pujo prolongado o lectura en el baño y baños de asiento tibios. En grados I, II y seleccionados grado III refractarios, los procedimientos de consultorio —principalmente ligadura con banda elástica— logran alta eficacia sin anestesia general.",
                            "La hemorroidectomía escisional (técnica abierta de Milligan-Morgan o cerrada de Ferguson) se reserva para enfermedad grado III sintomática refractaria, grado IV, enfermedad mixta extensa o hemorroides agudamente estranguladas con necrosis. Debe evitarse en lo posible la resección extensa de los tres paquetes en una sola sesión por riesgo de estenosis anal, y nunca se deben ligar ni extirpar lesiones situadas por debajo de la línea pectínea sin anestesia adecuada.",
                        ],
                    },
                    {
                        "titulo": "Fisura anal aguda y crónica: fisiopatología isquémica y escalamiento",
                        "rotulos": [
                            "Localización clásica frente a fisuras atípicas",
                            "Tríada de la fisura anal crónica",
                            "Manejo tópico relajante del esfínter interno",
                            "Opciones quirúrgicas ante refractariedad",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b6-svg-anorrectal",
                            "Diferenciación entre fisura anal típica posterior y fisura atípica lateral con indicación de descartar patología secundaria.",
                        ),
                        "puntos": [
                            "La fisura anal es una laceración longitudinal del anodermo distal a la línea pectínea que provoca dolor lacerante intenso durante y horas después de la defecación, acompañado de sangrado escaso en el papel higiénico. Cerca del noventa por ciento se localiza en la línea media posterior debido a menor perfusión vascular e hipertonía refleja del esfínter anal interno que perpetúa un ciclo de dolor, espasmo e isquemia.",
                            "Cuando una fisura se presenta en posición lateral, es múltiple, poco dolorosa, no cicatriza o muestra bordes indurados, se denomina atípica y obliga a descartar causas específicas como enfermedad de Crohn, tuberculosis, sífilis, infección por VIH, inmunosupresión o carcinoma epidermoide anal. En estos escenarios no debe realizarse ninguna esfinterotomía empírica antes de obtener biopsias y estudio etiológico dirigido.",
                            "Se considera aguda si evoluciona en menos de seis a ocho semanas y crónica cuando supera ese tiempo o presenta la tríada clásica: úlcera fibrótica profunda con fibras del esfínter interno visibles en su base, papila anal hipertrófica proximal y plicoma o hemorroide centinela distal. El manejo inicial en ambos escenarios incluye fibra, ablandadores de heces, analgesia, baños de asiento y relajación química con diltiazem tópico o nitroglicerina tópica.",
                            "Ante falla del tratamiento médico tras seis a ocho semanas de adherencia, la guía ASCRS respalda la toxina botulínica interesfintérica como alternativa segura sin daño muscular permanente o la esfinterotomía lateral interna (ELI) como estándar con mayor tasa de curación en pacientes con hipertonía documentada y continencia normal. En mujeres multíparas, ancianos o pacientes con incontinencia previa se prefiere colgajo de avance anocutáneo o toxina botulínica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 29 años refiere dolor anal agudo como 'vidrio molido' al evacuar desde hace tres meses. En la inspección separando suavemente los glúteos observas una úlcera en la línea media posterior con un colgajo cutáneo distal y fibras musculares blanquecinas en el fondo. ¿Cuál es el diagnóstico y la primera línea terapéutica?",
                            "respuesta": "Fisura anal crónica típica (tríada con úlcera crónica y plicoma centinela). Se inicia tratamiento conservador con fibra, hidratación, baños de asiento tibios y diltiazem o nitroglicerina tópicos durante 6 a 8 semanas antes de considerar toxina botulínica o esfinterotomía lateral interna.",
                        },
                    },
                    {
                        "titulo": "Abscesos anorrectales: fisiopatología criptoglandular y drenaje urgente",
                        "rotulos": [
                            "Clasificación por espacio anatómico",
                            "Principio de incisión y drenaje inmediato",
                            "Papel limitado de los antibióticos sistémicos",
                            "Signos de alarma de infección necrotizante",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-hemorragia-gi",
                            "Criterios de alarma hemodinámica y valoración integral en urgencias ante patología anorrectal aguda con sangrado o sepsis.",
                        ),
                        "puntos": [
                            "Alrededor del noventa por ciento de los abscesos anorrectales se originan por obstrucción e infección de las criptas y glándulas anales en el plano interesfintérico, desde donde el pus diseca hacia distintos espacios anatómicos. Los tipos principales en orden de frecuencia son perianal superficial, isquiorrectal, interesfintérico y supraelevador; los dos últimos pueden cursar con dolor pélvico profundo y pocos cambios cutáneos externos.",
                            "Todo absceso anorrectal diagnosticado requiere incisión y drenaje quirúrgico urgente como tratamiento definitivo; retrasar la cirugía hasta que la lesión fluctúe favorece la extensión hacia los espacios profundos o la sepsis. La incisión (en cruz o elíptica para evitar cierre prematuro de la piel) debe ubicarse lo más cerca posible del borde anal externo, respetando los esfínteres, para acortar el trayecto de una posible fístula futura.",
                            "En pacientes inmunocompetentes sin celulitis extensa ni datos de respuesta inflamatoria sistémica, los antibióticos no sustituyen ni complementan rutinariamente el drenaje adecuado. En cambio, se indican antibióticos adyuvantes tras drenar cuando existe celulitis perineal amplia, diabetes mal controlada, inmunosupresión, neutropenia, válvula protésica, enfermedad cardiaca de alto riesgo o sepsis sistémica, asegurando cobertura contra gramnegativos y anaerobios.",
                            "El residente debe evaluar con máxima alerta la presencia de dolor desproporcionado, crepitación subcutánea, eritema violáceo progresivo, bulas hemorrágicas, necrosis cutánea o choque, hallazgos que sugieren gangrena de Fournier o fascitis necrotizante perineal. Esta emergencia quirúrgica exige reanimación inmediata, antibióticos IV de amplio espectro con clindamicina y traslado urgente a quirófano para desbridamiento radical en bloque.",
                        ],
                    },
                    {
                        "titulo": "Fístula anal básica: regla de Goodsall y principios para el R1",
                        "rotulos": [
                            "Evolución natural tras un absceso drenado",
                            "Regla de Goodsall y su excepción clínica",
                            "Clasificación básica de Parks",
                            "Principios de referencia y protección esfinteriana",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b6-svg-anorrectal",
                            "Aplicación práctica de la regla de Goodsall para predecir la trayectoria de fístulas anales anteriores y posteriores.",
                        ),
                        "puntos": [
                            "Entre el treinta y el cuarenta por ciento de los abscesos perianales drenados evolucionan hacia una fístula anal crónica, un trayecto epitelizado que comunica la cripta interna con la piel perianal. Clínicamente se manifiesta como secreción purulenta o serohemática intermitente, prurito e irritación cutánea con episodios recurrentes de inflamación cuando el orificio externo se cierra temporalmente y vuelve a acumular pus.",
                            "La regla de Goodsall orienta el trayecto probable trazando una línea coronal transversa por el centro del ano: los orificios externos anteriores tienden a seguir un trayecto recto radial hacia la cripta más cercana, mientras los posteriores siguen una trayectoria curva en herradura hacia la línea media posterior. Su principal excepción son los orificios anteriores localizados a más de tres centímetros del margen anal, que pueden curvarse hacia la línea media posterior.",
                            "La clasificación de Parks divide las fístulas según su relación con el aparato esfinteriano en interesfintéricas (las más frecuentes), transesfintéricas, supraesfintéricas y extraesfintéricas. Para el cirujano general en formación, lo decisivo no es memorizar técnicas complejas sino reconocer cuándo una fístula es simple y baja (pocas fibras musculares involucradas) frente a una compleja, alta, anterior en mujeres o asociada a enfermedad de Crohn.",
                            "Durante la exploración nunca se debe forzar un estilete metálico a través del trayecto fistuloso porque puede crearse una falsa vía yatrogena. En fístulas simples y bajas fuera de sepsis aguda, la fistulotomía suele curar con bajo riesgo; ante sospecha de fístula compleja o recurrente se indica resonancia magnética pélvica o ultrasonido endoanal, colocación de setón de drenaje laxo si hay sepsis y referencia a coloproctología para procedimientos preservadores de esfínter.",
                        ],
                    },
                    {
                        "titulo": "Seguimiento posoperatorio, analgesia multimodal y prevención de errores",
                        "rotulos": [
                            "Cuidados locales y baños de asiento",
                            "Analgesia multimodal evitando estreñimiento",
                            "Manejo de retención urinaria y sangrado temprano",
                            "Criterios de urgencia para revaloración",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-hemorragia-gi",
                            "Monitorización posoperatoria de signos de alarma hemorrágica o infecciosa tras procedimientos anorrectales en urgencias y consulta.",
                        ),
                        "puntos": [
                            "Después del drenaje de un absceso o de una cirugía anorrectal menor, el cuidado local se basa en higiene suave con agua tibia después de cada evacuación, baños de asiento de diez a quince minutos dos o tres veces al día y cambio frecuente de gasa seca absorbente. No es necesario el empaquetamiento apretado repetitivo de la cavidad, el cual incrementa el dolor sin demostrar mejor tasa de cicatrización.",
                            "El dolor posoperatorio suele exacerbarse por espasmo esfinteriano y heces duras; por ello la analgesia multimodal combina paracetamol, antiinflamatorios no esteroideos si no existen contraindicaciones, relajantes tópicos en casos seleccionados y uso estrictamente limitado de opioides. Todo esquema con opioides debe acompañarse de fibra soluble, hidratación y laxantes osmóticos como polietilenglicol para impedir la impactación fecal.",
                            "La retención urinaria aguda es una complicación temprana frecuente tras cirugía anorrectal por reflejo doloroso del piso pélvico y sobrecarga hídrica perioperatoria; se previene limitando líquidos IV excesivos y controlando eficazmente el dolor. El sangrado secundario tardío puede ocurrir entre el día siete y catorce poshemorroidectomía al desprenderse la escara o caer la banda elástica, requiriendo valoración inmediata si es abundante o genera inestabilidad.",
                            "Todo paciente egresado debe recibir signos de alarma claros y escritos para regresar a urgencias: fiebre mayor a 38 °C, escalofríos, dolor perineal rápidamente progresivo, edema o cambio de coloración cutánea en escroto o glúteos, incapacidad para orinar por más de seis horas o rectorragia persistente con coágulos. Una comunicación directa y seguimiento estructurado previenen reingresos tardíos por sepsis o anemia aguda.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 54 años con diabetes tipo 2 mal controlada acude 48 horas después del drenaje superficial de un absceso perianal con fiebre de 39.1 °C, taquicardia de 124 lpm, dolor perineal insoportable y crepitación hacia la base del escroto. ¿Cuál es la conducta inmediata?",
                            "respuesta": "Sospecha de gangrena de Fournier (fascitis necrotizante perineal): iniciar reanimación con cristaloides, antibióticos IV de amplio espectro incluyendo clindamicina (efecto antitoxina), laboratorios y traslado urgente a quirófano para desbridamiento quirúrgico radical sin retraso por estudios de imagen.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen clínico comparativo de las cuatro patologías anorrectales benignas",
                    "columnas": ["Patología", "Síntoma cardinal", "Hallazgo clave", "Manejo inicial de elección"],
                    "filas": [
                        ["Hemorroides internas", "Rectorragia indolora / prolapso", "Cojinetes sobre línea pectínea (I–IV)", "Fibra/hábitos; ligadura con banda (I–III)"],
                        ["Trombosis externa", "Dolor agudo súbito", "Nódulo violáceo firme <72 h", "Escisión ambulatoria si <72 h y dolor severo"],
                        ["Fisura anal crónica", "Dolor lacerante posdefecación", "Úlcera posterior + plicoma centinela", "Baños de asiento + diltiazem/nitroglicerina"],
                        ["Absceso perianal", "Dolor pulsátil + fiebre", "Induración o fluctuación perianal", "Incisión y drenaje quirúrgico urgente"],
                        ["Fístula anal", "Secreción purulenta crónica", "Orificio externo (regla de Goodsall)", "RM si compleja; setón si sepsis; fistulotomía si simple"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar únicamente antibióticos orales y egresar a un paciente con absceso perianal fluctuante o profundo en lugar de drenarlo de urgencia.",
                    "Pasar por alto crepitación, dolor desproporcionado o eritema violáceo progresivo hacia escroto o periné (gangrena de Fournier).",
                    "Atribuir rectorragia en mayores de 45 años o con anemia exclusivamente a hemorroides sin solicitar colonoscopía para descartar cáncer.",
                    "Realizar esfinterotomía o fistulotomía agresiva ante una fisura atípica o fístula alta compleja con riesgo de incontinencia fecal.",
                ],
                "perlas": [
                    "La línea pectínea divide el anodermo doloroso somático inferior de la mucosa rectal insensible superior.",
                    "Todo absceso perianal exige drenaje quirúrgico urgente lo más cercano al margen anal para acortar eventuales fístulas.",
                    "Una hemorroide externa trombosada se escinde ambulatoriamente si tiene menos de 72 horas y dolor severo; después se maneja de forma conservadora.",
                    "Toda fisura anal lateral, múltiple o indolora es atípica hasta descartar Crohn, VIH, sífilis, tuberculosis o neoplasia.",
                    "Nunca fuerces un estilete metálico en una fístula anal: crea falsas vías y transforma un trayecto simple en uno complejo.",
                    "El sangrado rectal brillante en mayores de 45 años requiere descartar patología colónica proximal aunque existan hemorroides visibles.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al primer tema del Bloque 6 de Cirugía General R1: patología anorrectal benigna frecuente. Revisaremos cómo integrar la anatomía de la línea pectínea con el diagnóstico seguro y la toma de decisiones en hemorroides, fisura anal, abscesos perianales y fístulas básicas.",
                "puentes": [
                    "Comencemos por la anatomía esencial del conducto anal, la línea pectínea y cómo realizar una exploración proctológica ordenada.",
                    "Ahora repasemos la enfermedad hemorroidal interna según Goligher, el manejo de la trombosis externa aguda y cuándo indicar cirugía.",
                    "Enseguida analizaremos la fisura anal aguda y crónica, la tríada clásica y por qué una fisura atípica exige buscar causas secundarias.",
                    "Pasemos a la verdadera urgencia del bloque: los abscesos perianales, sus espacios anatómicos, el drenaje inmediato y las alertas de Fournier.",
                    "Después veremos la fístula anal básica, la regla de Goodsall y cómo evitar lesionar el aparato esfinteriano en la guardia.",
                    "Cerraremos con los cuidados posoperatorios, analgesia multimodal sin estreñimiento y signos de alarma para el egreso seguro.",
                ],
                "cierre": "En proctología del R1 tres reglas salvan pacientes: drena todo absceso sin esperar fluctuación, respeta siempre los esfínteres y nunca atribuyas un sangrado de riesgo únicamente a hemorroides sin estudiar el colon.",
            },
            "tarjetas": [
                card("¿Qué diferencias sensoriales y venosas establece la línea pectínea en el conducto anal?", "Por encima: inervación autonómica indolora y drenaje portal; por debajo: inervación pudenda somática muy dolorosa y drenaje sistémico cava."),
                card("¿Cómo clasifica Goligher los cuatro grados de enfermedad hemorroidal interna?", "I: sangrado sin prolapso; II: prolapso autorreducible; III: requiere reducción manual; IV: prolapso irreductible permanente."),
                card("¿Cuál es la ventana temporal clásica para escisión ambulatoria de una hemorroide externa trombosada?", "Menos de 48 a 72 horas desde el inicio del dolor severo; pasada esa ventana suele preferirse manejo conservador."),
                card("¿Cuál es el procedimiento de consultorio con mayor eficacia en hemorroides internas grados I a III refractarias?", "La ligadura con banda elástica aplicada siempre por encima de la línea pectínea para evitar dolor somático agudo."),
                card("¿Qué elementos conforman la tríada clásica de la fisura anal crónica?", "Úlcera anal profunda (>6–8 semanas), papila anal hipertrófica proximal y plicoma o hemorroide centinela distal."),
                card("¿Qué patologías obligan a descartarse ante una fisura anal lateral, múltiple o indolora?", "Enfermedad de Crohn, VIH, sífilis, tuberculosis y carcinoma epidermoide anal; nunca realizar esfinterotomía sin diagnóstico etiológico."),
                card("¿Cuál es la primera línea farmacológica tópica recomendada por ASCRS en fisura anal?", "Bloqueadores de canales de calcio tópicos (diltiazem o nifedipino) o nitroglicerina tópica junto con fibra y baños de asiento."),
                card("¿Dónde debe colocarse la incisión de drenaje de un absceso perianal y por qué?", "Lo más cerca posible del borde anal externo respetando el esfínter, para acortar el trayecto de una posible fístula posterior."),
                card("¿En qué pacientes con absceso perianal se añaden antibióticos sistémicos tras el drenaje quirúrgico?", "Celulitis extensa, inmunosupresión, diabetes descontrolada, neutropenia, válvula protésica, sepsis o datos sistémicos de infección."),
                card("¿Qué establece la regla de Goodsall para las fístulas anales?", "Orificios externos anteriores siguen trayecto recto radial; posteriores curvan hacia la línea media posterior (excepción: anteriores >3 cm)."),
                card("¿Por qué está contraindicado forzar un estilete metálico al explorar una fístula anal?", "Porque perfora tejidos sanos, crea falsas vías yatrogenas y puede convertir una fístula simple en una compleja."),
                card("¿Entre qué días posoperatorios suele presentarse el sangrado secundario tardío tras hemorroidectomía o ligadura?", "Entre los días 7 y 14, al desprenderse la escara mucosa o esfacelarse el tejido ligado."),
            ],
            "preguntas": [
                preg(
                    "Varón de 42 años con sangrado rojo brillante indoloro al evacuar y prolapso rectal durante el esfuerzo que requiere reducción digital para regresar al conducto anal. ¿Qué grado de Goligher corresponde y qué manejo ambulatorio de primera línea consideras si falla la fibra?",
                    [
                        "Grado II; esfinterotomía lateral interna inmediata",
                        "Grado III; ligadura con banda elástica o hemorroidectomía según sintomatología y fracaso conservador",
                        "Grado IV; escisión urgente en urgencias bajo anestesia local",
                        "Grado I; antibióticos orales y baños fríos",
                    ],
                    1,
                    "La necesidad de reducción manual define hemorroides internas grado III; tras optimizar fibra y hábitos se evalúa ligadura con banda elástica o hemorroidectomía quirúrgica.",
                ),
                preg(
                    "Un paciente de 31 años acude con dolor anal agudo intensísimo iniciado hace 24 horas y se observa un nódulo azulado firme y muy doloroso en el margen anal externo compatible con trombosis hemorroidal externa. ¿Cuál es la mejor conducta?",
                    [
                        "Ligadura con banda elástica sobre el nódulo externo",
                        "Observación con antibióticos orales durante dos semanas",
                        "Escisión elíptica ambulatoria completa del trombo y cojinete bajo anestesia local",
                        "Esfinterotomía lateral interna en quirófano",
                    ],
                    2,
                    "En las primeras 48–72 horas con dolor intenso, la escisión completa del paquete trombosado brinda alivio rápido y menor recurrencia que la simple incisión; nunca se liga bajo la línea pectínea.",
                ),
                preg(
                    "Mujer de 34 años con dolor anal crónico durante 10 semanas y dos fisuras laterales profundas con secreción mucosa y pérdida de 5 kg. ¿Cuál es el paso correcto?",
                    [
                        "Realizar esfinterotomía lateral interna bilateral de urgencia",
                        "Indicar únicamente pomada de esteroides por tres meses",
                        "Clasificarlas como hemorroides internas grado IV",
                        "Considerarlas fisuras atípicas y estudiar enfermedad de Crohn, VIH, sífilis, tuberculosis o neoplasia antes de cualquier cirugía esfinteriana",
                    ],
                    3,
                    "Las fisuras laterales o múltiples son atípicas y exigen descartar etiologías secundarias; una esfinterotomía empírica en Crohn o infección puede provocar sepsis e incontinencia.",
                ),
                preg(
                    "Un varón de 39 años sin comorbilidades acude con absceso perianal superficial bien delimitado de 3 cm, temperatura 37.9 °C y sin celulitis extensa ni datos de sepsis. ¿Cuál es el tratamiento correcto?",
                    [
                        "Incisión y drenaje quirúrgico adecuado cerca del margen anal sin necesidad rutinaria de antibióticos sistémicos",
                        "Esquema de amoxicilina-clavulanato oral por 10 días y cita de control en dos semanas",
                        "Punción con aguja fina y envío a casa sin abrir la cavidad",
                        "Fistulotomía radical extensa de todo el esfínter externo en el mismo acto",
                    ],
                    0,
                    "El drenaje quirúrgico es el pilar terapéutico; en pacientes sanos sin celulitis amplia ni sepsis, los antibióticos adyuvantes no son necesarios de rutina.",
                ),
                preg(
                    "Según la regla de Goodsall, una fístula anal con orificio externo situado en posición posterolateral izquierda a 2 cm del borde anal probablemente tiene su orificio interno en:",
                    [
                        "La cripta anterior derecha siguiendo un trayecto recto",
                        "La línea media posterior siguiendo un trayecto curvo",
                        "La línea media anterior por encima del músculo puborrectal",
                        "El borde lateral izquierdo sin comunicación con ninguna cripta",
                    ],
                    1,
                    "Los orificios posteriores curvan característicamente hacia la línea media posterior, donde suele ubicarse la cripta de origen.",
                ),
                preg(
                    "¿Cuál de los siguientes pacientes con rectorragia y hemorroides internas grado II visibles en anoscopía requiere colonoscopía obligatoria antes de atribuir todo el sangrado a las hemorroides?",
                    [
                        "Mujer de 24 años embarazada sin antecedentes familiares ni anemia",
                        "Varón de 27 años con fisura aguda posterior y hemoglobina normal",
                        "Varón de 56 años con anemia microcítica ferropénica y pérdida de peso de 6 kg en cuatro meses",
                        "Mujer de 28 años con sangrado escaso único tras estreñimiento agudo",
                    ],
                    2,
                    "La edad >=45 años, la anemia ferropénica y la pérdida ponderal son datos de alarma que exigen descartar neoplasia colorrectal con colonoscopía.",
                ),
                preg(
                    "¿Por qué se prefiere realizar una incisión de drenaje cerca del margen anal en lugar de en la zona más lateral del glúteo ante un absceso perianal?",
                    [
                        "Porque permite cerrar la piel con sutura no absorbible inmediatamente",
                        "Porque evita la necesidad de anestesia local o regional",
                        "Porque reduce la longitud de un eventual trayecto fistuloso posterior",
                        "Porque garantiza que nunca aparecerá una fístula crónica",
                    ],
                    2,
                    "Drenar cerca del borde anal mantiene el trayecto potencial más corto, facilitando un futuro tratamiento con menor riesgo esfinteriano.",
                ),
                preg(
                    "Un paciente refiere dolor pélvico profundo intenso y fiebre de 38.8 °C, pero la piel perianal luce casi normal. Al tacto rectal hay una masa fluctuante muy dolorosa por arriba del plano mucoso inferior. ¿Qué diagnóstico debes sospechar y cómo se confirma mejor si es estable?",
                    [
                        "Fisura anal aguda simple; se confirma con baños de asiento",
                        "Absceso interesfintérico o supraelevador profundo; confirmar con TC pélvica o RM antes del drenaje planificado en quirófano",
                        "Hemorroide externa trombosada; se resuelve con hielo local",
                        "Plicoma cutáneo benigno; no requiere valoración adicional",
                    ],
                    1,
                    "Los abscesos profundos interesfintéricos o supraelevadores causan pocos signos cutáneos pero fiebre y dolor intenso; la imagen pélvica define la ruta segura de drenaje.",
                ),
            ],
            "caso": {
                "titulo": "Urgencias quirúrgicas: dolor perianal agudo y sospecha de sepsis",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Varón de 48 años con diabetes tipo 2 acude a urgencias por dolor perianal pulsátil de cinco días, fiebre de 38.7 °C, FC 108 lpm y TA 114/68 mmHg. A la inspección hay un área indurada, caliente y eritematosa de 5 cm en el cuadrante posterolateral derecho perianal con celulitis circundante. No hay crepitación ni necrosis cutánea. ¿Cuál es tu conducta inicial?",
                        "opciones": [
                            {
                                "t": "Planear incisión y drenaje quirúrgico urgente cerca del margen anal, iniciar antibióticos IV de amplio espectro por diabetes y celulitis extensa, y solicitar laboratorios basales incluyendo glucosa y lactato",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Decisión impecable: el absceso exige drenaje urgente y, por diabetes más celulitis amplia y datos sistémicos, sí amerita antibioticoterapia adyuvante.",
                            },
                            {
                                "t": "Indicar cefalexina oral por siete días y citar en consulta externa cuando el absceso esté más fluctuante",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error peligroso: esperar fluctuación con antibióticos solos en un paciente diabético permite que el pus disecte planos profundos y progrese a fascitis necrotizante.",
                            },
                            {
                                "t": "Aspirar 2 mL de pus con jeringa en urgencias y darlo de alta con analgesia",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Insuficiente: la aspiración no evacua tabiques ni proporciona control adecuado de foco en un absceso perianal diabético.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "En quirófano realizas drenaje adecuado mediante incisión elíptica medial cerca del borde anal, rompes loculación con el dedo, lavas abundantemente y tomas cultivo del material purulento. Observas pus espeso pero tejido muscular rosado y sangrante, sin fascia necrótica. ¿Qué conducta posoperatoria inmediata evitas?",
                        "opciones": [
                            {
                                "t": "Dejar la herida abierta para cicatrización por segunda intención, indicar baños de asiento tibios, control glucémico estricto y analgesia multimodal con laxante osmótico",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Excelente manejo integral que asegura drenaje continuo, confort y control metabólico.",
                            },
                            {
                                "t": "Cerrar herméticamente la piel con sutura nylon 3-0 para mejorar el resultado estético",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Error crítico: el cierre primario de un absceso drenado atrapa infección residual y provoca recurrencia temprana o sepsis.",
                            },
                            {
                                "t": "Realizar una fistulotomía profunda inmediata atravesando todo el esfínter externo sin visualizar claramente el trayecto",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Alto riesgo de falsa vía e incontinencia fecal; en fase aguda inflamatoria nunca se fuerza la búsqueda agresiva de fístula.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Seis semanas después el paciente regresa a consulta sin fiebre, pero refiere secreción seropurulenta intermitente por el sitio del drenaje. Hay un pequeño orificio externo posterolateral derecho a 2 cm del margen anal. ¿Cómo orientas el diagnóstico y qué estudio o paso sigue?",
                        "opciones": [
                            {
                                "t": "Reconoces una probable fístula anal crónica; según Goodsall esperas trayecto curvo hacia la línea media posterior y solicitas RM pélvica o US endoanal si sospechas complejidad antes de definir fistulotomía simple o referencia a coloproctología",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Razonamiento quirúrgico sólido: integraste la evolución natural del absceso, la regla de Goodsall y la preservación del aparato esfinteriano.",
                            },
                            {
                                "t": "Introduces a la fuerza un estilete metálico en el consultorio hasta abrir el trayecto hacia el recto",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Riesgo severo de falsa vía, sangrado y lesión muscular evitable.",
                            },
                            {
                                "t": "Prescribes un ciclo de ciprofloxacino por un mes para que la fístula cierre espontáneamente de forma definitiva",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Un trayecto fistuloso epitelizado no se resuelve con antibióticos prolongados.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con criterio quirúrgico de primer nivel. Drenaste oportunamente el absceso en un paciente diabético, evitaste cierre primario y lesiones esfinterianas, y orientaste adecuadamente la fístula anal subsecuente.",
                    },
                },
            },
            "guias": [
                {"nombre": "ASCRS — Clinical Practice Guidelines for the Management of Anorectal Abscess, Fistula-in-Ano, and Rectovaginal Fistula", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35732009/"},
                {"nombre": "ASCRS — Clinical Practice Guidelines for the Management of Anal Fissures", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/36315510/"},
                {"nombre": "ASCRS — Clinical Practice Guidelines for the Management of Hemorrhoids", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/29420423/"},
                {"nombre": "ASCRS — Portal Oficial de Recursos Clínicos en Coloproctología", "anio": 2024, "url": "https://fascrs.org/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b6-mama-tiroides-basica",
            "numero": 2,
            "anio": "R1",
            "bloque": 6,
            "titulo": "Patología quirúrgica básica de mama y tiroides",
            "subtitulo": "Abordaje del nódulo mamario mediante triple evaluación, mastitis/absceso mamario y estudio inicial del nódulo tiroideo",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Triple evaluación mamaria y categorías ACR BI-RADS, manejo de mastitis/absceso lactacional y algoritmo TSH/TI-RADS/Bethesda para nódulo tiroideo",
            "preguntaInicial": "Una mujer de 46 años consulta por un nódulo mamario duro en cuadrante superoexterno y, por otra parte, una paciente de 38 años presenta un nódulo tiroideo incidental de 1.8 cm en ultrasonido: ¿qué secuencia diagnóstica exige cada caso antes de proponer una biopsia o cirugía?",
            "resumen": {
                "intro": "La evaluación inicial del nódulo mamario, la patología infecciosa de la mama y el estudio del nódulo tiroideo forman parte cotidiana de la consulta externa y la guardia del cirujano general. En ambos órganos, el objetivo primordial del residente de primer año es aplicar algoritmos estandarizados basados en evidencia —la triple evaluación con ACR BI-RADS en mama y la dupla TSH más ultrasonido ACR TI-RADS con Bethesda en tiroides— para diagnosticar a tiempo lesiones malignas sin someter a pacientes con enfermedad benigna a cirugías innecesarias o mal planeadas.",
                "secciones": [
                    {
                        "titulo": "Nódulo mamario: fundamentos de la triple evaluación diagnóstica",
                        "rotulos": [
                            "Anamnesis y factores de riesgo mamario",
                            "Exploración clínica sistematizada mama y axila",
                            "Selección racional de ultrasonido y mastografía",
                            "Concordancia obligatoria clínico-imagen-patología",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b6-svg-mama-tiroides",
                            "Algoritmo comparativo de abordaje del nódulo mamario (triple evaluación y BI-RADS), mastitis/absceso y nódulo tiroideo (TSH y TI-RADS).",
                        ),
                        "puntos": [
                            "Toda valoración de una masa mamaria comienza con una historia enfocada en la duración, relación con el ciclo menstrual, descarga sanguinolenta unilateral por un solo conducto, historia personal o familiar de cáncer de mama u ovario, edad de menarca, paridad, lactancia y uso de terapia hormonal. Sin embargo, la ausencia de factores de riesgo nunca descarta neoplasia ante una lesión palpable clínicamente sospechosa.",
                            "La exploración física abarca inspección sentada con brazos relajados, elevados y en cadera para detectar retracción cutánea o del pezón, piel de naranja o asimetrías, seguida de palpación sistemática en decúbito dorsal de los cuatro cuadrantes, complejo areola-pezón y regiones axilar, supraclavicular e infraclavicular. Documenta tamaño en centímetros, localización horaria, distancia al pezón, consistencia, bordes y fijación a piel o plano profundo.",
                            "La elección del estudio de imagen inicial depende de la edad: en mujeres menores de treinta a cuarenta años, embarazadas o lactantes se prioriza el ultrasonido mamario por mayor densidad glandular y diferenciación entre lesión quística y sólida. En mujeres de cuarenta años o más se indica mastografía diagnóstica bilateral complementada con ultrasonido dirigido; una mastografía negativa jamás descarta cáncer si persiste una masa palpable.",
                            "La triple evaluación integra exploración clínica, imagen y muestreo tisular con alta sensibilidad combinada cuando los tres componentes son concordantes. Si existe discordancia —por ejemplo un nódulo duro y fijo con biopsia benigna inespecífica o imagen sospechosa— se prohíbe cerrar el caso como benigno y debe repetirse la biopsia dirigida o considerar escisión diagnóstica guiada tras discusión multidisciplinaria.",
                        ],
                    },
                    {
                        "titulo": "Categorías ACR BI-RADS y selección adecuada de biopsia mamaria",
                        "rotulos": [
                            "Interpretación práctica de BI-RADS 0 a 6",
                            "Manejo diferenciado de lesiones quísticas y sólidas",
                            "Superioridad de biopsia con aguja de corte (Tru-Cut)",
                            "Errores frecuentes antes de una resección",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b4-tiroides-eje",
                            "Principios de correlación entre evaluación endocrina, estratificación ecográfica y confirmación citohistológica en patología de cabeza, cuello y mama.",
                        ),
                        "puntos": [
                            "El sistema ACR BI-RADS estandariza el riesgo de malignidad y dicta la conducta: 0 requiere imágenes adicionales; 1 y 2 son negativos o benignos con tamizaje rutinario; 3 es probablemente benigno (riesgo menor al dos por ciento) con vigilancia en seis meses; 4 es sospechoso subdividido en 4A, 4B y 4C; 5 es altamente sugestivo de malignidad (más del noventa y cinco por ciento) y 6 corresponde a cáncer ya confirmado.",
                            "Ante un quiste simple anecoico bien circunscrito con refuerzo acústico posterior (BI-RADS 2), no se requiere biopsia salvo aspiración por dolor sintomático. En cambio, un quiste complejo con componentes sólidos, tabiques gruesos o paredes irregulares, así como los nódulos sólidos con bordes espiculados, orientación no paralela (más alto que ancho), sombra posterior o microcalcificaciones sospechosas, obligan a estudio histológico.",
                            "En toda lesión BI-RADS 4 o 5 se prefiere la biopsia con aguja de corte (Tru-Cut) guiada por ultrasonido o estereotaxia sobre la biopsia por aspiración con aguja fina (BAAF). La biopsia de corte preserva la arquitectura tisular, distingue carcinoma in situ de invasor y permite determinar receptores hormonales de estrógeno, progesterona y HER2 indispensables para planificar neoadyuvancia o cirugía definitiva.",
                            "Realizar una biopsia escisional abierta a ciegas como primer gesto ante una masa sospechosa constituye un error técnico serio porque distorsiona el drenaje linfático, dificulta la futura biopsia de ganglio centinela y compromete márgenes oncológicos. Si se trata de un probable fibroadenoma en mujer joven con BI-RADS 3, el seguimiento clínico-ecográfico semestral es seguro salvo crecimiento rápido, dolor severo o sospecha de tumor filodes.",
                        ],
                    },
                    {
                        "titulo": "Mastitis aguda, absceso mamario y diagnóstico diferencial crítico",
                        "rotulos": [
                            "Espectro de mastitis lactacional y no lactacional",
                            "Terapia conservadora y drenaje ecoguiado del absceso",
                            "Indicaciones de incisión quirúrgica abierta",
                            "Descarte obligatorio de carcinoma inflamatorio",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b6-svg-mama-tiroides",
                            "Diferenciación operativa entre mastitis inflamatoria, absceso mamario drenable por punción ecoguiada y carcinoma inflamatorio.",
                        ),
                        "puntos": [
                            "La mastitis lactacional afecta frecuentemente las primeras semanas posparto por estasis láctea e infección ascendente principalmente por Staphylococcus aureus. Según los protocolos actuales, las medidas iniciales incluyen vaciamiento fisiológico manteniendo la lactancia o extracción suave, analgesia antiinflamatoria y frío local para reducir el edema; se añade antibiótico antiestafilocócico (dicloxacilina, cefalexina o clindamicina en alérgicas) ante fiebre, síntomas sistémicos o ausencia de mejoría en veinticuatro a cuarenta y ocho horas.",
                            "La falta de respuesta a tratamiento antibiótico o la presencia de una masa fluctuante obliga a realizar ultrasonido mamario para descartar absceso. Los abscesos uniloculados o menores de tres a cinco centímetros sin necrosis cutánea se tratan preferentemente con aspiración percutánea guiada por ultrasonido (a menudo seriada cada dos a cuatro días), envío de cultivo y antibiótico dirigido, logrando menor dolor y mejor resultado cosmético que la incisión abierta.",
                            "La incisión y drenaje quirúrgico se reservan para abscesos muy grandes, multitabicados con fracaso de aspiraciones repetidas, sepsis grave o piel adelgazada con necrosis inminente. La incisión se planea estética (periareolar o paralela a los pliegues cutáneos), tomando siempre biopsia de la pared del absceso si la paciente no está lactando o si el cuadro es atípico o recurrente.",
                            "Ante cualquier mama difusamente eritematosa, edematosa con aspecto de piel de naranja y calor local que no cede tras siete a catorce días de antibioticoterapia adecuada —especialmente fuera del posparto— debe sospecharse carcinoma inflamatorio de mama. Esta neoplasia agresiva exige mastografía, ultrasonido y biopsia cutánea en sacabocados (punch) para detectar émbolos tumorales linfáticos dérmicos antes de iniciar quimioterapia neoadyuvante.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 52 años sin antecedente de lactancia recibe diez días de cefalexina por supuesta 'mastitis', pero persiste con mama derecha enrojecida, indurada, piel de naranja y ganglio axilar palpable de 2 cm sin fiebre ni colección en el ultrasonido. ¿Cuál es la conducta correcta?",
                            "respuesta": "Sospecha de carcinoma inflamatorio de mama: no continuar ciclos empíricos repetidos de antibióticos; realizar mastografía diagnóstica bilateral, biopsia Tru-Cut de cualquier masa o axila y biopsia cutánea en sacabocados (punch) para descartar invasión linfática dérmica.",
                        },
                    },
                    {
                        "titulo": "Estudio inicial del nódulo tiroideo: TSH, función y ultrasonido",
                        "rotulos": [
                            "Evaluación clínica y factores de riesgo de cáncer",
                            "Papel decisivo de la TSH como primer paso",
                            "Conducta ante nódulo hiperfuncionante",
                            "Descarte de linfadenopatía cervical sospechosa",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b4-tiroides-eje",
                            "Eje hipotálamo-hipófisis-tiroides y algoritmo diagnóstico inicial basado en TSH sérica ante un nódulo tiroideo.",
                        ),
                        "puntos": [
                            "Los nódulos tiroideos son extraordinariamente frecuentes en la población adulta y alrededor del noventa al noventa y cinco por ciento son benignos. En el interrogatorio indaga antecedentes de radiación en cabeza o cuello durante la infancia, historia familiar de carcinoma papilar, medular o síndromes MEN-2, crecimiento rápido, disfonía, disfagia, disnea o sensación de masa fija al examen cervical.",
                            "El primer estudio bioquímico obligatorio ante todo nódulo tiroideo descubierto por palpación o incidentaloma es la medición sérica de hormona estimulante de la tiroides (TSH). No se recomienda solicitar tiroglobulina ni anticuerpos de forma indiscriminada para diferenciar malignidad, mientras la calcitonina solo se solicita ante historia familiar de carcinoma medular, MEN-2 o sospecha clínica específica.",
                            "Si la TSH se encuentra suprimida (baja), el siguiente paso es un gammagrama tiroideo con tecnecio-99m o yodo-123 para determinar si el nódulo es hiperfuncionante ('caliente'). Los nódulos calientes tienen un riesgo de malignidad muy bajo (<1 %) y generalmente no requieren biopsia por aspiración, sino tratamiento dirigido del hipertiroidismo mediante yodo radiactivo, cirugía o antitiroideos.",
                            "Si la TSH es normal o elevada, se procede a ultrasonido de cuello de alta resolución que evalúe no solo el parénquima tiroideo y el nódulo dominante, sino también sistemáticamente los compartimentos ganglionares cervicales central y lateral. La presencia de adenopatías redondeadas sin hilio graso, con microcalcificaciones, quísticas o hipervasculares aumenta drásticamente la probabilidad de carcinoma diferenciado con metástasis ganglionar.",
                        ],
                    },
                    {
                        "titulo": "Estratificación ecográfica ACR TI-RADS y citología Bethesda",
                        "rotulos": [
                            "Cinco características ecográficas ACR TI-RADS",
                            "Umbrales de tamaño para indicar BAAF ecoguiada",
                            "Categorías citológicas Bethesda I a VI",
                            "Seguimiento frente a indicación quirúrgica",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b6-svg-mama-tiroides",
                            "Criterios ACR TI-RADS de estratificación de riesgo y correlación operativa con las categorías citológicas del sistema Bethesda.",
                        ),
                        "puntos": [
                            "El sistema ACR TI-RADS asigna puntos en cinco dominios ecográficos: composición (sólido = 2), ecogenicidad (muy hipoecogénico = 3), forma (más alto que ancho = 3), márgenes (lobulado, irregular o extensión extratiroidea = 2–3) y focos ecogénicos (microcalcificaciones punteadas = 3). La suma clasifica el riesgo desde TR1 (benigno, 0 puntos) y TR2 (no sospechoso, 2 puntos) hasta TR5 (altamente sospechoso, >=7 puntos).",
                            "No todo nódulo tiroideo debe puncionarse: la BAAF guiada por ultrasonido se reserva según categoría y diámetro máximo en TR3 (>=2.5 cm), TR4 (>=1.5 cm) y TR5 (>=1.0 cm), mientras los nódulos TR1 y TR2 no requieren biopsia salvo síntomas compresivos. En lesiones limítrofes (p. ej. TR3 de 1.5–2.4 cm o TR4 de 1.0–1.4 cm) se indica vigilancia ecográfica seriada.",
                            "La citología se informa mediante el sistema Bethesda en seis categorías con riesgo creciente de malignidad: I (no diagnóstica, repetir BAAF en 1–3 meses), II (benigna, seguimiento ecográfico), III (atipia de significado indeterminado, repetir o prueba molecular), IV (neoplasia folicular, pruebas moleculares o lobectomía diagnóstica), V (sospechosa de malignidad, cirugía) y VI (maligna, tiroidectomía según estadificación).",
                            "Para el cirujano general es fundamental comprender que la BAAF no distingue adenoma folicular de carcinoma folicular porque este diagnóstico exige demostrar invasión capsular o vascular en el espécimen quirúrgico completo. Por ello, los nódulos Bethesda IV sin perfil molecular favorable suelen requerir hemitiroidectomía diagnóstica con estudio histopatológico definitivo antes de decidir completar una tiroidectomía total.",
                        ],
                    },
                    {
                        "titulo": "Preparación preoperatoria básica y signos de alarma en cirugía cervical",
                        "rotulos": [
                            "Estudios mínimos previos a tiroidectomía",
                            "Cuidados y anatomía crítica del cuello",
                            "Reconocimiento del hematoma cervical expansivo",
                            "Hipocalcemia aguda posoperatoria básica",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b4-tiroides-eje",
                            "Integración anatómica y fisiológica preoperatoria previa a cirugía tiroidea: eutiroidismo, vía aérea y riesgo nervioso/paratiroideo.",
                        ),
                        "puntos": [
                            "Antes de una resección tiroidea electiva el paciente debe encontrarse idealmente eutiroideo para evitar una tormenta tiroidea intraoperatoria o posoperatoria. Además, se valora la voz preoperatoria documentando cualquier disfonía, y se indica laringoscopía en pacientes con cambios vocales, antecedente de cirugía cervical previa o sospecha ecográfica de extensión extratiroidea posterior.",
                            "Dos estructuras determinan la morbilidad característica de la cirugía tiroidea: el nervio laríngeo recurrente (cuya lesión unilateral produce disfonía y bilateral origina obstrucción crítica de la vía aérea) y las glándulas paratiroides (cuya desvascularización o resección inadvertida produce hipocalcemia sintomática). Aunque el R1 no realiza la disección definitiva solo, debe vigilar ambas funciones desde la sala de recuperación.",
                            "La emergencia posoperatoria más letal tras cirugía tiroidea es el hematoma cervical expansivo que comprime la tráquea y obstruye el retorno venoso laríngeo. Si un paciente presenta aumento de volumen tenso en el cuello, agitación, sensación de asfixia o estridor en las primeras veinticuatro horas, NO se pierde tiempo pidiendo tomografía ni esperando quirófano: se retiran suturas y clips en la cama del paciente para descomprimir de inmediato y asegurar la vía aérea.",
                            "Durante las primeras cuarenta y ocho horas posoperatorias de una tiroidectomía total se vigila activamente la hipocalcemia mediante síntomas tempranos (parestesias periorales y acrales, signo de Chvostek o Trousseau) y niveles de calcio sérico ionizado o corregido. La hipocalcemia leve asintomática se maneja con calcio y vitamina D oral; la tetania, espasmo laríngeo o QT prolongado exigen gluconato de calcio IV inmediato.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente de 41 años operado hace cuatro horas de tiroidectomía total presenta súbitamente agitación extrema, aumento de volumen tenso y brillante en la herida cervical, disnea intensa y estridor inspiratorio. ¿Cuál es la primera acción salvadora en piso?",
                            "respuesta": "Abrir inmediatamente la herida quirúrgica en la cabecera del paciente retirando suturas cutáneas y planos musculares para evacuar el hematoma compresivo y descomprimir la tráquea, preparando simultáneamente intubación endotraqueal y traslado a quirófano para hemostasia definitiva.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo: umbrales de biopsia en ACR BI-RADS y ACR TI-RADS",
                    "columnas": ["Sistema", "Categoría", "Significado / riesgo", "Conducta principal"],
                    "filas": [
                        ["ACR BI-RADS", "3", "Probablemente benigno (<2 %)", "Vigilancia clínico-imagen en 6 meses"],
                        ["ACR BI-RADS", "4A–4C / 5", "Sospechoso a muy sugestivo", "Biopsia Tru-Cut obligatoria previa a cirugía"],
                        ["ACR TI-RADS", "TR1 / TR2", "Benigno / no sospechoso", "No requiere BAAF ni seguimiento estricto"],
                        ["ACR TI-RADS", "TR3", "Levemente sospechoso", "BAAF si >=2.5 cm; seguimiento si >=1.5 cm"],
                        ["ACR TI-RADS", "TR4 / TR5", "Moderada / altamente sospechoso", "BAAF si TR4 >=1.5 cm o TR5 >=1.0 cm"],
                    ],
                },
                "banderas_rojas": [
                    "Confiar en una mastografía negativa para tranquilizar y dar de alta a una paciente con un nódulo mamario duro y palpable.",
                    "Realizar una resección quirúrgica abierta sin biopsia Tru-Cut previa ante una lesión mamaria BI-RADS 4 o 5.",
                    "Continuar múltiples ciclos de antibióticos por 'mastitis' refractaria fuera de la lactancia sin descartar carcinoma inflamatorio.",
                    "Indicar BAAF de un nódulo tiroideo antes de medir la TSH sérica y descartar un nódulo hiperfuncionante en gammagrama.",
                    "Esperar tomografía o sala de quirófano en lugar de abrir la herida en la cama ante un hematoma cervical expansivo con estridor.",
                ],
                "perlas": [
                    "La triple evaluación mamaria (clínica + imagen + biopsia) exige concordancia: si un componente discrepa, continúa el estudio.",
                    "En lesiones BI-RADS 4 o 5 usa siempre biopsia con aguja de corte (Tru-Cut) para obtener arquitectura y receptores hormonales.",
                    "En mastitis lactacional con absceso pequeño, la aspiración ecoguiada seriada preserva mejor la lactancia y la cosmética que la incisión abierta.",
                    "El primer estudio de laboratorio ante todo nódulo tiroideo es la TSH; solo con TSH baja se pide gammagrama antes de considerar biopsia.",
                    "En ACR TI-RADS se puncionan TR3 >=2.5 cm, TR4 >=1.5 cm y TR5 >=1.0 cm; los nódulos calientes casi nunca son malignos.",
                    "Ante estridor y cuello tenso posoperatorio tras tiroidectomía, abre de inmediato la herida en la cabecera para salvar la vía aérea.",
                ],
            },
            "guion": {
                "entrada": "Continuamos el Bloque 6 de Cirugía General R1 con la patología quirúrgica básica de mama y tiroides. Dos escenarios de alta prevalencia en consulta externa donde el orden diagnóstico evita retrasar cánceres y previene cirugías innecesarias.",
                "puentes": [
                    "Empecemos por la triple evaluación del nódulo mamario y cómo escoger correctamente entre ultrasonido y mastografía según la edad.",
                    "A continuación revisemos el sistema ACR BI-RADS y por qué la biopsia Tru-Cut supera a la BAAF y a la escisión a ciegas.",
                    "Pasemos a la mastitis y al absceso mamario, destacando la aspiración ecoguiada y la obligación de descartar carcinoma inflamatorio.",
                    "En el segundo eje del tema, abordaremos el estudio inicial del nódulo tiroideo partiendo siempre de la TSH y el ultrasonido cervical.",
                    "Luego integraremos el puntaje ACR TI-RADS con sus umbrales de tamaño para punción y las categorías citológicas Bethesda I a VI.",
                    "Terminaremos con los principios preoperatorios de la cirugía tiroidea y la acción inmediata ante un hematoma cervical compresivo.",
                ],
                "cierre": "Dos mantras para tu consulta: en mama nunca operes una lesión sospechosa sin biopsia Tru-Cut previa; en tiroides nunca punciones sin ver primero la TSH y la estratificación ecográfica.",
            },
            "tarjetas": [
                card("¿Qué tres pilares integran la triple evaluación del nódulo mamario?", "Exploración clínica sistematizada, estudio de imagen dirigido (US o mastografía) y biopsia tisular concordante."),
                card("¿Qué estudio de imagen inicial se prefiere en un nódulo mamario palpable en una mujer menor de 30–40 años?", "El ultrasonido mamario, por mayor densidad del parénquima y capacidad para diferenciar lesiones quísticas de sólidas."),
                card("¿Por qué se prefiere la biopsia Tru-Cut sobre la BAAF ante una lesión mamaria BI-RADS 4 o 5?", "Porque preserva arquitectura tisular, diferencia carcinoma in situ de invasor y permite medir receptores hormonales y HER2."),
                card("¿Cuál es la conducta ante un nódulo mamario con mastografía negativa pero masa dura palpable?", "No descartar malignidad: complementar con ultrasonido dirigido y obtener biopsia si persiste sospecha clínica o ecográfica."),
                card("¿Qué conducta se prefiere hoy en un absceso mamario lactacional uniloculado menor de 3–5 cm sin necrosis?", "Aspiración percutánea guiada por ultrasonido (seriada si es necesario) más cultivo y antibiótico antiestafilocócico."),
                card("¿Qué diagnóstico obliga a descartar una 'mastitis' con piel de naranja refractaria a antibióticos?", "Carcinoma inflamatorio de mama, mediante imagen diagnóstica y biopsia cutánea en sacabocados (punch)."),
                card("¿Cuál es el primer estudio bioquímico obligatorio ante el hallazgo de un nódulo tiroideo?", "TSH sérica; si está suprimida se solicita gammagrama tiroideo para descartar un nódulo hiperfuncionante antes de puncionar."),
                card("¿Por qué los nódulos tiroideos hiperfuncionantes ('calientes') generalmente no requieren BAAF?", "Porque su riesgo de malignidad es menor al 1 % y se tratan por el hipertiroidismo más que por sospecha oncológica."),
                card("¿Cuáles son los umbrales mínimos de tamaño para indicar BAAF según ACR TI-RADS?", "TR3 >=2.5 cm, TR4 >=1.5 cm y TR5 >=1.0 cm (TR1 y TR2 no requieren punción de rutina)."),
                card("¿Por qué la BAAF tiroidea no puede diferenciar adenoma folicular de carcinoma folicular?", "Porque el diagnóstico de carcinoma folicular exige demostrar invasión capsular o vascular en la pieza histológica completa."),
                card("¿Qué hallazgo define una citología Bethesda I y cuál es la conducta indicada?", "Muestra no diagnóstica o insatisfactoria; repetir la BAAF guiada por ultrasonido en 1 a 3 meses."),
                card("¿Cuál es la acción inmediata en piso ante un hematoma cervical expansivo con estridor post-tiroidectomía?", "Abrir inmediatamente la herida en la cama del paciente (retirar suturas y abrir planos) para descomprimir la tráquea antes de trasladar a quirófano."),
            ],
            "preguntas": [
                preg(
                    "Mujer de 25 años acude por un nódulo móvil, bien delimitado de 2 cm en cuadrante superior externo derecho. ¿Cuál es el estudio de imagen inicial más apropiado?",
                    [
                        "Mastografía bilateral como único estudio",
                        "Ultrasonido mamario dirigido",
                        "PET-CT de cuerpo entero",
                        "Escisión quirúrgica abierta inmediata sin imagen",
                    ],
                    1,
                    "En mujeres jóvenes menores de 30–40 años, el tejido fibroglandular denso reduce la sensibilidad de la mastografía y el ultrasonido es la modalidad inicial de elección.",
                ),
                preg(
                    "Una paciente de 49 años presenta en mastografía una lesión espiculada con microcalcificaciones pleomórficas clasificada como ACR BI-RADS 5. ¿Cuál es el siguiente paso estándar?",
                    [
                        "Repetir mastografía en seis meses para confirmar crecimiento",
                        "Biopsia con aguja de corte (Tru-Cut) guiada por imagen para histología y biomarcadores",
                        "Mastectomía radical modificada directa sin biopsia",
                        "Resección estética periareolar abierta sin marcaje",
                    ],
                    1,
                    "Toda lesión BI-RADS 4 o 5 requiere confirmación histológica previa mediante Tru-Cut para planear cirugía oncológica, ganglio centinela y posible neoadyuvancia.",
                ),
                preg(
                    "Una mujer en la tercera semana posparto presenta fiebre de 38.4 °C, eritema en cuña y una colección dolorosa uniloculada de 3 cm confirmada por ultrasonido en la mama izquierda, sin necrosis cutánea. ¿Cuál es el manejo de elección?",
                    [
                        "Suspender abruptamente la lactancia y realizar drenaje amplio en quirófano",
                        "Aplicar calor húmedo solamente y revalorar en dos semanas",
                        "Mantener extracción/lactancia, iniciar antibiótico antiestafilocócico y realizar aspiración percutánea guiada por ultrasonido",
                        "Iniciar quimioterapia neoadyuvante empírica",
                    ],
                    2,
                    "Los abscesos lactacionales pequeños uniloculados responden excelentemente a aspiración ecoguiada repetida junto con antibiótico y vaciamiento fisiológico de la mama.",
                ),
                preg(
                    "¿Cuál de los siguientes signos clínicos obliga a sospechar carcinoma inflamatorio en lugar de una mastitis infecciosa simple?",
                    [
                        "Mejoría completa del eritema a las 36 horas de dicloxacilina",
                        "Edema cutáneo con aspecto de piel de naranja y eritema persistente sin respuesta tras 10–14 días de antibióticos",
                        "Secreción bilateral lechosa asociada a lactancia activa",
                        "Dolor leve cíclico bilateral previo a la menstruación",
                    ],
                    1,
                    "La persistencia de eritema y piel de naranja sin respuesta antibiótica —sobre todo fuera de la lactancia— exige descartar carcinoma inflamatorio con biopsia cutánea en sacabocados.",
                ),
                preg(
                    "Mujer de 42 años acude por un nódulo tiroideo palpable de 2.2 cm acompañado de palpitaciones y pérdida de peso. Su TSH resulta indetectable (<0.01 mUI/L). ¿Cuál es el siguiente estudio indicado?",
                    [
                        "BAAF guiada por ultrasonido inmediata",
                        "Gammagrama tiroideo para evaluar si es un nódulo hiperfuncionante",
                        "Tiroidectomía total de urgencia sin más estudios",
                        "Medición seriada de tiroglobulina sérica",
                    ],
                    1,
                    "Ante TSH suprimida, el gammagrama distingue un nódulo autónomo ('caliente'), cuyo riesgo de malignidad es mínimo y no requiere biopsia rutinaria.",
                ),
                preg(
                    "En un paciente eutiroideo se identifica por ultrasonido un nódulo tiroideo sólido, muy hipoecogénico, más alto que ancho, con microcalcificaciones punteadas (ACR TI-RADS 5) de 1.3 cm. ¿Cuál es la conducta recomendada?",
                    [
                        "Vigilancia en 2 años porque mide menos de 2.5 cm",
                        "No puncionar nunca nódulos menores de 2.0 cm",
                        "Indicar BAAF guiada por ultrasonido por cumplir el umbral TR5 (>=1.0 cm)",
                        "Realizar gammagrama tiroideo aunque la TSH sea normal",
                    ],
                    2,
                    "En lesiones altamente sospechosas TR5, el umbral de ACR TI-RADS para BAAF es >=1.0 cm.",
                ),
                preg(
                    "La citología de un nódulo tiroideo TR4 de 2.2 cm se reporta como Bethesda IV (neoplasia folicular). ¿Cuál es el principio diagnóstico que explica por qué no puede descartarse cáncer únicamente con la citología?",
                    [
                        "La BAAF nunca evalúa células foliculares tiroideas",
                        "El carcinoma folicular requiere demostrar invasión capsular o vascular en el estudio histológico del nódulo completo",
                        "Todas las lesiones Bethesda IV son quistes coloides benignos",
                        "La TSH se eleva siempre por encima de 10 mUI/L en carcinomas foliculares",
                    ],
                    1,
                    "La diferencia entre adenoma y carcinoma folicular depende de la invasión capsular/vascular, evaluable solo en pieza quirúrgica (salvo pruebas moleculares de exclusión).",
                ),
                preg(
                    "Dos horas después de una tiroidectomía total, una paciente presenta sensación de ahogo, ansiedad, estridor y abombamiento duro en el sitio quirúrgico. ¿Cuál es la intervención prioritaria?",
                    [
                        "Abrir la herida cervical en la cama retirando suturas para evacuar el hematoma y liberar la tráquea",
                        "Solicitar una tomografía cervical contrastada urgente antes de tocar el apósito",
                        "Administrar oxígeno por puntas nasales y revalorar en una hora",
                        "Indicar calcio oral y benzodiacepinas para controlar la ansiedad",
                    ],
                    0,
                    "Un hematoma cervical expansivo posoperatorio mata por obstrucción de vía aérea en minutos; se descomprime de inmediato en la cabecera del paciente.",
                ),
            ],
            "caso": {
                "titulo": "Consulta externa y posoperatorio: manejo seguro de nódulo tiroideo",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 44 años refiere sensación de cuerpo extraño cervical. A la palpación identificas un nódulo firme de 1.9 cm en el lóbulo tiroideo derecho sin adenopatías palpables. No tiene disfonía ni síntomas de hipertiroidismo. ¿Cuál es tu solicitud diagnóstica inicial exacta?",
                        "opciones": [
                            {
                                "t": "Solicitar TSH sérica y ultrasonido cervical de alta resolución (evaluando tiroides y compartimentos ganglionares) para estratificar con ACR TI-RADS",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Excelente apego a ATA/ACR: TSH como primer marcador funcional y ultrasonido cervical completo antes de decidir biopsia.",
                            },
                            {
                                "t": "Programar BAAF inmediata hoy mismo sin TSH ni evaluación ecográfica de ganglios",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Prematuro: omitiste evaluar si se trata de un nódulo hiperfuncionante y no caracterizaste el riesgo ecográfico ni ganglionar.",
                            },
                            {
                                "t": "Indicar gammagrama tiroideo de rutina y tiroglobulina sérica antes de pedir TSH",
                                "ok": False,
                                "ir": "n1",
                                "fb": "El gammagrama solo se solicita cuando la TSH está baja, y la tiroglobulina no diferencia nódulos benignos de malignos.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "La TSH resulta en 1.8 mUI/L (normal). El ultrasonido reporta un nódulo sólido de 1.9 cm, hipoecogénico, márgenes irregulares y microcalcificaciones punteadas (ACR TI-RADS 5), sin ganglios sospechosos. ¿Cuál es el siguiente paso?",
                        "opciones": [
                            {
                                "t": "Indicar BAAF guiada por ultrasonido porque supera el umbral de >=1.0 cm para TR5, y clasificar el resultado con el sistema Bethesda",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Exacto: un nódulo TR5 >=1.0 cm requiere citología ecoguiada estructurada bajo Bethesda.",
                            },
                            {
                                "t": "Vigilar en 12 meses porque mide menos de 2.0 cm y la paciente es eutiroidea",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Error de umbral: solo los nódulos TR3 tienen umbral de 2.5 cm; los TR5 se puncionan desde 1.0 cm.",
                            },
                            {
                                "t": "Programar tiroidectomía total de inmediato sin realizar citología",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Siempre debe intentarse confirmación citológica preoperatoria para definir extensión quirúrgica y consentimiento informado.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "La citología reporta Bethesda VI (carcinoma papilar de tiroides). Tras cirugía electiva sin incidentes, a las 6 horas de estancia la paciente desarrolla inquietud súbita, edema cervical tenso progresivo y estridor leve. ¿Qué acción ejecutas sin demora?",
                        "opciones": [
                            {
                                "t": "Descomprimir de inmediato la herida en la cabecera retirando suturas y abriendo planos cervicales para evacuar el hematoma, mientras activas apoyo de anestesia y quirófano",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Reacción salvadora impecable: priorizaste la permeabilidad de la vía aérea sobre cualquier estudio o retraso.",
                            },
                            {
                                "t": "Solicitar tomografía de cuello urgente y esperar resultado antes de retirar los puntos",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Retraso potencialmente fatal: el hematoma cervical evoluciona rápido a obstrucción total de la vía aérea.",
                            },
                            {
                                "t": "Administrar un diurético IV y elevar la cabecera 30 grados observando por 2 horas",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Completamente ineficaz frente a compresión mecánica traqueal por hematoma.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con excelencia. Aplicaste el algoritmo TSH -> ACR TI-RADS -> Bethesda de forma ordenada y manejaste con decisión la urgencia posoperatoria más temida en cirugía tiroidea.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACR — Breast Imaging Reporting & Data System (BI-RADS)", "anio": 2013, "url": "https://www.acr.org/Clinical-Resources/Reporting-and-Data-Systems/BI-RADS"},
                {"nombre": "ACR — Thyroid Imaging, Reporting and Data System (TI-RADS) White Paper", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28373110/"},
                {"nombre": "ATA — 2015 Management Guidelines for Adult Patients with Thyroid Nodules and Differentiated Thyroid Cancer", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/26462967/"},
                {"nombre": "ACR — Thyroid Imaging, Reporting & Data System (Portal Oficial)", "anio": 2017, "url": "https://www.acr.org/Clinical-Resources/Reporting-and-Data-Systems/TI-RADS"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b6-vascular-periferica-basica",
            "numero": 3,
            "anio": "R1",
            "bloque": 6,
            "titulo": "Patología vascular periférica básica",
            "subtitulo": "Insuficiencia venosa crónica, trombosis venosa profunda, isquemia arterial aguda (las 6 P) y pie diabético infectado",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Clasificación CEAP e ITB previo a compresión, algoritmo de Wells y Doppler en TVP, las 6 P y Rutherford en isquemia aguda y pie diabético IWGDF",
            "preguntaInicial": "Un varón de 64 años con fibrilación auricular acude por dolor intenso súbito, palidez, frialdad y ausencia de pulsos en la pierna derecha desde hace tres horas, además de parestesias en los dedos: ¿cuál es el diagnóstico, qué fármaco administras en el acto y por qué no debes solicitar estudios demorados?",
            "resumen": {
                "intro": "La patología vascular periférica exige que el residente de Cirugía General distinga en pocos minutos una condición crónica de manejo ambulatorio —como la insuficiencia venosa— de emergencias que amenazan la extremidad o la vida, entre ellas la trombosis venosa profunda, la isquemia arterial aguda y el pie diabético infectado severo. Dominar la exploración clínica vascular básica, el índice tobillo-brazo, las seis P, la escala de Rutherford y el control de foco quirúrgico oportuno permite salvar extremidades y evitar errores graves como comprimir una pierna isquémica o demorar una revascularización urgente.",
                "secciones": [
                    {
                        "titulo": "Insuficiencia venosa crónica: fisiopatología, CEAP y compresión segura",
                        "rotulos": [
                            "Hipertensión venosa ambulatoria y clínica",
                            "Clasificación CEAP de C0 a C6",
                            "Seguridad del índice tobillo-brazo antes de comprimir",
                            "Cuidado de la úlcera venosa y referencia",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b6-svg-vascular",
                            "Esquema de patología vascular periférica básica: CEAP, Wells/TVP, las 6 P de isquemia aguda y clasificación del pie diabético.",
                        ),
                        "puntos": [
                            "La insuficiencia venosa crónica (IVC) resulta de incompetencia valvular, reflujo venoso u obstrucción previa postrombótica que eleva de forma persistente la presión venosa ambulatoria en las extremidades inferiores. Clínicamente produce pesadez vespertina, calambres, edema blando que empeora al permanecer de pie y mejora al elevar la pierna, junto con prurito e hiperpigmentación ocre por depósito de hemosiderina.",
                            "La clasificación clínica CEAP organiza la gravedad desde C0 (sin signos visibles) y C1 (telangiectasias o venas reticulares) hasta C2 (várices visibles), C3 (edema), C4 (cambios cutáneos como pigmentación, eccema venoso o lipodermatoesclerosis), C5 (úlcera venosa cicatrizada) y C6 (úlcera venosa activa). Las úlceras venosas se localizan característicamente sobre el maléolo medial, tienen bordes irregulares, fondo rojo granulante y abundante exudado.",
                            "El pilar terapéutico en C3 a C6 es la terapia compresiva graduada (típicamente de 30 a 40 mmHg en úlcera activa) acompañada de elevación de extremidades, ejercicio de bomba gemelar e higiene cutánea. Regla de oro obligatoria: antes de colocar cualquier venda o media compresiva debes descartar enfermedad arterial periférica palpando pulsos y midiendo el índice tobillo-brazo (ITB); un ITB menor a 0.5–0.6 contraindica compresión firme por riesgo de necrosis cutánea.",
                            "En el estudio anatómico se prefiere ultrasonido Doppler dúplex venoso para mapear reflujo safeno y excluir obstrucción profunda antes de ablación endovenosa térmica o escleroterapia. Para el residente, el manejo local de la úlcera C6 se centra en apósitos húmedos no adherentes, desbridamiento conservador de esfacelos, tratamiento del eccema y antibióticos sistémicos únicamente ante infección clínica manifiesta (celulitis, fiebre o pus), no por colonización bacteriana superficial.",
                        ],
                    },
                    {
                        "titulo": "Trombosis venosa profunda (TVP): probabilidad clínica y anticoagulación",
                        "rotulos": [
                            "Tríada de Virchow y sospecha clínica",
                            "Escala de Wells y uso racional del dímero D",
                            "Doppler venoso de compresión como estándar",
                            "Selección inicial de anticoagulación segura",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-pocus-vexus-tvp",
                            "Ultrasonido Doppler venoso con prueba de compresión en dos puntos para detección rápida de trombosis venosa profunda proximal.",
                        ),
                        "puntos": [
                            "La trombosis venosa profunda (TVP) integra la tríada de Virchow: estasis venosa, lesión endotelial e hipercoagulabilidad, muy prevalente en pacientes quirúrgicos inmovilizados, con trauma, cáncer activo, embarazo, cirugía ortopédica o catéteres venosos. Los signos clásicos —edema unilateral asimétrico, aumento de volumen mayor a 3 cm respecto a la pantorrilla contralateral, dolor y eritema— son inespecíficos, y el signo de Homans carece de valor diagnóstico confiable.",
                            "La evaluación estructurada aplica la escala de Wells para TVP (un punto por cáncer activo, parálisis/inmovilización, encamamiento >=3 días o cirugía mayor reciente, hipersensibilidad profunda, edema de toda la pierna, pantorrilla >3 cm, edema con fóvea unilateral, venas colaterales superficiales y TVP previa; menos dos si existe otro diagnóstico igual de probable). Con Wells menor a 2 (improbable) se solicita dímero D de alta sensibilidad para descartar.",
                            "Si la probabilidad es probable (Wells >=2) o el dímero D resulta positivo, el estudio diagnóstico de elección es el ultrasonido Doppler venoso con prueba de compresión: la falta de colapso completo de la vena femoral común, femoral o poplítea bajo presión suave del transductor confirma trombosis. No obstante, en pacientes quirúrgicos con alta sospecha clínica y sin contraindicación hemorrágica debe iniciarse anticoagulación empírica mientras se completa la imagen.",
                            "Para el tratamiento inicial de TVP proximal, las guías CHEST prefieren anticoagulantes orales directos (apixabán o rivaroxabán) frente a antagonistas de vitamina K en la mayoría de los pacientes sin insuficiencia renal severa, embarazo o síndrome antifosfolípido triple positivo; en cáncer activo, inestabilidad o riesgo de intervención se utiliza heparina de bajo peso molecular o no fraccionada. Los filtros de vena cava se reservan exclusivamente para TVP aguda proximal con contraindicación absoluta de anticoagulación.",
                        ],
                    },
                    {
                        "titulo": "Isquemia arterial aguda: las 6 P, etiología y clasificación de Rutherford",
                        "rotulos": [
                            "Etiología embólica frente a trombótica aguda",
                            "Reconocimiento inmediato de las 6 P",
                            "Clasificación pronóstica de Rutherford",
                            "Heparinización urgente y revascularización",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b6-svg-vascular",
                            "Correlación clínica entre las 6 P de isquemia arterial aguda, las categorías de Rutherford y la urgencia de revascularización.",
                        ),
                        "puntos": [
                            "La isquemia arterial aguda es una disminución súbita de la perfusión arterial de una extremidad con menos de dos semanas de evolución que amenaza su viabilidad en cuestión de horas. Sus dos causas principales son embolia (aproximadamente 80 % de origen cardiaco por fibrilación auricular o trombo ventricular, inicio brusco y pulsos contralaterales normales) y trombosis in situ (placa ateroesclerótica previa, antecedentes de claudicación y pulsos contralaterales disminuidos).",
                            "El cuadro clínico se recuerda clásicamente con las 6 P: Pain (dolor intenso súbito), Pallor (palidez cérea), Pulselessness (ausencia de pulsos palpables o señal Doppler), Paresthesias (alteración sensorial temprana), Paralysis (debilidad o parálisis motora) y Poikilothermia (frialdad cutánea respecto a la extremidad sana). Recuerda que la presencia de parestesias y parálisis indica compromiso nervioso e isquemia muscular crítica porque el músculo esquelético tolera solo cuatro a seis horas sin perfusión.",
                            "La clasificación de Rutherford guía la conducta y urgencia quirúrgica: categoría I (viable, sin pérdida sensitiva ni motora, Doppler arterial y venoso audibles); IIa (amenazada marginalmente, pérdida sensitiva mínima limitada a dedos, Doppler arterial ausente y venoso presente); IIb (amenazada inmediatamente, pérdida sensitiva más allá de dedos y debilidad motora leve a moderada, requiere revascularización de urgencia inmediata); y III (irreversible, anestesia, parálisis rígida y ausencia de señales venosas y arteriales, requiere amputación primaria).",
                            "En el momento mismo de sospechar isquemia arterial aguda, sin esperar estudios de imagen, se inicia anticoagulación intravenosa con heparina no fraccionada en bolo seguido de infusión para impedir la propagación distal del trombo, además de analgesia adecuada y colocación neutra o ligeramente dependiente de la extremidad (sin elevarla). En Rutherford IIb nunca debe retrasarse el traslado a quirófano por una angio-TC si el cuadro es claro; las técnicas incluyen embolectomía con catéter de Fogarty, trombólisis o derivación.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 68 años con fibrilación auricular suspendida hace cinco días llega por dolor súbito en pierna izquierda de cuatro horas de evolución, palidez, frialdad, ausencia de pulso poplíteo y pedio, pérdida sensitiva hasta el tobillo y debilidad para flexionar el pie (Rutherford IIb). ¿Cuál es la secuencia prioritaria?",
                            "respuesta": "Iniciar de inmediato anticoagulación intravenosa con heparina no fraccionada, analgesia y notificación urgente a cirugía vascular/quirófano para revascularización inmediata (habitualmente embolectomía con catéter de Fogarty sin demorar por estudios extensos de imagen) y vigilancia posterior de síndrome compartimental.",
                        },
                    },
                    {
                        "titulo": "Síndrome de reperfusión y vigilancia del síndrome compartimental",
                        "rotulos": [
                            "Fisiopatología de la lesión por reperfusión",
                            "Hiperkalemia, acidosis y rabdomiólisis",
                            "Diagnóstico clínico del síndrome compartimental",
                            "Indicación temprana de fasciotomía",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-pocus-vexus-tvp",
                            "Evaluación vascular posoperatoria con ultrasonido a la cabecera para descartar trombosis recurrente y monitorizar permeabilidad.",
                        ),
                        "puntos": [
                            "Una vez restablecido el flujo arterial tras una isquemia prolongada —especialmente mayor a cuatro o seis horas en Rutherford IIb— el músculo sufre lesión por isquemia-reperfusión con edema celular masivo y liberación súbita a la circulación sistémica de potasio, mioglobina, lactato y radicales libres. En casos extensos esto puede desencadenar arritmias letales, acidosis metabólica grave y lesión renal aguda por rabdomiólisis.",
                            "La prevención renal y metabólica en reperfusión exige hidratación vigorosa con cristaloides balanceados guiada por diuresis (meta de 1 a 2 mL/kg/hora), monitoreo electrocardiográfico continuo, control seriado de potasio sérico, bicarbonato, creatinina y CPK. El residente debe evitar el uso de soluciones con potasio durante las primeras horas y tratar cualquier hiperkalemia de forma inmediata antes de que aparezcan cambios en el QRS.",
                            "El edema dentro de los compartimentos fasciales rígidos de la pierna eleva la presión intracompartimental y colapsa la microcirculación incluso con pulsos distales aún presentes. El signo más temprano y sensible es el dolor desproporcionado que empeora notablemente con el estiramiento pasivo de los dedos o el tobillo; la ausencia de pulsos es un hallazgo tardío e indica daño muscular avanzado.",
                            "Ante sospecha clínica firme de síndrome compartimental tras revascularización o presión compartimental elevada (>30 mmHg o delta menor a 30 mmHg respecto a la presión diastólica), la única intervención eficaz es la fasciotomía quirúrgica inmediata de los cuatro compartimentos de la pierna mediante dos incisiones amplias (anterolateral y posteromedial). Retirar un vendaje o férula restrictiva al detectar dolor es siempre el primer gesto en piso.",
                        ],
                    },
                    {
                        "titulo": "Pie diabético infectado: evaluación vascular, neuropática e IWGDF",
                        "rotulos": [
                            "Tríada fisiopatológica y prueba probe-to-bone",
                            "Clasificación clínica de infección IDSA/IWGDF",
                            "Diferenciación entre úlcera neuropática e isquémica",
                            "Control urgente de foco y antibióticos empíricos",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b6-svg-vascular",
                            "Evaluación estructurada del pie diabético infectado: perfusión, profundidad (probe-to-bone), severidad IWGDF y urgencia quirúrgica.",
                        ),
                        "puntos": [
                            "El pie diabético combina neuropatía periférica (pérdida de sensibilidad protectora y deformidades motoras), enfermedad arterial periférica acelerada e inmunoparesia que facilita infecciones polimicrobianas profundas. En toda úlcera diabética se inspecciona la planta y espacios interdigitales, se palpan pulsos pedio y tibial posterior (o se mide ITB/índice dedo-brazo porque la calcificación de Mönckeberg eleva falsamente el ITB >1.3) y se realiza la prueba de contacto óseo (probe-to-bone).",
                            "La prueba probe-to-bone consiste en introducir suavemente una sonda metálica estéril roma en la úlcera: tocar hueso duro y rugoso posee alta probabilidad positiva de osteomielitis subyacente en un paciente con úlcera infectada. El estudio de imagen inicial obligatorio es la radiografía simple bilateral del pie en dos proyecciones para detectar gas en tejidos blandos, cuerpos extraños, fracturas neuropáticas (Charcot) o erosión ósea.",
                            "Las guías IWGDF/IDSA clasifican la infección en leve (eritema <=2 cm limitado a piel y tejido subcutáneo), moderada (eritema >2 cm o compromiso de estructuras profundas como músculo, tendón, articulación o hueso sin toxicidad sistémica) y severa (infección con respuesta inflamatoria sistémica, fiebre, taquicardia, leucocitosis, hipotensión o descontrol metabólico grave). El cultivo ideal se obtiene tras desbridamiento mediante tejido profundo o curetaje, nunca con hisopo superficial.",
                            "Toda infección severa, absceso profundo, necrosis húmeda, gangrena gaseosa o presencia de gas subcutáneo en la radiografía exige desbridamiento quirúrgico urgente para drenar pus y resecar tejido inviable, acompañado de antibióticos intravenosos de amplio espectro (cobertura de SARM y gramnegativos/anaerobios según gravedad) y optimización glucémica. Jamás debe confiarse el manejo de una infección profunda con pus o necrosis únicamente a antibióticos y curaciones.",
                        ],
                    },
                    {
                        "titulo": "Prevención de amputaciones mayores, descarga plantar y seguimiento",
                        "rotulos": [
                            "Descarga mecánica y revascularización paralela",
                            "Criterios de referencia vascular oportuna",
                            "Distinción entre gangrena seca y gangrena húmeda",
                            "Educación preventiva y control metabólico integral",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-pocus-vexus-tvp",
                            "Integración de imagen Doppler vascular y evaluación clínica seriada para prevenir progresión isquémica y pérdida de extremidad.",
                        ),
                        "puntos": [
                            "La supervivencia de un pie diabético depende de corregir simultáneamente tres ejes: infección (desbridamiento y antibióticos adecuados), isquemia (valoración y revascularización temprana endovascular o abierta si existe enfermedad arterial periférica significativa) y trauma mecánico (descarga estricta de la zona ulcerada mediante férula de contacto total o calzado terapéutico). Sin descarga adecuada, una úlcera neuropática no cicatriza.",
                            "A diferencia de la gangrena seca momificada y no infectada (tejido negro delimitado, frío y sin eritema ascendente), que en pacientes con isquemia crítica suele vigilarse mientras se optimiza la revascularización antes de amputación electiva, la gangrena húmeda con olor fétido, exudado purulento, eritema ascendente o sepsis es una urgencia quirúrgica inmediata que no admite espera por estudios vasculares complejos.",
                            "El residente debe conocer la importancia de diferenciar amputaciones menores salvadoras de función (desbridamiento, rayo o transmetatarsiana cuando hay buena perfusión y control de infección) de una amputación mayor (infracondílea o supracondílea), reservada para sepsis incontrolable que amenaza la vida, destrucción irreparable del arco plantar o isquemia terminal no revascularizable (Rutherford III).",
                            "Al egreso hospitalario, todo paciente con enfermedad arterial, TVP o pie diabético requiere plan escrito de prevención secundaria: control estricto de HbA1c, presión arterial, lípidos con estatina de alta intensidad, antiagregación cuando corresponda, suspensión definitiva del tabaco, revisión diaria de pies con espejo y calzado cerrado protector. Estas medidas reducen significativamente la recurrencia de úlceras y la mortalidad cardiovascular a cinco años.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 61 años diabética acude por fiebre de 38.9 °C, glucosa de 410 mg/dL, eritema extenso en el dorso del pie izquierdo, olor fétido, exudado purulento plantar y crepitación con gas en la radiografía simple. No se palpan pulsos pedios. ¿Qué conducta priorizas primero?",
                            "respuesta": "Se trata de un pie diabético infectado severo (gangrena húmeda/infección necrotizante): iniciar reanimación IV, control glucémico, antibióticos de amplio espectro y desbridamiento quirúrgico urgente para control de foco vital antes de intentar estudios de revascularización electiva.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen de urgencia vascular: las categorías de Rutherford y conducta",
                    "columnas": ["Categoría", "Déficit sensitivo / motor", "Señal Doppler (Art / Ven)", "Conducta y urgencia"],
                    "filas": [
                        ["I — Viable", "Ninguno / Ninguno", "Audible / Audible", "Heparina IV y revascularización electiva/urgente"],
                        ["IIa — Amenazada marginal", "Mínimo (dedos) / Ninguno", "Frecuente ausente / Audible", "Heparina IV + imagen rápida + revascularización urgente"],
                        ["IIb — Amenazada inmediata", "Más allá de dedos / Debilidad", "Ausente / Audible", "Heparina IV + revascularización INMEDIATA en quirófano"],
                        ["III — Irreversible", "Anestesia / Parálisis rígida", "Ausente / Ausente", "Amputación primaria (evitar síndrome reperfusión)"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar medias o vendajes compresivos de 30–40 mmHg en un paciente con úlcera de pierna sin descartar primero enfermedad arterial periférica (ITB).",
                    "Retrasar el traslado a quirófano con una angio-TC prolongada en un paciente con isquemia arterial aguda Rutherford IIb claramente establecida.",
                    "Esperar la ausencia de pulsos distales para diagnosticar síndrome compartimental posreperfusión en lugar de evaluar dolor desproporcionado al estiramiento pasivo.",
                    "Tratar un pie diabético con absceso profundo, necrosis húmeda o gas en radiografía únicamente con antibióticos orales y curaciones superficiales.",
                ],
                "perlas": [
                    "Nunca prescribas compresión venosa firme sin verificar primero la perfusión arterial mediante pulsos o índice tobillo-brazo (ITB).",
                    "Con Wells >=2 para TVP o dímero D positivo, confirma con ultrasonido Doppler venoso con prueba de compresión e inicia anticoagulación si no hay contraindicación.",
                    "En isquemia arterial aguda (las 6 P), administra heparina IV no fraccionada de inmediato para evitar la propagación distal del trombo.",
                    "La parálisis y las parestesias extensas (Rutherford IIb) definen revascularización inmediata: el músculo esquelético solo tolera 4 a 6 horas.",
                    "Tras reperfusión isquémica prolongada vigila potasio, función renal (mioglobina) y dolor al estiramiento pasivo por síndrome compartimental.",
                    "En pie diabético, un ITB >1.3 suele ser falsamente elevado por calcificación arterial de Mönckeberg: evalúa índice dedo-brazo o Doppler.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al tercer tema del Bloque 6 de Cirugía General R1: patología vascular periférica básica. Aprenderemos a diferenciar en minutos patologías venosas de urgencias arteriales e infecciosas que amenazan la extremidad y la vida.",
                "puentes": [
                    "Empecemos por la insuficiencia venosa crónica, la clasificación CEAP y la regla obligatoria de medir el ITB antes de comprimir.",
                    "A continuación revisemos la trombosis venosa profunda aplicando la escala de Wells, el dímero D y el Doppler de compresión.",
                    "Ahora entremos a la máxima emergencia vascular: la isquemia arterial aguda, las 6 P y las cuatro categorías de Rutherford.",
                    "Seguiremos con la lesión por reperfusión y el reconocimiento temprano del síndrome compartimental tras restablecer el flujo.",
                    "Luego abordaremos el pie diabético infectado con la prueba probe-to-bone, la clasificación IWGDF y cuándo operar de urgencia.",
                    "Y cerraremos con los criterios de gangrena seca frente a húmeda, descarga plantar y prevención secundaria de amputaciones.",
                ],
                "cierre": "Cuatro hábitos salvan piernas en tu guardia: mide el ITB antes de vendar, anticoagula pronto la TVP y la isquemia aguda, opera el gas o la necrosis húmeda del pie diabético y nunca subestimes el dolor al estiramiento pasivo.",
            },
            "tarjetas": [
                card("¿Qué estudio básico debes realizar antes de indicar terapia compresiva (30–40 mmHg) en una úlcera venosa?", "Medición del índice tobillo-brazo (ITB) y palpación de pulsos para descartar enfermedad arterial periférica concomitante."),
                card("¿Dónde se ubica típicamente una úlcera por insuficiencia venosa crónica (CEAP C6)?", "Sobre el maléolo medial (área de la polaina), con bordes irregulares, abundante exudado e hiperpigmentación ocre perilesional."),
                card("¿Cuál es el umbral de puntuación de Wells que clasifica una sospecha de TVP como probable?", "Puntaje >=2 puntos: se omite el dímero D y se solicita directamente ultrasonido Doppler venoso con prueba de compresión."),
                card("¿En qué situación aguda se indica un filtro de vena cava inferior en TVP proximal?", "Únicamente cuando existe contraindicación absoluta para la anticoagulación sistémica o tromboembolia recurrente pese a anticoagulación óptima."),
                card("¿Cuáles son las 6 P clínicas clásicas de la isquemia arterial aguda?", "Pain (dolor), Pallor (palidez), Pulselessness (ausencia de pulso), Paresthesias, Paralysis (parálisis) y Poikilothermia (frialdad)."),
                card("¿Qué diferencia pronóstica existe entre Rutherford IIb y III en isquemia arterial aguda?", "IIb es amenazada inmediatamente (debilidad leve-moderada, revascularización urgente); III es irreversible (parálisis rígida, anestesia, amputación primaria)."),
                card("¿Qué fármaco se administra en el acto ante sospecha clínica de isquemia arterial aguda?", "Heparina no fraccionada intravenosa para detener la propagación del trombo distal y preservar el lecho receptor."),
                card("¿Cuál es el signo clínico más temprano y sensible del síndrome compartimental agudo?", "Dolor desproporcionado que se intensifica notablemente con el estiramiento pasivo de los músculos del compartimento afectado."),
                card("¿Por qué el índice tobillo-brazo (ITB) >1.3 no descarta isquemia en el paciente diabético?", "Porque la calcificación rígida de la media arterial (esclerosis de Mönckeberg) produce arterias no compresibles que falsamente elevan la presión."),
                card("¿Qué sugiere una prueba 'probe-to-bone' positiva al explorar una úlcera diabética infectada?", "Alta probabilidad de osteomielitis subyacente en la articulación o hueso expuesto al contacto con sonda metálica estéril."),
                card("¿Cómo se debe tomar un cultivo microbiológico confiable en un pie diabético infectado?", "Mediante biopsia de tejido profundo, aspirado estéril o curetaje después de desbridamiento y lavado; nunca con hisopo superficial."),
                card("¿Cuál es la diferencia terapéutica urgente entre gangrena seca delimitada y gangrena húmeda fétida?", "La gangrena húmeda con pus, eritema ascendente o sepsis exige desbridamiento/amputación urgente; la seca estable permite evaluar revascularización primero."),
            ],
            "preguntas": [
                preg(
                    "Mujer de 66 años presenta una úlcera superficial sobre el maléolo medial derecho con hiperpigmentación ocre, edema vespertino y pulsos pedios disminuidos. Antes de indicar medias de compresión de 30–40 mmHg, ¿qué verificación es obligatoria?",
                    [
                        "Solicitar una venografía contrastada invasiva",
                        "Realizar índice tobillo-brazo (ITB) para descartar enfermedad arterial periférica significativa",
                        "Indicar antibióticos orales empíricos por 14 días aunque no haya signos de infección",
                        "Aplicar vendaje compresivo elástico inmediato sin evaluar perfusión",
                    ],
                    1,
                    "La compresión firme sobre una pierna con isquemia arterial significativa (ITB <0.5–0.6) puede desencadenar necrosis cutánea grave.",
                ),
                preg(
                    "Varón de 59 años posoperado de cadera hace siete días presenta edema asimétrico en pantorrilla izquierda (+4 cm respecto a la derecha), dolor profundo y sensibilidad localizada. Tiene Wells de 3 puntos. ¿Cuál es el paso diagnóstico más adecuado?",
                    [
                        "Pedir dímero D y darlo de alta si está levemente elevado",
                        "Solicitar ultrasonido Doppler venoso con prueba de compresión e iniciar anticoagulación si no hay contraindicación",
                        "Confiar en un signo de Homans negativo para descartar TVP",
                        "Colocar inmediatamente un filtro de vena cava inferior sin imagen",
                    ],
                    1,
                    "Con Wells >=2 la TVP es probable; debe solicitarse Doppler venoso de compresión sin depender del dímero D ni del signo de Homans.",
                ),
                preg(
                    "Paciente de 72 años con fibrilación auricular crónica sin anticoagulación consulta por dolor súbito intenso en pierna derecha desde hace tres horas, palidez, frialdad y ausencia de pulso poplíteo y pedio, con pulsos izquierdos normales. ¿Cuál es la etiología más probable?",
                    [
                        "Insuficiencia venosa crónica grado C4",
                        "Embolia arterial aguda de origen cardioembólico",
                        "Neuropatía diabética dolorosa aguda",
                        "Linfedema primario de inicio tardío",
                    ],
                    1,
                    "El inicio brusco en un paciente con fibrilación auricular no anticoagulada y pulsos contralaterales conservados es clásico de embolia arterial.",
                ),
                preg(
                    "¿Cuál hallazgo de las 6 P sitúa a un paciente con isquemia arterial aguda en categoría Rutherford IIb (amenazada inmediatamente) que exige revascularización en quirófano sin demora?",
                    [
                        "Discreta frialdad cutánea sin déficit sensitivo ni motor",
                        "Dolor leve al caminar tres cuadras que cede al reposo",
                        "Pérdida sensitiva más allá de los dedos acompañada de debilidad motora",
                        "Várices dilatadas con pigmentación ocre maleolar",
                    ],
                    2,
                    "La pérdida sensitiva proximal a los dedos y la debilidad motora indican isquemia neuromuscular crítica que exige intervención urgente en menos de 4–6 horas.",
                ),
                preg(
                    "Seis horas después de una embolectomía femoral exitosa por isquemia aguda de ocho horas de evolución, el paciente refiere dolor intensísimo en la pantorrilla que se dispara al dorsiflexionar pasivamente el pie. El pulso pedio aún es palpable por Doppler. ¿Qué debes hacer?",
                    [
                        "Tranquilizar al paciente porque la presencia de pulso pedio descarta síndrome compartimental",
                        "Aumentar los analgésicos opioides y aplicar un vendaje elástico apretado",
                        "Reconocer probable síndrome compartimental posreperfusión y activar fasciotomía quirúrgica inmediata de los cuatro compartimentos",
                        "Administrar únicamente furosemida intravenosa y revalorar en 12 horas",
                    ],
                    2,
                    "En el síndrome compartimental los pulsos distales suelen persistir hasta fases tardías; el dolor desproporcionado al estiramiento pasivo exige descompresión fascial urgente.",
                ),
                preg(
                    "Un paciente diabético con úlcera plantar profunda presenta un ITB de 1.52 en la pierna derecha. ¿Cómo interpretas correctamente este resultado?",
                    [
                        "Descarta por completo enfermedad arterial periférica gracias a perfusión supranormal",
                        "Sugiere arterias calcificadas no compresibles (esclerosis de Mönckeberg); se requiere índice dedo-brazo o Doppler",
                        "Confirma insuficiencia venosa crónica grado C6",
                        "Obliga a iniciar terapia de compresión de 40 mmHg",
                    ],
                    1,
                    "Un ITB >1.3–1.4 en diabetes suele reflejar rigidez arterial por calcificación de la media y no garantiza perfusión adecuada del pie.",
                ),
                preg(
                    "¿Cuál de las siguientes situaciones en un paciente con pie diabético exige desbridamiento quirúrgico urgente inmediato?",
                    [
                        "Callosidad plantar indolora sin lesión cutánea ni eritema",
                        "Úlcera superficial seca con eritema menor a 1 cm sin fiebre",
                        "Gangrena húmeda fétida con eritema ascendente, gas en la radiografía simple y taquicardia",
                        "Hiperqueratosis distal con índice dedo-brazo normal",
                    ],
                    2,
                    "El gas subcutáneo, la necrosis húmeda y la respuesta inflamatoria sistémica constituyen una emergencia quirúrgica infecciosa que amenaza la vida.",
                ),
                preg(
                    "Respecto a la anticoagulación inicial de la trombosis venosa profunda proximal no asociada a cáncer, embarazo ni síndrome antifosfolípido, ¿qué recomendación respaldan las guías CHEST?",
                    [
                        "Ácido acetilsalicílico 100 mg diarios como monoterapia",
                        "Anticoagulantes orales directos (p. ej. apixabán o rivaroxabán) sobre antagonistas de vitamina K",
                        "Antiinflamatorios no esteroideos por 10 días y reposo absoluto en cama",
                        "Suspender anticoagulación tras 72 horas si disminuye el edema",
                    ],
                    1,
                    "Los ACOD ofrecen eficacia similar con menor riesgo de sangrado mayor y sin necesidad de monitoreo rutinario del INR frente a warfarina.",
                ),
            ],
            "caso": {
                "titulo": "Urgencia vascular: pierna fría y dolorosa de cuatro horas",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Varón de 67 años con antecedente de fibrilación auricular acude por dolor agudo súbito en la pierna derecha desde hace cuatro horas. Exploración: extremidad pálida y fría por debajo de la rodilla, pulsos femoral/poplíteo/pedio derechos ausentes (izquierdos normales), hipoestesia en el dorso del pie y leve debilidad para flexión dorsal. ¿Cuál es tu acción inmediata?",
                        "opciones": [
                            {
                                "t": "Diagnosticar isquemia arterial aguda Rutherford IIb (probable embolia), administrar bolo e infusión de heparina no fraccionada IV de inmediato, analgesia, proteger la extremidad y activar traslado urgente a cirugía vascular/quirófano",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Excelente criterio: reconociste urgencia Rutherford IIb, iniciaste heparina IV al instante y evitaste demoras diagnósticas.",
                            },
                            {
                                "t": "Solicitar angio-TC de tórax, abdomen y miembros pélvicos antes de iniciar cualquier medicamento y reevaluar en 4 horas",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Retraso peligroso: posponer la heparina y la valoración quirúrgica en Rutherford IIb arriesga la pérdida irreversible de la extremidad.",
                            },
                            {
                                "t": "Colocar vendaje compresivo elástico y elevar la pierna 45 grados sobre almohadas",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error grave: elevar y comprimir una extremidad arterialmente isquémica reduce aún más la perfusión colateral y agrava la necrosis.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "En quirófano se realiza embolectomía femoral exitosa con catéter de Fogarty recuperando pulso pedio y señal Doppler trifásica. Cuatro horas después en piso, el paciente está taquicárdico con dolor intenso creciente en pantorrilla derecha que empeora brutalmente al mover pasivamente los dedos, y CPK en 14,500 U/L con K+ de 5.4 mEq/L. ¿Qué sospechas y cómo actúas?",
                        "opciones": [
                            {
                                "t": "Sospechas síndrome compartimental y lesión por reperfusión con rabdomiólisis: avisas urgentemente para fasciotomía de cuatro compartimentos, retiras vendajes restrictivos, hidratas intensamente con cristaloides balanceados guiados por diuresis y vigilas potasio y ECG",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Impecable: actuaste sobre la complicación compartimental y metabólica crítica sin confiar falsamente en la persistencia del pulso.",
                            },
                            {
                                "t": "Descartas síndrome compartimental porque aún se palpa el pulso pedio y solo agregas morfina en infusión",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Trampa clásica fatal: los pulsos suelen perderse tarde; la analgesia enmascara el avance hacia necrosis muscular irreversible.",
                            },
                            {
                                "t": "Inicias infusión de solución salina con 40 mEq/L de potasio para compensar el estrés quirúrgico",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Peligroso: el paciente cursa con rabdomiólisis e hiperkalemia emergente; añadir potasio puede precipitar arritmias letales.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Tras la fasciotomía y reanimación adecuada, la diuresis se mantiene en 110 mL/h, el potasio baja a 4.2 mEq/L y la extremidad permanece tibia y viable. Antes del alta, ¿qué intervención preventiva reduce directamente el riesgo de una nueva embolia arterial?",
                        "opciones": [
                            {
                                "t": "Evaluar e iniciar anticoagulación terapéutica definitiva para su fibrilación auricular en coordinación con cardiología/vascular, junto con control de factores de riesgo cardiovascular",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Cierre magistral: trataste no solo la extremidad sino la causa cardioembólica subyacente para prevenir recurrencia o evento vascular cerebral.",
                            },
                            {
                                "t": "Egresarlo sin anticoagulación porque el émbolo ya fue extraído completamente",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Mientras persista la fibrilación auricular sin anticoagulación, el riesgo de reembolia sistémica o ictus permanece muy elevado.",
                            },
                            {
                                "t": "Colocar un filtro de vena cava inferior profiláctico antes de salir del hospital",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Un filtro venoso no protege frente a émbolos arteriales de origen cardiaco.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con sobresaliente rigor quirúrgico. Salvaste la extremidad ante una isquemia Rutherford IIb, detectaste oportunamente el síndrome compartimental y protegiste al paciente frente a recurrencia cardioembólica.",
                    },
                },
            },
            "guias": [
                {"nombre": "ESVS — 2020 Clinical Practice Guidelines on the Management of Acute Limb Ischaemia", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/31899099/"},
                {"nombre": "ESVS — 2022 Clinical Practice Guidelines on the Management of Chronic Venous Disease of the Lower Limbs", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35027279/"},
                {"nombre": "CHEST — Antithrombotic Therapy for VTE Disease: Second Update of the CHEST Guideline", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34352278/"},
                {"nombre": "IWGDF / ESVS / SVS — 2023 Guidelines on Diabetic Foot Disease and Peripheral Artery Disease", "anio": 2023, "url": "https://iwgdfguidelines.org/guidelines-2023/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b6-accesos-vasculares-drenajes",
            "numero": 4,
            "anio": "R1",
            "bloque": 6,
            "titulo": "Accesos vasculares y drenajes quirúrgicos",
            "subtitulo": "Catéter venoso central guiado por ultrasonido, línea arterial, drenajes activos y pasivos, y cuidados básicos de estomas",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "CVC guiado por US con barrera máxima, anatomía de línea arterial radial, drenajes Penrose vs Jackson-Pratt/Hemovac y evaluación de ileostomía/colostomía",
            "preguntaInicial": "Un paciente posoperado en choque séptico requiere vasopresores y monitoreo continuo de presión arterial; además tiene un drenaje cerrado abdominal y una ileostomía nueva: ¿qué sitio y técnica garantizan el CVC más seguro, cómo calibras la línea arterial y qué cambios en el drenaje o el estoma exigen acción inmediata?",
            "resumen": {
                "intro": "Durante el primer año de residencia en Cirugía General, la seguridad del paciente hospitalizado depende en gran medida del dominio técnico de los accesos vasculares, la vigilancia racional de los drenajes quirúrgicos y la evaluación temprana de los estomas digestivos. Colocar un catéter venoso central ecoguiado con máxima barrera estéril, canalizar e interpretar correctamente una línea arterial, distinguir un débito patológico en un drenaje cerrado y reconocer necrosis o deshidratación por ileostomía de alto gasto son competencias prácticas de impacto directo en morbimortalidad.",
                "secciones": [
                    {
                        "titulo": "Catéter venoso central guiado por ultrasonido: selección y asepsia",
                        "rotulos": [
                            "Indicaciones reales y elección del sitio",
                            "Paquete de máxima barrera estéril y antisepsia",
                            "Ventajas decisivas del ultrasonido en tiempo real",
                            "Confirmación de posición venosa y punta",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b6-svg-cvc-drenajes",
                            "Esquema operativo de accesos vasculares ecoguiados (CVC y línea arterial), drenajes quirúrgicos activos/pasivos y vigilancia de estomas.",
                        ),
                        "puntos": [
                            "Las indicaciones principales para colocar un catéter venoso central (CVC) incluyen infusión segura de vasopresores, nutrición parenteral total, fármacos hiperosmolares o vesicantes, monitoreo hemodinámico o ausencia absoluta de acceso venoso periférico. La vena yugular interna derecha suele ser la ruta más segura para aprendizaje y guía ecográfica directa hacia la cava; la subclavia presenta menor riesgo infeccioso crónico pero mayor dificultad para compresión, y la femoral se evita para permanencia prolongada por infección.",
                            "La guía ASA y los paquetes de prevención de bacteriemia relacionada con catéter exigen cinco medidas obligatorias: higiene estricta de manos, precauciones máximas de barrera estéril (gorro, cubrebocas, bata, guantes estériles y campo corporal completo), antisepsia cutánea con clorhexidina al 2 % en alcohol isopropílico al 70 % dejando secar por completo, selección óptima del sitio y revisión diaria de necesidad para retiro temprano.",
                            "El uso de ultrasonido en tiempo real para acceso yugular interno reduce drásticamente el número de intentos, las punciones arteriales accidentales y los hematomas cervicales frente a las referencias anatómicas a ciegas. El operador identifica la vena por su forma ovoide compresible sin pulsatilidad (diferenciándola de la carótida circular no compresible), puede verificar con Doppler color y sigue constantemente la punta de la aguja durante la punción (eje corto 'out-of-plane' o eje largo 'in-plane').",
                            "Antes de dilatar la vena con el dilatador rígido de la técnica de Seldinger —paso crítico que nunca debe realizarse a ciegas— confirma obligatoriamente localización venosa mediante ultrasonido visualizando la guía metálica dentro del lumen venoso en dos planos, o mediante transducción de presión/color de sangre si persiste duda. La punta óptima debe ubicarse en el tercio inferior de la vena cava superior o unión cavoatrial, verificada por radiografía de tórax o ECG intracavitario.",
                        ],
                    },
                    {
                        "titulo": "Complicaciones del CVC: prevención y manejo de emergencias inmediatas",
                        "rotulos": [
                            "Neumotórax y punción arterial inadvertida",
                            "Embolia aérea venosa y arritmias por guía",
                            "Prevención de dilatación arterial accidental",
                            "Bacteriemia y trombosis asociada a catéter",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b7-acceso-venoso-usg",
                            "Técnica de punción venosa central guiada por ultrasonido en tiempo real identificando vena compresible, arteria y recorrido de la guía.",
                        ),
                        "puntos": [
                            "Las complicaciones mecánicas tempranas dependen del sitio y la experiencia: el neumotórax ocurre con mayor frecuencia en accesos subclavios o punciones yugulares bajas, manifestándose con disnea, desaturación, taquicardia e hipoxemia; si es grande o sintomático requiere colocación de sonda endopleural. La punción arterial con aguja delgada suele resolverse retirando y comprimiendo firmemente por cinco a diez minutos si el paciente no tiene coagulopatía.",
                            "En cambio, si se dilata o introduce accidentalmente un catéter de grueso calibre dentro de la arteria carótida o subclavia, jamás debe retirarse a la ligera por riesgo de hemorragia masiva incontrolable, hematoma expansivo asfixiante o evento vascular cerebral; se deja el catéter in situ y se avisa de inmediato a cirugía vascular o radiología intervencionista para retiro controlado con reparación endovascular o quirúrgica.",
                            "La embolia aérea venosa se previene manteniendo posición de Trendelenburg ligera en accesos cervicales/subclavios, pidiendo apnea breve al desconectar jeringas y ocluyendo siempre el cono de la aguja o vaina con el pulgar. Asimismo, nunca introduzcas la guía metálica más allá de dieciocho a veinte centímetros ni pierdas el control de su extremo proximal: el exceso desencadena extrasístoles ventriculares o arritmias y la pérdida intravascular obliga a extracción endovascular.",
                            "A mediano plazo, las complicaciones principales son trombosis venosa asociada a catéter e infección del torrente sanguíneo. Todo acceso central debe revisarse diariamente en el pase de visita evaluando eritema, dolor o exudado en el sitio de inserción, integridad del apósito transparente estéril y necesidad clínica real: retirar un CVC tan pronto ya no se requiera es la medida preventiva más potente contra la sepsis nosocomial.",
                        ],
                    },
                    {
                        "titulo": "Línea arterial: indicaciones, técnica de canalización y calibración",
                        "rotulos": [
                            "Indicaciones en el paciente quirúrgico grave",
                            "Elección radial y evaluación de perfusión colateral",
                            "Técnica estéril y eje flebostático de referencia",
                            "Complicaciones isquémicas e infecciosas",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b6-svg-cvc-drenajes",
                            "Puntos de referencia de la línea arterial radial, prueba de Allen modificada y nivelación del transductor en el eje flebostático.",
                        ),
                        "puntos": [
                            "La cateterización arterial se indica en pacientes con inestabilidad hemodinámica o infusión de vasopresores para monitoreo continuo latido a latido de la presión arterial media, en cirugía mayor de alto riesgo y cuando se requieren gasometrías arteriales o laboratorios seriados frecuentes. Proporciona una lectura más confiable que el brazalete oscilométrico en choque vasoconstrictor, edema severo o arritmias rápidas.",
                            "La arteria radial es el sitio de elección por su fácil acceso, trayecto superficial y doble irrigación palmar a través de los arcos ulnares; las alternativas incluyen femoral, braquial y pedia. Antes de la punción radial suele evaluarse la circulación colateral con la prueba de Allen modificada o Doppler, aunque la evidencia contemporánea reconoce que su valor predictivo aislado es limitado y la ecografía en tiempo real mejora el éxito en pacientes hipotensos o vasoconstrictos.",
                            "Tras técnica aséptica y anestesia local en el paciente despierto, se canaliza mediante angiocatéter directo o técnica de Seldinger con guía fina, fijando el catéter con sutura o dispositivo estabilizador para evitar acodamiento. Para obtener mediciones fidedignas, el transductor presurizado debe nivelarse y ponerse a cero en el eje flebostático (cuarto espacio intercostal en la línea axilar media) y comprobarse el amortiguamiento con una prueba de onda cuadrada (flush test).",
                            "Las complicaciones de la línea arterial incluyen hematoma, infección local, pseudoaneurisma, trombosis arterial e isquemia digital distal (especialmente en choque séptico con dosis altas de vasopresores o enfermedad arterial previa). Nunca deben infundirse fármacos ni soluciones hipertónicas a través de una línea arterial, y debe inspeccionarse la coloración y llenado capilar de los dedos en cada turno retirando el catéter de inmediato ante frialdad o palidez digital.",
                        ],
                        "ejercicio": {
                            "pregunta": "En un paciente posoperado en UCI con norepinefrina, enfermería reporta una caída brusca de la presión arterial en el monitor de 112/68 a 72/48 mmHg mientras el paciente luce tranquilo, bien perfundido y con diuresis adecuada. Al revisar la cama observas que el transductor cayó al nivel de la sábana cerca del suelo después de bajar la cabecera. ¿Qué ocurrió?",
                            "respuesta": "Error de nivelación del eje flebostático (el transductor por debajo de la aurícula derecha en realidad sobrestima la presión; si se elevó por encima la subestima). Además verifica onda amortiguada, burbujas en el circuito, bolsa presurizadora y correlación con brazalete antes de escalar vasopresores.",
                        },
                    },
                    {
                        "titulo": "Drenajes quirúrgicos: sistemas pasivos frente a activos y manejo seguro",
                        "rotulos": [
                            "Objetivos reales y límites de un drenaje",
                            "Drenajes pasivos abiertos (Penrose)",
                            "Drenajes activos cerrados (Jackson-Pratt y Hemovac)",
                            "Interpretación clínica del débito y retiro oportuno",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b7-acceso-venoso-usg",
                            "Principios de vigilancia estéril de dispositivos invasivos, fijación segura y prevención de infección nosocomial en piso y UCI.",
                        ),
                        "puntos": [
                            "Un drenaje quirúrgico cumple objetivos concretos: evacuar colecciones existentes (pus, bilis, linfa, sangre), obliterar espacios muertos donde podría formarse seroma o hematoma, o detectar de manera temprana una fuga anastomótica o sangrado posoperatorio. Sin embargo, los ensayos modernos confirman que ningún drenaje sustituye una hemostasia prolija ni protege por completo contra una fuga anastomótica técnicamente defectuosa.",
                            "Los drenajes pasivos (como el Penrose de látex o silicona) funcionan por capilaridad y gravedad dentro de un sistema abierto hacia gasas estériles externas; son económicos y útiles en heridas contaminadas o abscesos superficiales, pero permiten contaminación bacteriana retrógrada y dificultan cuantificar con precisión el volumen drenado. Deben fijarse siempre con un punto seguro y alfiler estéril externo para evitar que se retraigan hacia la cavidad.",
                            "Los drenajes activos cerrados (como Jackson-Pratt tipo granada o Hemovac tipo fuelle) aplican succión negativa suave constante hacia un reservorio cerrado que se mantiene colapsado para funcionar. Ofrecen menor riesgo de infección ascendente, protegen la piel circundante del exudado irritante y permiten medir exactamente el volumen y aspecto en mililitros cada turno; si pierden el vacío o se llenan de coágulos pierden totalmente su eficacia.",
                            "En cada pase de visita el R1 debe registrar volumen acumulado en 24 horas y cambios de aspecto: serohemático decreciente es esperado; sangre roja brillante abundante con taquicardia alerta hemorragia; líquido amarillo verdoso orienta a fuga biliar; contenido turbio, lechoso o entérico alerta fuga pancreática, quilosa o intestinal; y secreción purulenta sugiere absceso. Un drenaje debe retirarse en cuanto cumpla su función, evitando dejarlo indefinidamente como cuerpo extraño.",
                        ],
                    },
                    {
                        "titulo": "Estomas básicos: ileostomía frente a colostomía y anatomía normal",
                        "rotulos": [
                            "Localización, forma y maduración esperada",
                            "Diferencias funcionales del gasto estomal",
                            "Evaluación visual diaria de la mucosa",
                            "Protección de piel periestomal básica",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b6-svg-cvc-drenajes",
                            "Comparación visual entre ileostomía evertida (CID) y colostomía (CII) con señales de alarma vascular y mecánica del estoma.",
                        ),
                        "puntos": [
                            "Todo residente debe reconocer las diferencias anatómicas y fisiológicas entre una ileostomía y una colostomía. La ileostomía suele ubicarse en el cuadrante inferior derecho, se construye evertida en forma de 'pico' o roseta de dos a tres centímetros sobre la piel para evitar que sus secreciones alcalinas ricas en enzimas proteolíticas quemen la dermis, y descarga efluente líquido a semilíquido continuo de quinientos a mil mililitros diarios.",
                            "La colostomía se ubica típicamente en el cuadrante inferior izquierdo (sigmoides o descendente), se confecciona plana o ligeramente elevada entre medio y un centímetro respecto a la piel y elimina gases y heces más formadas o semisólidas de forma intermitente gracias a la absorción colónica de agua. En cambio, una colostomía transversa derecha suele ubicarse más arriba y producir efluente más líquido y oloroso.",
                            "La exploración diaria del estoma evalúa cuatro aspectos: coloración (la mucosa sana es rosada o rojo brillante, húmeda y firme), protrusión/altura, permeabilidad al paso de gas o heces, y estado de la unión mucocutánea junto con la piel periestomal. Durante las primeras cuarenta y ocho horas posoperatorias es habitual un edema leve y discreto sangrado superficial de contacto que cede espontáneamente.",
                            "El cuidado de la piel periestomal se basa en recortar la barrera adhesiva exactamente al diámetro del estoma (solo uno a dos milímetros de margen libre) para evitar fugas químicas que generan dermatitis irritativa dolorosa. El apoyo temprano de enfermería estomal (terapia enterostomal) y la educación preoperatoria reducen drásticamente las complicaciones de ajuste, irritación cutánea y rechazo emocional del paciente.",
                        ],
                    },
                    {
                        "titulo": "Complicaciones tempranas de los estomas y manejo de alto gasto",
                        "rotulos": [
                            "Isquemia frente a necrosis transmural del estoma",
                            "Retracción, separación mucocutánea y prolapso",
                            "Síndrome de ileostomía de alto gasto",
                            "Reanimación hidroelectrolítica y dieta",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b7-acceso-venoso-usg",
                            "Acceso vascular temprano y reposición guiada en pacientes con ileostomía de alto gasto y riesgo de lesión renal aguda prerrenal.",
                        ),
                        "puntos": [
                            "Si la mucosa del estoma cambia de rojo brillante a violáceo oscuro, pálido grisáceo o negro, debe descartarse de inmediato isquemia o necrosis estomal utilizando una linterna y un tubo de ensayo o anoscopio transparente pequeño en el lumen. Si la necrosis es superficial y se limita por encima de la fascia suele vigilarse; si se extiende por debajo de la fascia muscular existe riesgo de perforación peritoneal y exige revisión quirúrgica urgente.",
                            "Otras complicaciones tempranas frecuentes incluyen retracción por tensión mesentérica o aumento de panículo adiposo (favorece fugas y dermatitis), separación mucocutánea superficial (generalmente cicatriza por segunda intención con polvo de hidrocoloide y buena barrera), estenosis temprana y prolapso o hernia parastomal a mediano plazo. Un prolapso agudo edematoso sin isquemia suele reducirse suavemente aplicando azúcar tópica osmótica para disminuir el edema.",
                            "Una ileostomía de alto gasto se define comúnmente por pérdidas superiores a mil quinientos a dos mil mililitros en veinticuatro horas y constituye una causa frecuente de reingreso hospitalario por deshidratación severa, hiponatremia, hipokalemia, hipomagnesemia, acidosis metabólica y lesión renal aguda prerrenal. El primer paso siempre es descartar causas reversibles como obstrucción parcial, infección por Clostridioides difficile, enteritis o fármacos procinéticos.",
                            "El manejo del alto gasto incluye reanimación intravenosa con cristaloides balanceados según estado de volumen, restricción de líquidos hipotónicos orales (agua pura y jugos aumentan aún más las pérdidas intestinales de sodio) sustituyéndolos por soluciones de rehidratación oral isotónicas ricas en sodio, dieta baja en residuos simples y uso titulado de antidiarreicos como loperamida (y ocasionalmente codeína o inhibidores de bomba de protones bajo supervisión).",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 58 años acude a urgencias seis días después de una ileostomía en asa por presentar gasto acuoso de 2,400 mL en 24 horas, mareo ortostático, creatinina que subió de 0.9 a 2.4 mg/dL, sodio de 128 mEq/L y magnesio de 1.3 mg/dL. ¿Cuál es el manejo prioritario y qué error dietético debes corregir?",
                            "respuesta": "Ileostomía de alto gasto con LRA prerrenal y alteraciones electrolíticas: iniciar cristaloides balanceados IV, reponer sodio, potasio y magnesio, descartar infección (p. ej. C. difficile) u obstrucción, añadir loperamida y suspender la ingesta libre de agua pura o líquidos hipotónicos sustituyéndola por solución de rehidratación oral isotónica rica en sodio.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa rápida de drenajes quirúrgicos y estomas digestivos",
                    "columnas": ["Dispositivo / estoma", "Mecanismo / gasto", "Ventaja o función principal", "Riesgo clave a vigilar"],
                    "filas": [
                        ["Penrose (pasivo)", "Capilaridad y gravedad (abierto)", "Evacua abscesos/heridas contaminadas", "Contaminación retrógrada y retracción interna"],
                        ["Jackson-Pratt / Hemovac", "Succión negativa (sistema cerrado)", "Cuantificación exacta, menor infección", "Pérdida de vacío, coágulos o erosión local"],
                        ["Ileostomía (CID)", "Evertida 2–3 cm · 500–1,000 mL/d", "Protege piel de enzimas alcalinas", "Dermatitis química y alto gasto (>1.5–2 L/d)"],
                        ["Colostomía (CII)", "Plana 0.5–1 cm · heces semisólidas", "Eliminación intermitente manejable", "Retracción, hernia parastomal, necrosis"],
                    ],
                },
                "banderas_rojas": [
                    "Dilatar un vaso con la vaina de Seldinger durante un CVC sin confirmar antes que la guía metálica se encuentra dentro de la vena.",
                    "Retirar bruscamente un catéter venoso central de grueso calibre que fue colocado accidentalmente dentro de la arteria carótida.",
                    "Infusiones terapéuticas o soluciones hipertónicas administradas a través de una línea arterial o ignorar dedos pálidos y fríos distales.",
                    "Ignorar una mucosa de estoma negra o grisácea sin evaluar con tubo transparente si la necrosis desciende por debajo de la fascia.",
                    "Recomendar beber grandes cantidades de agua pura en un paciente con ileostomía de alto gasto, agravando la deshidratación hiponatrémica.",
                ],
                "perlas": [
                    "En todo CVC aplica la máxima barrera estéril, clorhexidina al 2 % en alcohol y ultrasonido en tiempo real antes de puncionar.",
                    "Si se introduce accidentalmente un catéter grueso en la arteria carótida, déjalo in situ y solicita apoyo inmediato de cirugía vascular.",
                    "La guía metálica del CVC nunca debe avanzarse sin control proximal ni más allá de 18–20 cm para evitar arritmias o pérdida intravascular.",
                    "Un drenaje cerrado activo requiere succión mantenida y registro de cantidad y calidad; retíralo en cuanto deje de aportar beneficio clínico.",
                    "Ante sospecha de necrosis estomal, usa un tubo transparente o anoscopio para determinar si la isquemia rebasa el plano fascial.",
                    "En ileostomía de alto gasto (>1.5–2 L/día) evita líquidos hipotónicos y corrige volumen, sodio y magnesio descartando C. difficile.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al cuarto tema del Bloque 6 de Cirugía General R1: accesos vasculares y drenajes quirúrgicos. Aquí revisaremos las habilidades diarias de piso y terapia que previenen complicaciones graves: CVC ecoguiado, línea arterial, drenajes activos y pasivos y vigilancia de estomas.",
                "puentes": [
                    "Comencemos por la selección del sitio, el paquete de máxima barrera estéril y la punción de CVC guiada por ultrasonido.",
                    "Ahora repasemos las complicaciones mecánicas e infecciosas del CVC, incluyendo qué hacer ante una canulación arterial accidental.",
                    "Enseguida revisaremos la línea arterial radial, la nivelación exacta del eje flebostático y las alertas de isquemia digital.",
                    "Pasemos a los drenajes quirúrgicos comparando sistemas pasivos abiertos como Penrose frente a activos cerrados como Jackson-Pratt y Hemovac.",
                    "Luego distinguiremos anatómica y funcionalmente una ileostomía sana de una colostomía y cómo proteger la piel periestomal.",
                    "Terminaremos con las complicaciones tempranas del estoma, en especial necrosis transmural e ileostomía de alto gasto.",
                ],
                "cierre": "Recuerda tres principios prácticos: verifica siempre con ultrasonido la vena antes de dilatar, nivela tu transductor en el eje flebostático antes de mover vasopresores y vigila por turno el débito de drenajes y la vitalidad de todo estoma.",
            },
            "tarjetas": [
                card("¿Qué antiséptico cutáneo y medidas de barrera exige la guía ASA al colocar un catéter venoso central?", "Clorhexidina al 2 % en alcohol isopropílico al 70 % con tiempo de secado completo, higiene de manos y máxima barrera estéril corporal."),
                card("¿Qué dato ecográfico distingue rápidamente la vena yugular interna de la arteria carótida antes de puncionar?", "La vena es ovoide, de pared delgada y completamente compresible bajo presión suave del transductor; la arteria es circular, gruesa y pulsátil."),
                card("¿Qué conducta es obligatoria si se inserta inadvertidamente un catéter venoso grueso dentro de la arteria carótida?", "Dejar el catéter in situ sin retirarlo a ciegas y solicitar valoración urgente de cirugía vascular o intervencionismo para retiro controlado."),
                card("¿Cuál es la ubicación radiográfica ideal de la punta de un catéter venoso central yugular o subclavio?", "En el tercio distal de la vena cava superior o en la unión cavoatrial, evitando la aurícula derecha y paredes vasculares laterales."),
                card("¿En qué referencia anatómica debe nivelarse y ponerse a cero el transductor de una línea arterial?", "En el eje flebostático: cuarto espacio intercostal en la línea axilar media (aproximación externa de la aurícula derecha)."),
                card("¿Qué sustancias jamás deben infundirse a través de una línea arterial?", "Fármacos, antibióticos, soluciones hipertónicas ni vasopresores; solo solución salina isotónica presurizada de mantenimiento."),
                card("¿Qué diferencia funcional básica existe entre un drenaje Penrose y un drenaje Jackson-Pratt?", "Penrose es pasivo y abierto (capilaridad/gravedad, mayor riesgo retrógrado); Jackson-Pratt es activo y cerrado (succión negativa cuantificable)."),
                card("¿Qué aspecto del débito de un drenaje abdominal cerrado sugiere fuga biliar o entérica respectivamente?", "Bilioso amarillo verdoso sugiere fuga biliar; contenido turbio, marrón o con restos alimentarios alerta fuga entérica/anastomótica."),
                card("¿Por qué la ileostomía se construye evertida de 2 a 3 cm sobre la superficie cutánea?", "Para verter directamente el efluente alcalino rico en enzimas proteolíticas dentro de la bolsa sin quemar la piel periestomal."),
                card("¿Cómo se distingue una necrosis estomal superficial de una necrosis transmural que exige quirófano urgente?", "Introduciendo una fuente de luz y un tubo de ensayo transparente en el estoma para comprobar si la mucosa oscura desciende bajo la fascia."),
                card("¿A partir de qué gasto diario se considera una ileostomía de alto gasto con riesgo de deshidratación y LRA?", "Habitualmente mayor a 1,500–2,000 mL en 24 horas, acompañándose de pérdidas de agua, sodio, potasio y magnesio."),
                card("¿Qué tipo de líquidos orales empeoran paradójicamente el débito en una ileostomía de alto gasto?", "Los líquidos hipotónicos (agua pura, té sin electrolitos, jugos), que deben sustituirse por soluciones isotónicas ricas en sodio."),
            ],
            "preguntas": [
                preg(
                    "Al preparar la colocación de un catéter venoso central yugular interno derecho, ¿cuál de los siguientes elementos forma parte del paquete de máxima barrera estéril recomendado por las guías?",
                    [
                        "Únicamente guantes estériles y gasa pequeña fenestrada",
                        "Gorro, cubrebocas, bata estéril, guantes estériles y campo estéril de cuerpo completo con clorhexidina al 2 % en alcohol",
                        "Yodopovidona retirada inmediatamente con alcohol antes de secar",
                        "Solo lavado con agua estéril y campo de 20 x 20 cm",
                    ],
                    1,
                    "La máxima barrera estéril junto con clorhexidina al 2 % en alcohol y secado completo reduce significativamente la bacteriemia asociada a catéter.",
                ),
                preg(
                    "Durante la colocación de un CVC yugular derecho, el residente introduce la guía y el dilatador y luego avanza el catéter. Al conectar el transductor obtiene una curva pulsátil arterial con presión de 126/74 mmHg. ¿Cuál es la acción más segura?",
                    [
                        "Retirar rápidamente el catéter y colocar una venda elástica alrededor del cuello",
                        "Usar el catéter para administrar vasopresores mientras llega el anestesiólogo",
                        "Dejar el catéter in situ y activar de inmediato a cirugía vascular/intervencionismo para extracción reparadora segura",
                        "Reacomodar el catéter retirándolo 4 cm hacia atrás y fijarlo a la piel",
                    ],
                    2,
                    "Retirar a ciegas un catéter grueso de la carótida puede causar hemorragia masiva, hematoma asfixiante o ictus; debe permanecer in situ hasta su manejo controlado.",
                ),
                preg(
                    "¿Cuál de las siguientes medidas durante la técnica de Seldinger previene directamente tanto la pérdida intravascular de la guía metálica como las arritmias ventriculares?",
                    [
                        "Mantener siempre sujeta la guía proximal con la mano y evitar avanzarla más allá de 18–20 cm",
                        "Introducir la guía completa hasta sentir resistencia ventricular",
                        "Desconectar la guía antes de colocar el dilatador para trabajar más cómodo",
                        "Realizar la punción sin monitor electrocardiográfico",
                    ],
                    0,
                    "El control proximal continuo evita la embolización de la guía, y limitar su profundidad previene irritación endomiocárdica y arritmias.",
                ),
                preg(
                    "¿Qué error técnico hace que un monitor conectado a una línea arterial radial muestre una lectura falsamente alta respecto a la presión arterial real del paciente?",
                    [
                        "Nivelar el transductor 20 cm por debajo del eje flebostático",
                        "Nivelar el transductor 20 cm por encima del eje flebostático",
                        "Utilizar una bolsa presurizadora inflada a 300 mmHg",
                        "Verificar la circulación colateral antes de la punción",
                    ],
                    1,
                    "Por efecto hidrostático, un transductor demasiado bajo sobrestima la presión arterial (falsa hipertensión); si está demasiado alto la subestima.",
                ),
                preg(
                    "Respecto al uso de drenajes quirúrgicos en cirugía abdominal, ¿cuál afirmación es correcta?",
                    [
                        "Un drenaje Jackson-Pratt evita por completo que se produzca una fuga anastomótica",
                        "Los drenajes pasivos tipo Penrose ofrecen menor riesgo de infección retrógrada que los cerrados activos",
                        "Un drenaje cerrado activo requiere succión mantenida y permite cuantificar con exactitud el volumen y aspecto del débito; se retira cuando cesa su utilidad",
                        "Todo drenaje abdominal debe permanecer instalado al menos 21 días para prevenir seromas",
                    ],
                    2,
                    "Los sistemas cerrados activos reducen la contaminación retrógrada y permiten vigilancia precisa, pero no sustituyen una técnica quirúrgica segura ni deben perpetuarse innecesariamente.",
                ),
                preg(
                    "En el segundo día posoperatorio de una resección intestinal, un paciente con ileostomía nueva presenta mucosa de color negro violáceo en el centro del estoma. ¿Cuál es el paso inmediato correcto?",
                    [
                        "Aplicar crema hidratante y revalorar en cinco días durante consulta externa",
                        "Evaluar la profundidad de la isquemia con luz y un tubo de ensayo transparente para definir si rebasa el plano fascial",
                        "Irrigar vigorosamente el estoma con agua oxigenada caliente",
                        "Indicar dieta rica en fibra insoluble para estimular la mucosa",
                    ],
                    1,
                    "Confirmar si la necrosis es solo superficial (mucosa por arriba de la fascia) o transmural/subfascial determina si se requiere observación estrecha o reintervención urgente.",
                ),
                preg(
                    "Una paciente con ileostomía reciente egresa y regresa cuatro días después con gasto de 2,600 mL/24 h, debilidad muscular, creatinina elevada y magnesio sérico bajo. ¿Qué medida empeoraría su cuadro?",
                    [
                        "Administrar solución salina o Ringer lactato intravenoso y reponer magnesio y potasio",
                        "Indicar loperamida pautada y soluciones de rehidratación oral isotónicas ricas en sodio",
                        "Indicarle que tome 4 litros diarios de agua simple purificada para compensar la sed",
                        "Solicitar estudio de heces para descartar infección por Clostridioides difficile",
                    ],
                    2,
                    "El agua simple es hipotónica y arrastra sodio y electrolitos hacia la luz intestinal en pacientes con ileostomía, exacerbando el alto gasto y la hiponatremia.",
                ),
                preg(
                    "¿Cuál es la distancia recomendada al recortar la barrera adhesiva de la bolsa alrededor de un estoma maduro para proteger la piel periestomal?",
                    [
                        "Exactamente 1 a 2 mm mayor que el diámetro del estoma",
                        "De 2 a 3 cm más grande para dejar piel descubierta alrededor",
                        "Sobremontando la barrera 1 cm por encima de la mucosa húmeda",
                        "Sin recortar el orificio, permitiendo que se abra por presión fecal",
                    ],
                    0,
                    "Un margen mínimo de 1–2 mm protege la dermis del contacto con enzimas digestivas sin estrangular ni ulcerar la mucosa del estoma.",
                ),
            ],
            "caso": {
                "titulo": "Piso de Cirugía: CVC ecoguiado, drenaje alterado e ileostomía",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 62 años posoperada hace 48 horas de resección intestinal con ileostomía en asa y drenaje Jackson-Pratt pélvico. Desarrolla fiebre de 38.6 °C, TA 84/50 mmHg y FC 120 lpm que no remite con cristaloides. Se decide iniciar norepinefrina por lo que necesitas un CVC yugular interno derecho de urgencia. ¿Cuál es tu estándar de seguridad?",
                        "opciones": [
                            {
                                "t": "Aplicar máxima barrera estéril, clorhexidina al 2 % en alcohol con secado completo, punción guiada por ultrasonido en tiempo real, confirmar la guía venosa en dos planos antes de dilatar y verificar la punta en unión cavoatrial",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Ejecución ejemplar que minimiza complicaciones mecánicas, dilatación arterial accidental e infección asociada a catéter.",
                            },
                            {
                                "t": "Realizar punción rápida por referencias anatómicas usando solo guantes estériles para ganar tiempo",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error de seguridad: omitir ultrasonido y barrera máxima en choque séptico dispara el riesgo de punción carotídea, neumotórax y bacteriemia.",
                            },
                            {
                                "t": "Colocar directamente el catéter femoral sin asepsia y sin cubrir la región inguinal",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Inaceptable por elevadísimo riesgo séptico y falta de control estéril básico.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Con el CVC funcionando y línea arterial radial nivelada en el eje flebostático, revisas el drenaje Jackson-Pratt: estaba lleno de líquido turbio marrón fétido (240 mL en 6 horas) y su reservorio se encontraba inflado (sin succión). Además, la paciente ha drenado 2,200 mL de líquido por la ileostomía. ¿Cómo interpretas ambos hallazgos?",
                        "opciones": [
                            {
                                "t": "El aspecto turbio fétido del drenaje alerta posible fuga entérica o colección séptica intraabdominal (restableces vacío, cuantificas y escalas de inmediato a tomografía/reintervención según estabilidad), mientras la ileostomía cursa con alto gasto que agrava la hipovolemia",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Análisis clínico sobresaliente: integraste sepsis abdominal probable por fuga y alto gasto estomal como causas del deterioro.",
                            },
                            {
                                "t": "Retirar el drenaje Jackson-Pratt inmediatamente porque ya no está colapsado y esperar al turno matutino",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Grave error: el contenido turbio fétido es una bandera roja de fuga intestinal o absceso; retirarlo sin resolver la causa favorece peritonitis grave.",
                            },
                            {
                                "t": "Indicar que tome dos litros de agua natural por boca para compensar la ileostomía",
                                "ok": False,
                                "ir": "n2",
                                "fb": "En una ileostomía con alto gasto el agua hipotónica agrava las pérdidas hidroelectrolíticas.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Durante la revisión de la ileostomía notas además que el borde lateral de la mucosa luce pálido y algo violáceo. ¿Cuál es la evaluación correcta a la cabecera?",
                        "opciones": [
                            {
                                "t": "Inspeccionar suavemente con un tubo transparente y fuente de luz para verificar si la isquemia es superficial sobre la piel o se extiende bajo la fascia muscular, reportando de inmediato al cirujano titular",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Técnica precisa: distinguir isquemia superficial de necrosis subfascial define la urgencia de revisión quirúrgica.",
                            },
                            {
                                "t": "Ignorar el cambio de coloración porque los estomas siempre se vuelven morados durante la primera semana",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Falso y riesgoso: una mucosa sana siempre debe permanecer rosada o roja brillante y húmeda.",
                            },
                            {
                                "t": "Aplicar presión fuerte con una pinza metálica sobre el borde violáceo y cortar el tejido en piso",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Maniobra peligrosa con riesgo de perforación, hemorragia y retracción del estoma.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con gran criterio quirúrgico. Integraste seguridad en CVC y línea arterial, lectura crítica de un drenaje abdominal alterado y evaluación oportuna de ileostomía complicada.",
                    },
                },
            },
            "guias": [
                {"nombre": "ASA — Practice Guidelines for Central Venous Access 2020", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/31821240/"},
                {"nombre": "ASCRS — Clinical Practice Guidelines for Ostomy Surgery", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35616386/"},
                {"nombre": "CDC / HICPAC — Guideline for the Prevention of Surgical Site Infection", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28467526/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b6-cirugia-ambulatoria-menores",
            "numero": 5,
            "anio": "R1",
            "bloque": 6,
            "titulo": "Cirugía ambulatoria y procedimientos menores del R1",
            "subtitulo": "Escisión de lipomas, quistes epidérmicos, biopsia excisional de ganglio linfático, drenaje de abscesos cutáneos y circuncisión",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Anestesia local segura, escisión de lipoma vs alerta de sarcoma, quiste epidérmico en frío/infectado, biopsia ganglionar, absceso y circuncisión",
            "preguntaInicial": "Un paciente de 52 años consulta por una masa blanda en el muslo de 8 cm profunda a la fascia que creció en cuatro meses y otro paciente solicita retirar un 'quiste sebáceo' dorsal muy rojo y fluctuante: ¿por qué ninguno debe escindirse hoy en bloque bajo anestesia local en el consultorio?",
            "resumen": {
                "intro": "La cirugía ambulatoria y los procedimientos menores constituyen la escuela técnica donde el residente de primer año perfecciona la asepsia, el manejo delicado de los tejidos, la hemostasia, el diseño de incisiones sobre líneas de tensión cutánea y el criterio para saber cuándo NO operar. Escindir un lipoma típico, extirpar un quiste epidérmico en frío, obtener una biopsia excisional ganglionar íntegra, drenar un absceso cutáneo y realizar una circuncisión segura requieren exactamente el mismo respeto por el consentimiento informado, la farmacología de los anestésicos locales y el envío adecuado a patología que la cirugía mayor.",
                "secciones": [
                    {
                        "titulo": "Principios transversales: consentimiento, asepsia y anestesia local segura",
                        "rotulos": [
                            "Consentimiento informado y verificación de sitio",
                            "Dosis máximas tóxicas de lidocaína",
                            "Infiltración con epinefrina y señales de toxicidad",
                            "Líneas de tensión cutánea y sutura atraumática",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b6-svg-ambulatoria",
                            "Resumen técnico de procedimientos menores del R1: alertas de sarcoma en lipomas, quiste epidérmico, biopsia ganglionar, absceso y circuncisión.",
                        ),
                        "puntos": [
                            "Todo procedimiento menor exige consentimiento informado escrito (explicando indicación, cicatriz, infección, sangrado, recurrencia, lesión nerviosa y envío a patología), pausa de seguridad para confirmar identidad y sitio anatómico, valoración de anticoagulantes o alergias, antisepsia rigurosa y uso de guantes y campos estériles. Las 'cirugías rápidas de consultorio' mal planeadas originan buena parte de las quejas y complicaciones evitables.",
                            "La seguridad farmacológica exige calcular antes de infiltrar la dosis máxima de anestésico local según el peso real en kilogramos: para lidocaína simple sin vasoconstrictor es aproximadamente 4.5 mg/kg (máximo cercano a 300 mg por sesión), mientras que al añadir epinefrina (1:100,000 o 1:200,000) asciende a 7 mg/kg (máximo cercano a 500 mg) gracias a la vasoconstricción que reduce la absorción sistémica y prolonga el efecto.",
                            "Antes de infiltrar cada bolo aspira siempre suavemente para evitar inyección intravascular directa. Reconoce los síntomas tempranos de toxicidad sistémica por anestésicos locales (LAST): sabor metálico, adormecimiento perioral, acúfenos, mareo o agitación, que pueden evolucionar a convulsiones y paro cardiaco; el antídoto específico ante toxicidad grave es la emulsión lipídica intravenosa al 20 % junto con soporte vital.",
                            "La evidencia contemporánea demuestra que la lidocaína con epinefrina diluida es segura en dedos, orejas y nariz en pacientes sin enfermedad vascular distal grave, aunque se evita en bloqueos peneanos (circuncisión) por la circulación terminal del pene según la práctica clásica más segura. Diseña siempre las incisiones elípticas paralelas a las líneas de tensión cutánea de Langer (arrugas naturales) para minimizar tensión, dehiscencia y cicatriz hipertrófica.",
                        ],
                    },
                    {
                        "titulo": "Escisión de lipomas y signos de alarma obligatorios de sarcoma",
                        "rotulos": [
                            "Características del lipoma subcutáneo benigno",
                            "Banderas rojas que obligan a descartar sarcoma",
                            "Técnica de enucleación con cápsula intacta",
                            "Manejo de espacio muerto y patología",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Principios de afrontamiento cutáneo sin tensión y técnica de sutura evertida (Donati/Sarnoff) aplicables en cirugía ambulatoria.",
                        ),
                        "puntos": [
                            "El lipoma es el tumor mesenquimatoso benigno más frecuente: suele presentarse como una masa subcutánea blanda o gomosa, bien delimitada, lobulada, móvil sobre planos profundos, indolora y de crecimiento lento durante años. Una proporción pequeña (como angiolipomas o lipomas profundos/intramusculares) requiere estudio adicional antes de planear cualquier escisión ambulatoria.",
                            "La regla oncológica fundamental antes de cortar un supuesto 'lipoma' es buscar criterios de alarma para sarcoma de tejidos blandos: tamaño mayor a cinco centímetros, localización profunda por debajo de la fascia muscular (fija al contraer el músculo), crecimiento rápido en semanas o meses, consistencia firme/dura, dolor progresivo o ubicación en retroperitoneo o raíz de extremidad. Ante cualquiera de estos hallazgos NO se realiza escisión marginal: se indica resonancia magnética contrastada y biopsia con aguja gruesa planificada por especialista.",
                            "En un lipoma subcutáneo típico menor de cinco centímetros, tras infiltración perilesional, se efectúa una incisión lineal paralela a las líneas de Langer sobre la prominencia máxima (generalmente de dos tercios del diámetro del tumor), se diseca suavemente hasta identificar la delgada pseudocápsula amarilla y se libera en bloque mediante disección roma controlada y expresión suave. Nunca deben fragmentarse ni dejar lóbulos residuales porque favorecen la recurrencia local.",
                            "Tras extraer la pieza se realiza hemostasia meticulosa —preferentemente evitando grandes cavidades sin obliterar— aproximando el plano subcutáneo con sutura absorbible (p. ej. poliglactina 910 o poliglecaprona) para cerrar el espacio muerto y prevenir seroma o hematoma, seguido de cierre cutáneo sin tensión. Toda masa extirpada debe enviarse obligatoriamente a estudio histopatológico, incluso cuando macroscópicamente parezca un lipoma benigno clásico.",
                        ],
                    },
                    {
                        "titulo": "Quistes epidérmicos ('sebáceos'): resección en frío frente a fase infectada",
                        "rotulos": [
                            "Anatomía del quiste y el poro central",
                            "Escisión elíptica completa en frío",
                            "Conducta correcta ante quiste infectado o roto",
                            "Prevención de recurrencia y cicatriz",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b6-svg-ambulatoria",
                            "Diferencia entre resección en frío de quiste epidérmico (cápsula intacta + poro) y manejo en dos tiempos del quiste abscedado.",
                        ),
                        "puntos": [
                            "El llamado popularmente 'quiste sebáceo' corresponde histológicamente en la mayoría de los casos a un quiste epidérmico (de inclusión epidérmica), revestido por epitelio escamoso estratificado y relleno de queratina blanquecina con olor característico. Se ubica intradérmico/subcutáneo, firme y móvil, presentando casi siempre un punto o poro central (punctum) que lo une a la epidermis suprayacente.",
                            "Cuando el quiste se encuentra no inflamado ('en frío'), el objetivo quirúrgico es retirarlo intacto incluyendo su pared capsular completa y el poro central para evitar recurrencia. Se diseña una pequeña incisión en huso o elipse estrecha alrededor del poro (relación longitud-ancho aproximada 3:1 para cerrar sin 'orejas de perro') y se diseca cuidadosamente alrededor de la cápsula blanca grisácea sin romperla.",
                            "Si la cápsula se rompe inadvertidamente durante la disección en frío, se evacúa el contenido de queratina, se tracciona con pinza delicada y se retira hasta el último fragmento epitelial residual antes de lavar abundantemente. Cualquier resto microscópico de la pared del quiste regenerará la lesión semanas o meses después acompañado de cicatrización más difícil.",
                            "Por el contrario, cuando el quiste se presenta rojo, tenso, muy doloroso, fluctuante o abscedado, intentar resecar la cápsula íntegra suele fracasar porque la pared está friable y adherida a tejido inflamado. En fase aguda la conducta segura es incisión, drenaje completo del pus y queratina, lavado suave y manejo abierto (sin sutura primaria), difiriendo la escisión definitiva de la cápsula cuatro a ocho semanas una vez resuelta la inflamación.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 34 años acude a urgencias con un quiste epidérmico en la espalda de 3.5 cm que lleva tres días enrojecido, caliente, muy doloroso y fluctuante. Te pide que se lo 'quites de una vez con puntos para no volver'. ¿Qué debes hacer?",
                            "respuesta": "Explicar que en fase infectada/abscedada no se debe intentar resección en bloque ni cierre primario por alto riesgo de infección persistente y recurrencia. Realizar incisión, evacuación completa de pus y queratina, lavado, herida abierta con curaciones y diferir la escisión de la cápsula 4 a 8 semanas hasta que ceda la inflamación.",
                        },
                    },
                    {
                        "titulo": "Biopsia excisional de ganglio linfático: indicaciones y anatomía crítica",
                        "rotulos": [
                            "Cuándo indicar biopsia excisional frente a BAAF",
                            "Elección del ganglio representativo y envío fresco",
                            "Estructuras nerviosas vulnerables en cuello",
                            "Hemostasia y prevención de complicaciones",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Cierre cutáneo cosmético y hemostasia cuidadosa después de biopsia excisional ganglionar o resección de lesiones superficiales.",
                        ),
                        "puntos": [
                            "Una adenopatía periférica merece evaluación dirigida y posible biopsia cuando persiste más de cuatro semanas sin causa infecciosa clara, supera 1.5 a 2 cm de diámetro, presenta consistencia dura/pétrea o fijación, se ubica en la región supraclavicular (alto riesgo de malignidad) o se acompaña de síntomas B (fiebre, sudoración nocturna y pérdida ponderal inexplicable). Si se sospecha metástasis de carcinoma escamoso de cabeza y cuello, se prefiere BAAF inicial para evitar sembrar el cuello.",
                            "En cambio, cuando la sospecha principal es linfoma o enfermedad granulomatosa compleja, la BAAF resulta insuficiente porque destruye la arquitectura ganglionar. En estos escenarios se indica biopsia excisional extirpando el ganglio linfático más grande y anormal de forma íntegra (sin fragmentarlo ni quemar su centro con electrocauterio), idealmente enviándolo en fresco o según protocolo de Patología para permitir inmunohistoquímica, citometría de flujo y cultivos si corresponde.",
                            "El residente debe extremar el respeto anatómico según la región: en el triángulo posterior del cuello el nervio espinal accesorio (XI par) discurre superficialmente y su lesión causa caída del hombro e incapacidad para abducir el brazo por encima de la horizontal; en el área submandibular la rama marginal mandibular del nervio facial controla la comisura labial inferior. Disecciona siempre en plano longitudinal y bajo visualización directa.",
                            "La preparación incluye verificar coagulación, marcar el ganglio antes de la anestesia (porque la infiltración borra los bordes palpables), incisión transversal paralela a los pliegues cutáneos cervicales, disección delicada alrededor de la cápsula ligando cuidadosamente el pedículo hiliar vascular y hemostasia impecable. Un hematoma expansivo cervical tras una biopsia ganglionar puede comprimir la vía aérea igual que en cirugía tiroidea.",
                        ],
                    },
                    {
                        "titulo": "Drenaje de abscesos cutáneos y subcutáneos: técnica IDSA",
                        "rotulos": [
                            "Diferenciación entre celulitis y absceso",
                            "Técnica eficaz de incisión, desbridación y lavado",
                            "Cuándo añadir antibióticos sistémicos",
                            "Cuidado abierto, cultivo y control de dolor",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b6-svg-ambulatoria",
                            "Protocolo operativo para drenaje seguro de abscesos cutáneos: ruptura de tabiques, lavado, indicación selectiva de antibióticos y segunda intención.",
                        ),
                        "puntos": [
                            "La distinción clínica entre celulitis no purulenta y absceso cutáneo define el tratamiento: cuando existe duda diagnóstica por edema profundo o induración firme, el ultrasonido a la cabecera detecta con altísima sensibilidad colecciones líquidas hipoecogénicas con refuerzo posterior y evita tanto drenajes en seco como egresos fallidos tratados solo con antibióticos.",
                            "La técnica correcta de drenaje inicia con antisepsia, bloqueo en campo perilesional (recordando que el pH ácido del pus reduce la eficacia de la anestesia infiltrada directamente dentro de la cavidad) y una incisión longitudinal adecuada sobre la zona más fluctuante o declive. Tras evacuar el material purulento se introduce un dedo enguantado o pinza hemostática para romper suavemente todos los tabiques internos, seguido de lavado abundante con solución salina isotónica.",
                            "Según las guías IDSA para infecciones de piel y tejidos blandos, la incisión y drenaje son suficientes por sí solos en abscesos simples pequeños de pacientes inmunocompetentes sin síntomas sistémicos. Se añaden antibióticos sistémicos —considerando cobertura contra SARM como trimetoprim-sulfametoxazol, doxiciclina o clindamicina— cuando existe fiebre, taquicardia, leucocitosis, celulitis extensa (>5 cm), inmunosupresión, diabetes mal controlada, edad extrema, absceso perianal complejo o localización facial en el triángulo peligroso.",
                            "Una cavidad drenada jamás se cierra con sutura primaria; se deja abierta para drenaje continuo y cicatrización por segunda intención, colocando gasa húmeda holgada si se busca evitar cierre prematuro de la piel sin empaquetar a presión dolorosa. Debe reevaluarse en cuarenta y ocho horas para vigilar resolución del eritema y descartar extensión fascial necrotizante.",
                        ],
                    },
                    {
                        "titulo": "Circuncisión básica: indicaciones médicas, técnica y seguridad",
                        "rotulos": [
                            "Indicaciones médicas y contraindicaciones anatómicas",
                            "Bloqueo dorsal peneano SIN epinefrina",
                            "Principios de técnica quirúrgica y hemostasia",
                            "Cuidados posoperatorios y complicaciones tempranas",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Sutura mucocutánea absorbible fina sin tensión y manejo cuidadoso del tejido para evitar estenosis o dehiscencia en procedimientos menores.",
                        ),
                        "puntos": [
                            "En la práctica del cirujano general adulto o pediátrico bajo supervisión, las indicaciones médicas principales de circuncisión incluyen fimosis patológica (cicatrizal o por liquen escleroso/balanitis xerótica obliterante), balanopostitis recurrente refractaria, parafimosis recurrente tras reducción y prevención de complicaciones obstructivas. Entre las contraindicaciones anatómicas absolutas destacan hipospadias, epispadias, curvatura peneana grave (cordee) o pene enterrado, donde el prepucio se reserva para reconstrucción urológica.",
                            "La analgesia regional segura emplea bloqueo del nervio dorsal del pene (junto con bloqueo en anillo subcutáneo en la base) utilizando anestésico local SIMPLE sin epinefrina (p. ej. lidocaína o ropivacaína sin vasoconstrictor), debido a que el pene posee irrigación arterial terminal y los vasoconstrictores se asocian históricamente con riesgo de isquemia. Debe protegerse siempre el glande y confirmar la ausencia de sangrado o hematoma local antes de iniciar la resección.",
                            "Las dos técnicas abiertas más reproducibles en adultos y jóvenes son la técnica de manguito (sleeve) y la hendidura dorsal (dorsal slit) bajo visualización directa del glande y del surco balanoprepucial. La regla de oro es resecar el exceso de prepucio evitando dejar demasiado corto el manguito cutáneo (piel insuficiente que produce erecciones dolorosas) y lograr hemostasia meticulosa —en especial de la arteria del frenillo— antes de aproximar los bordes mucocutáneos con sutura absorbible fina (p. ej. poliglactina rápida o catgut crómico 4-0).",
                            "Las complicaciones tempranas más frecuentes son sangrado o hematoma (generalmente en el sitio del frenillo o vasos dorsales superficiales), edema transitorio del glande/mucosa, infección local, dehiscencia parcial y, raramente, lesión del glande o de la uretra. Al alta se indican apósito no adherente limpio, higiene suave, analgesia oral, evitar fricción o actividad sexual durante cuatro a seis semanas en adultos y regresar de inmediato ante sangrado activo incontrolable, retención urinaria o fiebre.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la preparación de una circuncisión en un adulto con fimosis cicatrizal, un compañero prepara una jeringa de lidocaína al 2 % con epinefrina 1:100,000 para el bloqueo del nervio dorsal del pene. ¿Qué corrección debes hacer antes de infiltrar?",
                            "respuesta": "Sustituirla inmediatamente por anestésico local SIMPLE SIN epinefrina (respetando dosis máxima por kg), ya que en el bloqueo peneano se evita el vasoconstrictor por la anatomía arterial terminal y el riesgo teórico de isquemia distal.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía rápida de decisión para procedimientos menores del R1",
                    "columnas": ["Procedimiento / lesión", "Manejo estándar", "Error crítico a evitar", "Patología / seguimiento"],
                    "filas": [
                        ["Lipoma <5 cm subcutáneo", "Enucleación íntegra + cierre espacio muerto", "Escindir masa >5 cm o subfascial sin RM/biopsia", "Envío obligatorio a histopatología"],
                        ["Quiste epidérmico frío", "Resección en huso con poro + cápsula", "Dejar restos capsulares (alta recurrencia)", "Histopatología + retiro de puntos"],
                        ["Quiste abscedado", "Incisión, drenaje y lavado (abierto)", "Resección forzada en fase aguda o sutura", "Diferir escisión 4–8 semanas"],
                        ["Ganglio sospechoso", "Excisional intacto (linfoma) o BAAF (SCC)", "Fragmentar/quemar ganglio o lesionar NC XI", "Enviar en fresco según protocolo"],
                        ["Absceso cutáneo simple", "Incisión, romper tabiques, lavado", "Cierre primario o antibiótico sin drenar", "Segunda intención + control 48 h"],
                    ],
                },
                "banderas_rojas": [
                    "Escindir ambulatoriamente un supuesto 'lipoma' mayor de 5 cm, profundo/subfascial o de crecimiento rápido sin RM y biopsia (riesgo de sarcoma).",
                    "Intentar cerrar con sutura primaria un absceso cutáneo o un quiste epidérmico infectado recién drenado.",
                    "Utilizar lidocaína con epinefrina en el bloqueo del nervio dorsal del pene o superar la dosis máxima tóxica por kilogramo.",
                    "Omitir el envío a estudio histopatológico de cualquier masa subcutánea o ganglio linfático extirpado en cirugía menor.",
                    "Realizar circuncisión sin descartar hipospadias u otras malformaciones donde el prepucio es indispensable para reconstrucción.",
                ],
                "perlas": [
                    "Calcula siempre la dosis máxima de lidocaína antes de infiltrar: 4.5 mg/kg simple (máx. ~300 mg) y 7 mg/kg con epinefrina (máx. ~500 mg).",
                    "Toda masa blanda mayor de 5 cm, subfascial o de crecimiento rápido es sarcoma hasta demostrar lo contrario con RM y biopsia dirigida.",
                    "En un quiste epidérmico frío retira poro y cápsula completa; en un quiste abscedado solo drena y difiere la escisión 4 a 8 semanas.",
                    "Ante sospecha de linfoma, extrae el ganglio linfático entero sin fragmentarlo y coordina con patología su envío en fresco para inmunohistoquímica.",
                    "En un absceso cutáneo simple rompe todos los tabiques, lava y deja abierto; añade antibiótico solo si hay celulitis extensa, inmunosupresión o sepsis.",
                    "En cirugía ambulatoria el bloqueo dorsal del pene se realiza SIEMPRE con anestésico local simple sin epinefrina.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el Bloque 6 de Cirugía General R1 con cirugía ambulatoria y procedimientos menores del R1. Aquí aprenderás los criterios técnicos y de seguridad que distinguen una intervención menor impecable de una complicación evitable.",
                "puentes": [
                    "Empecemos por las bases obligatorias de todo procedimiento menor: consentimiento, dosis máximas de lidocaína y líneas de tensión cutánea.",
                    "Ahora revisemos la escisión de lipomas y las banderas rojas que obligan a detenerse y descartar un sarcoma de tejidos blandos.",
                    "Enseguida compararemos el manejo del quiste epidérmico en frío frente al abordaje en dos tiempos cuando se encuentra infectado.",
                    "Pasemos a la biopsia excisional de ganglio linfático, el envío adecuado para linfoma y los nervios críticos del cuello.",
                    "Después veremos el drenaje de abscesos cutáneos según las guías IDSA y cuándo se justifica añadir antibióticos sistémicos.",
                    "Y terminaremos con la circuncisión básica: indicaciones médicas, contraindicaciones anatómicas, anestesia sin epinefrina y hemostasia del frenillo.",
                ],
                "cierre": "La excelencia quirúrgica empieza en los procedimientos pequeños: calcula tu anestésico, respeta las alertas oncológicas, deja drenar las infecciones y envía cada pieza a patología.",
            },
            "tarjetas": [
                card("¿Cuál es la dosis máxima segura de lidocaína simple y de lidocaína con epinefrina por kilogramo?", "Lidocaína simple: ~4.5 mg/kg (máx. 300 mg); con epinefrina: ~7 mg/kg (máx. 500 mg)."),
                card("¿Qué signos tempranos alertan toxicidad sistémica por anestésicos locales (LAST) y cuál es su antídoto?", "Sabor metálico, adormecimiento perioral, acúfenos, mareo y convulsiones; el antídoto grave es emulsión lipídica IV al 20 %."),
                card("¿Qué características clínicas en un supuesto 'lipoma' obligan a pedir RM y biopsia antes de operar?", "Tamaño >5 cm, ubicación subfascial/profunda, crecimiento rápido, consistencia dura o dolor progresivo (descartar sarcoma)."),
                card("¿Por qué las incisiones elípticas para lesiones cutáneas deben orientarse paralelas a las líneas de Langer?", "Porque siguen las líneas de mínima tensión cutánea, reduciendo dehiscencia, ancho cicatricial e hipertrofia."),
                card("¿Qué relación geométrica longitud-ancho evita 'orejas de perro' al cerrar una escisión en huso?", "Aproximadamente 3:1 a lo largo del eje paralelo a las líneas de tensión cutánea."),
                card("¿Cuál es la diferencia en el manejo de un quiste epidérmico en frío frente a uno abscedado?", "En frío se escinde intacto con cápsula y poro central; abscedado solo se drena y lava abierto, difiriendo escisión 4–8 semanas."),
                card("¿Por qué se prefiere biopsia excisional íntegra (no BAAF) cuando la sospecha principal es linfoma?", "Porque el diagnóstico de linfoma requiere evaluar la arquitectura ganglionar completa, citometría de flujo e inmunohistoquímica."),
                card("¿Qué nervio superficial del triángulo posterior del cuello corre mayor riesgo en una biopsia ganglionar cervical?", "El nervio espinal accesorio (XI par craneal); su lesión provoca caída del hombro y debilidad para elevar el brazo."),
                card("¿Por qué la anestesia infiltrada directamente dentro de un absceso resulta poco eficaz?", "Porque el pH ácido del tejido infectado/purulento reduce la fracción no ionizada del anestésico local necesaria para bloquear el nervio."),
                card("¿Cuándo añade antibióticos sistémicos la guía IDSA tras drenar un absceso cutáneo?", "Cuando hay fiebre/sepsis, celulitis extensa, inmunosupresión, diabetes descontrolada, área facial riesgosa o falla al drenaje previo."),
                card("¿Qué malformación congénita constituye una contraindicación absoluta para realizar circuncisión?", "Hipospadias (también epispadias o cordee), porque el prepucio se reserva como tejido indispensable para reconstrucción urológica."),
                card("¿Qué tipo de anestésico local debe emplearse en el bloqueo del nervio dorsal del pene para circuncisión?", "Anestésico local SIMPLE sin epinefrina, respetando la irrigación arterial terminal del pene."),
            ],
            "preguntas": [
                preg(
                    "Un paciente de 70 kg requiere infiltración amplia con lidocaína al 1 % SIMPLE (sin epinefrina) para escisión de un quiste. ¿Cuál es aproximadamente la dosis máxima segura?",
                    [
                        "~300 mg (4.5 mg/kg, equivalente a unos 30 mL al 1 %)",
                        "~1,000 mg (14 mg/kg)",
                        "~50 mg (0.7 mg/kg)",
                        "No existe límite de dosis mientras sea vía subcutánea",
                    ],
                    0,
                    "La lidocaína simple tiene límite de ~4.5 mg/kg (tope ~300 mg; 1 % = 10 mg/mL, es decir ~30 mL). Con epinefrina sube a ~7 mg/kg (~500 mg).",
                ),
                preg(
                    "Varón de 55 años consulta por una masa blanda de 9 cm localizada profunda al músculo cuádriceps en el muslo derecho que aumentó rápidamente de tamaño en tres meses. ¿Cuál es la conducta correcta?",
                    [
                        "Enucleación ambulatoria bajo anestesia local por el R1",
                        "Solicitar resonancia magnética contrastada y referir para biopsia planificada antes de cualquier resección por sospecha de sarcoma",
                        "Observar por un año porque las masas blandas nunca son malignas",
                        "Aplicar infiltración local de esteroides y compresas tibias",
                    ],
                    1,
                    "Un tumor >5 cm, subfascial y de crecimiento rápido es bandera roja absoluta de sarcoma de tejidos blandos y jamás debe escindirse marginalmente sin estadificación y biopsia.",
                ),
                preg(
                    "Durante la escisión electiva de un quiste epidérmico no infectado en la espalda, la cápsula se rompe y libera queratina. ¿Cuál es el paso indispensable para evitar recurrencia?",
                    [
                        "Cerrar rápidamente la piel dejando la pared capsular para que el cuerpo la reabsorba",
                        "Retirar meticulosamente todo fragmento remanente de la cápsula epitelial y lavar abundantemente antes del cierre",
                        "Aplicar antibiótico tópico sobre la cápsula y suturar",
                        "Cauterizar únicamente el poro superficial sin revisar el fondo",
                    ],
                    1,
                    "Cualquier fragmento de epitelio capsular residual regenera el quiste; debe extirparse completamente y lavarse la cavidad.",
                ),
                preg(
                    "Un paciente de 32 años presenta adenopatía supraclavicular izquierda dura de 2.5 cm de seis semanas de evolución acompañada de sudoración nocturna y pérdida de 7 kg. Se sospecha linfoma. ¿Qué procedimiento diagnóstico es de elección?",
                    [
                        "Biopsia excisional del ganglio completo íntegro sin fragmentarlo y envío coordinado con Patología",
                        "Ciclo de amoxicilina por 14 días sin biopsia",
                        "Punción evacuadora simple de líquido y desecho del material",
                        "Incisión y cauterización del centro del ganglio para reducir su tamaño",
                    ],
                    0,
                    "Una adenopatía supraclavicular con síntomas B sugiere malignidad; si se sospecha linfoma se requiere ganglio íntegro para arquitectura e inmunohistoquímica.",
                ),
                preg(
                    "Al realizar una biopsia ganglionar en el triángulo posterior del cuello, ¿qué nervio es especialmente vulnerable y produce caída del hombro si se lesiona?",
                    [
                        "Nervio frénico",
                        "Nervio espinal accesorio (XI par)",
                        "Nervio laríngeo superior",
                        "Nervio hipogloso (XII par)",
                    ],
                    1,
                    "El nervio espinal accesorio atraviesa superficialmente el triángulo posterior del cuello rumbo al trapecio y exige identificación cuidadosa.",
                ),
                preg(
                    "Mujer sana de 28 años acude con un absceso cutáneo fluctuante de 2.5 cm en el antebrazo, afebril, sin celulitis extensa ni comorbilidades. ¿Cuál es el manejo basado en la guía IDSA?",
                    [
                        "Incisión adecuada, ruptura de tabiques, lavado abundante y dejar abierto para cicatrización por segunda intención sin antibiótico rutinario",
                        "Clindamicina oral por 10 días sin abrir el absceso",
                        "Drenaje seguido de cierre hermético inmediato con puntos Nylon 3-0",
                        "Hospitalización obligatoria con vancomicina intravenosa",
                    ],
                    0,
                    "En abscesos cutáneos simples en pacientes sanos, el drenaje correcto sin sutura primaria cura la gran mayoría sin requerir antibióticos sistémicos.",
                ),
                preg(
                    "¿Cuál de las siguientes situaciones constituye una contraindicación anatómica absoluta para realizar una circuncisión rutinaria?",
                    [
                        "Fimosis cicatrizal sintomática en un adulto sano",
                        "Balanopostitis recurrente tratada previamente",
                        "Presencia de hipospadias u otra anomalía uretral que requiera reconstrucción",
                        "Parafimosis reducida con episodios repetidos",
                    ],
                    2,
                    "En el hipospadias el prepucio aporta tejido crucial para la futura uretroplastía y jamás debe resecarse mediante circuncisión.",
                ),
                preg(
                    "Después de una circuncisión, el paciente acude 4 horas más tarde con sangrado pulsátil persistente en la región ventral del glande. ¿Cuál es el origen anatómico más probable?",
                    [
                        "Vena dorsal profunda retroperitoneal",
                        "Arteria del frenillo con hemostasia insuficiente",
                        "Arteria pudenda interna intrapélvica",
                        "Lesión de la arteria femoral común",
                    ],
                    1,
                    "La arteria del frenillo es la causa clásica más frecuente de sangrado poscircuncisión; requiere compresión directa y, si persiste, punto hemostático preciso o cauterio bipolar cuidadoso.",
                ),
            ],
            "caso": {
                "titulo": "Consulta ambulatoria: criterios de seguridad en cirugía menor",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Durante tu turno en consulta externa de cirugía menor te asignan un varón de 53 años con una masa indolora en la cara lateral del muslo derecho de 7.5 cm, firme, poco móvil al contraer el cuádriceps y con crecimiento notable en los últimos tres meses. El paciente desea que 'se la saques hoy mismo como lipoma'. ¿Qué decides?",
                        "opciones": [
                            {
                                "t": "No realizar escisión ambulatoria: documentar las banderas rojas de sarcoma (>5 cm, subfascial/fija, crecimiento rápido), solicitar RM contrastada y referir para biopsia con aguja gruesa planificada",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Criterio oncológico impecable: evitaste una escisión marginal inadecuada ('whoops procedure') que compromete márgenes y salvamento de extremidad.",
                            },
                            {
                                "t": "Infiltrar lidocaína y retirar la masa en el consultorio bajo diagnóstico de lipoma gigante benigno",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error oncológico grave: operar un probable sarcoma sin RM ni biopsia previa contamina planos y dificulta gravemente la cirugía curativa.",
                            },
                            {
                                "t": "Asegurarle que es grasa benigna y darle cita hasta dentro de dos años si duele",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Retraso peligroso frente a tres banderas rojas simultáneas de sarcoma de tejidos blandos.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Tu siguiente paciente es una mujer de 29 años (peso 60 kg) con un quiste epidérmico en la región escapular de 3 cm, no inflamado, con poro central visible. Planeas resección en frío bajo anestesia local. ¿Cuál es la combinación técnica correcta?",
                        "opciones": [
                            {
                                "t": "Confirmar dosis máxima de lidocaína (simple ~270 mg o con epinefrina ~420 mg), diseñar incisión elíptica 3:1 paralela a líneas de Langer incluyendo el poro, disecar cápsula intacta, hemostasia y enviar a patología",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Excelente planeación quirúrgica: farmacología segura, buena geometría cicatricial, prevención de recurrencia y estudio histopatológico.",
                            },
                            {
                                "t": "Infiltrar 600 mg de lidocaína simple y hacer una incisión perpendicular a las líneas de tensión exprimiendo el quiste sin sacar la cápsula",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Dos errores graves: riesgo de toxicidad sistémica por lidocaína y recurrencia casi segura al dejar la cápsula epitelial.",
                            },
                            {
                                "t": "Drenar solo el contenido por punción con aguja gruesa y no enviar nada a patología",
                                "ok": False,
                                "ir": "n2",
                                "fb": "No cura un quiste epidérmico en frío y omite la confirmación histopatológica.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "El tercer y último caso de la tarde es un adulto de 24 años programado para circuncisión por fimosis cicatrizal sintomática, sin malformaciones uretrales. Al revisar la mesa de mayo ves una jeringa de anestésico con epinefrina. ¿Qué haces antes de iniciar?",
                        "opciones": [
                            {
                                "t": "Reemplazar por anestésico local SIMPLE sin epinefrina para el bloqueo dorsal del pene, comprobar hemostasia meticulosa del frenillo y entregar instrucciones escritas de cuidado y signos de alarma",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Conducta ejemplar de principio a fin: priorizaste seguridad vascular peneana, hemostasia y seguimiento posoperatorio.",
                            },
                            {
                                "t": "Usar la epinefrina concentrada al 1:10,000 porque ahorra tiempo en hemostasia",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Peligroso: los vasoconstrictores se evitan en bloqueos peneanos por riesgo de isquemia en circulación terminal.",
                            },
                            {
                                "t": "Continuar sin revisar la anatomía del meato uretral ni el tipo de anestésico",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Omitir la pausa de seguridad expone al paciente a errores farmacológicos y contraindicaciones no detectadas.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Turno ambulatorio completado con excelencia. Demostraste criterio oncológico para frenar un 'lipoma' sospechoso, técnica depurada en quiste epidérmico y seguridad total en bloqueo peneano para circuncisión.",
                    },
                },
            },
            "guias": [
                {"nombre": "IDSA — Practice Guidelines for the Diagnosis and Management of Skin and Soft Tissue Infections", "anio": 2014, "url": "https://pubmed.ncbi.nlm.nih.gov/24973422/"},
                {"nombre": "ESMO-EURACAN-GENTURIS — Soft Tissue and Visceral Sarcomas Clinical Practice Guidelines", "anio": 2021, "url": "https://www.esmo.org/guidelines/guidelines-by-topic/sarcoma-and-gist"},
                {"nombre": "CDC / HICPAC — Guideline for the Prevention of Surgical Site Infection", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28467526/"},
                {"nombre": "AAP — Male Circumcision Policy Statement", "anio": 2012, "url": "https://pubmed.ncbi.nlm.nih.gov/22926180/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(6, build_lessons(), anio="R1")



