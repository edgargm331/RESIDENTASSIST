"""Generador de Cirugía General R3 Bloque 7: Cuidados Intensivos Avanzados, Bioética e Investigación (Nivel R3).
Produce apps/study/galeria/cx-r3-b7.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,850–2,100 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r3-b7-svg-soporte-critico",
        "Soporte avanzado en el paciente quirúrgico crítico",
        "Monitoreo dinámico · ECMO VV/VA · CRRT · Falla hepática poshepatectomía (ISGLS)",
        [
            (
                "Hemodinámica",
                "Variables dinámicas y ecocardiografía en cabecera",
                "Línea arterial, PPV/SVV >=12–13 % (ritmo sinusal, VM controlada) y lactato. El POCUS cardiaco distingue choque distributivo, cardiogénico y obstructivo.",
            ),
            (
                "ECMO VV y VA",
                "Rescate extracorpóreo en falla respiratoria o cardiaca",
                "VV para SDRA grave refractario; VA para choque cardiogénico refractario. Exige valorar anticoagulación, sangrado quirúrgico y perfusión distal de extremidad.",
            ),
            (
                "Soporte Renal",
                "Terapia de reemplazo renal continua (CRRT) en choque",
                "Preferida en LRA inestable con acidosis, hiperkalemia o sobrecarga hídrica. En posoperatorio sangrante usar citrato regional o circuito sin anticoagulación.",
            ),
            (
                "PHLF (ISGLS)",
                "Falla hepática poshepatectomía: día 5 y regla 50-50",
                "INR elevado e hiperbilirrubinemia >=día 5 (grados A/B/C). Criterio 50-50: TP <50 % y BT >2.9 mg/dL. Descartar trombosis vascular o fuga biliar antes.",
            ),
        ],
        nota="Antes de etiquetar una falla hepática poshepatectomía como primaria, solicita Doppler y TC para descartar trombosis portal, arterial o fuga biliar.",
    )
    write_clinical_svg(
        "cx-r3-b7-svg-comite-tumores",
        "Comités multidisciplinarios de tumores (Tumor Board)",
        "Equipo colegiado · Estadificación TNM y biomarcadores · Secuenciación · NOM-004",
        [
            (
                "Equipo Central",
                "Integración real de especialidades oncológicas",
                "Cirugía oncológica/general, oncología médica, radiooncología, radiología, patología molecular, genética, nutrición y cuidados paliativos desde el inicio.",
            ),
            (
                "Caso Estructurado",
                "Preparación clínica, TNM, ECOG y revisión directa",
                "Presentar cronología, TNM clínico/patológico, biomarcadores, comorbilidades y revisar directamente imágenes e histología original, no solo el reporte.",
            ),
            (
                "Secuenciación",
                "Neoadyuvancia, cirugía inicial y oligometástasis",
                "Definir orden terapéutico para lograr R0, probar biología tumoral, erradicar micrometástasis y coordinar resección o ablación en enfermedad oligometastásica.",
            ),
            (
                "Registro y Ética",
                "Expediente clínico (NOM-004) y consentimiento válido",
                "Documentar participantes, consenso y disensos. El comité recomienda; la decisión final surge del diálogo informado entre cirujano tratante y paciente.",
            ),
        ],
        nota="Un comité multidisciplinario efectivo reduce la variabilidad quirúrgica, mejora el apego a guías NCCN/ESMO y agiliza el inicio del tratamiento multimodal.",
    )
    write_clinical_svg(
        "cx-r3-b7-svg-investigacion-tesis",
        "Investigación quirúrgica y avance de tesis en R3",
        "Cronograma hacia R4 · Poder y pruebas estadísticas · Sesgos quirúrgicos · IDEAL e ICMJE",
        [
            (
                "Ejecución R3",
                "Base de datos depurada, poder estadístico y hitos",
                "Concluir captura controlada, depurar datos faltantes, calcular tamaño muestral (alfa 0.05, poder 80–90 %) y calendarizar análisis previo a defensa en R4.",
            ),
            (
                "Bioestadística",
                "Paramétricas, no paramétricas, logística y Cox",
                "Elegir t/U según normalidad; chi cuadrada/Fisher en proporciones; logística (OR) en desenlaces binarios; Kaplan-Meier y Cox (HR) en supervivencia.",
            ),
            (
                "Sesgos e IDEAL",
                "Curva de aprendizaje, volumen y confusión clínica",
                "Controlar efecto volumen/cirujano, confusión por indicación y selección. El marco IDEAL (etapas 1–4) ordena la evaluación ética de innovación quirúrgica.",
            ),
            (
                "Ética y Reporte",
                "IMRyD, guías EQUATOR, Helsinki y autoría ICMJE",
                "Redactar con STROBE, CONSORT, SCARE o STROCSS. Registrar protocolos ante comité de ética y cumplir los cuatro criterios de autoría antes de publicar.",
            ),
        ],
        nota="En investigación quirúrgica, reportar intervalos de confianza y sesgos metodológicos importa más que perseguir únicamente un valor de p menor a 0.05.",
    )
    write_clinical_svg(
        "cx-r3-b7-svg-simulacion-docencia",
        "Simulación quirúrgica y enseñanza a residentes menores",
        "Práctica deliberada · Laparoscopía avanzada · OSATS/GOALS/GEARS/Zwisch · Modelo BID",
        [
            (
                "Simulación",
                "Práctica deliberada y aprendizaje por dominio",
                "Separar la curva de aprendizaje inicial del paciente mediante baja o alta fidelidad, sesiones distribuidas y metas objetivas de desempeño repetible.",
            ),
            (
                "Laparoscopía",
                "Triangulación, cámara de 30° y sutura intracorpórea",
                "Entrenar transferencia ambidiestra, corte preciso, asa preanudada y anudado intracorpóreo con aguja curva manteniendo ergonomía y ángulo de trabajo.",
            ),
            (
                "Evaluación",
                "Escalas OSATS, GOALS, GEARS y autonomía Zwisch",
                "OSATS en cirugía general, GOALS en laparoscopía y GEARS en robótica. Zwisch gradúa la autonomía en cuatro niveles sin comprometer seguridad clínica.",
            ),
            (
                "Supervisión BID",
                "Briefing, enseñanza intraoperatoria y Debriefing",
                "Acordar metas previas, dar microinstrucciones precisas durante la cirugía, cerrar con retroalimentación constructiva y detectar rezago para remediación.",
            ),
        ],
        nota="Supervisar a un R1 o R2 nunca significa abandonar el control de la seguridad: el R3 retoma de inmediato cuando se altera el plano o la hemostasia.",
    )
    write_clinical_svg(
        "cx-r3-b7-svg-bioetica-alto-riesgo",
        "Bioética y comunicación en cirugía de alto riesgo",
        "Principios bioéticos · Futilidad · Best Case/Worst Case · SPIKES · Ley General de Salud",
        [
            (
                "Principios",
                "Autonomía, beneficencia, no maleficencia y justicia",
                "Equilibrar deseo del paciente, beneficio realista, prevención de daño desproporcionado y uso justo de camas de terapia intensiva y quirófano.",
            ),
            (
                "Futilidad",
                "Cuantitativa vs. cualitativa en urgencia crítica",
                "En isquemia mesentérica total o perforación terminal refractaria, adecuar el esfuerzo evita obstinación terapéutica sin caer jamás en eutanasia.",
            ),
            (
                "Comunicación",
                "Best Case/Worst Case y protocolo SPIKES en crisis",
                "Usar narrativas visuales comparando cirugía vs. confort en lugar de cifras aisladas. Aplicar SPIKES con empatía, claridad y silencio terapéutico.",
            ),
            (
                "Marco y Confort",
                "LGS art. 166 Bis, NOM-004 y transición paliativa",
                "Documentar consentimiento válido, subrogación o voluntad anticipada. Pasar a cuidados paliativos intensifica alivio del dolor sin abandonar al paciente.",
            ),
        ],
        nota="Adecuar el esfuerzo quirúrgico nunca equivale a retirar la atención: significa cambiar el objetivo hacia confort, dignidad y acompañamiento familiar.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b7-soporte-critico-ecmo-phlf",
            "numero": 1,
            "anio": "R3",
            "bloque": 7,
            "titulo": "Soporte avanzado en el paciente quirúrgico crítico",
            "subtitulo": "Monitoreo hemodinámico dinámico, ECMO venovenoso y venoarterial, terapia de reemplazo renal continua (CRRT) y falla hepática poshepatectomía (ISGLS)",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Monitoreo dinámico con PPV/SVV y ecocardiografía focalizada, principios quirúrgicos de ECMO VV/VA, CRRT y criterios ISGLS/50-50 en PHLF",
            "preguntaInicial": "Atiendes en terapia intensiva quirúrgica a un paciente en día 5 tras hepatectomía derecha extendida con choque refractario, lactato de 6.8 mmol/L, oliguria e hiperbilirrubinemia con INR elevado: ¿cómo interpretas el monitoreo dinámico, cuándo considerar soporte renal o extracorpóreo y qué causas mecánicas debes descartar antes de diagnosticar falla hepática poshepatectomía primaria?",
            "resumen": {
                "intro": "El residente de tercer año de Cirugía General deja de limitarse al acto operatorio para liderar el rescate fisiológico del paciente quirúrgico crítico en la unidad de cuidados intensivos. Interpretar variables hemodinámicas dinámicas, diferenciar el fenotipo de choque junto a la cama, comprender las indicaciones y riesgos hemorrágicos del soporte extracorpóreo con ECMO, coordinar una terapia de reemplazo renal continua y reconocer precozmente la falla hepática poshepatectomía exigen criterio fisiopatológico fino y trabajo estrecho con medicina crítica, nefrología y cirugía hepatobiliopancreática.",
                "secciones": [
                    {
                        "titulo": "Monitoreo hemodinámico invasivo y variables dinámicas",
                        "rotulos": [
                            "Línea arterial invasiva",
                            "Criterios PPV y SVV",
                            "Lactato y delta CO2",
                            "Metas de reanimación",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b7-svg-soporte-critico",
                            "Mapa integrador de soporte avanzado en el paciente quirúrgico crítico: hemodinámica, ECMO, CRRT y PHLF.",
                        ),
                        "puntos": [
                            "La línea arterial invasiva permite medición continua latido a latido de la presión arterial media, toma seriada de gases arteriales y análisis de la morfología de la onda de pulso en el choque quirúrgico grave. La presión venosa central aislada no predice respuesta a volumen y jamás debe usarse como único criterio para administrar bolos repetidos de cristaloides.",
                            "La variación de presión de pulso (PPV) y la variación del volumen sistólico (SVV) identifican precarga-dependencia cuando superan 12 a 13 %, pero solo son válidas bajo condiciones estrictas: ritmo sinusal, ventilación mecánica controlada sin esfuerzo inspiratorio espontáneo, volumen corriente de al menos 8 mL/kg de peso predicho, tórax cerrado y distensibilidad toracopulmonar conservada.",
                            "En pacientes quirúrgicos con ventilación protectora, arritmias o abdomen abierto resulta más confiable la elevación pasiva de piernas acoplada a gasto cardiaco en tiempo real o un minibolo de 100 a 250 mL. Los marcadores de perfusión tisular complementarios incluyen depuración seriada de lactato, llenado capilar, saturación venosa central de oxígeno y diferencia venoarterial de dióxido de carbono mayor de 6 mmHg.",
                            "La reanimación contemporánea evita el balance hídrico excesivo porque el edema intersticial intestinal eleva la presión intraabdominal y compromete anastomosis recientes. Por ello, tras las fases iniciales de reposición se titula norepinefrina precoz buscando presión arterial media cercana a 65 mmHg, individualizada en hipertensos crónicos, evaluando continuamente la respuesta microvascular en cada revaloración clínica.",
                        ],
                    },
                    {
                        "titulo": "Diferenciación del choque y ecocardiografía en cabecera",
                        "rotulos": [
                            "Choque distributivo",
                            "Choque cardiogénico",
                            "Choque obstructivo",
                            "Gasto cardiaco y POCUS",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Evaluación fisiopatológica e integración hemodinámica para diferenciar los fenotipos de choque y guiar soporte vasoactivo.",
                        ),
                        "puntos": [
                            "El choque distributivo séptico posoperatorio es el patrón más habitual en cirugía general y combina vasodilatación periférica, permeabilidad capilar aumentada e inicialmente gasto cardiaco elevado con resistencias vasculares bajas. La prioridad absoluta junto a los vasopresores y antibióticos precoces es identificar y drenar de inmediato cualquier foco séptico quirúrgico como fuga anastomótica, colección profunda o isquemia intestinal.",
                            "El choque cardiogénico en el perioperatorio cursa con gasto cardiaco bajo, presiones de llenado elevadas e hipoperfusión tisular por infarto perioperatorio, miocardiopatía por estrés o descompensación valvular. En cambio, el choque obstructivo comparte bajo gasto pero nace de una causa mecánica reversible: taponamiento cardiaco, neumotórax a tensión o tromboembolia pulmonar masiva tras cirugías oncológicas o bariátricas prolongadas.",
                            "El monitoreo de gasto cardiaco mínimamente invasivo mediante análisis de contorno de pulso calibrado o termodilución transpulmonar ayuda en pacientes seleccionados con choque mixto o sobrecarga hídrica grave, cuantificando agua pulmonar extravascular y variabilidad del volumen sistólico. Sin embargo, su precisión decae ante cambios abruptos del tono vascular, insuficiencia aórtica severa o arritmias rápidas no controladas.",
                            "La ecocardiografía focalizada en cabecera complementa la exploración física al visualizar directamente contractilidad biventricular, dilatación del ventrículo derecho, derrame pericárdico con colapso diastólico y tamaño o variabilidad respiratoria de la vena cava inferior. En un paciente quirúrgico hipotenso, esta evaluación rápida evita administrar líquidos dañinos en falla derecha y acelera la toracocentesis, pericardiocentesis o reintervención dirigida.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 64 años en día 3 posoperatorio de colectomía presenta hipotensión, ingurgitación yugular, hipoxemia súbita, PPV de 16 % pero en ritmo de fibrilación auricular y esfuerzo espontáneo. En el ecocardiograma focalizado ves ventrículo derecho muy dilatado y septum interventricular aplanado. ¿Confiarías en la PPV para dar líquidos?",
                            "respuesta": "No. La fibrilación auricular y la respiración espontánea invalidan la PPV; además el hallazgo ecocardiográfico apunta a choque obstructivo por tromboembolia pulmonar masiva. Administrar bolos de volumen empeoraría la sobrecarga del ventrículo derecho y el colapso hemodinámico.",
                        },
                    },
                    {
                        "titulo": "Principios quirúrgicos de ECMO venovenoso (VV)",
                        "rotulos": [
                            "Indicaciones VV",
                            "Configuración venosa",
                            "Ventilación ultraprotectora",
                            "Papel del cirujano",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-sdra-ventilacion-prono",
                            "Escalonamiento ventilatorio protector y pronación en SDRA grave previo a considerar rescate con ECMO venovenoso.",
                        ),
                        "puntos": [
                            "La oxigenación por membrana extracorpórea venovenosa (ECMO VV) sustituye temporalmente el intercambio gaseoso pulmonar cuando el síndrome de dificultad respiratoria aguda posoperatorio o por trauma resulta refractario a ventilación protectora, maniobras optimizadas de presión positiva al final de la espiración, bloqueo neuromuscular y posición prona. Las guías ELSO consideran relación presión arterial de oxígeno/fracción inspirada menor de 80 por más de seis horas o menor de 50 por más de tres horas.",
                            "La modalidad venovenosa drena sangre desoxigenada desde una vena central de gran calibre, la oxigena y depura dióxido de carbono en un oxigenador de membrana, y la retorna a la circulación venosa proximal hacia la aurícula derecha. Puede realizarse mediante dos cánulas separadas (femoral y yugular interna derecha) o una cánula única bicaval de doble lumen guiada por ultrasonido y ecocardiografía.",
                            "Este circuito no ofrece soporte hemodinámico directo, pues la eyección hacia la circulación sistémica depende íntegramente de la función nativa del corazón. Su mayor beneficio fisiológico consiste en permitir ventilación ultraprotectora de reposo pulmonar —volúmenes corrientes mínimos, baja presión meseta y baja energía mecánica— mientras la infección, contusión pulmonar o inflamación sistémica se resuelven progresivamente.",
                            "Para el cirujano general, conocer la logística de canulación percutánea o abierta, prevenir la recirculación entre cánulas y vigilar complicaciones como hematomas retroperitoneales, sangrado nasal o en heridas quirúrgicas resulta indispensable. Igualmente debe coordinar la decanulación controlada y sospechar trombosis venosa profunda posterior en los sitios de acceso vascular tras suspender el soporte.",
                        ],
                    },
                    {
                        "titulo": "ECMO venoarterial (VA), sangrado y contraindicaciones",
                        "rotulos": [
                            "Indicaciones VA",
                            "Hipoxemia diferencial",
                            "Anticoagulación y riesgo",
                            "Contraindicaciones clave",
                        ],
                        "puntos": [
                            "La modalidad venoarterial (ECMO VA) brinda soporte tanto respiratorio como circulatorio al drenar sangre venosa e impulsarla oxigenada directamente al árbol arterial, típicamente por vía femoral periférica o central torácica. Se reserva para choque cardiogénico refractario con falla biventricular, infarto masivo, miocarditis fulminante, tromboembolia pulmonar catastrófica o poscardiotomía cuando fallan inotrópicos y soporte mecánico menos invasivo.",
                            "El flujo retrógrado femoral genera riesgos fisiológicos particulares que el equipo quirúrgico debe reconocer: sobrecarga y distensión del ventrículo izquierdo por aumento de poscarga, síndrome de arlequín o hipoxemia diferencial (sangre desoxigenada eyectada por pulmones enfermos hacia coronarias y cerebro mientras la parte inferior recibe sangre oxigenada) e isquemia de la extremidad canulada si no se coloca cánula de perfusión distal.",
                            "El contacto de la sangre con el circuito extracorpóreo activa la coagulación e inflamación, obligando frecuentemente a anticoagulación sistémica con heparina no fraccionada vigilada con metas específicas. En pacientes recién operados o politraumatizados el sangrado en el lecho quirúrgico, retroperitoneo o sistema nervioso central constituye la complicación más temida, por lo que ocasionalmente se opera con circuitos libres de heparina por periodos breves.",
                            "Antes de iniciar ECMO debe comprobarse la reversibilidad razonable del proceso agudo o la elegibilidad para trasplante o asistencia ventricular duradera. Entre las contraindicaciones absolutas destacan hemorragia intracraneal grave, daño neurológico irreversible, neoplasia terminal diseminada y enfermedad orgánica incompatible con recuperación; el sangrado quirúrgico activo no controlado y la cirugía mayor reciente representan contraindicaciones relativas que exigen decisión multidisciplinaria inmediata.",
                        ],
                    },
                    {
                        "titulo": "Terapia de reemplazo renal continua (CRRT) en cirugía",
                        "rotulos": [
                            "Indicaciones KDIGO",
                            "Ventajas en inestabilidad",
                            "Anticoagulación del circuito",
                            "Fármacos y nutrición",
                        ],
                        "puntos": [
                            "La lesión renal aguda posoperatoria definida por criterios KDIGO mediante elevación de creatinina o caída de uresis agrava notablemente la mortalidad en sepsis abdominal, choque hemorrágico o cirugía mayor hepatobiliar. Las indicaciones urgentes de soporte renal incluyen acidosis metabólica grave refractaria, hiperkalemia amenazante, intoxicaciones dializables, sobrecarga hídrica con edema pulmonar refractario y complicaciones urémicas como encefalopatía o pericarditis.",
                            "En pacientes hemodinámicamente inestables dependientes de vasopresores, la terapia de reemplazo renal continua (CRRT) —como hemofiltración o hemodiafiltración venovenosa continua— supera a la hemodiálisis intermitente porque remueve solutos y volumen de forma lenta y sostenida durante las veinticuatro horas. Ello minimiza la hipotensión intradialítica, protege la perfusión visceral y de anastomosis intestinales y atenúa el edema cerebral en pacientes neuroquirúrgicos o hepáticos.",
                            "El acceso requiere un catéter venoso central de doble lumen de gran calibre, preferiblemente en yugular interna derecha o femoral cuando existen riesgos pulmonares. Para prolongar la vida del filtro en cirugía se prefiere anticoagulación regional con citrato —vigilando calcio ionizado y posible acumulación tóxica en insuficiencia hepática severa— o un circuito sin anticoagulación si existe sangrado activo o coagulopatía.",
                            "El cirujano en terapia intensiva debe recordar que la CRRT depura eficientemente ciertos antibióticos hidrofílicos, fósforo, potasio, magnesio y aminoácidos. Por tanto es obligatorio ajustar las dosis antimicrobianas con farmacología clínica para evitar subdosificación fatal en sepsis abdominal, reponer electrolitos seriados y elevar el aporte proteico enteral o parenteral para contrarrestar el intenso catabolismo posoperatorio.",
                        ],
                    },
                    {
                        "titulo": "Falla hepática poshepatectomía (PHLF): ISGLS y manejo",
                        "rotulos": [
                            "Prevención y RHF",
                            "ISGLS grados A–C",
                            "Criterio 50-50 día 5",
                            "Descartar causa mecánica",
                        ],
                        "puntos": [
                            "La falla hepática poshepatectomía (PHLF) es la complicación más letal tras resecciones mayores y depende principalmente de un remanente hepático futuro insuficiente o de baja calidad. En general se busca preservar al menos 20 a 25 % en hígado sano, 30 % tras quimioterapia prolongada o esteatohepatitis y 40 % en cirrosis compensada; cuando no alcanza se planifican estrategias previas como embolización portal o resección en etapas.",
                            "El consenso ISGLS de 2011 define la PHLF como el deterioro en la síntesis, excreción y depuración hepáticas expresado por elevación simultánea del INR y la bilirrubina sérica en el día cinco posoperatorio o después, según los rangos locales. El grado A no altera el manejo rutinario; el grado B exige intervenciones no invasivas como plasma, albúmina o diuréticos; el grado C requiere soporte invasivo como ventilación, CRRT o reoperación.",
                            "El criterio 50-50 de Balzan funciona como predictor temprano de mortalidad elevada al quinto día posoperatorio cuando coexisten tiempo de protrombina inferior al 50 % (INR elevado) y bilirrubina total superior a 50 micromoles por litro (aproximadamente 2.9 mg/dL). Ambos criterios requieren correlación clínica cuidadosa con encefalopatía, ascitis progresiva, hiperlactatemia sostenida, hipoglucemia recurrente e inestabilidad hemodinámica.",
                            "Nunca se debe atribuir una elevación de bilirrubina e INR únicamente a insuficiencia parenquimatosa sin excluir primero complicaciones corregibles. Es prioritario solicitar ultrasonido Doppler y tomografía contrastada para descartar trombosis portal o arterial hepática, obstrucción del drenaje venoso, fuga biliar infectada o sepsis intraabdominal, manteniendo simultáneamente soporte orgánico, prevención de sangrado, lactulosa, nutrición precoz y vigilancia estricta de hipoglucemia.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 58 años en día 5 tras hepatectomía derecha por metástasis colorrectales desarrolla bilirrubina total de 4.2 mg/dL, tiempo de protrombina de 44 %, encefalopatía grado II e hipotensión que requiere norepinefrina y ventilación mecánica invasiva. ¿Cómo clasificas la PHLF y cuál es el primer paso diagnóstico?",
                            "respuesta": "Cumple tanto el criterio 50-50 de Balzan como PHLF grado C de ISGLS por requerir soporte orgánico invasivo. El primer paso diagnóstico inmediato es realizar ultrasonido Doppler hepático y tomografía contrastada para descartar trombosis portal o arterial, obstrucción venosa, fuga biliar o colección séptica potencialmente tratables.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen de soportes avanzados en cirugía crítica",
                    "columnas": ["Modalidad", "Indicación clave", "Alerta quirúrgica"],
                    "filas": [
                        ["PPV / SVV", "Precarga-dependencia (>=12–13 %)", "Inválido en arritmia o respiración espontánea"],
                        ["ECMO VV", "SDRA refractario tras prono", "Sin soporte cardiaco; riesgo de sangrado"],
                        ["ECMO VA", "Choque cardiogénico refractario", "Vigilar arlequín e isquemia distal"],
                        ["CRRT", "LRA inestable, acidosis, hiperkalemia", "Evitar citrato si falla hepática severa"],
                        ["PHLF ISGLS", "INR alto + BT alta >=día 5", "Descartar trombosis vascular o fuga biliar"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar bolos de líquidos basándose en PPV elevada en un paciente con fibrilación auricular, esfuerzo espontáneo o tórax abierto.",
                    "Iniciar anticoagulación sistémica plena para ECMO sin consenso quirúrgico ante sangrado activo en un lecho operatorio reciente.",
                    "Indicar citrato regional en CRRT a un paciente con choque profundo o falla hepática aguda sin vigilar relación calcio total/ionizado.",
                    "Etiquetar una PHLF grado B o C como primaria sin realizar Doppler y tomografía para excluir trombosis vascular o fuga biliar.",
                    "Omitir el ajuste de dosis de antibióticos hidrofílicos y el aporte proteico adicional en un paciente séptico conectado a CRRT.",
                ],
                "perlas": [
                    "La variación de presión de pulso solo predice respuesta a volumen con ritmo sinusal, ventilación controlada, volumen corriente >=8 mL/kg y tórax cerrado.",
                    "En el paciente quirúrgico en choque, el ecocardiograma focalizado evita sobrecarga hídrica dañina cuando la causa real es falla ventricular derecha.",
                    "El ECMO venovenoso permite reposo pulmonar mediante ventilación ultraprotectora pero exige bomba cardiaca nativa competente.",
                    "En ECMO venoarterial femoral vigila siempre la oxigenación radial derecha por síndrome de arlequín y coloca cánula de perfusión distal para proteger la pierna.",
                    "La CRRT preserva mejor la estabilidad hemodinámica y visceral que la hemodiálisis intermitente en pacientes dependientes de norepinefrina.",
                    "El criterio 50-50 de Balzan al día cinco poshepatectomía (TP <50 % y bilirrubina >2.9 mg/dL) identifica riesgo muy elevado de mortalidad.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al bloque siete de Cirugía General R tres, donde abordamos cuidados intensivos avanzados, bioética e investigación. En este primer tema revisamos el rescate hemodinámico del paciente quirúrgico crítico, los principios esenciales de oxigenación extracorpórea, la terapia de reemplazo renal continua y el manejo estructurado de la falla hepática poshepatectomía.",
                "puentes": [
                    "Arranquemos con el monitoreo hemodinámico invasivo y los requisitos fisiológicos exactos para interpretar variación de presión de pulso sin caer en errores.",
                    "Veamos ahora cómo diferenciar choque distributivo, cardiogénico y obstructivo con apoyo de ecocardiografía focalizada directamente en la cabecera del enfermo.",
                    "Entremos a los conceptos esenciales de soporte extracorpóreo venovenoso cuando el síndrome de dificultad respiratoria aguda resulta refractario incluso al decúbito prono.",
                    "Revisemos después la modalidad venoarterial, sus complicaciones vasculares típicas como el síndrome de arlequín y el difícil equilibrio frente al sangrado quirúrgico.",
                    "Continuemos con la terapia de reemplazo renal continua en el choque séptico posoperatorio, sus opciones de anticoagulación y el ajuste de antimicrobianos.",
                    "Cerremos con la falla hepática poshepatectomía, diferenciando grados A, B y C del consenso internacional y excluyendo causas mecánicas reversibles antes de concluir.",
                ],
                "cierre": "El cirujano moderno no solo resuelve el problema en el quirófano: lidera la fisiología en terapia intensiva, reconoce límites seguros en cada soporte invasivo y busca incansablemente causas corregibles antes de aceptar una falla orgánica irreversible.",
            },
            "tarjetas": [
                card(1, "¿Qué cuatro requisitos fisiológicos deben cumplirse para que la variación de presión de pulso (PPV >=12–13 %) sea válida en un paciente quirúrgico?", "Ritmo sinusal, ventilación mecánica controlada sin esfuerzo espontáneo, volumen corriente >=8 mL/kg de peso predicho y tórax cerrado (sin hipertensión intraabdominal grave)."),
                card(2, "En un paciente quirúrgico hipotenso con arritmia o ventilación protectora, ¿qué maniobra funcional predice mejor la respuesta a volumen?", "La elevación pasiva de piernas acoplada a medición de gasto cardiaco o volumen sistólico en tiempo real (o un minibolo controlado de 100–250 mL)."),
                card(3, "¿Qué sugiere una diferencia venoarterial de dióxido de carbono (delta CO2) mayor a 6 mmHg pese a presión arterial media normalizada?", "Bajo flujo o hipoperfusión persistente por gasto cardiaco insuficiente para lavar el dióxido de carbono producido en los tejidos periféricos."),
                card(4, "¿Qué diferencia hemodinámica central separa al ECMO venovenoso (VV) del venoarterial (VA)?", "El ECMO VV solo sustituye el intercambio gaseoso pulmonar y depende del corazón nativo; el ECMO VA brinda soporte respiratorio y también gasto cardiaco sistémico."),
                card(5, "¿Qué es el síndrome de arlequín (hipoxemia diferencial) en un paciente conectado a ECMO venoarterial femoral?", "Llegada de sangre desoxigenada del pulmón nativo a las arterias coronarias y al cerebro mientras la mitad inferior recibe sangre oxigenada retrógrada desde la cánula femoral."),
                card(6, "¿Qué medida vascular profiláctica protege la extremidad inferior ipsilateral durante el soporte con ECMO venoarterial femoral periférico?", "La colocación de una cánula de perfusión distal dirigida hacia la arteria femoral superficial para evitar isquemia crítica y síndrome compartimental."),
                card(7, "¿Qué complicación metabólica obliga a vigilar de cerca la anticoagulación regional con citrato en CRRT en pacientes con choque o falla hepática?", "La toxicidad o acumulación de citrato, sospechada cuando la relación entre calcio total y calcio ionizado supera 2.5 con acidosis metabólica persistente."),
                card(8, "¿Por qué se prefiere la CRRT sobre la hemodiálisis intermitente en un paciente séptico quirúrgico dependiente de norepinefrina?", "Porque extrae solutos y volumen de forma gradual y continua en 24 horas, evitando episodios de hipotensión que agraven la isquemia renal, intestinal o anastomótica."),
                card(9, "¿Cómo se define la falla hepática poshepatectomía (PHLF) según el consenso ISGLS de 2011 y qué distingue los grados A, B y C?", "INR elevado e hiperbilirrubinemia en el día >=5: grado A sin cambios de manejo; grado B con terapia no invasiva (plasma, albúmina, diuréticos); grado C con soporte invasivo."),
                card(10, "¿Qué parámetros integran el criterio 50-50 de Balzan en el quinto día posterior a una hepatectomía?", "Tiempo de protrombina inferior al 50 % (INR elevado) coexistiendo con bilirrubina total sérica mayor a 50 µmol/L (aproximadamente 2.9 mg/dL)."),
                card(11, "¿Cuáles son los umbrales orientativos mínimos de remanente hepático futuro (RHF) según la calidad del parénquima?", "Al menos 20–25 % en hígado sano, 30 % tras quimioterapia prolongada o esteatohepatitis y 40 % en cirrosis hepática compensada."),
                card(12, "Ante un paciente en día 5 tras hepatectomía con bilirrubina e INR en ascenso, ¿qué causas mecánicas deben descartarse antes de diagnosticar PHLF primaria?", "Trombosis portal o arterial hepática, obstrucción del flujo venoso hepático, fuga biliar infectada o colección séptica mediante Doppler hepático y tomografía contrastada."),
            ],
            "preguntas": [
                preg(1, "Un paciente de 61 años en día 2 posoperatorio de reparación de perforación colónica permanece intubado con volumen corriente de 6 mL/kg, ritmo sinusal y abdomen tenso con presión intraabdominal de 18 mmHg. El monitor arterial marca PPV de 15 %. ¿Cuál es la conducta más acertada?", [
                    ("Evaluar respuesta real mediante elevación pasiva de piernas y ecocardiografía en cabecera antes de infundir más cristaloides", True, "Con volumen corriente protector bajo e hipertensión intraabdominal la PPV pierde especificidad; la elevación pasiva de piernas y el ecocardiograma evitan sobrecarga hídrica dañina."),
                    ("Administrar 2 litros rápidos de solución salina hasta lograr PPV menor a 5 %", False, "Sobrecargar con líquidos empeora el edema intestinal, eleva aún más la presión intraabdominal y compromete la reparación colónica."),
                    ("Suspender la norepinefrina de inmediato porque la PPV elevada excluye vasodilatación séptica", False, "La PPV no descarta choque distributivo; suspender vasopresores precipitaría hipotensión crítica y falla orgánica."),
                    ("Aumentar el volumen corriente a 12 mL/kg de manera sostenida para normalizar la curva arterial", False, "Un volumen corriente tan alto induce lesión pulmonar asociada a ventilación mecánica."),
                ]),
                preg(2, "Tras una resección abdominoperineal de 6 horas, un paciente de 70 años presenta presión arterial de 74/42 mmHg, ingurgitación yugular, saturación de 84 % y murmullo vesicular simétrico. El ecocardiograma muestra ventrículo derecho muy dilatado y colapso del izquierdo. ¿Qué fenotipo de choque explica el cuadro?", [
                    ("Choque distributivo por sepsis abdominal temprana con gasto cardiaco hiperdinámico", False, "El choque distributivo no suele causar dilatación aguda severa del ventrículo derecho ni presión venosa yugular tan elevada de forma súbita."),
                    ("Choque hipovolémico puro secundario a pérdida sanguínea oculta en la pelvis", False, "La hipovolemia se caracteriza por venas cavas colapsables y cavidades cardiacas pequeñas, no por dilatación ventricular derecha."),
                    ("Choque obstructivo compatible con tromboembolia pulmonar masiva posoperatoria", True, "La dilatación aguda del ventrículo derecho con murmullo simétrico e hipoxemia súbita tras cirugía pélvica oncológica orienta directamente a embolia pulmonar masiva."),
                    ("Choque neurogénico por analgesia epidural torácica alta", False, "El bloqueo simpático epidural ocasiona vasodilatación y bradicardia relativa, no dilatación ventricular derecha aguda."),
                ]),
                preg(3, "Un paciente de 48 años con pancreatitis grave desarrolla SDRA posoperatorio con relación PaO2/FiO2 de 62 mmHg durante 8 horas pese a ventilación protectora, bloqueo neuromuscular y posición prona optimizada; su fracción de eyección ventricular izquierda es del 60 %. ¿Qué soporte extracorpóreo está indicado?", [
                    ("ECMO venoarterial periférico femoral como primera línea obligatoria", False, "No existe choque cardiogénico ni falla ventricular que justifique el mayor riesgo arterial e isquémico de la configuración venoarterial."),
                    ("ECMO venovenoso para asegurar intercambio gaseoso y permitir ventilación ultraprotectora de reposo pulmonar", True, "Según las guías ELSO, PaO2/FiO2 <80 por más de 6 horas refractaria a prono con función cardiaca preservada es indicación clásica de ECMO venovenoso."),
                    ("Aumento de presión meseta a 38 cmH2O y volumen corriente a 10 mL/kg para reclutar alvéolos", False, "Superar presión meseta de 30 cmH2O provoca barotrauma grave e incrementa la mortalidad en SDRA."),
                    ("Hemodiálisis intermitente de alto flujo para corregir directamente la hipoxemia alveolar", False, "La hemodiálisis no oxigena la sangre ni depura cantidades clínicamente suficientes de dióxido de carbono para rescatar un SDRA refractario."),
                ]),
                preg(4, "Un hombre de 62 años conectado a ECMO venoarterial femoral izquierdo por choque cardiogénico tras infarto perioperatorio desarrolla saturación de 97 % en el pie derecho, pero saturación de 72 % en el dedo índice derecho y elevación de lactato. ¿Qué complicación debes sospechar de inmediato?", [
                    ("Falla completa del oxigenador de membrana con cese total del flujo", False, "Si el oxigenador fallara por completo, la extremidad inferior también recibiría sangre desoxigenada."),
                    ("Trombosis venosa aislada de la vena subclavia derecha sin relación con el circuito", False, "Una trombosis venosa subclavia no provoca desaturación arterial selectiva en la mano derecha."),
                    ("Recirculación típica exclusiva del ECMO venovenoso bicaval", False, "La recirculación veno-venosa no ocurre en la configuración venoarterial con retorno al árbol arterial."),
                    ("Síndrome de arlequín (hipoxemia diferencial) con eyección nativa desoxigenada hacia coronarias y arco aórtico", True, "Cuando el corazón recupera contractilidad pero el pulmón sigue severamente enfermo, la sangre desoxigenada perfunde el arco aórtico proximal; por ello se vigila la saturación radial derecha."),
                ]),
                preg(5, "Debes coordinar CRRT en un paciente con choque séptico abdominal, plaquetas de 38,000/µL y sangrado reciente en el sitio quirúrgico tras laparotomía por isquemia intestinal. ¿Qué estrategia de anticoagulación para el circuito es la más segura inicialmente?", [
                    ("Heparina no fraccionada en dosis terapéuticas plenas para evitar coagulación del filtro", False, "La anticoagulación sistémica plena agrava de forma peligrosa el sangrado activo en un abdomen recién operado."),
                    ("Circuito sin anticoagulación sistémica o evaluación cuidadosa de citrato regional si el hígado conserva depuración adecuada", True, "En alto riesgo hemorrágico posoperatorio se evita heparina sistémica; un circuito sin anticoagulación (o citrato con vigilancia estricta si no hay falla hepática grave) protege al paciente."),
                    ("Warfarina oral a través de la sonda nasogástrica desde el primer día", False, "La warfarina carece de utilidad para anticoagular circuitos de CRRT aguda y eleva el riesgo hemorrágico de forma irreversible."),
                    ("Doble antiagregación con aspirina y clopidogrel en bolo", False, "Los antiagregantes no sustituyen la anticoagulación de membrana y multiplican la hemorragia quirúrgica."),
                ]),
                preg(6, "En día 6 tras una hepatectomía derecha ampliada, un paciente muestra bilirrubina total de 3.8 mg/dL, tiempo de protrombina de 46 %, pero permanece alerta, hemodinámicamente estable y solo requiere albúmina intravenosa, furosemida y ajuste de plasma fresco antes de retirar un drenaje. ¿Qué grado ISGLS presenta?", [
                    ("PHLF grado B por requerir intervenciones terapéuticas no invasivas que modifican el curso rutinario", True, "La necesidad de albúmina, diuréticos o hemoderivados sin ventilación, diálisis ni reintervención define el grado B de ISGLS."),
                    ("PHLF grado A porque no se encuentra bajo ventilación mecánica invasiva", False, "El grado A corresponde exclusivamente a alteraciones bioquímicas que no requieren ningún cambio en el manejo clínico posoperatorio."),
                    ("PHLF grado C aunque no precise vasopresores, CRRT ni reoperación", False, "El grado C se reserva para disfunciones graves que demandan medidas invasivas de soporte vital o reintervención."),
                    ("Ausencia de PHLF porque la bilirrubina debe superar obligatoriamente 10 mg/dL", False, "ISGLS no exige bilirrubina >10 mg/dL; basta la elevación simultánea sobre el límite superior normal junto con INR alto al día cinco o después."),
                ]),
                preg(7, "Un paciente de 66 años sometido a trisectionectomía hepática desarrolla elevación súbita de transaminasas a 2,400 U/L, bilirrubina de 4.9 mg/dL, INR de 2.4 y lactato ascendente al cuarto día posoperatorio. ¿Cuál es la primera prioridad diagnóstica?", [
                    ("Iniciar de inmediato soporte con albúmina y diferir estudios de imagen hasta completar una semana", False, "Esperar días oculta complicaciones vasculares o biliares agudas cuya ventana de rescate es muy estrecha."),
                    ("Solicitar biopsia hepática percutánea guiada antes de cualquier estudio Doppler", False, "Una biopsia con coagulopatía aguda no identifica trombosis vascular macroscópica y conlleva alto riesgo de hemoperitoneo."),
                    ("Realizar solo serología viral para hepatitis B y C como explicación más probable", False, "Una hepatitis viral aguda no explica un ascenso fulminante de transaminasas al cuarto día poshepatectomía."),
                    ("Realizar ultrasonido Doppler hepático urgente y tomografía contrastada para descartar trombosis arterial o portal", True, "La elevación brusca de transaminasas con falla hepática precoz obliga a descartar inmediatamente trombosis vascular susceptible de rescate quirúrgico o endovascular."),
                ]),
                preg(8, "Un paciente obeso con cirrosis Child-Pugh A será sometido a resección hepática mayor por hepatocarcinoma. ¿Qué porcentaje mínimo aproximado de remanente hepático futuro (RHF) se recomienda preservar para reducir drásticamente el riesgo de PHLF?", [
                    ("Entre 10 y 15 % del volumen hepático total", False, "Un remanente menor de 20 % es insuficiente incluso en hígado completamente sano."),
                    ("Al menos 20 %, sin importar el grado de fibrosis ni el antecedente de quimioterapia", False, "20 % se reserva para parénquima sano joven sin esteatosis severa ni daño por fármacos."),
                    ("Al menos 40 % del volumen hepático total funcional por tratarse de parénquima cirrótico", True, "El parénquima cirrótico tiene capacidad regenerativa reducida y exige preservar al menos 40 % de remanente funcional, o recurrir antes a embolización portal."),
                    ("Exactamente 85 %, lo cual prohíbe cualquier resección segmentaria", False, "Un 85 % solo permitiría biopsias en cuña; la mayoría de las resecciones curativas requieren entre 25 y 40 % según calidad hepática."),
                ]),
            ],
            "caso": {
                "titulo": "Rescate en terapia quirúrgica tras hepatectomía extendida",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Es el día 5 posoperatorio de una hepatectomía derecha extendida en un varón de 60 años. Presenta presión arterial 84/48 mmHg, FC 118 lpm, bilirrubina 4.1 mg/dL, TP 43 %, creatinina 3.2 mg/dL y uresis de 12 mL/h. Respira con esfuerzo bajo ventilación no invasiva y tiene fibrilación auricular de respuesta rápida. ¿Cuál es tu primer paso?",
                        "opciones": [
                            {"t": "Diagnosticar PHLF primaria terminal y dar 2 litros de solución salina guiado por una PPV estimada en el monitor", "ok": False, "ir": "n1", "fb": "Error: la fibrilación auricular y la ventilación no invasiva invalidan la PPV, y jamás se asume PHLF primaria sin excluir complicaciones vasculares o biliares."},
                            {"t": "Asegurar vía aérea/reanimación guiada por ecocardiografía focalizada y norepinefrina, y solicitar Doppler hepático más TC contrastada urgentes", "ok": True, "ir": "n2", "fb": "Exacto: estabilizas con monitoreo confiable y descartas de inmediato trombosis portal, arterial o fuga biliar séptica."},
                            {"t": "Programar hemodiálisis intermitente rápida para retirar 4 litros antes de estudiar el hígado", "ok": False, "ir": "n1", "fb": "Peligroso: la extracción brusca de volumen agravaría la hipotensión y la isquemia hepatorrenal sin diagnosticar la causa aguda."},
                        ],
                    },
                    "n2": {
                        "texto": "El Doppler y la tomografía confirman permeabilidad de la vena porta, arteria hepática y venas suprahepáticas, pero identifican una colección biliosa infectada de 7 cm adyacente al lecho de sección con sepsis progresiva y acidosis metabólica severa (pH 7.12, potasio 6.1 mEq/L). ¿Qué decides?",
                        "opciones": [
                            {"t": "Tratar solo con antibióticos orales y observar 72 horas sin drenar", "ok": False, "ir": "n2", "fb": "En sepsis abdominal y choque con falla hepática incipiente, demorar el control de foco es mortal."},
                            {"t": "Coordinar drenaje percutáneo o quirúrgico urgente de la colección biliosa, iniciar antibióticos IV ajustados e instalar CRRT continua sin anticoagulación sistémica", "ok": True, "ir": "n3", "fb": "Excelente decisión integral: resuelves el foco séptico, corriges la acidosis e hiperkalemia sin hipotensión intradialítica y evitas sangrado o toxicidad por citrato."},
                            {"t": "Iniciar CRRT con anticoagulación regional plena con citrato y diferir indefinidamente el drenaje", "ok": False, "ir": "n2", "fb": "El citrato puede acumularse peligrosamente en insuficiencia hepática aguda y la CRRT nunca sustituye el control del foco bilioso."},
                        ],
                    },
                    "n3": {
                        "texto": "Controlado el foco y estabilizada la uresis, 48 horas después el paciente desarrolla SDRA grave por neumonía nosocomial (PaO2/FiO2 72 mmHg durante 7 horas pese a prono y bloqueo neuromuscular) con fracción de eyección ventricular izquierda de 58 %. ¿Qué opción extracorpórea corresponde valorar?",
                        "opciones": [
                            {"t": "ECMO venovenoso con ventilación ultraprotectora y vigilancia estrecha del sangrado quirúrgico", "ok": True, "ir": "fin", "fb": "Correcto: el problema dominante es hipoxemia refractaria con corazón conservado; el ECMO VV permite reposo pulmonar mientras se resuelve la infección."},
                            {"t": "ECMO venoarterial femoral sin cánula distal pese a función cardiaca normal", "ok": False, "ir": "n3", "fb": "Sobretratamiento riesgoso: el VA añade complicaciones arteriales e isquemia de extremidad innecesarias cuando la bomba nativa funciona bien."},
                            {"t": "Aumentar el volumen corriente a 10 mL/kg para normalizar la PaO2 de manera rápida", "ok": False, "ir": "n3", "fb": "El aumento agresivo del volumen corriente induce volutrauma grave y empeora la mortalidad en SDRA."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste monitoreo hemodinámico dinámico, diagnóstico diferencial de PHLF (ISGLS/50-50), elección segura de CRRT y criterios de ECMO venovenoso.",
                    },
                },
            },
            "guias": [
                {"nombre": "ISGLS — Posthepatectomy Liver Failure: Definition and Grading (Rahbari et al.)", "anio": 2011, "url": "https://doi.org/10.1016/j.surg.2010.10.001"},
                {"nombre": "Surviving Sepsis Campaign — International Guidelines for Management of Sepsis and Septic Shock", "anio": 2021, "url": "https://link.springer.com/article/10.1007/s00134-021-06506-y"},
                {"nombre": "ELSO — Adult VV and VA ECMO Clinical Practice Guidelines", "anio": 2021, "url": "https://www.elso.org/"},
                {"nombre": "KDIGO — Clinical Practice Guideline for Acute Kidney Injury", "anio": 2012, "url": "https://kdigo.org/wp-content/uploads/2016/10/KDIGO-2012-AKI-Guideline-English.pdf"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b7-comites-multidisciplinarios-tumores",
            "numero": 2,
            "anio": "R3",
            "bloque": 7,
            "titulo": "Comités multidisciplinarios de tumores",
            "subtitulo": "Estructura y roles colegiados, preparación de caso con TNM y biomarcadores, secuenciación multimodal, impacto en sobrevida y registro NOM-004",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Sesión colegiada de tumor board con cirugía, oncología médica, radiooncología, radiología y patología molecular para definir secuencia multimodal",
            "preguntaInicial": "Un paciente de 63 años es diagnosticado con adenocarcinoma rectal medio localmente avanzado (cT3N1M0) y en otro caso acude una mujer de 56 años con cáncer de páncreas limítrofe para resección: ¿cómo estructuras la presentación en el comité multidisciplinario de tumores y qué respaldo documental exige la NOM-004 antes de iniciar el tratamiento multimodal?",
            "resumen": {
                "intro": "La cirugía oncológica contemporánea no puede ejercerse de manera aislada ni depender exclusivamente del criterio individual del primer especialista que evalúa al paciente. El comité multidisciplinario de tumores (tumor board) constituye el espacio clínico donde la evidencia, la biología molecular, la anatomía radiológica y el estado funcional se integran para diseñar la secuencia terapéutica óptima. Para el R3, aprender a preparar, defender y documentar casos ante este órgano colegiado resulta indispensable para ejercer cirugía de alto valor y centrada en el paciente.",
                "secciones": [
                    {
                        "titulo": "Arquitectura y roles del comité multidisciplinario de tumores",
                        "rotulos": [
                            "Núcleo oncológico",
                            "Soporte transversal",
                            "Liderazgo y quórum",
                            "Cultura sin jerarquía rígida",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b7-svg-comite-tumores",
                            "Organización del comité multidisciplinario de tumores, preparación de casos, secuenciación multimodal y registro NOM-004.",
                        ),
                        "puntos": [
                            "El núcleo indispensable de un comité multidisciplinario de tumores reúne a cirugía general u oncológica, oncología médica, radiooncología, radiología diagnóstica e intervencionista y anatomía patológica con experiencia molecular. Cada disciplina aporta una perspectiva irremplazable: resecabilidad anatómica, control sistémico, radioterapia focal o estereotáctica, caracterización vascular e histopatología predictiva que ningún cirujano puede dominar aislado.",
                            "En sesiones maduras se suman actores transversales determinantes para evitar complicaciones evitables: genética clínica en sospecha de síndromes hereditarios como Lynch o BRCA, nutrición clínica y prehabilitación estructurada para mitigar sarcopenia preoperatoria, enfermería navegadora para asegurar continuidad entre consultas y estudios, psicooncología y cuidados paliativos tempranos cuando la carga tumoral o fragilidad amenazan la tolerancia terapéutica.",
                            "Un comité funcional opera con periodicidad fija, agenda publicada con antelación, moderador imparcial y quórum mínimo para cada órgano o aparato discutido. Cuando falta radiología o patología se posterga la resolución salvo urgencias reales, porque deliberar sobre resúmenes secundarios sin revisar cortes ni imágenes multiplica el riesgo de subestadificación y decisiones quirúrgicas prematuras.",
                            "La eficacia del órgano depende de un clima psicológicamente seguro donde el residente, el patólogo joven o enfermería puedan señalar un detalle anatómico o discordancia social sin temor al rango jerárquico. El objetivo no es validar una cirugía ya programada por el jefe de turno, sino confrontar opciones reales basadas en evidencia y valores del enfermo.",
                        ],
                    },
                    {
                        "titulo": "Preparación estructurada del caso clínico oncológico",
                        "rotulos": [
                            "Resumen oncológico",
                            "TNM clínico y patológico",
                            "Estado funcional ECOG",
                            "Revisión directa",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b1-cpc-razonamiento-experto",
                            "Integración estructurada de datos clínicos, imagen y patología para el razonamiento colegiado en casos oncológicos complejos.",
                        ),
                        "puntos": [
                            "La presentación ideal del R3 dura entre tres y cinco minutos y sigue un formato constante: edad, motivo de diagnóstico, comorbilidades mayores, antecedentes heredofamiliares relevantes, cirugías previas y pregunta clínica específica que debe resolver el comité. Formular una pregunta concreta —por ejemplo, neoadyuvancia frente a resección inicial o elegibilidad para ablación hepática— evita discusiones dispersas y acelera consensos accionables.",
                            "Todo caso requiere estadificación TNM rigurosa conforme a la edición vigente del sistema AJCC, especificando claramente el prefijo cTNM clínico, pTNM patológico o ypTNM posterior a terapia neoadyuvante. A la par se incluyen marcadores séricos basales pertinentes (antígeno carcinoembrionario, CA 19-9 o alfafetoproteína), márgenes en biopsia endoscópica y datos completos de estadificación sistémica toracoabdominal.",
                            "El estado funcional medido mediante escala ECOG (0 a 4) o índice de Karnofsky, sumado a escalas geriátricas de fragilidad, función renal, reserva hepática y soporte social, define tanto como la biología tumoral qué terapias son factibles. Un paciente con tumor técnicamente resecable pero ECOG 3 y desnutrición severa puede deteriorar catastróficamente tras cirugía mayor si no recibe prehabilitación o manejo alterno.",
                            "Regla innegociable del tumor board: revisar en pantalla los cortes originales de tomografía, resonancia magnética o PET-TC junto con la laminilla o microfotografía patológica. En un porcentaje sustancial de revisiones externas la segunda lectura identifica invasión vascular mesentérica, ganglios sospechosos o una estirpe neuroendocrina inesperada que cambia radicalmente la indicación quirúrgica original.",
                        ],
                        "ejercicio": {
                            "pregunta": "Presentas a un hombre de 71 años con adenocarcinoma gástrico T3N1 aparente, pérdida de 12 % de peso en 3 meses, albúmina de 2.6 g/dL, ECOG 2 y un nódulo hepático indeterminado de 12 mm en el reporte escrito de tomografía. ¿Qué información clave falta antes de proponer gastrectomía directa?",
                            "respuesta": "Falta revisar directamente las imágenes del nódulo hepático (idealmente caracterizado con resonancia hepática), completar estadificación con laparoscopía diagnóstica y citología peritoneal si procede, conocer el perfil biomarcador (HER2, MSI/MMR, PD-L1) y evaluar prehabilitación nutricional intensa antes de decidir entre quimioterapia perioperatoria o cirugía.",
                        },
                    },
                    {
                        "titulo": "Biomarcadores, patología molecular e imagen de precisión",
                        "rotulos": [
                            "Biomarcadores predictivos",
                            "Inestabilidad microsatelital",
                            "Imagen de resecabilidad",
                            "Biopsia líquida y genética",
                        ],
                        "puntos": [
                            "En oncología moderna la decisión quirúrgica depende tanto de la anatomía como del perfil molecular. Pruebas como HER2 en estómago y mama, mutaciones KRAS/NRAS/BRAF en cáncer colorrectal, PD-L1 en esófago o estómago y receptores hormonales o alteraciones BRCA orientan terapias sistémicas neoadyuvantes, ayudan a evitar esquemas ineficaces con toxicidad innecesaria y definen con mayor precisión quién se beneficia realmente de resecciones extensas o cirugías preservadoras.",
                            "Determinar inestabilidad microsatelital o deficiencia de proteínas reparadoras (MSI/MMR) desde la biopsia inicial ha transformado el manejo digestivo. En cáncer de recto o colon localmente avanzado con MSI-alta, los esquemas con inmunoterapia pueden inducir respuestas patológicas completas muy elevadas, evitando resecciones mutilantes o permitiendo estrategias de vigilancia estricta cuando existe consenso experto y seguimiento riguroso.",
                            "La resonancia magnética pélvica de alta resolución define con precisión milimétrica el margen de resección circunferencial e invasión venosa extramural en cáncer de recto, mientras la tomografía trifásica pancreática clasifica la relación tumoral con arteria mesentérica superior, tronco celiaco y eje venoso mesentérico-portal en resecable, limítrofe o localmente avanzado. Estas lecturas guían si operar o iniciar tratamiento sistémico.",
                            "Ante sospecha de tumor hereditario —inicio temprano, tumores sincrónicos o agregación familiar— el comité remite oportunamente a asesoría genética porque el hallazgo de síndromes como Lynch o mutación CDH1 modifica la extensión quirúrgica (colectomía ampliada o gastrectomía profiláctica). En escenarios seleccionados la biopsia líquida complementa la detección de enfermedad mínima residual o resistencias adquiridas.",
                        ],
                    },
                    {
                        "titulo": "Secuenciación multimodal y enfermedad oligometastásica",
                        "rotulos": [
                            "Neoadyuvancia estratégica",
                            "Cirugía inicial selectiva",
                            "Terapia adyuvante oportuna",
                            "Enfermedad oligometastásica",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "Integración de quimioterapia, radioterapia y terapias blanco en la secuenciación multimodal de tumores sólidos.",
                        ),
                        "puntos": [
                            "La neoadyuvancia (quimioterapia, quimiorradioterapia o terapia neoadyuvante total) busca tres objetivos biológicos: erradicar micrometástasis tempranas, reducir el volumen tumoral para elevar la probabilidad de resección R0 o preservar órgano (como en recto distal o mama) y probar in vivo la respuesta tumoral. Un paciente con progresión sistémica agresiva durante quimioterapia suele ahorrar una morbilidad quirúrgica fútil.",
                            "La cirugía inicial conserva su papel central cuando el tumor está localizado sin compromiso vascular ni riesgo alto de margen positivo, cuando existe alta tolerancia posoperatoria prevista y cuando urge controlar síntomas agudos como obstrucción completa o sangrado incoercible. No obstante, incluso ante obstrucción colónica izquierda se considera evaluar prótesis puente en centros expertos para permitir optimización y cirugía oncológica definitiva.",
                            "La adyuvancia se indica tras la cirugía según el estadio patológico definitivo, márgenes, invasión linfovascular o perineural y calidad de linfadenectomía. Un determinante crítico que el cirujano debe proteger es el intervalo libre hacia la quimioterapia posoperatoria: complicaciones mayores, fístulas o infecciones retrasan su inicio más allá de ocho semanas y deterioran significativamente la supervivencia libre de recaída.",
                            "La enfermedad oligometastásica —típicamente pocas metástasis confinadas a hígado o pulmón con biología controlada— desafía la dicotomía histórica entre curación y paliación. En el comité se coordinan estrategias híbridas combinando quimioterapia de conversión, resección simultánea o escalonada, ablación térmica percutánea o radioterapia estereotáctica corporal buscando supervivencia prolongada con función orgánica suficiente.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 54 años con adenocarcinoma de colon sigmoide y tres metástasis hepáticas bilobares resecables presenta buena respuesta tras 4 ciclos de quimioterapia sistémica. ¿Cómo decide el comité el paso siguiente?",
                            "respuesta": "Se evalúa la anatomía hepática y el remanente funcional futuro para definir si procede resección simultánea colon-hígado o estrategia escalonada (por ejemplo, abordar primero el hígado si la carga hepática amenaza la resecabilidad), asegurando márgenes R0 y posibilidad de completar terapia sistémica.",
                        },
                    },
                    {
                        "titulo": "Impacto en calidad, concordancia con guías y barreras",
                        "rotulos": [
                            "Apego a guías clínicas",
                            "Cambio en diagnóstico/plan",
                            "Impacto en supervivencia",
                            "Sesgos y demoras",
                        ],
                        "puntos": [
                            "La participación sistemática en comités multidisciplinarios incrementa la concordancia con guías internacionales como NCCN y ESMO y estandariza criterios de linfadenectomía, márgenes quirúrgicos y uso racional de adyuvancia. Programas de acreditación como la Comisión de Cáncer del Colegio Americano de Cirujanos consideran estas sesiones requisito estructural indispensable para garantizar atención oncológica equitativa y auditable.",
                            "Diversas cohortes hospitalarias demuestran que revisar casos en comité modifica el diagnóstico radiológico, la estadificación TNM o el plan terapéutico en aproximadamente 15 a 35 % de los pacientes discutidos. La mayoría de estos cambios evitan resecciones incompletas R1/R2, incorporan neoadyuvancia oportuna o previenen cirugías mayores innecesarias ante enfermedad metastásica oculta detectada en la revisión directa.",
                            "Si bien el beneficio varía según tipo de tumor, varios estudios en cáncer colorrectal, esofágico, mama y pulmón asocian las decisiones colegiadas con mejoría medible en supervivencia global, mayor acceso a ensayos clínicos y reducción de reoperaciones. Además, fortalecen la educación médica continua del R3 al exponerlo al razonamiento actualizado de subespecialistas.",
                            "Los comités también enfrentan fallas operativas que debemos prevenir activamente: presentación incompleta de datos clínicos, sobrecarga con decenas de casos que induce fatiga decisional, dominancia de una sola voz con sesgo de autoridad, ausencia de datos psicosociales del paciente y retrasos administrativos que aplazan semanas el inicio de tratamiento. Registrar indicadores de tiempo y concordancia mantiene la calidad viva.",
                        ],
                    },
                    {
                        "titulo": "Documentación clínica (NOM-004) y ética de las decisiones",
                        "rotulos": [
                            "Nota colegiada NOM-004",
                            "Disensos fundamentados",
                            "Responsabilidad y consentimiento",
                            "Preferencias del paciente",
                        ],
                        "puntos": [
                            "Conforme a la NOM-004-SSA3-2012 en México, la deliberación del comité debe incorporarse al expediente clínico mediante una nota formal fechada, con nombre completo y cédula o firma de los participantes, resumen diagnóstico con estadio TNM, biomarcadores, alternativa terapéutica recomendada, secuencia propuesta, plazo máximo sugerido para inicio y criterios de reevaluación clínica o radiológica.",
                            "Cuando no existe unanimidad absoluta, omitir la discrepancia empobrece el registro y oculta incertidumbre clínica real. Las mejores minutas consignan claramente los disensos fundamentados —por ejemplo, controversia entre vigilancia estrecha o resección tras respuesta clínica completa en cáncer de recto— explicando el peso relativo de la evidencia disponible, los riesgos estimados de cada ruta terapéutica, la postura de cada especialidad y los estudios adicionales requeridos.",
                            "Desde la perspectiva ético-legal, el tumor board emite una recomendación experta de apoyo pero nunca reemplaza la relación médico-paciente ni diluye la responsabilidad profesional del cirujano tratante. La intervención definitiva solo procede tras obtener consentimiento informado válido, comprendido y firmado, exponiendo con honestidad la recomendación del comité junto con alternativas razonables y posibles efectos adversos.",
                            "En última instancia, una recomendación biológicamente óptima puede no ser la mejor para un paciente concreto si contradice sus prioridades vitales, creencias, capacidad económica o redes de apoyo familiar. Integrar explícitamente sus preferencias y retroalimentar al comité cuando el paciente elige una vía distinta protege la autonomía y evita imponer medicina tecnocrática alejada de la persona.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Lista de verificación para presentar un caso en comité",
                    "columnas": ["Componente", "Dato mínimo exigido", "Error frecuente"],
                    "filas": [
                        ["Identificación clínica", "Edad, comorbilidades, pregunta concreta", "Discutir caso sin pregunta definida"],
                        ["Estadificación", "TNM vigente (c/p/yp), marcadores", "Omitir imagen de tórax o grado"],
                        ["Biología", "Histología revisada, MSI, HER2, KRAS", "Operar sin revisar biopsia original"],
                        ["Estado funcional", "ECOG, nutrición, apoyo familiar", "Proponer cirugía solo por anatomía"],
                        ["Registro NOM-004", "Consenso, disensos y tiempos", "Confiar solo en acuerdo verbal"],
                    ],
                },
                "banderas_rojas": [
                    "Presentar un caso basándose únicamente en el reporte escrito de radiología o patología sin revisar las imágenes y laminillas originales.",
                    "Ejecutar cirugía oncológica mayor en un tumor localmente avanzado de páncreas o recto sin discusión previa sobre terapia neoadyuvante.",
                    "Omitir el estado funcional ECOG, la desnutrición o la red de apoyo social al proponer una resección multimodal de alta morbilidad.",
                    "Asumir que la recomendación verbal del comité sustituye la nota formal en el expediente clínico (NOM-004) o el consentimiento informado.",
                    "Retrasar varias semanas el inicio de quimioterapia o radioterapia esperando una sesión mensual en lugar de escalar casos urgentes.",
                ],
                "perlas": [
                    "El comité multidisciplinario modifica la estadificación o estrategia terapéutica en aproximadamente 15 a 35 % de los casos oncológicos revisados.",
                    "Formular una pregunta clínica precisa al inicio de la presentación convierte una sesión dispersa en una decisión clara y accionable.",
                    "La inestabilidad microsatelital (MSI/MMR) desde la biopsia inicial puede cambiar radicalmente el algoritmo hacia inmunoterapia o preservación de órgano.",
                    "Una cirugía con complicaciones mayores que retrasa la quimioterapia adyuvante más de ocho semanas compromete la supervivencia libre de recaída.",
                    "En enfermedad oligometastásica hepática o pulmonar, la combinación de terapia sistémica, cirugía y ablación busca control prolongado real.",
                    "El tumor board recomienda, pero el cirujano tratante responde legalmente por el consentimiento informado y la alineación con los valores del paciente.",
                ],
            },
            "guion": {
                "entrada": "En este segundo tema exploramos cómo funcionan los comités multidisciplinarios de tumores, la herramienta central de la oncología quirúrgica moderna. Veremos cómo estructurar un caso riguroso, por qué los biomarcadores guían la secuenciación multimodal y qué exigencias éticas y legales rigen su documentación en México.",
                "puentes": [
                    "Primero revisemos quiénes conforman el núcleo indispensable de un tumor board y por qué la diversidad de especialidades protege contra sesgos individuales.",
                    "Pasemos a la preparación técnica que se espera de un residente de tercer año: resumen breve, clasificación T N M exacta, escala funcional y revisión directa de imagen y patología.",
                    "Analicemos ahora el papel decisivo de los biomarcadores moleculares y la resonancia o tomografía de alta resolución para definir resecabilidad anatómica y biológica.",
                    "Exploremos las estrategias de secuenciación multimodal entre neoadyuvancia, cirugía inicial, adyuvancia oportuna y manejo híbrido de enfermedad oligometastásica.",
                    "Revisemos la evidencia sobre concordancia con guías y supervivencia, además de las barreras prácticas como la fatiga decisional y el sesgo de autoridad.",
                    "Cerraremos con la documentación obligatoria en el expediente clínico conforme a la norma mexicana y el respeto absoluto al consentimiento informado del paciente.",
                ],
                "cierre": "Cuando llevas un caso bien preparado al comité de tumores, dejas de actuar como un técnico aislado y te integras como líder quirúrgico capaz de orquestar la mejor estrategia biológica, humana y ética para cada paciente.",
            },
            "tarjetas": [
                card(1, "¿Qué cinco especialidades integran el núcleo indispensable de un comité multidisciplinario de tumores?", "Cirugía general u oncológica, oncología médica, radiooncología, radiología diagnóstica/intervencionista y anatomía patológica con soporte molecular."),
                card(2, "¿Por qué no basta leer el reporte escrito de tomografía o patología durante la sesión del comité?", "Porque revisar directamente imágenes originales y cortes histológicos cambia estadificación, invasión vascular o estirpe en una proporción clínicamente decisiva de casos."),
                card(3, "¿Qué prefijos del sistema TNM distinguen la estadificación clínica inicial, la patológica quirúrgica y la posterior a neoadyuvancia?", "cTNM (clínica), pTNM (patológica tras cirugía inicial) y ypTNM (patológica tras quimioterapia o quimiorradioterapia neoadyuvante)."),
                card(4, "¿Qué parámetros clínicos ajenos al tumor deben incluirse siempre para valorar tolerancia a un plan multimodal?", "Estado funcional ECOG o Karnofsky, comorbilidades mayores, estado nutricional/fragilidad, función renal o hepática y red de apoyo social."),
                card(5, "¿Qué biomarcador en biopsia inicial de cáncer colorrectal o gástrico puede redirigir drásticamente la estrategia hacia inmunoterapia?", "La inestabilidad microsatelital alta o deficiencia de proteínas reparadoras del ADN (MSI/MMR)."),
                card(6, "¿Cuáles son los tres objetivos principales de la terapia neoadyuvante antes de una resección oncológica?", "Tratar micrometástasis tempranas, reducir el volumen tumoral para facilitar márgenes R0 o preservación orgánica, y evaluar in vivo la biología tumoral."),
                card(7, "¿Qué estudio de imagen define con mayor precisión el margen circunferencial e invasión venosa extramural en cáncer de recto?", "La resonancia magnética pélvica de alta resolución, esencial antes de decidir neoadyuvancia total o cirugía."),
                card(8, "¿En qué proporción aproximada de casos discutidos en un tumor board cambia la estadificación o el plan terapéutico original?", "Aproximadamente en 15 a 35 % de los pacientes evaluados, evitando resecciones incompletas o sobretratamientos innecesarios."),
                card(9, "¿Por qué evitar complicaciones quirúrgicas graves importa también para el éxito de la quimioterapia adyuvante?", "Porque una fístula o infección mayor retrasa la adyuvancia más de ocho semanas, disminuyendo significativamente la supervivencia libre de recaída."),
                card(10, "¿Qué caracteriza el manejo moderno de la enfermedad oligometastásica en comité multidisciplinario?", "Integrar quimioterapia sistémica, resección quirúrgica R0, ablación térmica o radioterapia estereotáctica buscando supervivencia prolongada o potencial curación."),
                card(11, "¿Qué elementos mínimos debe registrar la nota del comité en el expediente clínico según la NOM-004-SSA3-2012?", "Fecha, participantes, estadio TNM y biomarcadores, consenso recomendado, disensos fundamentados, secuencia terapéutica y plazo sugerido de inicio."),
                card(12, "¿Sustituye el consenso del comité multidisciplinario la responsabilidad médico-legal o el consentimiento informado del cirujano tratante?", "No; el comité emite una recomendación colegiada, pero la decisión final requiere consentimiento informado válido alineado con los valores del paciente."),
            ],
            "preguntas": [
                preg(1, "Al preparar un caso de cáncer pancreático en la sesión del comité multidisciplinario, el residente solo lleva el informe escrito de una tomografía de fase única realizada dos meses atrás. ¿Cuál es la principal limitación de presentar así el caso?", [
                    ("Ninguna, porque el informe textual reemplaza completamente la revisión radiológica colegiada", False, "Los informes escritos sin revisión directa ni protocolo trifásico suelen omitir contacto arterial o venoso crítico."),
                    ("Falta imagen trifásica reciente revisada directamente por radiología para clasificar resecabilidad vascular y descartar progresión", True, "En páncreas la relación con arteria mesentérica superior, tronco celiaco y eje venoso requiere protocolo pancreático reciente visto en pantalla durante la sesión."),
                    ("Solo haría falta añadir una radiografía simple de abdomen en bipedestación", False, "La placa simple carece de utilidad para estadificar cáncer de páncreas o invasión vascular."),
                    ("La tomografía debe omitirse siempre y sustituirse por gammagrafía ósea de rutina", False, "La gammagrafía ósea no es estudio estándar de estadificación inicial pancreática."),
                ]),
                preg(2, "Un paciente de 59 años con adenocarcinoma rectal medio cT3N1M0 presenta deficiencia confirmada de proteínas reparadoras (MSI-alta) y margen circunferencial amenazado en resonancia pélvica. ¿Cuál es el mayor valor de discutirlo en comité antes de llevarlo a quirófano?", [
                    ("Programar cirugía abdominal urgente esa misma noche sin evaluar neoadyuvancia", False, "Operar de inicio con margen amenazado aumenta drásticamente recaída local y resección R1."),
                    ("Solicitar directamente biopsia hepática ciega en ausencia de lesiones", False, "No existe indicación de biopsia hepática sin hallazgos sospechosos en imagen."),
                    ("Confirmar ausencia total de seguimiento posterior si se opta por terapia sistémica", False, "Las estrategias neoadyuvantes o de preservación orgánica exigen vigilancia endoscópica y radiológica muy estrecha."),
                    ("Definir estrategia multimodal personalizada considerando neoadyuvancia o inmunoterapia y posible preservación de órgano", True, "El perfil MSI-alta junto con la resonancia pélvica permite considerar inmunoterapia o neoadyuvancia total con altas tasas de respuesta."),
                ]),
                preg(3, "Un hombre de 76 años con cáncer de esófago distal anatómicamente resecable tiene ECOG 3, pérdida ponderal de 18 % en dos meses, albúmina de 2.3 g/dL y vive solo sin red de apoyo. ¿Qué conclusión debería priorizar el comité?", [
                    ("Rechazar esofagectomía inmediata y valorar prehabilitación intensa, nutrición enteral o alternativas no quirúrgicas acordes a sus metas", True, "La fragilidad severa y ECOG 3 elevan de forma prohibitiva la mortalidad posoperatoria; tratar solo la anatomía sin considerar reserva funcional es inseguro."),
                    ("Indicar esofagectomía transtorácica inmediata porque la lesión aún es cT2N0", False, "Incluso en estadios tempranos, una fragilidad extrema sin optimización multiplica fugas y mortalidad hospitalaria."),
                    ("Omitir cualquier evaluación nutricional o de cuidados paliativos para ahorrar tiempo", False, "El soporte nutricional y paliativo temprano mejora calidad de vida y tolerancia a cualquier modalidad."),
                    ("Ocultar el riesgo quirúrgico al paciente para evitar que rechace la intervención", False, "Omitir riesgos vulnera gravemente el principio de autonomía e invalida el consentimiento informado."),
                ]),
                preg(4, "Tras una resección colónica electiva por adenocarcinoma estadio III, el paciente desarrolla fuga anastomótica y sepsis abdominal que retrasan el inicio de la quimioterapia adyuvante hasta la semana 14. ¿Cuál es el impacto oncológico esperado de este retraso?", [
                    ("Mejora la eficacia citotóxica porque permite que el tumor residual entre en reposo", False, "La demora no mejora eficacia; al contrario, favorece el crecimiento de micrometástasis."),
                    ("No tiene impacto alguno mientras la quimioterapia se inicie durante el primer año", False, "Diversos metaanálisis demuestran deterioro de supervivencia cuando el retraso supera 8 semanas."),
                    ("Se asocia con disminución significativa de la supervivencia libre de recaída y global", True, "Iniciar adyuvancia más allá de las 8 semanas posoperatorias merma el control micrometastásico y la supervivencia."),
                    ("Sustituye automáticamente la indicación de adyuvancia por radioterapia abdominal total", False, "Una complicación posoperatoria no convierte el cáncer de colon en candidato a radioterapia abdominal total."),
                ]),
                preg(5, "Un paciente de 61 años presenta adenocarcinoma de colon derecho y dos metástasis hepáticas pequeñas confinadas al lóbulo izquierdo, sin enfermedad extrahepática. ¿Cuál enfoque refleja mejor el razonamiento moderno de un comité de tumores?", [
                    ("Clasificarlo como enfermedad oligometastásica y coordinar quimioterapia sistémica más resección R0 o ablación con intención curativa", True, "La enfermedad oligometastásica bien seleccionada alcanza supervivencias prolongadas con estrategia multimodal combinada."),
                    ("Asignarlo automáticamente a cuidados paliativos exclusivos sin evaluar resecabilidad hepática", False, "Un número reducido de metástasis hepáticas resecables no equivale a futilidad curativa."),
                    ("Resecar el colon y prohibir cualquier vigilancia hepática por ser lesión secundaria", False, "Ignorar las lesiones hepáticas deja enfermedad macroscópica activa y anula la posibilidad de control duradero."),
                    ("Iniciar únicamente antibióticos de amplio espectro y reevaluar en un año", False, "Los antibióticos no tratan enfermedad metastásica colorrectal."),
                ]),
                preg(6, "¿Cuál de las siguientes prácticas representa una barrera operativa clásica que reduce la calidad decisional de un comité multidisciplinario de tumores?", [
                    ("Contar con moderador imparcial y una pregunta clínica definida por paciente", False, "Estas son fortalezas estructurales que mejoran claridad y calidad del consenso."),
                    ("Incluir a genética, nutrición y cuidados paliativos en casos complejos", False, "La participación transversal previene subtratamiento nutricional y demoras paliativas."),
                    ("Permitir fatiga decisional por saturación de casos y sesgo de autoridad sin voz para desacuerdos fundados", True, "La sobrecarga temporal y la jerarquía rígida impiden deliberar evidencia y suprimen alertas valiosas de otros especialistas."),
                    ("Auditar periódicamente la concordancia de decisiones con guías internacionales", False, "La auditoría es una práctica de mejora continua que fortalece al comité."),
                ]),
                preg(7, "Durante un comité de tumores, cirugía propone resección y radiooncología argumenta quimiorradioterapia definitiva por alto riesgo funcional; tras discutir, se acuerda recomendar quimiorradioterapia. ¿Cómo debe quedar documentada la decisión según la NOM-004?", [
                    ("Solo en un mensaje privado de texto entre el residente y el cirujano adscrito", False, "Los mensajes informales carecen de validez como parte oficial del expediente clínico."),
                    ("Borrando la postura alternativa para proyectar unanimidad absoluta en el expediente", False, "Omitir disensos oculta incertidumbre clínica relevante para la toma de decisiones compartida."),
                    ("Como orden irreversible que exime al médico tratante de recabar consentimiento informado", False, "El comité no puede obligar a un paciente competente ni sustituir el consentimiento informado."),
                    ("En nota fechada dentro del expediente con participantes, TNM, consenso, disenso fundamentado y plazos propuestos", True, "La NOM-004 exige registro formal trazable, claro y completo que respalde la discusión colegiada y el seguimiento."),
                ]),
                preg(8, "El comité multidisciplinario recomienda quimiorradioterapia neoadyuvante seguida de cirugía para una paciente competente de 52 años, pero ella rechaza la radioterapia tras comprender riesgos y beneficios por temor a secuelas pélvicas. ¿Cuál es la conducta ética correcta?", [
                    ("Programarla igualmente a radioterapia bajo la autoridad del comité", False, "Imponer un tratamiento rechazado por una paciente competente vulnera frontalmente su autonomía."),
                    ("Explorar sus temores, validar valores, documentar la negativa informada y ofrecer la mejor alternativa quirúrgica o sistémica segura", True, "El comité asesora, pero la paciente decide; dialogar empáticamente y pactar el plan alterno seguro protege dignidad y ética clínica."),
                    ("Darla de alta definitiva sin ofrecer opciones ni seguimiento médico", False, "Rechazar una modalidad no justifica el abandono asistencial."),
                    ("Pedir a un familiar que firme en contra de la voluntad de la paciente lúcida", False, "La subrogación familiar solo aplica ante incapacidad decisoria, jamás sobre la voluntad de un adulto competente."),
                ]),
            ],
            "caso": {
                "titulo": "Decisión colegiada en cáncer de recto localmente avanzado",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Presentas en el comité a un hombre de 60 años con adenocarcinoma de recto a 5 cm del margen anal. Tienes biopsia externa, pero faltan revisión histológica interna, resonancia magnética pélvica y perfil MSI/MMR. El cirujano adjunto sugiere pasarlo a cirugía directa la próxima semana. ¿Qué propones?",
                        "opciones": [
                            {"t": "Programar resección abdominoperineal inmediata sin más estudios para no perder turno de quirófano", "ok": False, "ir": "n1", "fb": "Error oncológico grave: operar un recto medio-bajo sin resonancia pélvica ni estado molecular arriesga margen positivo y pierde oportunidad de preservación de esfínter."},
                            {"t": "Solicitar resonancia pélvica de alta resolución, TC toracoabdominal, revisión directa de patología y prueba MSI/MMR antes de emitir recomendación definitiva", "ok": True, "ir": "n2", "fb": "Excelente liderazgo de R3: exiges la información diagnóstica mínima indispensable antes de comprometer la vida y función del paciente."},
                            {"t": "Pedir solo marcador tumoral antígeno carcinoembrionario y decidir por teléfono", "ok": False, "ir": "n1", "fb": "Insuficiente: el antígeno carcinoembrionario no define TNM local, margen circunferencial ni biología reparadora."},
                        ],
                    },
                    "n2": {
                        "texto": "Los estudios completos revelan tumor cT3cN1M0 con margen de resección circunferencial amenazado (<1 mm), invasión venosa extramural positiva y estabilidad microsatelital (pMMR); el paciente tiene ECOG 1. ¿Cuál es la recomendación más sólida del comité?",
                        "opciones": [
                            {"t": "Cirugía inicial inmediata seguida únicamente de observación", "ok": False, "ir": "n2", "fb": "Inadecuado: con margen amenazado e invasión venosa extramural, la cirugía inicial eleva el riesgo de márgenes positivos y recaída local."},
                            {"t": "Terapia neoadyuvante total (quimiorradioterapia más quimioterapia sistémica) con reestadificación por resonancia y endoscopía para decidir cirugía R0 o vigilancia experta", "ok": True, "ir": "n3", "fb": "Decisión apegada a guías NCCN y ESMO: maximiza respuesta tumoral, trata micrometástasis y abre la puerta a mejor control local y funcional."},
                            {"t": "Cuidados paliativos exclusivos por considerarlo fuera de tratamiento curativo", "ok": False, "ir": "n2", "fb": "Equivocado: se trata de enfermedad localmente avanzada sin metástasis a distancia con alto potencial curativo."},
                        ],
                    },
                    "n3": {
                        "texto": "El comité aprueba la recomendación por mayoría aunque existe un disenso sobre el esquema corto frente al largo de radioterapia. Al concluir la sesión, ¿cómo cierras el proceso correctamente?",
                        "opciones": [
                            {"t": "Enviar directamente al paciente a quimioterapia sin nota en el expediente ni nueva entrevista", "ok": False, "ir": "n3", "fb": "Incumple la NOM-004 y el principio de consentimiento informado válido."},
                            {"t": "Redactar nota colegiada en el expediente (NOM-004) con participantes, TNM, consenso, disenso y plazos, y dialogar con el paciente para recabar su consentimiento informado", "ok": True, "ir": "fin", "fb": "Ejecución impecable: unes rigor documental, transparencia sobre alternativas y autonomía del paciente."},
                            {"t": "Anotar únicamente la firma del residente sin mencionar especialistas ni estadio clínico", "ok": False, "ir": "n3", "fb": "Registro incompleto sin trazabilidad clínica ni respaldo ético-legal."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Aplicaste los estándares de preparación, secuenciación multimodal y registro NOM-004 propios de un comité de tumores moderno.",
                    },
                },
            },
            "guias": [
                {"nombre": "NCCN — Clinical Practice Guidelines in Oncology (Multidisciplinary Care)", "anio": 2024, "url": "https://www.nccn.org/guidelines/category_1"},
                {"nombre": "ESMO — Clinical Practice Guidelines (Gastrointestinal & Multimodal Oncology)", "anio": 2024, "url": "https://www.esmo.org/guidelines"},
                {"nombre": "ACS — Commission on Cancer (CoC) Optimal Resources for Cancer Care", "anio": 2020, "url": "https://www.facs.org/quality-programs/cancer-programs/commission-on-cancer/"},
                {"nombre": "DOF — Norma Oficial Mexicana NOM-004-SSA3-2012, Del expediente clínico", "anio": 2012, "url": "https://www.dof.gob.mx/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b7-investigacion-quirurgica-tesis",
            "numero": 3,
            "anio": "R3",
            "bloque": 7,
            "titulo": "Investigación quirúrgica y avance de tesis",
            "subtitulo": "Avance metodológico hacia R4, tamaño muestral, selección de pruebas estadísticas y supervivencia, sesgos quirúrgicos, marco IDEAL, guías EQUATOR y ética ICMJE",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Ruta metodológica de tesis quirúrgica en R3: base de datos, análisis de supervivencia, sesgos de curva de aprendizaje, IDEAL y ética ICMJE",
            "preguntaInicial": "Al cierre de tu tercer año revisas la cohorte retrospectiva de tu tesis comparando abordaje laparoscópico frente a abierto en resección colónica: notas que los casos más complejos fueron a cirugía abierta, que los primeros casos laparoscópicos tuvieron más fugas y que tu muestra aún no alcanza el poder planeado. ¿Cómo corriges el diseño, el análisis estadístico y el reporte científico?",
            "resumen": {
                "intro": "En el tercer año de residencia el protocolo de tesis aprobado deja de ser un requisito en papel y se convierte en una investigación real que debe concluir con datos auditables antes de la defensa en cuarto año. Dominar la bioestadística aplicada, reconocer los sesgos particulares de las intervenciones quirúrgicas, conocer el marco IDEAL para evaluar técnicas innovadoras y aplicar con honestidad las guías de reporte y criterios éticos transforma al cirujano en lector crítico y autor confiable.",
                "secciones": [
                    {
                        "titulo": "Hoja de ruta de la tesis en R3 hacia la defensa en R4",
                        "rotulos": [
                            "Transición a ejecución",
                            "Cronograma por hitos",
                            "Calidad de datos",
                            "Detección de retrasos",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b7-svg-investigacion-tesis",
                            "Hoja de ruta de tesis quirúrgica en R3: datos, bioestadística, sesgos propios de cirugía, IDEAL y ética científica.",
                        ),
                        "puntos": [
                            "El mayor riesgo de la tesis de especialidad es postergar la captura de pacientes hasta el segundo semestre de R4, produciendo análisis apresurados y muestras insuficientes. El tercer año debe dedicarse a ejecutar la recolección aprobada, cerrar al menos dos terceras partes de los registros, depurar inconsistencias trimestralmente y sostener reuniones formales con el asesor metodológico y el asesor clínico.",
                            "Un cronograma realista divide el trabajo en hitos verificables: primer trimestre para validar el diccionario de variables con una prueba piloto de diez casos; segundo y tercer trimestres para captura activa y monitoreo de reclutamiento; cuarto trimestre para cierre preliminar de base, limpieza estadística y borrador inicial de resultados y métodos listos para afinarse y defenderse en R4.",
                            "La depuración sistemática consiste en verificar rangos biológicos plausibles, fechas coherentes entre cirugía y alta, duplicados y proporción exacta de datos faltantes antes de correr cualquier prueba. Si más de 10 a 15 % de una variable clave falta en el expediente, debe declararse abiertamente y evaluar análisis de sensibilidad o imputación múltiple en lugar de eliminar casos arbitrariamente.",
                            "Cuando el reclutamiento real avanza más lento de lo proyectado conviene actuar de inmediato: revisar criterios de exclusión innecesariamente rígidos, ampliar el periodo retrospectivo mediante enmienda formal al comité o plantear un diseño multicéntrico con hospitales sede. Nunca se añaden pacientes ni se modifican desenlaces después de observar resultados preliminares para forzar significancia estadística.",
                        ],
                    },
                    {
                        "titulo": "Tamaño muestral, poder estadístico y custodia de datos",
                        "rotulos": [
                            "Error alfa y beta",
                            "Poder estadístico",
                            "Diferencia relevante",
                            "Bases seguras",
                        ],
                        "puntos": [
                            "El cálculo previo del tamaño muestral previene dos fracasos costosos: realizar estudios tan pequeños que no detectan beneficios reales (error tipo II o beta) y derrochar recursos reclutando miles de sujetos para hallar diferencias irrelevantes. Sus cuatro insumos esenciales son nivel de significancia alfa (habitualmente 0.05 bilateral), poder estadístico (80 a 90 %), varianza esperada y tamaño mínimo de efecto clínicamente significativo.",
                            "En cirugía conviene siempre añadir entre 10 y 20 % adicional al número calculado para compensar pérdidas durante el seguimiento posoperatorio, conversiones no previstas o expedientes incompletos. Asimismo, la hipótesis primaria debe quedar fijada antes de iniciar la captura, diferenciando claramente desenlaces secundarios exploratorios de la pregunta principal que sustenta el poder estadístico.",
                            "Las hojas de cálculo informales sin control de versiones favorecen errores catastróficos al copiar fórmulas o filtrar columnas aisladas. Es preferible emplear plataformas estructuradas como REDCap o formularios codificados con validación automática de rangos, diccionario de variables explícito donde cada número tenga etiqueta clara y doble verificación aleatoria de al menos 10 % de los registros capturados.",
                            "La confidencialidad exige separar la tabla de identidad (nombre, número de expediente o fecha exacta de nacimiento) de la base de análisis, asignando un folio alfanumérico único a cada paciente. La llave de decodificación se resguarda cifrada con acceso restringido al investigador principal, prohibiendo compartir listas con datos personales por mensajería móvil o correos personales.",
                        ],
                    },
                    {
                        "titulo": "Pruebas estadísticas y análisis de supervivencia en cirugía",
                        "rotulos": [
                            "Normalidad y bivariado",
                            "Regresión logística",
                            "Kaplan-Meier y Cox",
                            "Intervalo frente a p",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b6-diseno-eca-no-inferioridad",
                            "Rigor metodológico en diseño de estudios comparativos, potencia estadística e interpretación clínica más allá del valor de p.",
                        ),
                        "puntos": [
                            "La selección bivariada parte del tipo de variable y su distribución. En continuas con distribución normal (evaluada con histogramas y pruebas como Shapiro-Wilk) se usan media, desviación estándar, t de Student o ANOVA; en distribuciones asimétricas como estancia hospitalaria o sangrado operatorio corresponden mediana, rango intercuartílico, U de Mann-Whitney o Kruskal-Wallis. En variables categóricas se emplea chi cuadrada o exacta de Fisher cuando hay frecuencias esperadas menores de cinco.",
                            "Como la mayoría de las cohortes quirúrgicas incluyen variables confusoras como edad, puntaje ASA o estadio tumoral, el análisis bivariado aislado rara vez basta. Para desenlaces binarios (fuga anastomótica, infección de sitio quirúrgico o mortalidad a treinta días) se aplica regresión logística multivariable reportando razón de momios ajustada (OR), respetando la regla orientativa de diez eventos por cada predictor para evitar sobreajuste.",
                            "Cuando el interés radica en el tiempo hasta un evento —como recurrencia tumoral, estenosis o muerte con seguimiento desigual y pacientes censurados— las curvas de Kaplan-Meier comparadas mediante prueba log-rank visualizan la supervivencia. La regresión de riesgos proporcionales de Cox permite ajustar por múltiples factores simultáneamente generando razones de riesgo instantáneo (hazard ratio, HR), previa verificación del supuesto de proporcionalidad.",
                            "Un valor de p menor de 0.05 únicamente indica improbabilidad del hallazgo bajo la hipótesis nula, nunca la magnitud clínica ni la ausencia de sesgo. En tesis y artículos se deben reportar siempre estimadores de efecto acompañados de sus intervalos de confianza del 95 %, permitiendo al lector juzgar precisión, relevancia práctica y compatibilidad con ausencia de beneficio o daño real.",
                        ],
                        "ejercicio": {
                            "pregunta": "En tu tesis comparas días de estancia hospitalaria (distribución muy sesgada a la derecha) entre dos técnicas de hernia ventral y mortalidad a 5 años con distintos tiempos de seguimiento en 140 pacientes. ¿Qué pruebas seleccionas?",
                            "respuesta": "Para estancia hospitalaria asimétrica corresponde U de Mann-Whitney reportando mediana y rango intercuartílico (o Kruskal-Wallis si son tres grupos). Para mortalidad a cinco años con datos censurados se utilizan curvas de Kaplan-Meier con log-rank y regresión de Cox ajustada por confusores.",
                        },
                    },
                    {
                        "titulo": "Sesgos propios de la cirugía y el marco IDEAL",
                        "rotulos": [
                            "Curva de aprendizaje",
                            "Volumen y confusión",
                            "Dificultad de cegamiento",
                            "Etapas IDEAL 1 a 4",
                        ],
                        "puntos": [
                            "Las intervenciones quirúrgicas introducen sesgos poco frecuentes en ensayos farmacológicos. El más característico es la curva de aprendizaje: comparar una técnica nueva durante sus primeros casos frente a una operación madura penaliza injustamente la innovación en sangrado, tiempo o complicaciones. Para mitigarlo conviene documentar la experiencia previa del equipo o diseñar ensayos basados en pericia (expertise-based).",
                            "El efecto volumen del hospital y del cirujano distorsiona los desenlaces en resecciones complejas como esofagectomía o pancreatoduodenectomía, por lo que no se deben extrapolar tasas de centros de alto volumen sin ajustar. Asimismo, en cohortes retrospectivas la confusión por indicación resulta devastadora: los pacientes más frágiles o con tumores más grandes suelen asignarse a cirugía abierta, inflando falsamente la aparente ventaja laparoscópica.",
                            "El cegamiento del cirujano operador es técnicamente imposible, generando sesgo de realización y de detección si quien evalúa el desenlace conoce el abordaje. Este problema se atenúa usando evaluadores independientes enmascarados, apósitos opacos idénticos cuando es éticamente aceptable, desenlaces objetivos duros como reoperación o mortalidad y controles frente al sesgo de tiempo inmortal en análisis de exposición posoperatoria.",
                            "El marco internacional IDEAL propone evaluar la innovación quirúrgica en etapas progresivas y seguras: Etapa 1 (Idea, primer caso reportado), Etapa 2a (Desarrollo técnico iterativo transparente), Etapa 2b (Exploración mediante cohortes prospectivas estandarizando técnica y curva de aprendizaje), Etapa 3 (Evaluación formal mediante ensayo controlado aleatorizado) y Etapa 4 (Seguimiento a largo plazo en registros poblacionales).",
                        ],
                        "ejercicio": {
                            "pregunta": "Una cohorte retrospectiva reporta que la colecistectomía laparoscópica tiene tres veces menos mortalidad que la abierta sin ajustar por edad, choque ni gravedad Tokio. ¿Qué sesgo domina este hallazgo?",
                            "respuesta": "Confusión por indicación (y sesgo de selección): los pacientes con inestabilidad hemodinámica, sepsis severa o anatomía hostil suelen ser elegidos directamente para cirugía abierta, explicando gran parte del exceso de mortalidad independientemente de la vía de acceso.",
                        },
                    },
                    {
                        "titulo": "Redacción científica IMRyD y guías de reporte EQUATOR",
                        "rotulos": [
                            "Estructura IMRyD",
                            "STROBE y CONSORT",
                            "SCARE y STROCSS",
                            "Discusión rigurosa",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b6-tesis-defensa-redaccion",
                            "Estructura de redacción científica IMRyD, coherencia metodológica y preparación rigurosa para defensa de tesis.",
                        ),
                        "puntos": [
                            "El manuscrito científico y la tesis clínica se articulan bajo el formato IMRyD: Introducción (brecha de conocimiento y objetivo exacto), Métodos (diseño, población, variables, sesgos, tamaño muestral y plan estadístico reproducible), Resultados (flujo de pacientes sin repeticiones redundantes en texto y tablas) y Discusión (hallazgo principal, comparación crítica, fortalezas, limitaciones y conclusión sobria).",
                            "Antes de redactar o someter cualquier trabajo conviene consultar la red EQUATOR para seguir la lista de verificación exacta del diseño: STROBE para estudios observacionales (cohortes, casos y controles, transversales) y CONSORT para ensayos clínicos aleatorizados incluyendo diagrama de flujo de reclutamiento, pérdidas y análisis por intención de tratar.",
                            "En cirugía existen extensiones validadas específicas que mejoran la transparencia técnica: SCARE guía la redacción rigurosa de reportes de caso quirúrgico (cronología, intervención, perlas técnicas y perspectiva del paciente), mientras STROCSS adapta STROBE para estudios de cohortes quirúrgicas exigiendo detallar experiencia del cirujano, curva de aprendizaje, estandarización anestésica y clasificación Clavien-Dindo de complicaciones.",
                            "Una discusión madura evita dos tropiezos habituales del residente: sobreinterpretar asociaciones observacionales usando verbos causales y ocultar las debilidades del estudio. Declarar con transparencia los sesgos residuales, el poder alcanzado y la aplicabilidad externa incrementa la credibilidad del autor ante jurados y revisores de revistas indexadas.",
                        ],
                    },
                    {
                        "titulo": "Ética en investigación, registro y autoría ICMJE",
                        "rotulos": [
                            "Comité y Helsinki 2024",
                            "Registro y privacidad",
                            "Criterios ICMJE",
                            "Integridad científica",
                        ],
                        "puntos": [
                            "Todo proyecto con seres humanos o sus datos clínicos —incluso revisiones retrospectivas de expedientes— debe contar con aprobación escrita previa del Comité de Ética en Investigación y del Comité de Investigación institucional. La Declaración de Helsinki actualizada en 2024 protege la dignidad, minimiza riesgos, exige consentimiento informado voluntario y solo admite dispensa de consentimiento en retrospectivos bajo condiciones estrictas de confidencialidad.",
                            "Los ensayos clínicos que comparan prospectivamente intervenciones quirúrgicas deben registrarse antes de reclutar al primer paciente en plataformas públicas como ClinicalTrials.gov para impedir el reporte selectivo de desenlaces favorables. Además, en México el resguardo de expedientes y bases anonimizadas debe ajustarse a las leyes vigentes de protección de datos personales y a los lineamientos de la COFEPRIS cuando corresponda.",
                            "La autoría académica conlleva mérito y responsabilidad legal. El Comité Internacional de Editores de Revistas Médicas (ICMJE) exige cumplir simultáneamente cuatro criterios: contribución sustancial al diseño o análisis de datos, redacción o revisión crítica intelectual, aprobación de la versión final y compromiso de responder por la exactitud e integridad de todo el trabajo. El prestigio o la jefatura no justifican autoría honoraria.",
                            "La integridad científica rechaza sin matices el plagio, el autoplagio, la publicación fragmentada, la fabricación de datos y la búsqueda selectiva de valores de p significativos. Citar fuentes primarias reales, conservar trazabilidad de código y archivos originales durante varios años y declarar abiertamente cualquier conflicto de interés financiero o institucional cimientan la reputación académica del futuro especialista.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía rápida de pruebas estadísticas y reporte en cirugía",
                    "columnas": ["Escenario", "Prueba / Herramienta", "Guía de reporte"],
                    "filas": [
                        ["Continua normal (2 grupos)", "t de Student (media, DE)", "STROBE / CONSORT"],
                        ["Continua asimétrica (2 grupos)", "U de Mann-Whitney (mediana, RIC)", "STROBE / STROCSS"],
                        ["Desenlace binario ajustado", "Regresión logística (OR, IC 95 %)", "STROBE / STROCSS"],
                        ["Tiempo hasta evento censurado", "Kaplan-Meier, log-rank y Cox (HR)", "STROBE / CONSORT"],
                        ["Innovación técnica inicial", "Etapas IDEAL 1 y 2a/2b", "SCARE / IDEAL"],
                    ],
                },
                "banderas_rojas": [
                    "Capturar datos con nombres reales o expedientes sin anonimización y compartirlos mediante aplicaciones móviles personales.",
                    "Ejecutar t de Student en variables muy asimétricas como estancia hospitalaria o reportar únicamente p sin intervalos de confianza.",
                    "Iniciar recolección retrospectiva o prospectiva sin dictamen de aprobación previa del comité de ética e investigación.",
                    "Comparar una técnica laparoscópica incipiente con cirugía abierta histórica ignorando curva de aprendizaje y confusión por indicación.",
                    "Otorgar autoría honoraria a alguien que no cumple los cuatro criterios simultáneos del ICMJE o modificar hipótesis tras ver los datos.",
                ],
                "perlas": [
                    "En R3 conviene cerrar al menos dos tercios de la captura y realizar depuración trimestral para llegar a R4 con resultados limpios y defendibles.",
                    "Añade entre 10 y 20 % al tamaño muestral calculado para proteger el poder estadístico frente a pérdidas de seguimiento o expedientes incompletos.",
                    "La regla orientativa de diez eventos por predictor previene sobreajuste en modelos de regresión logística multivariable quirúrgica.",
                    "En estudios de cohortes quirúrgicas no aleatorizados, la confusión por indicación es el sesgo más potente y difícil de eliminar totalmente.",
                    "El marco IDEAL (etapas 1, 2a, 2b, 3 y 4) permite introducir innovaciones técnicas con seguridad, transparencia y evaluación escalonada.",
                    "Un autor legítimo cumple los cuatro criterios ICMJE simultáneamente: contribución sustancial, revisión crítica, aprobación final y responsabilidad integral.",
                ],
            },
            "guion": {
                "entrada": "En este tercer tema aterrizamos la metodología de investigación directamente a tu realidad como residente de tercer año: cómo avanzar tu tesis sin llegar saturado a cuarto año, elegir las pruebas estadísticas correctas, controlar los sesgos propios del quirófano y cumplir con rigor las guías de publicación y ética.",
                "puentes": [
                    "Comencemos trazando un cronograma trimestral realista en R tres con depuración periódica de variables y control activo del reclutamiento.",
                    "Revisemos ahora el cálculo del tamaño muestral, el poder estadístico y la forma segura de custodiar y anonimizar una base de datos clínica.",
                    "Pasemos al corazón analítico: distinguir pruebas paramétricas y no paramétricas, regresión logística y modelos de supervivencia con curvas de Kaplan-Meier y Cox.",
                    "Entremos después a los sesgos únicos de la investigación quirúrgica —curva de aprendizaje, volumen y confusión por indicación— junto con el marco I D E A L.",
                    "Veamos cómo estructurar un manuscrito bajo formato I M R y D apoyado en las listas internacionales de reporte para estudios observacionales, ensayos y casos.",
                    "Cerremos con la ética en investigación, la Declaración de Helsinki actualizada, el registro previo de ensayos y los cuatro criterios de autoría científica.",
                ],
                "cierre": "Una tesis rigurosa no solo sirve para titularte: te entrena para leer artículos con ojo crítico, detectar promesas quirúrgicas infladas por sesgos y ofrecer a tus pacientes decisiones sustentadas en verdadera evidencia.",
            },
            "tarjetas": [
                card(1, "¿Qué cuatro parámetros básicos exige el cálculo del tamaño muestral en un protocolo quirúrgico?", "Nivel de significancia alfa (ej. 0.05), poder estadístico (80–90 %), varianza o proporción esperada y tamaño mínimo de diferencia clínicamente relevante."),
                card(2, "¿Por qué se suma habitualmente entre 10 y 20 % al tamaño muestral calculado antes de iniciar reclutamiento?", "Para compensar pérdidas de seguimiento, datos faltantes o conversiones/exclusiones imprevistas sin perder poder estadístico final."),
                card(3, "¿Qué prueba bivariada eliges para comparar estancia hospitalaria (variable muy asimétrica) entre dos grupos independientes?", "La prueba no paramétrica U de Mann-Whitney, resumiendo cada grupo con mediana y rango intercuartílico en lugar de media."),
                card(4, "¿Qué prueba categórica sustituye a la chi cuadrada cuando existen celdas con frecuencia esperada menor a 5?", "La prueba exacta de Fisher, más precisa en muestras pequeñas o eventos quirúrgicos infrecuentes."),
                card(5, "¿Qué modelo multivariable se utiliza para desenlaces binarios (p. ej. fuga anastomótica) y qué regla orientativa evita el sobreajuste?", "La regresión logística multivariable (reporta OR ajustada); conviene mantener aproximadamente al menos 10 eventos por cada variable predictora."),
                card(6, "¿Cuándo se prefieren curvas de Kaplan-Meier y regresión de Cox frente a comparar simples porcentajes de mortalidad?", "Cuando el seguimiento es variable y existen datos censurados en el análisis del tiempo hasta el evento (recurrencia o muerte), obteniendo hazard ratios ajustados."),
                card(7, "¿Qué es la confusión por indicación en cohortes quirúrgicas retrospectivas?", "Sesgo que ocurre cuando la elección de la técnica (abierta vs. laparoscópica) depende de la gravedad del paciente, distorsionando la comparación de desenlaces."),
                card(8, "¿Cómo mitiga un ensayo quirúrgico basado en pericia (expertise-based) el sesgo de curva de aprendizaje?", "Permitiendo que cada procedimiento sea realizado únicamente por cirujanos con dominio demostrado en esa técnica específica en lugar de forzar a todos a operar ambas."),
                card(9, "¿Cuáles son las cinco etapas progresivas del marco IDEAL para evaluar innovación quirúrgica?", "Etapa 1 Idea, Etapa 2a Desarrollo, Etapa 2b Exploración (estandarización y curva), Etapa 3 Evaluación (ensayo aleatorizado) y Etapa 4 Seguimiento a largo plazo."),
                card(10, "¿Qué guías de la red EQUATOR corresponden a estudios observacionales, ensayos aleatorizados, reportes de caso y cohortes quirúrgicas?", "STROBE (observacionales), CONSORT (ensayos clínicos), SCARE (reportes de caso quirúrgico) y STROCSS (cohortes quirúrgicas)."),
                card(11, "¿Por qué todo ensayo clínico quirúrgico prospectivo debe registrarse públicamente antes de reclutar al primer paciente?", "Para garantizar transparencia, prevenir el reporte selectivo de resultados positivos y evitar la alteración posterior del desenlace primario."),
                card(12, "¿Cuáles son los cuatro criterios simultáneos del ICMJE requeridos para otorgar autoría científica legítima?", "Contribución sustancial al diseño o análisis, redacción o revisión crítica intelectual, aprobación final del manuscrito y responsabilidad por la integridad de la obra."),
            ],
            "preguntas": [
                preg(1, "En tu tesis evalúas tiempo de sangrado intraoperatorio (mL) con distribución marcadamente asimétrica en 28 pacientes sometidos a técnica A y 30 a técnica B. ¿Qué estadísticos descriptivos y prueba comparativa corresponden?", [
                    ("Media con desviación estándar y prueba t de Student para muestras independientes", False, "En distribuciones muy asimétricas la media se distorsiona por valores extremos y viola el supuesto de normalidad de t de Student."),
                    ("Mediana con rango intercuartílico y prueba U de Mann-Whitney", True, "Las variables continuas no normales entre dos grupos independientes se describen con mediana/RIC y se comparan con U de Mann-Whitney."),
                    ("Porcentajes acumulados y prueba de log-rank", False, "Log-rank se usa para tiempo hasta un evento con censura, no para comparar volúmenes de sangrado."),
                    ("Razón de momios obtenida mediante chi cuadrada", False, "La chi cuadrada compara proporciones categóricas, no variables continuas medidas en mililitros."),
                ]),
                preg(2, "Un residente presenta un estudio retrospectivo de 200 resecciones hepáticas con solo 18 eventos de fuga biliar y construye una regresión logística multivariable incluyendo 10 variables predictoras simultáneas. ¿Qué problema metodológico grave comete?", [
                    ("Sobreajuste (overfitting) por incluir demasiados predictores respecto al número real de eventos", True, "Con solo 18 eventos (aproximadamente 1.8 por predictor frente a la regla de ~10 por predictor), los coeficientes e intervalos serán inestables e irreproducibles."),
                    ("Error de tipo II causado únicamente por usar una muestra excesivamente grande", False, "El problema aquí no es tamaño excesivo sino escasez de eventos en relación con los predictores."),
                    ("Violación del principio de confidencialidad de la NOM-004 por usar regresión", False, "La técnica estadística no vulnera confidencialidad si la base está anonimizada."),
                    ("Imposibilidad matemática de calcular razones de momios en estudios hepáticos", False, "Sí es posible modelar fuga biliar con logística siempre que se limite el número de covariables."),
                ]),
                preg(3, "Quieres comparar la supervivencia libre de recurrencia tumoral a 5 años entre cirugía robótica y abierta en pacientes seguidos entre 8 y 60 meses, algunos aún sin recaída. ¿Cuál es el método estadístico óptimo?", [
                    ("Comparar únicamente la proporción cruda de recaídas sin considerar tiempo de seguimiento", False, "Ignora los distintos tiempos en riesgo y la censura, sesgando fuertemente la comparación."),
                    ("Aplicar una prueba t de Student a los meses totales de vida de los pacientes fallecidos", False, "Excluir pacientes vivos censurados destruye información crucial y produce estimaciones erróneas."),
                    ("Ejecutar curvas de Kaplan-Meier con prueba log-rank y modelo multivariable de Cox (reportando HR e IC 95 %)", True, "Los modelos de supervivencia manejan adecuadamente seguimientos desiguales, datos censurados y ajuste por confusores."),
                    ("Realizar una prueba exacta de Fisher entre vivos y muertos sin ajustar por estadio", False, "No contempla censura, tiempo hasta el evento ni variables confusoras como el estadio TNM."),
                ]),
                preg(4, "Una publicación compara sus primeros 25 casos de pancreatoduodenectomía laparoscópica con 300 procedimientos abiertos históricos realizados por cirujanos expertos y concluye que la vía laparoscópica tiene mayor mortalidad. ¿Qué par de sesgos comprometen la validez interna?", [
                    ("Únicamente sesgo de memoria del paciente posoperado", False, "La mortalidad operatoria es un desenlace duro que no depende del recuerdo del paciente."),
                    ("Sesgo de publicación por tratarse de un reporte de caso aislado", False, "El estudio incluye 325 casos, no un reporte aislado."),
                    ("Error de digitación atribuible exclusivamente al comité de ética", False, "El sesgo es metodológico y de pericia operatoria, no administrativo del comité."),
                    ("Curva de aprendizaje de la nueva técnica y confusión/diferencia de periodos históricos", True, "Evaluar la fase inicial técnica contra un estándar consolidado penaliza injustamente la intervención innovadora y mezcla diferencias temporales de soporte."),
                ]),
                preg(5, "Un cirujano desarrolla una nueva anastomosis pancreatoyeyunal y desea evaluar su factibilidad y seguridad paso a paso en sus primeros 15 pacientes antes de lanzar un ensayo aleatorizado multicéntrico. ¿En qué etapa del marco IDEAL se ubica?", [
                    ("Etapa 3: evaluación definitiva mediante ensayo clínico aleatorizado", False, "Aún no existe técnica estabilizada ni conocimiento suficiente de curva de aprendizaje para iniciar un ensayo formal."),
                    ("Etapa 4: vigilancia poblacional de muy largo plazo", False, "La etapa 4 evalúa efectividad tardía y eventos raros tras adopción generalizada."),
                    ("Etapa 0: diseño exclusivamente en simulador sin pacientes", False, "El trabajo ya involucra seguimiento prospectivo en pacientes reales."),
                    ("Etapa 2a: desarrollo técnico iterativo prospectivo con reporte transparente de modificaciones", True, "La etapa 2a documenta de forma abierta refinamientos técnicos y seguridad temprana en cohortes pequeñas antes de la exploración 2b."),
                ]),
                preg(6, "¿Cuál guía internacional de la red EQUATOR deberías completar antes de enviar un estudio de cohorte quirúrgica que analiza factores de riesgo de fístula enterocutánea?", [
                    ("CONSORT, exclusiva de ensayos clínicos aleatorizados", False, "CONSORT se reserva para ensayos controlados aleatorizados."),
                    ("STROCSS (y su base STROBE) para estudios observacionales de cohortes quirúrgicas", True, "STROCSS extiende STROBE añadiendo detalles operatorios críticos como experiencia, estandarización técnica y clasificación de complicaciones."),
                    ("SCARE, enfocada únicamente en reportes de un solo caso clínico", False, "SCARE aplica a reportes de caso, no a estudios de cohorte analíticos."),
                    ("PRISMA, diseñada para revisiones sistemáticas y metaanálisis", False, "PRISMA regula revisiones sistemáticas, no cohortes primarias hospitalarias."),
                ]),
                preg(7, "Un residente planea publicar su tesis retrospectiva de revisión de expedientes sin pedir permiso al comité de ética porque 'no realizará ninguna intervención en los pacientes'. ¿Cuál afirmación es correcta?", [
                    ("Es correcto omitir al comité siempre que el estudio tenga menos de 100 pacientes", False, "El tamaño muestral no exime de supervisión ética."),
                    ("Solo se requiere pedir permiso verbal al jefe de archivo clínico", False, "El archivo clínico no sustituye el dictamen del comité de ética en investigación."),
                    ("Requiere aprobación previa por escrito del comité de ética en investigación y protección estricta de confidencialidad aunque solo use expedientes", True, "Conforme a la Declaración de Helsinki y la normativa mexicana, todo estudio con datos de humanos exige dictamen previo ético y anonimización segura."),
                    ("Puede publicar los números de expediente para facilitar verificación externa", False, "Difundir identificadores vulnera gravemente la privacidad y las leyes de protección de datos."),
                ]),
                preg(8, "Al finalizar tu artículo derivado de la tesis, el jefe de servicio que no participó en diseño, captura, análisis ni redacción solicita aparecer como primer autor 'por cortesía académica'. Según el ICMJE, ¿qué corresponde hacer?", [
                    ("Aceptar inmediatamente como primer autor porque ocupa la jefatura", False, "La autoría honoraria viola directamente los estándares internacionales de integridad científica."),
                    ("Cambiarlo a autor corresponsal aunque nunca haya leído el manuscrito", False, "El autor corresponsal debe dominar todo el trabajo y responder por su integridad."),
                    ("Omitir también la contribución de quienes sí analizaron los datos para compensar", False, "Omitir autores reales (autoría fantasma) constituye otra falta grave a la ética editorial."),
                    ("Explicar respetuosamente los cuatro criterios ICMJE; sin cumplirlos simultáneamente puede incluirse en agradecimientos, no como autor", True, "Solo quien cumple contribución sustancial, revisión crítica, aprobación final y responsabilidad integral califica como autor."),
                ]),
            ],
            "caso": {
                "titulo": "Rescate metodológico de una tesis quirúrgica en R3",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "A mitad de R3 revisas tu base de datos comparando colecistectomía laparoscópica temprana frente a tardía en pancreatitis biliar. Descubres que tu archivo de Excel contiene nombres completos, 18 % de valores faltantes en índice de masa corporal y que el comité de ética aún no emite dictamen porque 'empezaste a capturar para ganar tiempo'. ¿Qué decides?",
                        "opciones": [
                            {"t": "Seguir capturando en secreto y mandar el Excel por grupo de mensajería para pedir ayuda con las fórmulas", "ok": False, "ir": "n1", "fb": "Falta ética y de confidencialidad severa: expone datos personales y carece de respaldo institucional."},
                            {"t": "Detener la captura de inmediato, someter el protocolo al comité de ética antes de usar datos, anonimizar con folios y migrar a una base validada con diccionario de variables", "ok": True, "ir": "n2", "fb": "Actitud profesional ejemplar: proteges la legalidad ética del estudio y aseguras trazabilidad y calidad técnica de los datos."},
                            {"t": "Inventar los datos faltantes de IMC usando el promedio nacional para no reportar ausencias", "ok": False, "ir": "n1", "fb": "Fabricación de datos: falta científica gravísima sancionable con anulación de tesis y título."},
                        ],
                    },
                    "n2": {
                        "texto": "Con dictamen ético aprobado y captura limpia, notas que estancia hospitalaria tiene distribución fuertemente asimétrica y que los pacientes con pancreatitis más grave se asignaron preferentemente a cirugía tardía. ¿Cómo manejas el análisis?",
                        "opciones": [
                            {"t": "Usar t de Student en estancia hospitalaria y omitir ajustar por gravedad porque baja la significancia", "ok": False, "ir": "n2", "fb": "Distorsiona la estadística e ignora la confusión por indicación."},
                            {"t": "Aplicar U de Mann-Whitney (mediana y RIC) en estancia, regresión logística o ajuste multivariable por gravedad y declarar confusión residual como limitación", "ok": True, "ir": "n3", "fb": "Excelente rigor bioestadístico: seleccionas pruebas acordes a la distribución y controlas transparentemente el sesgo principal."},
                            {"t": "Eliminar manualmente los 10 pacientes más graves de la base para lograr diferencia estadísticamente significativa", "ok": False, "ir": "n2", "fb": "Manipulación inaceptable de datos (p-hacking) que destruye validez interna y ética."},
                        ],
                    },
                    "n3": {
                        "texto": "Tus resultados finales están listos para redactar el artículo de tesis en formato IMRyD y tu asesor te sugiere enviarlo a una revista quirúrgica indexada. ¿Qué paso garantiza máxima transparencia de reporte y autoría?",
                        "opciones": [
                            {"t": "Completar la lista de verificación STROCSS/STROBE, incluir intervalos de confianza 95 % y confirmar que cada autor cumpla los cuatro criterios ICMJE", "ok": True, "ir": "fin", "fb": "Impecable cierre metodológico: tu trabajo resiste cualquier jurado de tesis o revisión por pares internacional."},
                            {"t": "Usar la lista CONSORT aunque no sea ensayo aleatorizado y agregar como autores a toda la guardia", "ok": False, "ir": "n3", "fb": "Guía incorrecta para diseño observacional y práctica indebida de autoría honoraria."},
                            {"t": "Publicar solo el valor de p en el resumen sin mencionar limitaciones ni dictamen ético", "ok": False, "ir": "n3", "fb": "Reporte incompleto y poco confiable que incumple estándares editoriales."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste gobernanza ética, calidad de base de datos, estadística quirúrgica, control de sesgos y reporte transparente bajo guías internacionales.",
                    },
                },
            },
            "guias": [
                {"nombre": "EQUATOR Network — Reporting Guidelines (STROBE, CONSORT, SCARE, STROCSS, IDEAL)", "anio": 2024, "url": "https://www.equator-network.org/"},
                {"nombre": "WMA — Declaration of Helsinki: Ethical Principles for Medical Research Involving Human Participants", "anio": 2024, "url": "https://www.wma.net/policies-post/wma-declaration-of-helsinki-ethical-principles-for-medical-research-involving-human-subjects/"},
                {"nombre": "ICMJE — Recommendations for the Conduct, Reporting, Editing, and Publication of Scholarly Work", "anio": 2024, "url": "https://www.icmje.org/"},
                {"nombre": "DOF — Ley General de Salud y Regulación de Investigación en Salud (México)", "anio": 2024, "url": "https://www.dof.gob.mx/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b7-simulacion-laparoscopia-docencia",
            "numero": 4,
            "anio": "R3",
            "bloque": 7,
            "titulo": "Simulación quirúrgica y enseñanza a residentes menores",
            "subtitulo": "Práctica deliberada por competencias, ejercicios avanzados de laparoscopía y sutura intracorpórea, escalas OSATS/GOALS/GEARS/Zwisch, modelo BID y remediación",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Laboratorio de simulación laparoscópica con sutura intracorpórea, escalas OSATS/GOALS/GEARS/Zwisch y supervisión segura BID de R1 y R2",
            "preguntaInicial": "Como residente de tercer año te asignan guiar a un R1 en su primera colecistectomía laparoscópica y organizar el taller semanal de sutura intracorpórea: ¿cómo diseñas sesiones de práctica deliberada, qué escalas objetivas empleas para medir progreso técnico y qué protocolo sigues antes, durante y después de la cirugía para enseñar sin arriesgar la seguridad del paciente?",
            "resumen": {
                "intro": "En el tercer año de residencia ocurre una transición pedagógica crucial: de aprendiz supervisado pasas a formador cotidiano de residentes de primero y segundo año tanto en quirófano como en hospitalización y laboratorio. El viejo modelo informal de ver una vez y hacer una vez resulta inaceptable para la seguridad del paciente contemporáneo. Integrar simulación con práctica deliberada, escalas objetivas validadas, supervisión graduada mediante el modelo BID y retroalimentación constructiva profesionaliza la docencia quirúrgica.",
                "secciones": [
                    {
                        "titulo": "Diseño de simulación quirúrgica y práctica deliberada",
                        "rotulos": [
                            "Baja vs. alta fidelidad",
                            "Práctica deliberada",
                            "Aprendizaje por dominio",
                            "Práctica distribuida",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b7-svg-simulacion-docencia",
                            "Marco integral de simulación quirúrgica, habilidades laparoscópicas avanzadas, evaluación objetiva y supervisión BID.",
                        ),
                        "puntos": [
                            "Elegir el simulador correcto depende del objetivo docente y no del precio del equipo. Los modelos de baja fidelidad —como cajas entrenadoras, suturas en espuma o tejidos sintéticos— permiten entrenar eficazmente triangulación, manejo tisular y economía de movimientos con bajo costo; la alta fidelidad (realidad virtual háptica, cadáver o tejido perfundido) añade realismo anatómico, trabajo en equipo y respuesta ante crisis intraoperatorias.",
                            "La repetición mecánica sin retroalimentación solo automatiza vicios técnicos. La práctica deliberada descrita por Ericsson exige cuatro ingredientes: meta específica y exigente que supere levemente el nivel actual, concentración plena, retroalimentación correctiva inmediata por un tutor o métrica objetiva y repetición orientada hasta erradicar sistemáticamente el error identificado.",
                            "En el aprendizaje por dominio (mastery learning), todos los residentes practican el tiempo que sea necesario hasta alcanzar un estándar preestablecido mínimo de seguridad —por ejemplo exactitud anatómica, tiempo objetivo y ausencia de errores críticos— antes de trasladar la maniobra al quirófano. Así se protege al paciente al desplazar la fase empinada y peligrosa de la curva de aprendizaje fuera del cuerpo humano.",
                            "La evidencia en adquisición de destrezas psicomotoras demuestra que la práctica distribuida en sesiones breves de treinta a cuarenta y cinco minutos varios días a la semana retiene mucho mejor la habilidad que los talleres maratónicos de un solo día. Incorporar microsesiones semanales programadas reduce el cansancio cognitivo, consolida memoria motora y facilita la transferencia real al quirófano.",
                        ],
                    },
                    {
                        "titulo": "Laparoscopía avanzada: triangulación y sutura intracorpórea",
                        "rotulos": [
                            "Currículo base FLS",
                            "Triangulación y fulcro",
                            "Sutura intracorpórea",
                            "Cámara de 30 grados",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-vestido-quirurgico",
                            "Estándares técnicos, ergonomía estéril y disciplina operativa que el R3 modela y exige en el entrenamiento quirúrgico.",
                        ),
                        "puntos": [
                            "El currículo Fundamentals of Laparoscopic Surgery (FLS) impulsado por SAGES estandariza cinco destrezas transferibles: transferencia ambidiestra de objetos, corte de precisión respetando tensión y contratracción, colocación segura de asa preanudada, sutura extracorpórea y sutura con anudado intracorpóreo. Entrenarlas fuera del paciente acorta tiempos operatorios y disminuye errores de profundidad percibida en pantalla bidimensional.",
                            "La ergonomía y geometría previenen fatiga lumbar y bloqueos de muñeca: los trócares de trabajo deben colocarse respetando triangulación de 60 a 90 grados con la cámara en el centro, manteniendo los hombros relajados y los codos cerca del cuerpo. El efecto fulcro invierte el desplazamiento de la punta en la pared abdominal, exigiendo movimientos suaves con ambas manos dentro del campo visual.",
                            "La sutura intracorpórea con aguja curva requiere una secuencia reproducible: introducir la aguja sujetando el hilo a dos centímetros, cargarla con ángulo perpendicular a la mordaza del portaagujas en la unión de dos tercios anteriores y tercio posterior, atravesar ambos bordes siguiendo la curvatura de la aguja y formar lazadas en forma de C usando un cabo corto que no supere diez a doce centímetros.",
                            "El asistente que maneja la óptica de 30 grados determina la calidad de todo el campo quirúrgico. Debe mantener el horizonte nivelado guiándose por el cable de luz o botones del cabezal, centrar la punta del instrumento activo sin perder referencias anatómicas y rotar la lente intencionadamente para observar detrás de la vesícula, el ángulo hepático o el borde posterior de una anastomosis.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el taller de sutura intracorpórea, un R2 logra atravesar el tejido pero batalla cada vez para formar los lazos porque deja un cabo libre de 25 cm y carga la aguja paralela al eje del portaagujas. ¿Qué dos correcciones inmediatas le indicas?",
                            "respuesta": "Primero, acortar el hilo a 10–12 cm (dejando un cabo distal corto de 2–3 cm tras pasar) para evitar enredos fuera de cámara; segundo, orientar la aguja curva a 90 grados respecto al eje del portaagujas agarrándola en su tercio posterior para aprovechar su arco natural al penetrar el tejido.",
                        },
                    },
                    {
                        "titulo": "Escalas objetivas de evaluación: OSATS, GOALS, GEARS y Zwisch",
                        "rotulos": [
                            "OSATS general",
                            "GOALS laparoscópica",
                            "GEARS robótica",
                            "Autonomía Zwisch",
                        ],
                        "puntos": [
                            "Sustituir comentarios vagos como 'operó bien' por rúbricas validadas transforma la evaluación en guía accionable. La escala OSATS (Objective Structured Assessment of Technical Skills) evalúa destrezas quirúrgicas generales y abiertas mediante dos componentes: una lista de verificación específica del procedimiento y una escala global de calificación con dominios como respeto tisular, flujo operatorio, conocimiento de instrumentos y economía de movimientos.",
                            "Para cirugía laparoscópica se diseñó GOALS (Global Operative Assessment of Laparoscopic Skills), que califica de 1 a 5 cinco dominios críticos: percepción de profundidad, destreza bimanual, eficiencia, manejo de tejidos y grado de autonomía. Su sencillez permite aplicarla al término de colecistectomías o apendicectomías reales para graficar objetivamente la progresión longitudinal entre primero y cuarto año.",
                            "En centros que incorporan plataformas robóticas, la escala GEARS (Global Evaluative Assessment of Robotic Skills) adapta estos principios añadiendo un dominio específico de sensibilidad de fuerza y control de la cámara y ergonomía de consola. Estas herramientas comparten el mismo objetivo educativo: objetivar brechas precisas antes de avanzar a procedimientos de mayor complejidad.",
                            "La escala Zwisch (George et al., 2014) complementa las escalas técnicas midiendo la autonomía intraoperatoria real otorgada por el supervisor en cuatro niveles escalonados: Mostrar y explicar (Show and Tell), Ayuda activa (Active Help), Ayuda pasiva (Passive Help) y Solo supervisión (Supervision Only). Registrar el nivel Zwisch y la dificultad del caso revela si el residente avanza hacia práctica independiente segura.",
                        ],
                    },
                    {
                        "titulo": "Supervisión graduada y modelo BID en quirófano",
                        "rotulos": [
                            "Briefing preoperatorio",
                            "Enseñanza intraoperatoria",
                            "Debriefing inmediato",
                            "Seguridad del paciente",
                        ],
                        "puntos": [
                            "El modelo BID (Briefing, Intraoperative Teaching, Debriefing) de Roberts et al. estructura la docencia en el quirófano en menos de cinco minutos adicionales. Durante el briefing preoperatorio —idealmente al lavado quirúrgico— el supervisor y el R1 revisan los pasos críticos, evalúan la preparación anatómica y pactan de uno a dos objetivos específicos del día (por ejemplo, exponer la visión crítica de seguridad sin cruzar instrumentos).",
                            "En la fase intraoperatoria se evita saturar cognitivamente al aprendiz con largas disertaciones fisiopatológicas. La enseñanza eficaz emplea microinstrucciones claras, concretas y orientadas a la acción ('eleva el infundíbulo lateralmente', 'mantén la punta visible antes de activar energía'), manteniendo silencio atento en momentos de máxima concentración o riesgo anatómico para proteger el desempeño del residente.",
                            "Al retirar guantes o en el traslado posoperatorio se realiza el debriefing inmediato: primero se solicita autoevaluación breve al residente, luego se refuerza un acierto observable y finalmente se señala una mejora prioritaria para la próxima cirugía. Diferir esta conversación días después diluye el recuerdo motor de los errores cometidos durante la disección.",
                            "La progresión docente jamás prevalece sobre la seguridad del paciente. Antes de iniciar el caso conviene definir reglas explícitas de toma de control: si el residente pierde orientación anatómica, provoca sangrado persistente, realiza dos intentos fallidos en un plano delicado o compromete tiempos de estabilidad fisiológica, el R3 o el adscrito asume serenamente el instrumental explicando en voz calma la maniobra correctiva.",
                        ],
                        "ejercicio": {
                            "pregunta": "Guías a un R1 en su segunda colecistectomía laparoscópica. El triángulo hepatocístico luce muy inflamado, él confunde la dirección de tracción y lleva dos minutos intentando coagular cerca de un vaso pulsátil sin visualizar claramente la punta. ¿Qué haces?",
                            "respuesta": "Aplicas el criterio de seguridad deteniendo el disparo de energía, retomas con calma el control (nivel Zwisch Mostrar y explicar) sin humillar al residente, identificas claramente los puntos de referencia anatómicos para la visión crítica de seguridad y, al salir, analizas el episodio en el debriefing fijando metas de laboratorio.",
                        },
                    },
                    {
                        "titulo": "Retroalimentación constructiva y docencia en sala y piso",
                        "rotulos": [
                            "Feedback observable",
                            "Técnica Ask-Tell-Ask",
                            "Ambiente seguro",
                            "Docencia pie de cama",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-docencia-pie-cama",
                            "Docencia clínica estructurada al pie de cama, retroalimentación inmediata y razonamiento guiado junto a residentes menores.",
                        ),
                        "puntos": [
                            "Una retroalimentación efectiva cumple tres requisitos: ser oportuna (idealmente dentro de las primeras horas), específica (describir conductas observables en lugar de juzgar personalidad) y limitada (enfocarse en una o dos mejoras accionables). Decir 'tienes que ser más seguro al disecar' genera ansiedad estéril; decir 'mantén tracción constante con la mano izquierda antes de cortar' orienta directamente la práctica.",
                            "La estructura Ask-Tell-Ask fomenta metacognición y compromiso: primero preguntas al residente cómo percibió su desempeño en el pase de visita o procedimiento; después compartes observaciones concretas equilibrando fortalezas y brechas; finalmente le pides resumir qué cambiará en su próximo caso. Este diálogo bilateral evita monólogos punitivos y revela malentendidos anatómicos ocultos.",
                            "El ambiente psicológicamente seguro es un requisito clínico, no un lujo: residentes humillados o intimidados esconden dudas diagnósticas, temen avisar cambios en signos vitales y ocultan errores menores hasta que escalan a eventos adversos graves. Corregir con firmeza, respeto profesional y calma ante crisis modela la conducta ética que ellos replicarán cuando sean R3.",
                            "La enseñanza diaria fuera del quirófano tiene igual peso formativo. Al pie de la cama, en curaciones de heridas, colocación de sondas o discusiones nocturnas de guardia, el R3 guía a R1 e internos mediante preguntas escalonadas de razonamiento clínico (qué esperas encontrar, qué cambiaría tu conducta) en lugar de resolver todo mecánicamente por prisa asistencial.",
                        ],
                    },
                    {
                        "titulo": "Detección de rezago técnico y remediación estructurada",
                        "rotulos": [
                            "Diagnóstico del rezago",
                            "Descartar burnout o estrés",
                            "Plan de remediación",
                            "Reevaluación documentada",
                        ],
                        "puntos": [
                            "Algunos residentes tardan más en alcanzar hitos psicomotores o juicio clínico esperado; detectarlo tempranamente en R1 o R2 evita graduar especialistas inseguros o frustrados. Conviene clasificar con precisión el origen de la brecha: déficit cognitivo anatómico, dificultad psicomotora bimanual, problemas de comunicación/trabajo en equipo, organización asistencial o falta de preparación previa al quirófano.",
                            "Antes de etiquetar un bajo rendimiento como falta de interés o capacidad, el tutor debe explorar factores humanos subyacentes: agotamiento crónico, privación extrema de sueño, ansiedad escénica, problemas familiares o salud mental. Canalizar oportunamente a apoyo psicológico o bienestar médico resuelve en múltiples ocasiones bloqueos que aparentaban incapacidad técnica.",
                            "El plan de remediación estructurada se construye de manera transparente junto con la jefatura de enseñanza y el propio residente. Incluye diagnóstico objetivo de la brecha, calendario protegido en laboratorio de simulación con práctica deliberada supervisada, lecturas focalizadas, reducción temporal de casos de alta complejidad para asegurar progreso gradual y asignación de un mentor consistente.",
                            "Toda remediación exige seguimiento documentado con metas observables, fechas de corte y evaluación con escalas objetivas (OSATS, GOALS o Zwisch) realizadas idealmente por más de un evaluador para evitar sesgos personales. Cuando el residente alcanza el estándar, se reincorpora progresivamente con confianza; si persiste rezago severo pese a apoyo íntegro, la institución toma decisiones formales protegiendo siempre al paciente.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparación de escalas objetivas en educación quirúrgica",
                    "columnas": ["Escala", "Ámbito principal", "Qué mide exactamente"],
                    "filas": [
                        ["OSATS", "Cirugía general / abierta", "Lista de pasos + escala global técnica"],
                        ["GOALS", "Cirugía laparoscópica", "Profundidad, bimanual, tejido, autonomía"],
                        ["GEARS", "Cirugía robótica", "Incluye fuerza y control de cámara/consola"],
                        ["Zwisch", "Autonomía en quirófano", "4 niveles de supervisión intraoperatoria"],
                        ["Modelo BID", "Estructura de enseñanza", "Briefing, guía intraop y debriefing"],
                    ],
                },
                "banderas_rojas": [
                    "Permitir que un R1 inicie suturas o disecciones de alto riesgo en pacientes reales sin dominio previo en simulador de laboratorio.",
                    "Usar la intimidación o humillación pública como método de enseñanza, inhibiendo que el residente reporte dudas o sangrados precoces.",
                    "Omitir el briefing y el debriefing y limitar la evaluación a frases vagas como 'estuvo bien' o 'échale más ganas'.",
                    "Permitir que el aprendiz continúe operando tras dos intentos fallidos en un plano delicado o sin visualizar la punta del instrumento activo.",
                    "Postergar la detección de rezago técnico grave hasta R4 sin un plan formal documentado de remediación en simulación.",
                ],
                "perlas": [
                    "La práctica deliberada en sesiones distribuidas de 30–45 minutos retiene la habilidad laparoscópica mucho mejor que un taller masivo único.",
                    "En sutura intracorpórea, un hilo de 10–12 cm y carga de aguja perpendicular en su tercio posterior resuelven la mayoría de los enredos iniciales.",
                    "La escala GOALS califica cinco dominios (profundidad, bimanualidad, eficiencia, respeto tisular y autonomía) ideales para seguir progreso laparoscópico.",
                    "Los cuatro niveles de autonomía Zwisch son: Mostrar y explicar, Ayuda activa, Ayuda pasiva y Solo supervisión.",
                    "El modelo BID toma menos de cinco minutos adicionales por cirugía pero multiplica la transferencia real de aprendizaje y la seguridad.",
                    "Un rezago técnico identificado a tiempo en R1–R2 suele revertirse con remediación objetiva, práctica deliberada supervisada y descarte de agotamiento.",
                ],
            },
            "guion": {
                "entrada": "En este cuarto tema cambiamos el sombrero de aprendiz por el de formador: como residente de tercer año te toca enseñar laparoscopía, supervisar en quirófano y acompañar a los residentes menores. Veremos cómo hacerlo con herramientas pedagógicas validadas que protegen tanto al alumno como al paciente.",
                "puentes": [
                    "Iniciemos con los pilares de la simulación quirúrgica: fidelidad adecuada al objetivo, práctica deliberada, aprendizaje por dominio y sesiones distribuidas.",
                    "Revisemos luego los fundamentos técnicos de laparoscopía avanzada: triangulación, efecto fulcro, cámara de treinta grados y pasos exactos de sutura intracorpórea.",
                    "Conozcamos las cuatro escalas objetivas clave para evaluar desempeño y autonomía: O S A T S, GOALS, GEARS y la escala Zwisch.",
                    "Entremos al quirófano para aplicar el modelo B I D: briefing breve, microinstrucciones intraoperatorias seguras y debriefing inmediato sin humillación.",
                    "Analicemos cómo dar retroalimentación observable y constructiva con la técnica preguntar, decir y preguntar tanto en sala como al pie de cama.",
                    "Cerraremos con la detección temprana de rezago técnico, exploración de factores humanos y diseño de planes formales de remediación documentada.",
                ],
                "cierre": "Enseñar bien multiplica tu impacto quirúrgico: cada residente menor al que formas con rigor, respeto y seguridad llevará esos estándares a cientos de pacientes futuros a lo largo de su carrera.",
            },
            "tarjetas": [
                card(1, "¿Qué diferencia la práctica deliberada de la simple repetición mecánica en un simulador quirúrgico?", "La práctica deliberada combina meta específica desafiante, atención plena, retroalimentación correctiva inmediata y repetición orientada hasta erradicar el error."),
                card(2, "¿Por qué las sesiones breves distribuidas (30–45 min) superan a los talleres maratónicos de un solo día en laparoscopía?", "Porque favorecen la consolidación motora, reducen fatiga cognitiva y logran mejor retención y transferencia al quirófano."),
                card(3, "¿Qué cinco tareas clásicas evalúa el módulo manual de Fundamentals of Laparoscopic Surgery (FLS) de SAGES?", "Transferencia ambidiestra de objetos, corte de precisión, colocación de asa preanudada, sutura extracorpórea y sutura con anudado intracorpóreo."),
                card(4, "¿Qué longitud de hilo y ángulo de carga facilitan la sutura intracorpórea laparoscópica con aguja curva?", "Longitud aproximada de 10–12 cm (dejando cabo corto de 2–3 cm) y aguja cargada perpendicular (90°) al eje del portaagujas en su tercio posterior."),
                card(5, "¿Qué geometría de trócares evita bloqueos y fatiga en laparoscopía avanzada?", "Triangulación de 60 a 90 grados entre los instrumentos de trabajo con la óptica centrada entre ambos y hombros relajados."),
                card(6, "¿Qué dos componentes conforman la escala OSATS para evaluar habilidades quirúrgicas generales?", "Una lista de verificación de pasos específicos del procedimiento y una escala global de calificación técnica (respeto tisular, flujo, economía, instrumental)."),
                card(7, "¿Qué cinco dominios evalúa la escala GOALS específicamente en cirugía laparoscópica?", "Percepción de profundidad, destreza bimanual, eficiencia, manejo de tejidos y grado de autonomía."),
                card(8, "¿Qué añade la escala GEARS al evaluar cirugía robótica frente a GOALS?", "Evalúa específicamente sensibilidad de fuerza y control de cámara y ergonomía desde la consola robótica."),
                card(9, "¿Cuáles son los cuatro niveles progresivos de autonomía intraoperatoria en la escala Zwisch?", "1) Mostrar y explicar (Show and Tell), 2) Ayuda activa, 3) Ayuda pasiva y 4) Solo supervisión."),
                card(10, "¿Qué significan las siglas del modelo docente quirúrgico BID (Roberts et al., 2009)?", "Briefing (metas previas), Intraoperative Teaching (guía concisa durante la cirugía) y Debriefing (reflexión y retroalimentación inmediata al cerrar)."),
                card(11, "¿Cómo opera la técnica Ask-Tell-Ask para ofrecer retroalimentación constructiva a un residente menor?", "Preguntas primero su autoevaluación, después entregas observaciones específicas basadas en conductas observables y finalmente pides su meta concreta para el siguiente caso."),
                card(12, "¿Qué elementos esenciales integran un plan ético de remediación para un residente con rezago técnico?", "Diagnóstico de la brecha (explorando también burnout o estrés), metas medibles, práctica deliberada en simulador con mentor y reevaluación objetiva documentada."),
            ],
            "preguntas": [
                preg(1, "Coordinas el taller semanal de laparoscopía para los nuevos R1. Dispones de dos opciones: un curso único de 8 horas continuas al año o sesiones de 40 minutos dos veces por semana durante dos meses con retroalimentación directa. ¿Cuál diseño respalda la evidencia?", [
                    ("El curso intensivo anual de 8 horas porque permite cansar al grupo y memorizar todo rápido", False, "La práctica masiva induce fatiga y produce peor retención motora a mediano plazo."),
                    ("Las sesiones breves distribuidas con práctica deliberada y retroalimentación inmediata", True, "La práctica distribuida más práctica deliberada consolida la memoria psicomotora y mejora la transferencia real al quirófano."),
                    ("Dejarlos practicar solos sin tutor durante 8 horas para fomentar independencia total", False, "Repetir sin retroalimentación consolida hábitos deficientes difíciles de corregir después."),
                    ("Reemplazar completamente las cajas entrenadoras por clases teóricas en diapositivas", False, "La habilidad psicomotora bimanual no se adquiere únicamente mediante exposiciones teóricas."),
                ]),
                preg(2, "Durante un entrenamiento de sutura intracorpórea en caja, un R2 logra introducir la aguja pero el hilo largo obstruye la pantalla y pierde la punta curva cada vez que intenta el nudo. ¿Qué ajuste corrige directamente el problema?", [
                    ("Aumentar la longitud del hilo a 40 cm para tener margen sobrado de maniobra", False, "Un hilo más largo empeora drásticamente los enredos fuera del campo visual bidimensional."),
                    ("Cambiar la óptica de 30 grados por un bisturí ultrasónico", False, "El bisturí ultrasónico no resuelve la técnica geométrica de anudado intracorpóreo."),
                    ("Acortar la sutura a 10–12 cm, dejar un cabo distal corto y mantener siempre ambas puntas dentro del campo visual", True, "Controlar longitud del hilo y visibilidad de instrumentos elimina enredos y facilita lazadas en forma de C."),
                    ("Sujetar la aguja curva exclusivamente por su punta afilada con la mano dominante", False, "Tomar la punta daña el filo y altera el arco natural de penetración tisular."),
                ]),
                preg(3, "Una residente de primer año opera una apendicectomía laparoscópica sencilla donde realiza casi todo el procedimiento con orientación puntual mínima sobre la tracción del mesoapéndice, sin necesidad de que el adjunto tome el instrumental. Según la escala Zwisch, ¿en qué nivel operó?", [
                    ("Ayuda pasiva (Passive Help)", True, "En ayuda pasiva el residente lidera la disección y recibe solo orientación ocasional menor o exposición asistida sin guía paso a paso."),
                    ("Mostrar y explicar (Show and Tell)", False, "En este nivel el supervisor ejecuta la cirugía y el aprendiz principalmente observa y asiste."),
                    ("Ayuda activa (Active Help)", False, "En ayuda activa el supervisor dirige continuamente el paso a paso y guía la mano con instrucciones constantes."),
                    ("Solo supervisión (Supervision Only)", False, "Supervision Only implica ejecución plenamente independiente lista para egreso sin requerir guía técnica."),
                ]),
                preg(4, "¿Qué escala evaluativa resulta más apropiada para calificar específicamente destrezas en una cirugía robótica incluyendo sensibilidad de fuerza y control de consola?", [
                    ("OSATS exclusiva de nudos abiertos", False, "OSATS evalúa cirugía general/abierta y no contempla ergonomía de consola robótica."),
                    ("Escala de Glasgow-Blatchford", False, "Es una escala clínica de hemorragia digestiva alta, ajena a evaluación técnica quirúrgica."),
                    ("Clasificación de Clavien-Dindo", False, "Clavien-Dindo gradúa complicaciones posoperatorias del paciente, no destrezas técnicas del operador."),
                    ("GEARS (Global Evaluative Assessment of Robotic Skills)", True, "GEARS fue validada específicamente para plataformas robóticas incorporando dominios de fuerza y control de cámara/consola."),
                ]),
                preg(5, "Vas a supervisar a un R1 en su primera colecistectomía laparoscópica. ¿Cuál intervención resume correctamente la fase de Briefing del modelo BID antes de iniciar?", [
                    ("Guardar silencio total y solo señalar los errores una semana después en sesión mensual", False, "Omitir metas previas y diferir la retroalimentación desperdicia el aprendizaje del caso."),
                    ("Definir en uno o dos minutos los pasos clave, verificar preparación anatómica y pactar una meta concreta (p. ej. exposición de la visión crítica)", True, "Un briefing focalizado orienta atención, alinea expectativas y previene saturación cognitiva durante la disección."),
                    ("Interrogar duramente al residente frente al paciente despierto sobre datos raros", False, "Genera ansiedad e intimidación innecesaria, rompiendo la seguridad psicológica."),
                    ("Decirle que opere todo sin pedir ayuda para demostrar carácter quirúrgico", False, "Peligroso para el paciente e incongruente con la supervisión graduada."),
                ]),
                preg(6, "Tras terminar una reparación de hernia inguinal con un R2, necesitas darle retroalimentación constructiva sobre una disección nerviosa imprecisa. ¿Cuál comentario cumple los estándares docentes modernos?", [
                    ("Eres demasiado torpe para la cirugía abierta; deberías reconsiderar tu especialidad", False, "Juicio personal hiriente y destructivo que no enseña técnica ni ofrece ruta de mejora."),
                    ("Todo salió bastante bien, sigue echándole muchas ganas en las guardias", False, "Comentario vago que oculta la brecha técnica real y no permite mejorar en el siguiente caso."),
                    ("Identificar el acierto en la apertura del plano, señalar que faltó identificar el nervio ilioinguinal antes de incidir y pactar repasarlo juntos antes del próximo caso", True, "Retroalimentación oportuna, respetuosa, específica en conductas observables y orientada a la mejora práctica."),
                    ("No hables durante las próximas tres cirugías y deja que otro compañero entre siempre", False, "Exclusión punitiva sin remediación ni retroalimentación accionable."),
                ]),
                preg(7, "En pleno tiempo quirúrgico de una laparotomía, un R2 muestra pérdida de orientación en el retroperitoneo y tras dos intentos infructuosos provoca sangrado venoso persistente. ¿Cuál es la acción prioritaria del supervisor?", [
                    ("Retomar serenamente el control del plano, cohibir el sangrado explicando la anatomía relevante y realizar debriefing constructivo al concluir", True, "La seguridad del paciente siempre prevalece; retomar con calma preserva hemostasia y mantiene valor educativo."),
                    ("Dejarlo seguir intentando indefinidamente hasta que aprenda bajo presión", False, "Expone al paciente a hemorragia grave y viola el deber ético de no maleficencia."),
                    ("Salir del quirófano molesto dejando al R2 solo con el interno", False, "Abandono grave de supervisión médica con responsabilidad ética y legal."),
                    ("Gritar frente al equipo de enfermería sin ayudar a controlar el vaso", False, "Deteriora la comunicación de crisis en quirófano y empeora el riesgo del evento adverso."),
                ]),
                preg(8, "Detectas que un R1 de primer semestre muestra rezago consistente en nudos, coordinación bimanual y manejo de estrés tras guardias continuas. ¿Cuál estrategia corresponde aplicar?", [
                    ("Reprobarlo inmediatamente sin investigar causas ni ofrecer apoyo en simulación", False, "Ignora factores reversibles como agotamiento y omite el deber formativo institucional."),
                    ("Ocultar el problema en sus evaluaciones para evitar trámites con jefatura de enseñanza", False, "Graduar o promover sin corregir brechas compromete la seguridad de futuros pacientes."),
                    ("Explorar factores humanos/burnout, estructurar un plan formal de remediación con práctica deliberada en simulador, mentoría y reevaluación objetiva (OSATS/GOALS)", True, "Combina justicia pedagógica, bienestar del residente y rigor en seguridad clínica con seguimiento documentado."),
                    ("Asignarlo exclusivamente a tareas administrativas todo el año sin práctica alguna", False, "Aislarlo del aprendizaje técnico agrava el rezago en lugar de resolverlo."),
                ]),
            ],
            "caso": {
                "titulo": "Supervisión segura y remediación en laparoscopía R3",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Es martes por la mañana y tienes asignada una colecistectomía laparoscópica electiva con un R1 que aún muestra inseguridad bimanual en caja entrenadora. Antes de iniciar el caso, ¿qué haces?",
                        "opciones": [
                            {"t": "Entrar directo a quirófano sin hablar y decidir improvisadamente cuánto operará", "ok": False, "ir": "n1", "fb": "Sin briefing previo aumenta la ansiedad, se pierde foco docente y crece el riesgo de errores de coordinación."},
                            {"t": "Realizar un briefing de dos minutos (modelo BID) revisando anatomía, pactando que él coloque trócares y asista cámara de 30° y acordando criterios claros de toma de control", "ok": True, "ir": "n2", "fb": "Excelente liderazgo: ajustas el nivel Zwisch al desempeño real del aprendiz y proteges desde el inicio al paciente."},
                            {"t": "Prometerle que él hará toda la disección del triángulo de Calot aunque no domine la triangulación", "ok": False, "ir": "n1", "fb": "Imprudente: traslada la curva inicial de alto riesgo biliar directamente sobre el paciente."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante la cirugía notas que el R1 rota accidentalmente el horizonte de la cámara de 30° y se siente frustrado; además, al realizar una sutura previa en taller mostró dificultad recurrente con el cabo largo. ¿Cuál es tu manejo intraoperatorio y de debriefing?",
                        "opciones": [
                            {"t": "Dar una microinstrucción tranquila ('nivela el botón superior del cabezal'), completar la cirugía segura y hacer debriefing inmediato con Ask-Tell-Ask al salir", "ok": True, "ir": "n3", "fb": "Perfecto equilibrio entre calma intraoperatoria, seguridad quirúrgica y retroalimentación oportuna."},
                            {"t": "Regañarlo en voz alta durante cinco minutos mientras el neumoperitoneo está activo", "ok": False, "ir": "n2", "fb": "Daña la seguridad psicológica del equipo, prolonga tiempo anestésico y bloquea el aprendizaje."},
                            {"t": "Ignorar el error y calificarlo con 5/5 en GOALS para evitar confrontación", "ok": False, "ir": "n2", "fb": "Falsear la evaluación impide detectar brechas y pone en peligro a pacientes futuros."},
                        ],
                    },
                    "n3": {
                        "texto": "Un mes después el R1 sigue por debajo del estándar esperado en GOALS pese a consejos informales y notas que luce fatigado e irritable por estrés familiar. ¿Cuál es la intervención adecuada?",
                        "opciones": [
                            {"t": "Suspenderle toda entrada a quirófano sin explicaciones ni plan de mejora", "ok": False, "ir": "n3", "fb": "Punitivo e improductivo: no diagnostica ni resuelve la causa real del rezago."},
                            {"t": "Coordinar con jefatura de enseñanza una conversación privada explorando agotamiento/apoyo psicológico y establecer remediación documentada con metas en simulador y reevaluación GOALS", "ok": True, "ir": "fin", "fb": "Gestión ejemplar de un R3 líder: combinas empatía humana, protección del paciente y evaluación objetiva trazable."},
                            {"t": "Esperar hasta el cuarto año para ver si el rezago desaparece espontáneamente", "ok": False, "ir": "n3", "fb": "Demorar la remediación consolida errores graves y perjudica tanto al residente como al hospital."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste simulación por competencias, modelo BID, escalas GOALS/Zwisch, retroalimentación respetuosa y remediación estructurada.",
                    },
                },
            },
            "guias": [
                {"nombre": "SAGES — Fundamentals of Laparoscopic Surgery (FLS) Program", "anio": 2024, "url": "https://www.sages.org/"},
                {"nombre": "Zwisch Scale — Reliability, Validity and Feasibility (George et al., J Surg Educ)", "anio": 2014, "url": "https://doi.org/10.1016/j.jsurg.2014.06.018"},
                {"nombre": "GOALS — Global Operative Assessment of Laparoscopic Skills (Vassiliou et al.)", "anio": 2005, "url": "https://doi.org/10.1016/j.amjsurg.2005.04.004"},
                {"nombre": "OSATS — Objective Structured Assessment of Technical Skills (Martin et al.)", "anio": 1997, "url": "https://doi.org/10.1046/j.1365-2168.1997.02502.x"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b7-bioetica-alto-riesgo-futilidad",
            "numero": 5,
            "anio": "R3",
            "bloque": 7,
            "titulo": "Bioética en cirugía de alto riesgo",
            "subtitulo": "Principios bioéticos aplicados, futilidad cuantitativa y cualitativa en urgencia, Best Case/Worst Case, protocolo SPIKES, Ley General de Salud y cuidados paliativos",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Deliberación bioética en cirugía de alto riesgo: futilidad, narrativa Best Case/Worst Case, protocolo SPIKES y marco legal mexicano (LGS art. 166 Bis)",
            "preguntaInicial": "A las tres de la mañana encuentras en laparotomía exploradora a un paciente de 84 años con fragilidad severa, choque refractario y necrosis isquémica total desde el ligamento de Treitz hasta el recto: ¿cómo diferencias futilidad cuantitativa de cualitativa, qué marco legal mexicano respalda adecuar el esfuerzo quirúrgico y cómo comunicas la noticia a su familia mediante SPIKES y cuidados de confort sin abandono?",
            "resumen": {
                "intro": "Saber operar técnicamente una catástrofe abdominal no implica que siempre deba hacerse. En cirugía de alto riesgo y urgencias críticas el mayor desafío del residente de tercer año es discernir cuándo una intervención agresiva prolonga dignamente la vida y cuándo solo añade sufrimiento y obstinación terapéutica. Dominar los principios bioéticos, el concepto de futilidad, la comunicación estructurada con familias en crisis y la normativa mexicana de cuidados paliativos distingue al cirujano prudente y humano.",
                "secciones": [
                    {
                        "titulo": "Principios bioéticos ante el paciente quirúrgico crítico y frágil",
                        "rotulos": [
                            "Autonomía y valores",
                            "Beneficencia realista",
                            "No maleficencia activa",
                            "Justicia distributiva",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b7-svg-bioetica-alto-riesgo",
                            "Mapa bioético en cirugía de alto riesgo: principios, futilidad, Best Case/Worst Case, SPIKES y marco legal mexicano.",
                        ),
                        "puntos": [
                            "La autonomía exige respetar las decisiones informadas y voluntarias del paciente competente conforme a su propio proyecto de vida, incluso cuando rechaza una cirugía de alto riesgo que el equipo recomienda. En el contexto crítico con sedación o delirium, proteger la autonomía significa reconstruir fielmente sus deseos previos mediante voluntad anticipada o la voz del representante que actúe en su beneficio.",
                            "La beneficencia obliga a proponer tratamientos que tengan probabilidad razonable de restaurar salud o al menos calidad de vida aceptable para la persona. No se confunde con paternalismo ni con el imperativo tecnológico de intervenir simplemente porque existe un quirófano disponible; el beneficio real se mide en supervivencia funcional, independencia y alivio del sufrimiento, nunca en parámetros bioquímicos aislados.",
                            "La no maleficencia recuerda el compromiso de no infligir daño desproporcionado cuando la reserva fisiológica está agotada. En adultos mayores con fragilidad avanzada, demencia severa o choque refractario, una laparotomía prolongada, intubación crónica, accesos invasivos y dolor posoperatorio pueden representar un daño grave sin posibilidad tangible de recuperación hacia fuera de la terapia intensiva.",
                            "La justicia distributiva cobra relieve particular en hospitales públicos donde las camas de terapia intensiva, turnos de quirófano y hemoderivados son recursos finitos. Aunque cada enfermo merece respeto y alivio digno, destinar soporte extraordinario fútil a un proceso irreversible desplaza indirectamente atención vital a otros pacientes con alta probabilidad de rescate clínico.",
                        ],
                    },
                    {
                        "titulo": "Adecuación del esfuerzo y futilidad en cirugía de urgencia",
                        "rotulos": [
                            "Futilidad cuantitativa",
                            "Futilidad cualitativa",
                            "Escenarios de urgencia",
                            "Ortotanasia vs. eutanasia",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-bioetica-futilidad-dilemas",
                            "Deliberación ética frente a futilidad fisiológica, adecuación del esfuerzo terapéutico y decisiones al final de la vida.",
                        ),
                        "puntos": [
                            "La futilidad cuantitativa ocurre cuando la evidencia científica y la fisiología demuestran una probabilidad extremadamente baja o nula de alcanzar el objetivo fisiológico pretendido —por ejemplo, lograr supervivencia mediante cirugía pese a falla multiorgánica irreversible o necrosis intestinal incompatible con la vida—. El médico no está obligado ética ni legalmente a ejecutar una intervención fisiológicamente inútil.",
                            "La futilidad cualitativa, más compleja y sujeta a deliberación, describe procedimientos que quizá mantengan latido cardiaco o presión arterial pero incapaces de devolver una vida con calidad mínima aceptable para los valores del paciente —como dependencia permanente de ventilador o nutrición parenteral exclusiva tras resección masiva en un anciano frágil—. Aquí el diálogo con la familia es indispensable.",
                            "En cirugía de urgencia surgen escenarios emblemáticos: isquemia mesentérica total irrecuperable hallada al abrir el abdomen, perforación visceral en paciente oncológico terminal en choque séptico refractario u obstrucción maligna multinivel por carcinomatosis difusa. En tales casos cerrar sin resecciones mutilantes y priorizar control de dolor, ansiólisis y compañía familiar constituye una decisión quirúrgica madura.",
                            "Adecuar el esfuerzo terapéutico (evitar o retirar medidas extraordinarias desproporcionadas) busca permitir una muerte natural digna con control sintomático pleno, concepto conocido como ortotanasia. Se opone frontalmente tanto a la obstinación o encarnizamiento terapéutico —prolongar artificialmente la agonía— como a la eutanasia activa, que permanece prohibida por la legislación sanitaria y penal mexicana.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una laparotomía exploradora en una mujer de 82 años con fibrilación auricular y choque refractario encuentras necrosis franca continua desde 20 cm distales al ligamento de Treitz hasta el colon descendente. ¿Qué clase de futilidad representa resecar todo el intestino y cuál es tu conducta?",
                            "respuesta": "Representa futilidad cuantitativa y cualitativa: la supervivencia funcional es prácticamente nula y resecar no ofrece recuperación viable. Corresponde no realizar resecciones fútiles, cerrar la pared abdominal, iniciar soporte de confort agresivo y comunicar honestamente el hallazgo a la familia usando SPIKES.",
                        },
                    },
                    {
                        "titulo": "Decisiones compartidas y herramienta Best Case / Worst Case",
                        "rotulos": [
                            "Límite de cifras abstractas",
                            "Tres escenarios narrativos",
                            "Apoyo gráfico sencillo",
                            "Alinear con valores",
                        ],
                        "puntos": [
                            "Decir a una familia angustiada que una cirugía tiene '60 % de mortalidad y 40 % de complicaciones' casi nunca permite imaginar qué significa vivir los siguientes meses. La herramienta Best Case / Worst Case desarrollada por Schwarze sustituye estadísticas frías por narrativas comprensibles que ayudan a pacientes y cuidadores a visualizar trayectorias funcionales concretas antes de elegir.",
                            "Para cada opción razonable —típicamente cirugía mayor de alto riesgo frente a manejo no operatorio o cuidados de confort— el cirujano describe tres caminos claros: el mejor escenario realista (no una curación mágica, sino recuperar quizá parte de su independencia tras semanas de hospital), el peor escenario (fallecimiento tras sufrimiento invasivo en terapia intensiva) y el escenario más probable basado en fragilidad y comorbilidad.",
                            "Apoyar la explicación con un esquema simple dibujado a mano en una hoja —dos líneas verticales comparando cirugía frente a confort, marcando un asterisco para el mejor caso, un cuadrado para el peor y un óvalo para lo más probable— facilita que la familia retenga información bajo estrés agudo y pueda compartirla luego con otros parientes sin distorsiones.",
                            "El paso final de la conversación consiste en guardar silencio y preguntar abiertamente qué es más importante para el paciente: intentar cualquier posibilidad de ganar tiempo aceptando internamiento prolongado y secuelas, o priorizar comodidad, lucidez y estar rodeado de sus seres queridos sin tubos ni máquinas. Así la recomendación final se alinea genuinamente con sus valores.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 79 años con insuficiencia cardiaca avanzada y neumopatía dependiente de oxígeno sufre perforación colónica estable inicialmente. La familia pregunta si 'tiene alguna esperanza si lo operan'. ¿Cómo respondes aplicando Best Case / Worst Case?",
                            "respuesta": "Evitas promesas absolutas o cifras frías y dibujas dos rutas (cirugía frente a cuidados de confort). En cirugía describes mejor caso (sobrevivir con colostomía y rehabilitación larga en casa), peor caso (morir conectado a ventilador en terapia tras semanas difíciles) y lo más probable (recuperación muy incierta con pérdida severa de independencia), contrastando luego con el enfoque de confort.",
                        },
                    },
                    {
                        "titulo": "Comunicación de malas noticias en crisis: protocolo SPIKES",
                        "rotulos": [
                            "Setting y Perception",
                            "Invitation y Knowledge",
                            "Emotions y silencio",
                            "Strategy y Summary",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-calidad-valor-bioetica",
                            "Comunicación empática de alto valor, deliberación ética centrada en la persona y acompañamiento digno en decisiones críticas.",
                        ),
                        "puntos": [
                            "El protocolo SPIKES (Baile et al., 2000) ordena conversaciones difíciles bajo seis pasos que reducen trauma emocional y conflictos médicos. Setting asegura un espacio privado, sin interrupciones ni teléfonos, sentado a la altura de la familia e incluyendo a las personas clave. Perception explora primero qué entienden ellos de la gravedad actual antes de soltar datos nuevos.",
                            "Invitation pregunta cuánta información desean escuchar en ese momento y en qué nivel de detalle. Knowledge entrega la noticia clara y directa precedida de una breve frase de advertencia ('lamento darles una noticia muy difícil'), empleando español sencillo sin eufemismos confusos como 'se complicó tantito' ni tecnicismos como 'falla multiorgánica refractaria' sin explicarlos.",
                            "Emotions es el corazón humano de la entrevista y exige responder con empatía genuina al llanto, enojo o negación ('entiendo que esto es devastador y completamente inesperado'). Guardar silencio terapéutico durante algunos segundos permite procesar el impacto; llenar el silencio con más datos fisiológicos o justificarse a la defensiva rompe la confianza con la familia.",
                            "Strategy y Summary sintetizan un plan inmediato y concreto antes de despedirse: qué ocurrirá en las próximas horas, quién vigilará dolor y disnea, en qué momento podrán pasar a ver al paciente y cuándo volverán a reunirse. Dejar siempre canales claros de acompañamiento reduce el miedo a la soledad y previene quejas injustas nacidas de la desinformación.",
                        ],
                    },
                    {
                        "titulo": "Marco legal mexicano, voluntad anticipada y consentimiento",
                        "rotulos": [
                            "LGS artículo 166 Bis",
                            "NOM-004 y expediente",
                            "Consentimiento subrogado",
                            "Voluntad anticipada",
                        ],
                        "puntos": [
                            "En México, el Título Octavo Bis de la Ley General de Salud (artículo 166 Bis y subsecuentes) reconoce los derechos de los enfermos en situación terminal —padecimiento irreversible, progresivo e incurable con pronóstico menor a seis meses—, garantizando acceso a cuidados paliativos, tratamiento efectivo del dolor, trato digno y derecho a aceptar o rechazar medios extraordinarios que prolonguen artificialmente la agonía.",
                            "La NOM-004-SSA3-2012 integra los cuidados paliativos como parte formal de la hospitalización y exige documentar íntegramente en el expediente clínico la evaluación pronóstica, las juntas con la familia, la adecuación del esfuerzo terapéutico acordada y las cartas de consentimiento informado correspondientes. Un registro claro protege éticamente al paciente y respalda jurídicamente el uso proporcional de opioides.",
                            "El consentimiento informado válido requiere capacidad de decisión, información comprensible sobre riesgos, beneficios y alternativas, y voluntariedad sin coerción. Cuando el paciente está sedado, en choque o incapacitado, decide el representante legal o familiar subrogado autorizado buscando reproducir lo que el paciente habría deseado; en urgencia vital inmediata sin acompañantes, se actúa bajo el principio de beneficencia salvo directriz previa conocida.",
                            "Las directrices o documentos de voluntad anticipada —regulados mediante leyes estatales aplicables y compatibles con la Ley General de Salud— permiten a cualquier adulto manifestar con antelación su rechazo a tratamientos obstinados. Cuando existen y son verificables, el equipo quirúrgico debe respetarlos plenamente, resguardando copia en el expediente y consultando al comité hospitalario de bioética ante conflictos familiares irresolubles.",
                        ],
                    },
                    {
                        "titulo": "Transición a cuidados paliativos y apoyo sin abandono",
                        "rotulos": [
                            "Nunca es abandono",
                            "Control de síntomas",
                            "Soporte al equipo",
                            "Duelo y dignidad",
                        ],
                        "puntos": [
                            "El error comunicativo más doloroso es decir a una familia 'ya no hay nada más que hacer'. Al retirar soporte invasivo desproporcionado o decidir no reoperar, el equipo médico no abandona al enfermo: cambia activamente la meta terapéutica hacia comodidad máxima, presencia afectiva y dignidad durante el cierre de la vida. La transición se acompaña idealmente del servicio interconsultante de cuidados paliativos.",
                            "El cuidado paliativo de calidad es técnicamente activo e inmediato: titulación oportuna de opioides intravenosos para dolor y disnea, anticolinérgicos para estertores, antieméticos y haloperidol en delirium agitado, suspensión de tomas de laboratorio innecesarias y monitoreo agresivo que solo alarma la habitación, además de flexibilizar visitas familiares y respeto a rituales espirituales o culturales significativos.",
                            "En casos seleccionados con agonía prolongada y sufrimiento refractario intratable, la sedación paliativa proporcional busca aliviar el síntoma insoportable reduciendo el nivel de conciencia según respuesta clínica, bajo consentimiento informado y nota detallada en el expediente. A diferencia de la eutanasia, su intención terapéutica es estrictamente mitigar sufrimiento sin acelerar intencionalmente la muerte.",
                            "Tomar decisiones de vida o muerte repetidamente en guardias nocturnas genera desgaste moral y fatiga por compasión en residentes y enfermería. Realizar breves reuniones de cierre tras fallecimientos difíciles, reconocer las emociones del equipo sin estigma y apoyarse en los comités de bioética hospitalarios protege la integridad humana del cirujano a lo largo de toda su formación.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Referencia rápida de bioética y comunicación quirúrgica",
                    "columnas": ["Herramienta / Concepto", "Propósito clave", "Error a evitar"],
                    "filas": [
                        ["Futilidad cuantitativa", "Nula probabilidad fisiológica de éxito", "Operar solo por 'hacer algo'"],
                        ["Best Case / Worst Case", "Narrativas visuales cirugía vs. confort", "Dar solo porcentajes fríos aislados"],
                        ["Protocolo SPIKES", "Comunicar malas noticias con empatía", "Llenar silencios con jerga médica"],
                        ["LGS Art. 166 Bis", "Ortotanasia y cuidados paliativos", "Confundir paliación con eutanasia"],
                        ["Transición paliativa", "Control activo de dolor y dignidad", "Decir 'ya no hay nada que hacer'"],
                    ],
                },
                "banderas_rojas": [
                    "Ejecutar resecciones mutilantes en isquemia mesentérica total irrecuperable o choque terminal refractario por temor a conversar sobre límites.",
                    "Dar malas noticias de pie en el pasillo usando eufemismos confusos o llenando el silencio emocional con estadísticas técnicas frías.",
                    "Decir a la familia 'ya no hay nada que hacer' al adecuar el esfuerzo quirúrgico, generando sensación de abandono médico.",
                    "Ignorar una directriz de voluntad anticipada válida o imponer una cirugía rechazada por un adulto plenamente competente.",
                    "Omitir en el expediente clínico (NOM-004) el sustento pronóstico, los acuerdos de limitación del esfuerzo y el consentimiento paliativo.",
                ],
                "perlas": [
                    "La futilidad cuantitativa evalúa la nula probabilidad fisiológica de sobrevivir; la cualitativa valora si el resultado ofrece calidad de vida aceptable.",
                    "La herramienta Best Case / Worst Case transforma porcentajes abstractos en trayectorias funcionales comparables entre cirugía y cuidados de confort.",
                    "En el protocolo SPIKES, el silencio terapéutico y la validación emocional son tan indispensables como la claridad médica del diagnóstico.",
                    "En México, la Ley General de Salud (art. 166 Bis) protege la ortotanasia y prohíbe tanto la obstinación terapéutica como la eutanasia activa.",
                    "Adecuar el esfuerzo terapéutico intensifica el cuidado humano: retira máquinas sin utilidad pero redobla analgesia, confort y presencia.",
                    "La sedación paliativa proporcional difiere de la eutanasia porque busca aliviar sufrimiento refractario, no provocar intencionalmente la muerte.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque siete de Cirugía General R tres con el tema que define la madurez ética del cirujano: tomar decisiones en cirugía de alto riesgo cuando las posibilidades de recuperación son mínimas. Hablaremos de futilidad, narrativas compartidas, comunicación en crisis y marco legal mexicano.",
                "puentes": [
                    "Empecemos aplicando los cuatro principios bioéticos clásicos —autonomía, beneficencia, no maleficencia y justicia— al paciente quirúrgico frágil y crítico.",
                    "Analicemos la diferencia entre futilidad cuantitativa y cualitativa en urgencias como la isquemia mesentérica masiva, separando ortotanasia de obstinación y eutanasia.",
                    "Conozcamos la herramienta visual del mejor y peor escenario para ayudar a las familias a decidir entre cirugía mayor y cuidados de confort.",
                    "Repasemos paso a paso el protocolo S P I K E S para comunicar malas noticias con empatía, lenguaje llano y respeto al silencio terapéutico.",
                    "Revisemos el respaldo legal en México: Ley General de Salud artículo ciento sesenta y seis bis, expediente clínico norma cero cero cuatro y voluntad anticipada.",
                    "Terminemos con la transición activa a cuidados paliativos y el cuidado emocional del propio equipo quirúrgico tras pérdidas complejas.",
                ],
                "cierre": "Operar con maestría exige técnica impecable; decidir no operar cuando la cirugía solo prolonga el sufrimiento y acompañar a la familia con compasión exige todavía mayor valentía, sabiduría clínica y humanidad.",
            },
            "tarjetas": [
                card(1, "¿Cómo se diferencia la futilidad cuantitativa de la futilidad cualitativa en cirugía de urgencia?", "La cuantitativa refleja probabilidad fisiológica nula/mínima de lograr el objetivo (ej. sobrevivir); la cualitativa describe resultados incapaces de ofrecer calidad de vida aceptable para el paciente."),
                card(2, "¿Qué conducta corresponde si al abrir el abdomen en urgencia hallas necrosis isquémica total desde Treitz hasta recto en choque refractario?", "Evitar resecciones fútiles, cerrar el abdomen, iniciar control intensivo de confort/dolor y comunicar con claridad empática la irreversibilidad a la familia."),
                card(3, "¿Qué diferencia ética y legal separa a la ortotanasia de la obstinación terapéutica y de la eutanasia?", "La ortotanasia adecua medidas desproporcionadas permitiendo muerte digna natural con confort; la obstinación prolonga artificialmente la agonía; la eutanasia provoca intencionalmente la muerte (prohibida en México)."),
                card(4, "¿Qué ventaja ofrece la herramienta Best Case / Worst Case (Schwarze) frente a dar porcentajes aislados de mortalidad?", "Convierte cifras abstractas en narrativas visuales que muestran la mejor, peor y más probable trayectoria funcional de operar frente a cuidados de confort."),
                card(5, "¿Qué representa el gráfico manual básico de la herramienta Best Case / Worst Case?", "Dos columnas comparativas (cirugía frente a confort) marcando mejor escenario, peor escenario y escenario más probable para guiar la conversación según valores del paciente."),
                card(6, "¿Qué significan las seis letras del protocolo SPIKES para comunicar malas noticias (Baile et al., 2000)?", "Setting (entorno), Perception (percepción previa), Invitation (cuánto desean saber), Knowledge (información clara), Emotions (respuesta empática) y Strategy/Summary (plan y cierre)."),
                card(7, "¿Qué debes hacer en los segundos posteriores a comunicar un hallazgo fatal si la familia rompe en llanto?", "Validar la emoción con empatía y guardar silencio terapéutico breve en lugar de llenar la pausa con más datos fisiológicos o tecnicismos defensivos."),
                card(8, "¿Qué regula el Título Octavo Bis (artículo 166 Bis y subsecuentes) de la Ley General de Salud en México?", "Los derechos de los enfermos en situación terminal, el acceso a cuidados paliativos, alivio del dolor y rechazo de tratamientos obstinados, prohibiendo la eutanasia."),
                card(9, "¿Quién toma las decisiones médicas en un paciente crítico incapacitado sin directriz anticipada previa?", "El representante legal o familiar subrogado autorizado, buscando reproducir los valores y deseos que el propio paciente habría expresado."),
                card(10, "¿Qué debe documentarse en el expediente clínico (NOM-004) al acordar adecuación del esfuerzo quirúrgico?", "Criterio pronóstico objetivo, resumen de juntas familiares, alternativas explicadas, acuerdos alcanzados, plan paliativo y cartas de consentimiento correspondientes."),
                card(11, "¿Por qué debe evitarse la frase 'ya no hay nada más que hacer' al transicionar a cuidados paliativos?", "Porque induce sensación de abandono; siempre existe manejo activo para controlar dolor, disnea, delirium y acompañar dignamente al paciente y su familia."),
                card(12, "¿Qué distingue a la sedación paliativa proporcional de la eutanasia?", "La sedación paliativa reduce la conciencia estrictamente para aliviar un síntoma refractario intratable bajo consentimiento, sin intención de acelerar la muerte."),
            ],
            "preguntas": [
                preg(1, "Un anciano de 86 años con demencia avanzada y choque séptico refractorio entra a quirófano por sospecha de isquemia intestinal y encuentras necrosis total del intestino delgado y colon derecho sin pulsos mesentéricos. ¿Qué principio y concepto guían la decisión de no resecar?", [
                    ("No maleficencia y reconocimiento de futilidad cuantitativa y cualitativa para evitar daño desproporcionado", True, "Resecar todo el intestino carece de viabilidad fisiológica y funcional; cerrar y brindar confort evita obstinación terapéutica."),
                    ("Imperativo tecnológico obligatorio de resecar siempre que el abdomen sea abierto", False, "Abrir el abdomen nunca obliga a realizar maniobras destructivas sin probabilidad de recuperación."),
                    ("Autonomía exclusiva del cirujano residente para practicar anastomosis", False, "Jamás se utiliza un paciente terminal para practicar técnicas sin beneficio clínico."),
                    ("Obligación legal mexicana de practicar eutanasia activa en quirófano", False, "La eutanasia activa está estrictamente prohibida en México; corresponde ortotanasia y cuidado paliativo."),
                ]),
                preg(2, "¿En cuál escenario se ilustra con mayor claridad el concepto de futilidad cualitativa frente a futilidad meramente fisiológica?", [
                    ("Paciente joven de 25 años con apendicitis aguda perforada y presión arterial normal", False, "Es una urgencia plenamente curable con alta expectativa funcional."),
                    ("Paciente de 38 años con traumatismo esplénico grado IV hipotenso que responde a reanimación", False, "Intervención potencialmente salvadora que restaura vida plena."),
                    ("Paciente de 70 años con colecistitis crónica litiásica sintomática y riesgo ASA II", False, "Cirugía electiva de bajo riesgo y claro beneficio clínico."),
                    ("Intervención capaz de mantener soporte vital mecánico prolongado en un paciente con daño neurológico y visceral severo sin posibilidad de vida independiente ni interacción valorada por él", True, "La futilidad cualitativa surge cuando el resultado no restaura una existencia con significado aceptable para la persona aunque mantenga constantes vitales."),
                ]),
                preg(3, "Una mujer de 80 años con fragilidad extrema presenta perforación colónica y duda entre operarse o recibir cuidados de confort. ¿Qué enfoque de comunicación aplica correctamente la herramienta Best Case / Worst Case?", [
                    ("Leerle únicamente una tabla de mortalidad del 68 % y pedir que firme rápido", False, "Los porcentajes abstractos no permiten imaginar trayectorias reales de calidad de vida."),
                    ("Asegurarle que todo saldrá perfecto para darle ánimo antes del procedimiento", False, "Ocultar riesgos invalida el consentimiento y genera profunda ruptura de confianza si ocurre una complicación."),
                    ("Dibujar dos rutas (cirugía frente a confort) describiendo mejor, peor y más probable escenario funcional y explorando qué valora más la paciente", True, "La narrativa visual comparativa empodera decisiones compartidas verdaderamente alineadas con metas personales."),
                    ("Decidir unilateralmente operar sin comentarle la opción no quirúrgica", False, "Omite alternativas razonables y vulnera la autonomía de la paciente competente."),
                ]),
                preg(4, "Tras cerrar un abdomen por hallazgo de carcinomatosis irresecable e isquemia terminal, debes comunicar la noticia a los hijos del paciente. Según el protocolo SPIKES, ¿cuál secuencia es correcta?", [
                    ("Hablar de pie en el pasillo lleno de gente y usar tecnicismos para sonar objetivo", False, "Viola Setting (privacidad) y Knowledge (lenguaje comprensible)."),
                    ("Entrar a una sala privada sentado, explorar qué comprenden, dar frase de advertencia y noticia clara, validar emociones con silencio y acordar plan de confort inmediato", True, "Cumple los seis pasos de SPIKES reduciendo impacto traumático y protegiendo la relación terapéutica."),
                    ("Delegar la noticia por teléfono al interno de guardia mientras regresas a descansar", False, "Abandono comunicativo grave en una situación de máximo duelo familiar."),
                    ("Decir 'hubo una complicacioncita pero sigue estable' para postergar la verdad hasta mañana", False, "Los eufemismos engañosos distorsionan expectativas y destruyen la credibilidad del equipo."),
                ]),
                preg(5, "Un paciente consciente de 67 años con enfermedad oncológica terminal (pronóstico menor a 6 meses) solicita en uso pleno de sus facultades rechazar una laparotomía paliativa de alto riesgo y recibir únicamente manejo de dolor en casa con cuidados paliativos. Según la Ley General de Salud en México, ¿qué procede?", [
                    ("Operarlo de todas formas porque la familia no está de acuerdo con su negativa", False, "La voluntad de un paciente adulto competente prevalece legal y éticamente sobre la discrepancia familiar."),
                    ("Negarle analgésicos opioides como castigo por rechazar la cirugía", False, "Vulnera el derecho humano y legal a recibir tratamiento efectivo del dolor."),
                    ("Respetar su autonomía amparada en el artículo 166 Bis, documentar su decisión en el expediente y activar plan integral de cuidados paliativos", True, "El Título Octavo Bis garantiza al enfermo terminal rechazar medidas extraordinarias y recibir cuidados dignos y alivio del dolor."),
                    ("Remitirlo al ministerio público por considerar su rechazo ilegal", False, "Rechazar tratamientos extraordinarios es un derecho reconocido en la legislación mexicana."),
                ]),
                preg(6, "¿Cuál es la diferencia fundamental entre ortotanasia y obstinación terapéutica en cirugía crítica?", [
                    ("La ortotanasia respeta el proceso natural de muerte adecuando medidas fútiles y manteniendo confort; la obstinación prolonga artificialmente la agonía sin beneficio realista", True, "Ortotanasia equivale a cuidado proporcionado digno al final de la vida; obstinación implica encarnizamiento invasivo dañino."),
                    ("Ambas exigen aplicar medicamentos letales para acelerar el fallecimiento", False, "Ninguna consiste en eutanasia activa."),
                    ("La obstinación terapéutica es el estándar ético preferido en pacientes con cáncer terminal", False, "La ética clínica contemporánea rechaza expresamente la obstinación por causar sufrimiento innecesario."),
                    ("La ortotanasia exige retirar analgésicos, hidratación de confort y acompañamiento familiar", False, "Al contrario: la ortotanasia intensifica el control sintomático y el acompañamiento humano."),
                ]),
                preg(7, "Un paciente de 74 años ingresa sedado y en choque sin acompañantes ni documento de voluntad anticipada localizable; requiere cirugía urgente para controlar una hemorragia intraabdominal activa potencialmente reversible. ¿Qué principio ético fundamenta intervenir de inmediato?", [
                    ("Futilidad cualitativa automática por tener más de 70 años", False, "La edad cronológica aislada jamás constituye criterio de futilidad en una urgencia reversible."),
                    ("Beneficencia en urgencia vital inmediata cuando no existen directrices previas ni subrogado presente", True, "Ante peligro inminente de muerte reversible sin rechazo previo conocido, el deber médico es salvar la vida."),
                    ("Justicia distributiva denegando quirófano sin valorar pronóstico", False, "Denegar atención reversible por edad o falta de familiar es discriminatorio."),
                    ("Esperar 24 horas en urgencias hasta localizar a un familiar lejano antes de detener la hemorragia", False, "La demora provocaría la muerte evitable de un paciente recuperable."),
                ]),
                preg(8, "Un paciente en fase terminal posoperatoria tras decisión consensuada de confort presenta disnea angustiante refractaria pese a opioides ajustados. El equipo plantea sedación paliativa proporcional con consentimiento de la familia. ¿Por qué esta práctica es éticamente distinta de la eutanasia?", [
                    ("No existe ninguna diferencia: ambas buscan provocar el paro respiratorio inmediato", False, "Confundir ambas vulnera la comprensión correcta de los cuidados paliativos."),
                    ("Porque solo se permite realizarla en el quirófano con anestesia general inhalatoria", False, "La sedación paliativa se titula en cama de hospitalización o terapia según síntomas."),
                    ("Porque requiere suspender toda documentación en el expediente clínico NOM-004", False, "Debe quedar exhaustivamente justificada y firmada en el expediente clínico."),
                    ("Porque su intención terapéutica y titulación buscan únicamente aliviar un síntoma refractario insoportable, no acelerar ni provocar la muerte", True, "El principio del doble efecto y la proporcionalidad clínica separan éticamente y legalmente la sedación paliativa de la eutanasia."),
                ]),
            ],
            "caso": {
                "titulo": "Decisión nocturna en urgencias: isquemia mesentérica masiva",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "A las 2:30 de la madrugada operas de urgencia a un hombre de 84 años con fragilidad avanzada y choque séptico. Al abrir encuentras necrosis franca continua desde el yeyuno proximal hasta el colon transverso, sin flujo mesentérico recuperable. No existen opciones de revascularización ni soporte compatible con vida funcional. ¿Qué decides intraoperatoriamente?",
                        "opciones": [
                            {"t": "Realizar enterectomía masiva y colectomía dejando abdomen abierto pese a viabilidad nula", "ok": False, "ir": "n1", "fb": "Obstinación quirúrgica: añade trauma grave y sangrado sin posibilidad fisiológica ni cualitativa de supervivencia."},
                            {"t": "Reconocer futilidad cuantitativa/cualitativa, evitar resecciones inútiles, cerrar la pared abdominal y preparar manejo activo de confort posoperatorio", "ok": True, "ir": "n2", "fb": "Juicio quirúrgico maduro y ético: proteges al paciente de una mutilación fútil y orientas el cuidado hacia la dignidad."},
                            {"t": "Aplicar una dosis letal de potasio para ahorrar agonía en quirófano", "ok": False, "ir": "n1", "fb": "Ilegal y antiético: la eutanasia activa está estrictamente prohibida en México."},
                        ],
                    },
                    "n2": {
                        "texto": "Sales del quirófano a encontrarte con la esposa e hijos del paciente en sala de espera. ¿Cómo inicias la conversación siguiendo el protocolo SPIKES?",
                        "opciones": [
                            {"t": "Decirles de pie frente a otros pacientes 'salió malito pero ahí la lleva' y retirarte", "ok": False, "ir": "n2", "fb": "Falta grave de privacidad, honestidad y empatía que provoca trauma y desconfianza."},
                            {"t": "Llevarlos a una sala privada, sentarte, preguntar qué entendían hasta ahora, advertir que la noticia es muy grave y explicar en lenguaje claro la irreversibilidad, validando su llanto en silencio", "ok": True, "ir": "n3", "fb": "Comunicación impecable conforme a SPIKES: combinas claridad veraz, respeto emocional y presencia humana."},
                            {"t": "Recitar inmediatamente estadísticas de mortalidad y acidosis sin pausar a escuchar sus emociones", "ok": False, "ir": "n2", "fb": "Saturar con datos técnicos durante el choque emocional bloquea la comprensión y se percibe frío."},
                        ],
                    },
                    "n3": {
                        "texto": "La familia comprende con dolor el pronóstico y acepta priorizar que no sufra más. Te preguntan '¿entonces ya no harán nada por él?'. ¿Cuál es tu respuesta y cierre en expediente?",
                        "opciones": [
                            {"t": "Explicar que jamás se abandona: se retiran medidas fútiles y se intensifica control activo de dolor, disnea y compañía familiar; documentar todo en el expediente (NOM-004 y LGS art. 166 Bis)", "ok": True, "ir": "fin", "fb": "Excelente cierre ético, humano y legal: transformas la despedida en cuidado compasivo respaldado formalmente."},
                            {"t": "Confirmar que suspenderán hasta los analgésicos y cerrarán el expediente sin más notas", "ok": False, "ir": "n3", "fb": "Abandono cruel e incumplimiento legal grave."},
                            {"t": "Volverlo a pasar a quirófano si la familia duda unos segundos para evitar trámites", "ok": False, "ir": "n3", "fb": "Las dudas nacidas del duelo exigen escucha y apoyo, jamás cirugías fútiles."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Bloque 7 de Cirugía General R3 completado con excelencia. Dominaste soporte avanzado crítico, comités tumorales, metodología de tesis, docencia quirúrgica y bioética de alto riesgo.",
                    },
                },
            },
            "guias": [
                {"nombre": "DOF — Ley General de Salud (Título Octavo Bis, art. 166 Bis: Cuidados Paliativos)", "anio": 2024, "url": "https://www.dof.gob.mx/"},
                {"nombre": "DOF — Norma Oficial Mexicana NOM-004-SSA3-2012, Del expediente clínico", "anio": 2012, "url": "https://www.dof.gob.mx/"},
                {"nombre": "Patient Preferences / Schwarze et al. — Best Case / Worst Case Communication Framework", "anio": 2020, "url": "https://patientpreferences.org/"},
                {"nombre": "SPIKES — Six-Step Protocol for Delivering Bad News (Baile et al., Oncologist)", "anio": 2000, "url": "https://www.ncbi.nlm.nih.gov/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(7, build_lessons(), anio="R3")
