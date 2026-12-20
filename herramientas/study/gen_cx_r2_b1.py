"""Generador de Cirugía General R2 Bloque 1: Cirugía del Tracto Digestivo Superior (Nivel R2).
Produce apps/study/galeria/cx-r2-b1.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,870–2,060 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r2-b1-svg-erge-hernia-hiatal",
        "ERGE y hernia hiatal: fisiología, clasificación y cirugía antirreflujo",
        "Consenso de Lyon 2.0 · Manometría/pHmetría · Hernias tipos I–IV · Nissen vs. Toupet/Dor",
        [
            (
                "Estudio Funcional",
                "Confirmar reflujo objetivo y descartar trastorno motor",
                "Lyon 2.0: esofagitis LA B–D, Barrett o AET >6 % confirman ERGE. La manometría de alta resolución descarta acalasia y orienta envoltura completa vs. parcial.",
            ),
            (
                "Hernias Hiatales",
                "Tipos I (deslizante) y II–IV (paraesofágicas/mixtas)",
                "Tipo I (>90 %) desplaza la unión esofagogástrica; tipo II hernia fondo junto a cardias intraabdominal; tipo III es mixta; tipo IV incluye colon, bazo o páncreas.",
            ),
            (
                "Técnica Quirúrgica",
                "Principios clave de funduplicatura laparoscópica segura",
                "Movilización mediastinal (>=3 cm esófago intraabdominal), escisión del saco herniario, cruroplastia posterior sin tensión y Nissen 360° corto/flojo o Toupet 270°.",
            ),
            (
                "Complicaciones",
                "Disfagia, síndrome gas-bloat, deslizamiento y recurrencia",
                "Disfagia temprana suele ceder con dieta blanda; si persiste >6–8 semanas estudiar con trago baritado y endoscopía para descartar envoltura apretada o herniada.",
            ),
        ],
        nota="Nunca indiques cirugía antirreflujo sin endoscopía previa, manometría de alta resolución y evidencia objetiva de ERGE; en hernia paraesofágica con vólvulo la urgencia es inmediata.",
    )
    write_clinical_svg(
        "cx-r2-b1-svg-trastornos-motores",
        "Trastornos motores del esófago y divertículos esofágicos",
        "Chicago v4.0 (tipos I–III) · Eckardt · Heller + Dor/Toupet vs. POEM · Zenker y epifrénico",
        [
            (
                "Acalasia (Chicago 4.0)",
                "IRP elevada + 100 % aperistalsis en tres fenotipos",
                "Tipo I clásica sin presurización; tipo II con presurización panesofágica >=20 % (mejor pronóstico); tipo III espástica >=20 % prematuras (DL <4.5 s). Descartar pseudoacalasia.",
            ),
            (
                "Heller vs. POEM",
                "Selección terapéutica personalizada según subtipo y reflujo",
                "Heller laparoscópico (6 cm esófago + 2–3 cm estómago) + Dor 180° o Toupet 270° controla mejor ERGE. POEM es superior en tipo III por permitir miotomía proximal larga.",
            ),
            (
                "Divertículo de Zenker",
                "Pulsión en triángulo de Killian (tirofaríngeo y cricofaríngeo)",
                "Disfagia orofaríngea, halitosis, regurgitación no digerida y broncoaspiración. La cricofaringomiotomía es indispensable junto con diverticulectomía o septotomía endoscópica.",
            ),
            (
                "Divertículo Epifrénico",
                "Pulsión distal casi siempre ligado a trastorno motor",
                "Ubicado en los 10 cm distales (generalmente derecho). Si es sintomático: diverticulectomía + miotomía larga contralateral obligatoria + funduplicatura parcial antirreflujo.",
            ),
        ],
        nota="La remisión clínica en acalasia se define por puntaje de Eckardt <=3; operar un divertículo de Zenker o epifrénico sin miotomía dispara fugas y recurrencias.",
    )
    write_clinical_svg(
        "cx-r2-b1-svg-patologia-gastrica",
        "Patología gástrica benigna, emergencias y accesos enterales",
        "Johnson I–V · Parche de Graham · Estenosis pilórica · Bezoares · Borchardt · PEG/Stamm/Witzel",
        [
            (
                "Úlcera y Perforación",
                "Clasificación de Johnson (I–V) y reparación con epiplón",
                "Johnson II/III cursan con hiperacidez; I/IV con ácido normal/bajo; V por AINE. En perforación: parche de Graham laparoscópico/abierto y biopsia obligatoria en úlcera gástrica.",
            ),
            (
                "Estenosis y Bezoares",
                "Alcalosis hipoclorémica hipokalémica y síndrome de Rapunzel",
                "Estenosis pilórica: SNG, NaCl 0.9 % + KCl, biopsia y dilatación endoscópica. Fitobezoar suele responder a disolución/endoscopía; tricobezoar y Rapunzel requieren gastrotomía.",
            ),
            (
                "Vólvulo Gástrico",
                "Tríada de Borchardt: urgencia quirúrgica por riesgo de necrosis",
                "Dolor epigástrico severo, arcadas improductivas e imposibilidad de pasar SNG. Más frecuente organoaxial sobre hernia paraesofágica: desvolvular, revisar viabilidad y gastropexia.",
            ),
            (
                "Accesos Enterales",
                "Gastrostomía (PEG, Stamm, Witzel) y yeyunostomía",
                "PEG (técnica pull) es primera línea si hay acceso endoscópico y transiluminación. Stamm (doble jareta) y Witzel (túnel seroso) o yeyunostomía con aguja en cirugía mayor.",
            ),
        ],
        nota="Hasta 10–15 % de las úlceras gástricas perforadas ocultan adenocarcinoma: nunca cierres una perforación gástrica sin biopsia de bordes ni olvides endoscopía de control a las 6–8 semanas.",
    )
    write_clinical_svg(
        "cx-r2-b1-svg-bariatrica-metabolica",
        "Principios de cirugía bariátrica y metabólica",
        "ASMBS/IFSO 2022 · Grelina, GLP-1 y PYY · LSG vs. BGYR · Fuga, hernia interna y tiamina",
        [
            (
                "Selección ASMBS/IFSO",
                "Criterios modernos de indicación y evaluación multidisciplinaria",
                "IMC >=35 kg/m² sin requerir comorbilidad; IMC 30–34.9 con DM2 o enfermedad metabólica refractaria (asiáticos >=27.5). Requiere evaluación nutricional, psicológica y endoscópica.",
            ),
            (
                "Fisiología Hormonal",
                "Manga gástrica (LSG) vs. bypass gástrico en Y de Roux (BGYR)",
                "LSG reseca fondo gástrico (cae grelina) y acelera vaciamiento. BGYR suma pico intenso de GLP-1/PYY y modulación de ácidos biliares; es elección en ERGE severo o Barrett.",
            ),
            (
                "Alertas Tempranas",
                "Taquicardia >120 lpm: signo más sensible de fuga anastomótica",
                "En LSG la fuga predomina en el ángulo de His; en BGYR en gastroyeyunoanastomosis. Estabilizar, TC/laparoscopía diagnóstica sin demora; vigilar sangrado y embolia pulmonar.",
            ),
            (
                "Tardías y Nutrición",
                "Hernia de Petersen, úlcera marginal y déficit de tiamina/B12",
                "Dolor cólico pos-BGYR obliga a descartar hernia interna (espacio de Petersen/mesentérico). Vómito prolongado agota tiamina en 2–3 semanas: dar tiamina IV antes de dextrosa.",
            ),
        ],
        nota="En el paciente bariátrico la exploración abdominal puede ser engañosa por el panículo adiposo: una taquicardia sostenida >120 lpm o taquipnea exige descartar fuga de inmediato.",
    )
    write_clinical_svg(
        "cx-r2-b1-svg-hemorragia-gist",
        "Hemorragia digestiva de origen quirúrgico y tumores GIST",
        "Forrest Ia–III · Falla endoscópica · Ligadura 3 puntos AGD · Dieulafoy/FAE · GIST R0 + imatinib",
        [
            (
                "Rescate en HDA",
                "Forrest de alto riesgo y criterios de embolización o cirugía",
                "Forrest Ia–IIb requieren terapia endoscópica dual e IBP IV. Indican cirugía/TAE: falla de 2 intentos endoscópicos, choque refractario, perforación o transfusión masiva continua.",
            ),
            (
                "Táctica Hemostática",
                "Úlcera duodenal posterior, gástrica, Dieulafoy y fístula aortoentérica",
                "Duodenal posterior: duodenotomía + ligadura en 3 puntos de arteria gastroduodenal. Gástrica: resección en cuña. Sospechar fístula aortoentérica ante sangrado centinela e injerto aórtico.",
            ),
            (
                "Biología del GIST",
                "Células de Cajal, inmunohistoquímica CD117/DOG1 y genotipo",
                "CD117 (c-KIT) positivo en ~95 % y DOG1 clave en casos KIT-negativos. Genotipificar KIT (exón 11 sensible; exón 9 dosis alta) y PDGFRA (D842V resistente a imatinib).",
            ),
            (
                "Cirugía e Imatinib",
                "Resección en cuña R0 sin linfadenectomía ni ruptura capsular",
                "Riesgo según tamaño, mitosis, localización y ruptura. GIST gástrico: cuña R0 con márgenes 1–2 cm sin disección ganglionar rutinaria. Imatinib adyuvante 3 años en alto riesgo.",
            ),
        ],
        nota="Romper la pseudocápsula de un GIST gástrico convierte una lesión localizada en enfermedad peritoneal de alto riesgo; manipula el tejido sano adyacente y extrae en bolsa.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b1-erge-hernia-hiatal",
            "numero": 1,
            "anio": "R2",
            "bloque": 1,
            "titulo": "Enfermedad por reflujo gastroesofágico y hernia hiatal",
            "subtitulo": "Estudios funcionales (manometría, pHmetría/impedancia, consenso de Lyon 2.0), hernias hiatales I–IV, funduplicatura Nissen vs. Toupet/Dor y manejo de complicaciones",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Consenso de Lyon 2.0, manometría de alta resolución, clasificación de hernias hiatales I–IV y funduplicatura laparoscópica Nissen frente a Toupet y Dor",
            "preguntaInicial": "Un paciente de 48 años con pirosis y regurgitación ácida refractaria a inhibidores de bomba de protones a dosis doble tiene una hernia hiatal tipo III de 5 cm y esofagitis grado C de Los Ángeles: ¿qué estudios funcionales preoperatorios son indispensables antes de llevarlo a quirófano y cómo eliges entre una funduplicatura de Nissen 360° o una parcial de Toupet 270°?",
            "resumen": {
                "intro": "La enfermedad por reflujo gastroesofágico y las hernias hiatales representan uno de los motivos más frecuentes de cirugía electiva del tracto digestivo superior en la residencia de Cirugía General R2. El éxito operatorio no depende únicamente de ejecutar una funduplicatura laparoscópica pulcra, sino de confirmar de manera objetiva la fisiopatología del reflujo, descartar trastornos motores ocultos, clasificar con exactitud la anatomía hiatal y adaptar el tipo de envoltura al perfil manométrico del paciente. Un estudio preoperatorio incompleto expone a disfagia incapacitante, recurrencia herniaria y reoperaciones técnicamente complejas.",
                "secciones": [
                    {
                        "titulo": "Evaluación funcional preoperatoria y Consenso de Lyon 2.0",
                        "rotulos": [
                            "Consenso de Lyon 2.0",
                            "pHmetría e impedancia 24 h",
                            "Manometría alta resolución",
                            "Esofagograma y endoscopía",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b1-svg-erge-hernia-hiatal",
                            "Mapa diagnóstico y quirúrgico de ERGE y hernia hiatal: Lyon 2.0, clasificación I–IV, técnicas y complicaciones.",
                        ),
                        "puntos": [
                            "El Consenso de Lyon 2.0 establece qué hallazgos aportan evidencia concluyente de ERGE accionable antes de una intervención quirúrgica: esofagitis erosiva grados B, C o D de Los Ángeles, esófago de Barrett confirmado por biopsia, estenosis péptica o tiempo de exposición ácida (AET) mayor al 6 % en monitorización ambulatoria sin inhibidores de bomba de protones. La esofagitis grado A o un AET entre 4 y 6 % caen en zona gris y exigen parámetros complementarios.",
                            "La pHmetría con impedancia intraluminal multicanal de 24 horas (o cápsula inalámbrica de 96 horas) cuantifica tanto el reflujo ácido como el débilmente ácido o no ácido, aporta el puntaje compuesto de DeMeester (anormal >14.7), mide la impedancia basal nocturna media y calcula la probabilidad de asociación sintomática (SAP >95 %). Se realiza sin supresión ácida para confirmar ERGE en pacientes no diagnosticados, o con terapia optimizada cuando persisten síntomas pese a ERGE comprobada.",
                            "La manometría esofágica de alta resolución (MAR) es obligatoria antes de cualquier cirugía antirreflujo porque descarta acalasia, obstrucción al flujo de la unión esofagogástrica y aperistalsis severa que contraindican una envoltura total de 360 grados. Además cuantifica la integral de contractilidad distal (DCI), la morfología de la unión esofagogástrica, la reserva peristáltica ante degluciones rápidas múltiples y localiza con precisión el esfínter esofágico inferior para la pHmetría.",
                            "La endoscopía digestiva alta evalúa la mucosa esofágica, descarta neoplasias, estenosis o esofagitis eosinofílica y gradúa la válvula gastroesofágica de Hill. En paralelo, el esofagograma baritado resulta indispensable en hernias grandes o síntomas de disfagia porque ofrece un mapa anatómico tridimensional del tamaño herniario, la posición de la unión esofagogástrica, un posible esófago corto o una rotación organoaxial gástrica previa al quirófano.",
                        ],
                    },
                    {
                        "titulo": "Clasificación anatómica de las hernias hiatales (tipos I a IV)",
                        "rotulos": [
                            "Tipo I deslizante",
                            "Tipo II paraesofágica pura",
                            "Tipo III hernia mixta",
                            "Tipo IV hernia compleja",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "Valoración preoperatoria estructurada, riesgo cardiopulmonar y optimización del paciente candidato a cirugía hiatal.",
                        ),
                        "puntos": [
                            "La hernia hiatal tipo I o por deslizamiento constituye entre el 90 y 95 % de los casos. Se produce por laxitud circunferencial de la membrana frenoesofágica que permite el ascenso axial de la unión esofagogástrica y el cardias por encima del hiato diafragmático hacia el mediastino posterior, separando el esfínter esofágico inferior de los pilares crurales y debilitando gravemente la barrera antirreflujo fisiológica.",
                            "La hernia tipo II o paraesofágica verdadera representa menos del 5 % y se caracteriza por un defecto focal anterolateral de la membrana frenoesofágica a través del cual el fondo gástrico asciende paralelo al esófago hacia el tórax, mientras la unión esofagogástrica permanece fijada en su posición intraabdominal normal. Aunque puede cursar sin pirosis típica, conlleva riesgo significativo de incarceración, vólvulo gástrico y úlceras de Cameron con anemia ferropénica.",
                            "La hernia tipo III o mixta reúne los dos mecanismos previos: tanto la unión esofagogástrica como una porción importante del fondo y cuerpo gástrico migran hacia el mediastino. Representa más del 90 % de las hernias paraesofágicas tratadas en la práctica quirúrgica y suele evolucionar progresivamente hasta conformar un estómago intratorácico invertido susceptible de obstrucción aguda o isquemia parietal.",
                            "La hernia tipo IV define la protrusión a través de un hiato ampliamente dilatado de otro órgano intraabdominal distinto al estómago —como colon transverso, epiplón mayor, bazo, intestino delgado o cola pancreática— acompañado usualmente de gran herniación gástrica. La tomografía toracoabdominal contrastada es fundamental en los tipos III y IV para delinear el contenido herniado, planificar la disección mediastinal y anticipar adherencias pleurales.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 69 años con anemia microcítica crónica y saciedad posprandial temprana muestra en la tomografía una hernia hiatal donde tanto el cardias como la mitad proximal del estómago y un asa de colon transverso se localizan en el mediastino posterior. ¿Qué tipo de hernia hiatal es y qué hallazgo endoscópico explica su anemia?",
                            "respuesta": "Se trata de una hernia hiatal tipo IV por la migración concomitante de colon transverso junto con el estómago al mediastino. La anemia ferropénica crónica en hernias hiatales grandes suele originarse por úlceras lineales de Cameron sobre los pliegues gástricos comprimidos mecánicamente a nivel del anillo diafragmático.",
                        },
                    },
                    {
                        "titulo": "Indicaciones quirúrgicas en ERGE y hernias paraesofágicas",
                        "rotulos": [
                            "ERGE objetiva refractaria",
                            "Regurgitación volumétrica",
                            "Hernia paraesofágica sintomática",
                            "Contraindicaciones relativas",
                        ],
                        "puntos": [
                            "Según las guías SAGES y ACG, la cirugía antirreflujo se indica en adultos con ERGE objetivamente demostrada que presentan síntomas persistentes pese a inhibidores de bomba de protones optimizados, intolerancia o rechazo a medicación crónica de por vida, esofagitis erosiva severa o estenosis péptica recurrente. Los mejores resultados posoperatorios se predicen en pacientes con síntomas típicos de pirosis y regurgitación que sí respondieron parcialmente al bloqueo ácido y tienen pHmetría claramente positiva.",
                            "La regurgitación de volumen persistente —especialmente posprandial o nocturna con microaspiración, tos crónica o laringitis asociada— responde mal a la supresión ácida porque los fármacos modifican el pH sin reconstruir la barrera mecánica incompetente. En este subgrupo la reparación anatómica hiatal y la funduplicatura alcanzan tasas de control sintomático superiores al 85–90 % a cinco años.",
                            "Todas las hernias paraesofágicas (tipos II a IV) sintomáticas que ocasionan disfagia, dolor retroesternal, saciedad temprana, disnea compresiva o anemia por úlceras de Cameron tienen indicación quirúrgica electiva. En contraste, una hernia paraesofágica verdaderamente asintomática en un adulto mayor frágil puede observarse de forma estrecha porque el riesgo anual de urgencia catastrófica ronda 1 a 2 %; cualquier sospecha de obstrucción aguda o vólvulo exige cirugía urgente.",
                            "Antes de ofrecer cirugía antirreflujo debes reconocer escenarios donde la funduplicatura estándar ofrece malos resultados o está contraindicada: pacientes con obesidad grado II o III (IMC >=35 kg/m²), en quienes el bypass gástrico en Y de Roux controla simultáneamente el reflujo y evita tasas elevadas de recurrencia herniaria; así como pacientes con pirosis funcional o hipersensibilidad al reflujo sin evidencia objetiva en Lyon 2.0.",
                        ],
                    },
                    {
                        "titulo": "Técnica laparoscópica: Nissen 360° frente a Toupet 270° y Dor 180°",
                        "rotulos": [
                            "Movilización esofágica",
                            "Cruroplastia posterior",
                            "Nissen corto y flojo",
                            "Toupet 270° y Dor 180°",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Preparación de campo estéril, ergonomía de puertos laparoscópicos y principios de seguridad en cirugía del hiato.",
                        ),
                        "puntos": [
                            "El acceso laparoscópico con cinco trócares en posición francesa o americana modificada inicia con la apertura de la pars flaccida del ligamento hepatogástrico preservando la rama hepática del vago, la disección meticulosa de ambos pilares diafragmáticos y la movilización circunferencial del esófago mediastinal hasta obtener al menos 3 cm de longitud esofágica intraabdominal libre de tensión, identificando y protegiendo los troncos vagales anterior y posterior.",
                            "Una vez restaurada la anatomía infradiafragmática se realiza el cierre posterior de los pilares crurales con puntos separados de sutura no absorbible calibre 0 o 2-0 (frecuentemente reforzados con teflón en tejido friable), calibrando el hiato alrededor del esófago con una bujía o dejando holgura equivalente a un instrumento laparoscópico para prevenir tanto la herniación temprana como la estenosis crural.",
                            "La funduplicatura de Nissen de 360 grados es el estándar histórico en pacientes con motilidad esofágica normal. Requiere seccionar los vasos gástricos cortos para movilizar completamente el fondo gástrico, realizar la maniobra del lustrabotas confirmando ausencia de tensión o torsión, y construir una envoltura corta y floja ('short floppy Nissen') de aproximadamente 2 cm de longitud sobre una bujía de 52 a 60 Fr fijada al esófago para evitar deslizamiento.",
                            "Las funduplicaturas parciales —Toupet posterior de 270 grados (fijada a ambos pilares y bordes esofágicos laterales) y Dor anterior de 180 grados— logran control antirreflujo comparable al Nissen con menor incidencia de disfagia posoperatoria, incapacidad para eructar y síndrome gas-bloat. Toupet es la elección preferida en pacientes con motilidad esofágica inefectiva o reserva peristáltica limítrofe en la manometría, mientras Dor se emplea ampliamente tras miotomía de Heller o cuando se busca cobertura anterior.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 54 años con ERGE comprobada por AET de 11.4 % y hernia hiatal tipo I de 3 cm tiene en su manometría de alta resolución 70 % de degluciones inefectivas (DCI <450 mmHg·s·cm) y pobre reserva contráctil ante degluciones rápidas múltiples. ¿Qué procedimiento antirreflujo es el más adecuado?",
                            "respuesta": "Una funduplicatura laparoscópica parcial posterior de Toupet (270 grados) acompañada de cruroplastia posterior. La motilidad esofágica inefectiva sin reserva contráctil confiere un riesgo elevado de disfagia persistente si se confecciona una envoltura completa de Nissen de 360 grados.",
                        },
                    },
                    {
                        "titulo": "Principios técnicos específicos en hernias paraesofágicas complejas",
                        "rotulos": [
                            "Escisión completa del saco",
                            "Esófago corto y Collis",
                            "Malla crural selectiva",
                            "Gastropexia en alto riesgo",
                        ],
                        "puntos": [
                            "En hernias paraesofágicas tipos II a IV, la escisión completa del saco herniario mediastinal constituye un paso crítico que reduce de manera significativa la recurrencia radiológica. El saco se incide en el borde anterior del hiato y se separa por plano areolar avascular de las pleuras y el pericardio sin traccionar bruscamente el estómago; su persistencia ejerce tracción cefálica continua que favorece el reascenso de la reparación.",
                            "Si después de una disección mediastinal alta hasta el nivel de las venas pulmonares inferiores no se alcanzan al menos 2.5 a 3 cm de esófago intraabdominal sin tensión, existe un esófago corto verdadero (presente en cerca de 10–15 % de hernias gigantes). En ese escenario debe efectuarse una gastroplastia en cuña de Collis con engrapadora lineal sobre bujía para crear un neoesófago tubular sobre el cual asentar la funduplicatura sin tensión axial.",
                            "La cruroplastia primaria en defectos hiatales grandes conlleva tasas de recurrencia anatómica de hasta 15–30 % a mediano plazo, muchas veces asintomáticas. El refuerzo selectivo en configuración en U con mallas bioabsorbibles sintéticas o biológicas reduce la recurrencia temprana cuando los pilares están atenuados, mientras que las mallas sintéticas permanentes no absorbibles (polipropileno/PTFE) se evitan hoy de forma rutinaria por el riesgo devastador de erosión intraluminal esofágica o estenosis fibrosa.",
                            "En pacientes ancianos con comorbilidad cardiopulmonar extrema o vólvulo agudo inestable en quienes una reconstrucción prolongada aumenta la mortalidad, una reducción gástrica laparoscópica combinada con gastropexia anterior múltiple (o fijación mediante sonda de gastrostomía) puede resolver la obstrucción y prevenir la revolvulación como estrategia de control de daños, aceptando mayor riesgo de reflujo residual tratable médicamente.",
                        ],
                    },
                    {
                        "titulo": "Complicaciones posoperatorias y vigilancia estructurada",
                        "rotulos": [
                            "Disfagia temprana y tardía",
                            "Síndrome gas-bloat",
                            "Slipped Nissen y recurrencia",
                            "Lesión vagal y pleural",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Precisión en calibración de suturas crurales y fijación funduplicada para prevenir estenosis, torsión o deslizamiento.",
                        ),
                        "puntos": [
                            "La disfagia leve durante las primeras 4 a 6 semanas es frecuente por edema en la unión esofagogástrica y suele ceder con dieta líquida a blanda progresiva y antieméticos profilácticos (evitar arcadas violentas es crucial para proteger la cruroplastia). Si persiste más allá de 6 a 8 semanas o impide ingerir líquidos desde el posoperatorio inmediato, se requiere esofagograma contrastado y endoscopía para diferenciar edema/estenosis tratable mediante dilatación de un defecto técnico mecánico.",
                            "El síndrome gas-bloat —caracterizado por distensión epigástrica posprandial, imposibilidad para eructar o vomitar y flatulencia excesiva— ocurre hasta en 15–20 % tras Nissen y con mucha menor frecuencia tras Toupet. Se maneja con cambios dietéticos (evitar bebidas carbonatadas, popotes y aerofagia), procinéticos o simeticona, y solo en casos refractarios incapacitantes puede plantearse conversión a funduplicatura parcial.",
                            "La migración transdiafragmática de la envoltura y el 'slipped Nissen' (deslizamiento del estómago proximal a través de la funduplicatura con imagen radiológica en reloj de arena) constituyen las principales causas anatómicas de recurrencia de reflujo o disfagia tardía. La evaluación incluye esofagograma, endoscopía en retroflexión, tomografía y nueva manometría antes de decidir reoperación laparoscópica en un centro con experiencia.",
                            "Entre las complicaciones intraoperatorias destacan el neumotórax por desgarro pleural durante la disección mediastinal (usualmente resuelto con presión positiva al final de la espiración y desuflación sin necesidad de sonda pleural salvo compromiso hemodinámico), la hemorragia esplénica o de vasos cortos, la perforación esofágica inadvertida y la lesión de los nervios vagos que origina gastroparesia y diarrea crónica posvagotomía.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Clasificación y conducta quirúrgica en hernias hiatales (tipos I–IV)",
                    "columnas": ["Tipo", "Anatomía clave", "Presentación predominante", "Conducta quirúrgica R2"],
                    "filas": [
                        ["Tipo I (deslizante)", "UEG desplazada arriba del hiato (>90 %)", "Pirosis, regurgitación, esofagitis", "Cirugía solo si ERGE refractaria/complicada tras Lyon 2.0 y MAR"],
                        ["Tipo II (paraesofágica)", "UEG intraabdominal; fondo herniado paralelo", "Saciedad, dolor, anemia, riesgo de vólvulo", "Reparación electiva si sintomática; escisión de saco + cruroplastia"],
                        ["Tipo III (mixta)", "UEG + fondo y cuerpo gástrico en tórax", "Disfagia, ERGE, anemia por úlceras de Cameron", "Disección mediastinal, escisión de saco, cruroplastia y funduplicatura"],
                        ["Tipo IV (compleja)", "Estómago + colon, bazo, epiplón o páncreas", "Disnea, obstrucción, anemia, riesgo de isquemia", "TC previa, reducción visceral cuidadosa, evaluar Collis y refuerzo bioabsorbible"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar una funduplicatura de Nissen 360° sin manometría de alta resolución previa, enmascarando una acalasia o aperistalsis severa.",
                    "Permitir arcadas o vómitos no controlados en el posoperatorio inmediato, principal detonante de dehiscencia crural y herniación aguda de la envoltura.",
                    "Dejar el saco herniario intacto en el mediastino durante la reparación de una hernia paraesofágica, duplicando el riesgo de recurrencia.",
                    "Colocar malla sintética permanente en contacto directo con la pared esofágica por riesgo de erosión intraluminal tardía.",
                    "Tratar con observación prolongada una hernia paraesofágica que debuta con dolor retroesternal agudo, arcadas improductivas o imposibilidad de pasar sonda nasogástrica.",
                ],
                "perlas": [
                    "En el Consenso de Lyon 2.0, la esofagitis grado B de Los Ángeles ya se considera evidencia concluyente de ERGE junto con grados C, D, Barrett y AET >6 %.",
                    "Obtener al menos 3 cm de esófago intraabdominal libre de tensión es el paso más determinante para prevenir el ascenso mediastinal de la funduplicatura.",
                    "La funduplicatura de Nissen debe ser corta (2 cm) y floja sobre bujía 52–60 Fr; si existe motilidad esofágica inefectiva, prefiere Toupet 270°.",
                    "En pacientes con ERGE severo y obesidad con IMC >=35 kg/m², el bypass gástrico en Y de Roux supera ampliamente a la funduplicatura estándar.",
                    "Una hernia paraesofágica con anemia ferropénica crónica suele asociarse a úlceras lineales de Cameron en el cuello herniario diafragmático.",
                    "Un trago baritado con estómago en reloj de arena tras Nissen sugiere un 'slipped Nissen' o envoltura mal posicionada sobre el cuerpo gástrico.",
                ],
            },
            "guion": {
                "entrada": "Iniciamos Cirugía General R2 en el tracto digestivo superior abordando enfermedad por reflujo gastroesofágico y hernia hiatal: cómo seleccionar al paciente correcto mediante estudios funcionales, clasificar las hernias tipos uno a cuatro y construir una funduplicatura laparoscópica duradera sin disfagia.",
                "puentes": [
                    "Comencemos por la fisiología diagnóstica: qué exige el Consenso de Lyon dos punto cero, la pHmetría con impedancia y la manometría de alta resolución antes de operar.",
                    "Pasemos ahora a la anatomía hiatal para diferenciar con precisión las hernias tipo uno por deslizamiento de las paraesofágicas y mixtas tipos dos a cuatro.",
                    "Definamos las indicaciones quirúrgicas actuales en reflujo refractario, regurgitación de volumen y hernias paraesofágicas sintomáticas o complicadas.",
                    "Entremos al quirófano laparoscópico comparando la movilización mediastinal, el cierre crural y la elección entre Nissen trescientos sesenta grados, Toupet o Dor.",
                    "Revisemos los pasos técnicos decisivos en hernias paraesofágicas gigantes: escisión del saco, manejo del esófago corto con gastroplastia de Collis y refuerzo crural selectivo.",
                    "Cerremos identificando a tiempo disfagia persistente, síndrome de atrapamiento aéreo y deslizamiento de la envoltura durante el seguimiento posoperatorio.",
                ],
                "cierre": "En cirugía antirreflujo el mejor desenlace se decide mucho antes del neumoperitoneo: reflujo comprobado objetivamente, motilidad verificada por manometría, tres centímetros de esófago intraabdominal sin tensión y una envoltura hecha a la medida del paciente.",
            },
            "tarjetas": [
                card("¿Qué hallazgos endoscópicos y de pHmetría constituyen evidencia concluyente de ERGE en el Consenso de Lyon 2.0?", "Esofagitis erosiva grados B, C o D de Los Ángeles, esófago de Barrett comprobado por biopsia, estenosis péptica o tiempo de exposición ácida (AET) >6 % sin IBP."),
                card("¿Por qué la manometría esofágica de alta resolución (MAR) es obligatoria antes de cualquier funduplicatura?", "Porque descarta acalasia y trastornos obstructivos de la unión esofagogástrica y evalúa la reserva peristáltica para elegir entre envoltura total (Nissen) o parcial (Toupet/Dor)."),
                card("¿Cómo se diferencia una hernia hiatal tipo II (paraesofágica pura) de una tipo III (mixta)?", "En la tipo II la unión esofagogástrica permanece intraabdominal y solo asciende el fondo gástrico; en la tipo III ascienden tanto la unión esofagogástrica como el fondo/cuerpo gástrico."),
                card("¿Qué define a una hernia hiatal tipo IV en la clasificación anatómica?", "La herniación a través del hiato diafragmático de un órgano adicional distinto al estómago, como colon transverso, bazo, epiplón mayor, intestino delgado o páncreas."),
                card("¿Qué son las úlceras de Cameron y cómo se presentan típicamente en hernias hiatales grandes?", "Son erosiones o úlceras lineales en los pliegues gástricos comprimidos a nivel del anillo hiatal; suelen manifestarse con anemia ferropénica crónica por sangrado oculto."),
                card("¿Cuál es la longitud mínima de esófago intraabdominal libre de tensión recomendada antes de construir una funduplicatura?", "Al menos 2.5 a 3 centímetros por debajo del hiato diafragmático; si no se logra tras disección mediastinal alta, se considera gastroplastia de Collis."),
                card("¿Qué características definen a una funduplicatura de Nissen técnicamente óptima ('short floppy Nissen')?", "Envoltura posterior completa de 360 grados, corta (~2 cm), floja sin tensión (calibrada sobre bujía 52–60 Fr tras seccionar vasos cortos) y fijada al esófago."),
                card("¿Cuándo se prefiere una funduplicatura parcial de Toupet (270°) sobre un Nissen (360°) en cirugía de ERGE?", "En pacientes con motilidad esofágica inefectiva o reserva contráctil limítrofe en la manometría para reducir disfagia posoperatoria y síndrome gas-bloat."),
                card("¿Por qué es obligatoria la escisión completa del saco herniario en la reparación de una hernia paraesofágica?", "Porque dejar el saco en el mediastino mantiene tracción cefálica sobre la unión esofagogástrica y eleva significativamente la recurrencia herniaria."),
                card("¿Por qué se evita hoy la colocación rutinaria de mallas sintéticas permanentes no absorbibles en la cruroplastia hiatal?", "Por el riesgo tardío de erosión transmural hacia el esófago o estómago y estenosis fibrosa severa; cuando se refuerza, se prefieren mallas bioabsorbibles o biológicas."),
                card("¿Qué procedimiento antirreflujo es de elección en un paciente con ERGE severo comprobado e IMC >=35 kg/m²?", "El bypass gástrico laparoscópico en Y de Roux, ya que controla el reflujo y la obesidad evitando las altas tasas de falla de una funduplicatura aislada."),
                card("¿Cuál es el hallazgo característico de un 'slipped Nissen' en el esofagograma baritado y qué clínica produce?", "Imagen gástrica en 'reloj de arena' por deslizamiento del estómago proximal a través de la envoltura, provocando disfagia tardía y recurrencia del reflujo."),
            ],
            "preguntas": [
                preg(
                    "De acuerdo con el Consenso de Lyon 2.0, ¿cuál de los siguientes hallazgos confirma por sí solo evidencia concluyente de ERGE accionable para valorar cirugía antirreflujo?",
                    [
                        "Esofagitis erosiva grado B de Los Ángeles en endoscopía alta",
                        "Esofagitis erosiva grado A aislada sin pHmetría",
                        "Tiempo de exposición ácida de 4.5 % sin síntomas asociados",
                        "Pirosis esporádica que no responde a doble dosis de IBP con endoscopía normal",
                    ],
                    0,
                    "El Consenso de Lyon 2.0 elevó la esofagitis grado B de Los Ángeles a criterio concluyente de ERGE junto con grados C, D, Barrett confirmado y AET >6 %.",
                ),
                preg(
                    "Una paciente de 59 años con hernia hiatal grande consulta por disnea posprandial y hemoglobina de 9.1 g/dL con ferritina baja. La tomografía muestra la unión esofagogástrica en el mediastino junto con dos tercios del estómago y el colon transverso. ¿Cómo se clasifica esta hernia?",
                    [
                        "Hernia hiatal tipo I por deslizamiento",
                        "Hernia hiatal tipo IV",
                        "Hernia hiatal tipo II paraesofágica pura",
                        "Hernia diafragmática traumática de Bochdalek",
                    ],
                    1,
                    "La migración de un órgano abdominal adicional al estómago (como colon transverso, bazo o páncreas) define una hernia hiatal tipo IV.",
                ),
                preg(
                    "¿Cuál es el objetivo principal de realizar una manometría esofágica de alta resolución antes de programar una funduplicatura laparoscópica de Nissen?",
                    [
                        "Medir la longitud exacta del esófago de Barrett para decidir ablación",
                        "Sustituir por completo la necesidad de endoscopía digestiva alta",
                        "Descartar acalasia o trastornos obstructivos y evaluar la contractilidad para decidir envoltura total vs. parcial",
                        "Cuantificar la producción basal de ácido clorhídrico en células parietales",
                    ],
                    2,
                    "La MAR descarta acalasia/pseudoacalasia y evalúa la potencia peristáltica y reserva contráctil, evitando disfagia severa tras un Nissen 360°.",
                ),
                preg(
                    "Durante la reparación laparoscópica de una hernia paraesofágica tipo III, tras una disección mediastinal extensa hasta las venas pulmonares inferiores, la unión esofagogástrica se retrae inmediatamente hacia el hiato dejando solo 1 cm de esófago intraabdominal. ¿Qué maniobra quirúrgica está indicada?",
                    [
                        "Fijar la funduplicatura dentro del mediastino sin cerrar los pilares",
                        "Abandonar el procedimiento y realizar esofagectomía transhiatal inmediata",
                        "Realizar únicamente sección del nervio vago posterior para ganar longitud",
                        "Confeccionar una gastroplastia en cuña de Collis para crear un neoesófago tubular sin tensión",
                    ],
                    3,
                    "Ante un esófago corto verdadero que impide lograr >=2.5–3 cm de esófago intraabdominal sin tensión, la gastroplastia de Collis evita la recurrencia axial.",
                ),
                preg(
                    "Un paciente de 51 años con ERGE comprobado (AET 12 %) y hernia tipo I presenta en la MAR 80 % de degluciones inefectivas sin respuesta aumentada a las degluciones rápidas múltiples. ¿Cuál es la cirugía antirreflujo más recomendable?",
                    [
                        "Funduplicatura laparoscópica parcial posterior de Toupet (270°)",
                        "Funduplicatura de Nissen apretada de 4 cm sin bujía",
                        "Cardiomiotomía de Heller sin funduplicatura",
                        "Manga gástrica laparoscópica calibrada sobre bujía 36 Fr",
                    ],
                    0,
                    "En motilidad esofágica inefectiva con baja reserva contráctil, la funduplicatura parcial de Toupet 270° controla el reflujo con menor riesgo de disfagia que un Nissen 360°.",
                ),
                preg(
                    "Un varón de 42 años con IMC de 39 kg/m², diabetes tipo 2 y esofagitis grado C con AET de 14 % solicita tratamiento quirúrgico definitivo de su reflujo. ¿Qué procedimiento ofrece el mejor control integral y menor recurrencia?",
                    [
                        "Funduplicatura de Nissen laparoscópica aislada",
                        "Bypass gástrico laparoscópico en Y de Roux",
                        "Manga gástrica laparoscópica aislada",
                        "Gastropexia anterior aislada sin cruroplastia",
                    ],
                    1,
                    "Con IMC >=35 kg/m² y ERGE severo, el bypass gástrico en Y de Roux reduce peso, mejora diabetes y controla el reflujo mucho mejor que Nissen o manga gástrica (que empeora ERGE).",
                ),
                preg(
                    "En el día 1 posoperatorio de una funduplicatura de Nissen laparoscópica, el paciente refiere náusea intensa y presenta dos episodios de arcadas violentas seguidos de dolor retroesternal súbito e intolerancia a su propia saliva. ¿Qué complicación aguda debes sospechar en primer lugar?",
                    [
                        "Síndrome de dumping tardío hipoglucémico",
                        "Esofagitis candidiásica oportunista",
                        "Dehiscencia crural con herniación intratorácica aguda de la funduplicatura",
                        "Estenosis péptica crónica por recurrencia ácida",
                    ],
                    2,
                    "Las arcadas violentas posoperatorias generan presión intraabdominal extrema que puede romper la cruroplastia y herniar de forma aguda la envoltura al tórax, exigiendo esofagograma urgente y reintervención temprana.",
                ),
                preg(
                    "¿Cuál de las siguientes medidas técnicas intraoperatorias reduce específicamente el riesgo de torsión gástrica y tensión durante una funduplicatura laparoscópica de Nissen?",
                    [
                        "Preservar intacto el saco herniario mediastinal para amortiguar el hiato",
                        "Construir una envoltura de 5 cm de longitud sin utilizar bujía intraesofágica",
                        "Colocar malla de polipropileno circunferencial pegada a la pared esofágica",
                        "Seccionar los vasos gástricos cortos y verificar movilidad del fondo con la maniobra del lustrabotas",
                    ],
                    3,
                    "La sección de vasos cortos libera completamente el fondo gástrico y la maniobra del lustrabotas confirma una envoltura floja, simétrica y libre de tensión.",
                ),
            ],
            "caso": {
                "titulo": "Cirugía antirreflujo R2: de la valoración funcional al posoperatorio",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Evaluas en consulta a un varón de 53 años con 6 años de pirosis y regurgitación posprandial persistente pese a esomeprazol 40 mg cada 12 horas. Su IMC es 27 kg/m². La endoscopía reporta hernia hiatal tipo III de 5 cm y esofagitis grado C de Los Ángeles (biopsias sin displasia). ¿Qué estudios solicitas antes de programar quirófano?",
                        "opciones": [
                            {"t": "Llevarlo directamente a Nissen 360° sin estudios adicionales porque la esofagitis grado C basta", "ok": False, "ir": "n1", "fb": "Incompleto: aunque LA grado C confirma ERGE según Lyon 2.0, nunca debes operar sin manometría de alta resolución para descartar acalasia o hipomotilidad severa."},
                            {"t": "Manometría esofágica de alta resolución y esofagograma baritado (o TC toracoabdominal) para evaluar motilidad y anatomía de la hernia tipo III", "ok": True, "ir": "n2", "fb": "Correcto: LA grado C ya confirma ERGE objetiva, pero la MAR es obligatoria para elegir la envoltura y el estudio contrastado mapea la hernia tipo III."},
                            {"t": "Gammagrama hepatobiliar HIDA y colonoscopía como únicos estudios preoperatorios", "ok": False, "ir": "n1", "fb": "No evalúan la fisiología esofágica ni la anatomía hiatal necesarias para planificar una cirugía antirreflujo segura."},
                        ],
                    },
                    "n2": {
                        "texto": "La manometría descarta acalasia (IRP normal) pero reporta motilidad esofágica inefectiva en 70 % de las degluciones con baja reserva contráctil. El esofagograma confirma hernia hiatal tipo III con unión esofagogástrica 4 cm arriba del hiato. ¿Cuál es la estrategia quirúrgica laparoscópica óptima?",
                        "opciones": [
                            {"t": "Reducción herniaria, escisión completa del saco, movilización mediastinal (>=3 cm esófago intraabdominal), cruroplastia posterior y funduplicatura parcial de Toupet 270°", "ok": True, "ir": "n3", "fb": "Excelente decisión R2: combinas reparación anatómica completa de la hernia tipo III con una envoltura parcial de 270° adaptada a la hipomotilidad."},
                            {"t": "Funduplicatura de Nissen apretada de 360° y 4 cm sin resecar el saco herniario", "ok": False, "ir": "n2", "fb": "Doble error: dejar el saco aumenta la recurrencia y un Nissen largo/apretado en hipomotilidad genera disfagia grave."},
                            {"t": "Colocar una malla de polipropileno circunferencial rodeando el esófago sin realizar funduplicatura", "ok": False, "ir": "n2", "fb": "Contraindicado: la malla sintética permanente alrededor del esófago acarrea alto riesgo de erosión intraluminal."},
                        ],
                    },
                    "n3": {
                        "texto": "A las 8 horas posoperatorias en recuperación, el paciente está estable hemodinámicamente pero comienza con náuseas moderadas. ¿Qué orden posoperatoria inmediata protege más tu cruroplastia y tu funduplicatura?",
                        "opciones": [
                            {"t": "Iniciar de inmediato dieta normal con bebidas gaseosas para probar el paso de la envoltura", "ok": False, "ir": "n3", "fb": "Peligroso: sólidos y gas en el primer día favorecen impactación, distensión gástrica y arcadas que rompen la reparación."},
                            {"t": "Administrar antieméticos programados agresivos (ondansetrón/dexametasona según protocolo), analgesia sin exceso de opioides y progresión gradual a líquidos claros/dieta blanda", "ok": True, "ir": "fin", "fb": "Manejo impecable: prevenir el vómito y las arcadas evita la herniación aguda de la funduplicatura y asegura una convalecencia segura."},
                            {"t": "Colocar a ciegas una sonda nasogástrica gruesa 18 Fr sin visualización en caso de cualquier molestia", "ok": False, "ir": "n3", "fb": "Riesgoso: pasar sondas a ciegas sobre una reparación recién hecha puede perforar el esófago distal o desarmar la funduplicatura; si se requiere descompresión, hazlo guiado por endoscopía."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste Lyon 2.0, manometría de alta resolución, técnica laparoscópica en hernia tipo III y profilaxis antiemética posoperatoria.",
                    },
                },
            },
            "guias": [
                {"nombre": "Lyon Consensus 2.0 — Updates to the Modern Diagnosis of GERD (Gut)", "anio": 2024, "url": "https://doi.org/10.1136/gutjnl-2023-330616"},
                {"nombre": "SAGES — Guidelines for the Surgical Treatment of Gastroesophageal Reflux (GERD)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34282500/"},
                {"nombre": "SAGES — Guidelines for the Management of Hiatal Hernia", "anio": 2013, "url": "https://pubmed.ncbi.nlm.nih.gov/24018762/"},
                {"nombre": "ACG — Clinical Guideline for the Diagnosis and Management of Gastroesophageal Reflux Disease", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/34807007/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b1-trastornos-motores-diverticulos",
            "numero": 2,
            "anio": "R2",
            "bloque": 1,
            "titulo": "Trastornos motores del esófago y divertículos",
            "subtitulo": "Acalasia (Chicago v4.0 tipos I–III, puntaje de Eckardt, esofagograma), miotomía de Heller con Dor/Toupet frente a POEM y manejo de divertículos de Zenker y epifrénicos",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Clasificación de Chicago v4.0 en acalasia, esofagograma en pico de pájaro, miotomía de Heller frente a POEM y divertículos de Zenker y epifrénico",
            "preguntaInicial": "Un hombre de 41 años con disfagia progresiva a sólidos y líquidos de 18 meses, regurgitación de alimento no digerido y puntaje de Eckardt de 8 presenta esofagograma en pico de pájaro y manometría de alta resolución compatible con acalasia tipo III: ¿por qué debes descartar primero pseudoacalasia y por qué el subtipo de Chicago define si eliges miotomía de Heller con funduplicatura parcial o POEM?",
            "resumen": {
                "intro": "Los trastornos motores primarios del esófago y los divertículos por pulsión comparten una base fisiopatológica común: la obstrucción funcional al vaciamiento esofágico por disfunción neuromuscular de los esfínteres o del cuerpo esofágico. Para el residente de Cirugía General R2, el abordaje moderno exige dominar la clasificación de Chicago versión 4.0, cuantificar la gravedad sintomática mediante el puntaje de Eckardt, comparar con rigor la cardiomiotomía laparoscópica de Heller con funduplicatura parcial frente a la miotomía endoscópica peroral (POEM) y reconocer por qué la miotomía muscular es el pilar imprescindible tanto en el divertículo de Zenker como en los divertículos epifrénicos.",
                "secciones": [
                    {
                        "titulo": "Fisiopatología de la acalasia, diagnóstico y clasificación de Chicago v4.0",
                        "rotulos": [
                            "Plexo de Auerbach",
                            "Descartar pseudoacalasia",
                            "Chicago v4.0 tipos I–III",
                            "Eckardt y esofagograma",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b1-svg-trastornos-motores",
                            "Resumen operativo de acalasia (Chicago v4.0), selección entre Heller y POEM, divertículo de Zenker y divertículo epifrénico.",
                        ),
                        "puntos": [
                            "La acalasia idiopática se produce por degeneración inflamatoria selectiva de las neuronas inhibitorias nitrinérgicas y productoras de péptido intestinal vasoactivo en el plexo mientérico de Auerbach. La pérdida de inhibición desencadena dos defectos cardinales: falla de relajación del esfínter esofágico inferior (EEI) durante la deglución y pérdida completa de la peristalsis propagada del cuerpo esofágico, con estasis alimentaria y dilatación progresiva.",
                            "Todo paciente con sospecha de acalasia requiere endoscopía digestiva alta con retroflexión cuidadosa del cardias —y tomografía o ultrasonido endoscópico cuando existe edad mayor de 55 años, evolución menor de 6 meses o pérdida ponderal rápida— para descartar pseudoacalasia secundaria a adenocarcinoma de la unión esofagogástrica, linfoma o compresión extrínseca, así como enfermedad de Chagas en zonas endémicas.",
                            "La manometría de alta resolución bajo la clasificación de Chicago v4.0 establece el diagnóstico definitivo combinando presión de relajación integrada (IRP) elevada en posición supina y erguida con 100 % de peristalsis fallida en tres subtipos pronósticos: tipo I (clásica, sin presurización esofágica), tipo II (presurización panesofágica en al menos 20 % de las degluciones, con la mayor tasa de éxito terapéutico) y tipo III (espástica, con al menos 20 % de contracciones prematuras definidas por latencia distal menor de 4.5 segundos).",
                            "La gravedad clínica se objetiva con el puntaje de Eckardt (0 a 12 puntos sumando 0–3 por disfagia, regurgitación, dolor torácico y pérdida de peso), considerándose éxito o remisión clínica un puntaje igual o menor a 3 tras el tratamiento. El esofagograma baritado minutado complementa la evaluación mostrando estrechamiento liso distal en 'pico de pájaro', dilatación o esófago sigmoideo terminal y altura de columna de bario retenida al minuto 1, 2 y 5.",
                        ],
                    },
                    {
                        "titulo": "Cardiomiotomía laparoscópica de Heller y funduplicatura parcial",
                        "rotulos": [
                            "Extensión de miotomía",
                            "Protección mucosa",
                            "Dor 180° vs. Toupet 270°",
                            "Resultados a largo plazo",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "Preparación preoperatoria del paciente con acalasia: dieta líquida previa, lavado esofágico y prevención de broncoaspiración en la inducción.",
                        ),
                        "puntos": [
                            "La preparación preoperatoria exige dieta líquida clara por 48 horas e intubación de secuencia rápida porque el esófago dilatado retiene residuos sólidos con alto riesgo de aspiración durante la inducción anestésica. La cardiomiotomía laparoscópica de Heller divide de forma longitudinal tanto las fibras musculares longitudinales como las circulares internas en la cara anterior del esófago distal sin lesionar la submucosa ni la mucosa subyacente.",
                            "La extensión correcta de la miotomía determina la durabilidad del alivio: debe abarcar al menos 6 cm sobre el esófago distal y prolongarse de 2 a 3 cm sobre el estómago proximal atravesando por completo las fibras oblicuas en cabestrillo del cardias. Una miotomía gástrica demasiado corta constituye la causa técnica más frecuente de disfagia persistente o recurrencia temprana tras Heller.",
                            "Durante la disección muscular se evita el uso excesivo de energía monopolar cerca de la mucosa para prevenir perforación térmica diferida; si ocurre una microperforación mucosa intraoperatoria se repara de inmediato con sutura absorbible fina 4-0 y se verifica hermeticidad con endoscopía e insuflación sumergida. Al completar la miotomía, la abolición total del EEI deja al paciente expuesto a reflujo severo si no se agrega una barrera antirreflujo.",
                            "Por ello las guías SAGES y ACG recomiendan asociar sistemáticamente una funduplicatura parcial: Dor anterior de 180 grados (que además cubre y protege la mucosa expuesta si existió microperforación y evita disección posterior extensa) o Toupet posterior de 270 grados (que mantiene separados los bordes de la miotomía). Nunca se realiza un Nissen de 360 grados en acalasia debido al riesgo prohibitivo de obstrucción y disfagia severa en un esófago aperistáltico.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una cardiomiotomía laparoscópica de Heller ocurre una perforación puntiforme de 3 mm en la mucosa del esófago distal al seccionar las fibras circulares. ¿Cuál es la reparación intraoperatoria y qué funduplicatura parcial prefieres añadir?",
                            "respuesta": "Se cierra primariamente el defecto mucoso con puntos separados de sutura absorbible fina (4-0 o 5-0), se confirma ausencia de fuga mediante endoscopía intraoperatoria con prueba neumática bajo agua y se realiza una funduplicatura anterior de Dor (180 grados) para parchear biológicamente la zona reparada.",
                        },
                    },
                    {
                        "titulo": "POEM, dilatación neumática graduada y toxina botulínica",
                        "rotulos": [
                            "Técnica de POEM",
                            "Superioridad en tipo III",
                            "Riesgo de ERGE pos-POEM",
                            "Dilatación y toxina botulínica",
                        ],
                        "puntos": [
                            "La miotomía endoscópica peroral (POEM) es un procedimiento endoscópico del tercer espacio que consiste en crear una incisión mucosa en el esófago medio, disecar un túnel submucoso descendente hasta 2–3 cm en el cardias gástrico, realizar la miotomía selectiva de las fibras circulares (o de espesor total) desde adentro y cerrar la entrada mucosa con clips endoscópicos sin incisiones abdominales.",
                            "Según las guías SAGES y ACG, en la acalasia tipos I y II el POEM y la miotomía laparoscópica de Heller con funduplicatura parcial logran tasas equivalentes de éxito clínico cercano al 85–92 % a dos años. Sin embargo, en la acalasia tipo III espástica el POEM constituye la terapia de elección porque permite extender la miotomía proximalmente a lo largo de todo el segmento espástico del cuerpo esofágico (10–15 cm), algo anatómicamente difícil por laparoscopía abdominal.",
                            "La principal desventaja del POEM frente a Heller con Dor o Toupet es la ausencia de un procedimiento antirreflujo acompañante: el reflujo ácido objetivo y la esofagitis erosiva pos-POEM alcanzan tasas de 30 a 45 %, obligando a consejería preoperatoria explícita, vigilancia endoscópica y con frecuencia terapia crónica con inhibidores de bomba de protones.",
                            "La dilatación neumática graduada con balones rígidos de 30, 35 y 40 mm logra buena eficacia especialmente en acalasia tipo II y pacientes mayores, aunque requiere con frecuencia sesiones repetidas y conlleva riesgo de perforación esofágica de 1 a 3 %. La inyección endoscópica de toxina botulínica en el EEI produce alivio transitorio (3 a 6 meses) y provoca fibrosis submucosa que dificulta cirugías posteriores, por lo que se reserva exclusivamente para pacientes ancianos o con comorbilidad prohibitiva.",
                        ],
                    },
                    {
                        "titulo": "Otros trastornos motores y enfermedad terminal (megaesófago)",
                        "rotulos": [
                            "EGJOO y espasmo distal",
                            "Esófago hipercontráctil",
                            "Falla de miotomía previa",
                            "Esofagectomía de rescate",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Precisión técnica en cierre de perforaciones mucosas, suturas de funduplicatura parcial y reconstrucción esofágica.",
                        ),
                        "puntos": [
                            "La obstrucción al flujo de la unión esofagogástrica (EGJOO) combina IRP elevada con peristalsis preservada; Chicago v4.0 exige síntomas relevantes más un estudio confirmatorio (esofagograma minutado o planimetría FLIP) y descartar causas mecánicas como hernia hiatal, estenosis o uso crónico de opioides antes de considerarla clínicamente accionable.",
                            "El espasmo esofágico distal (>=20 % contracciones prematuras con IRP normal) y el esófago hipercontráctil o 'jackhammer' (>=20 % degluciones con DCI >8,000 mmHg·s·cm) se tratan inicialmente con medidas médicas: descartar ERGE asociado, bloqueadores de canales de calcio, nitratos o neuromoduladores del dolor; el POEM de miotomía larga se reserva solo para casos refractarios seleccionados.",
                            "Cuando reaparece disfagia tras una miotomía previa (Eckardt >3), el estudio con esofagograma minutado, endoscopía y manometría distingue entre miotomía incompleta (causa más común), cicatrización fibrosa, funduplicatura demasiado apretada o estenosis péptica por reflujo. El rescate puede efectuarse mediante dilatación neumática, POEM en una orientación opuesta (posterior) o nueva miotomía laparoscópica.",
                            "En el esófago terminal sigmoideo gravemente dilatado (>6–7 cm) con tortuosidad severa, retención masiva, desnutrición o episodios repetidos de neumonía aspirativa refractarios a miotomía previa, la esofagectomía subtotal con ascenso gástrico puede ser necesaria como tratamiento definitivo, recordando además que la acalasia de larga evolución incrementa moderadamente el riesgo de carcinoma epidermoide esofágico.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 37 años con acalasia tipo III (Chicago v4.0) y puntaje de Eckardt de 9 presenta espasmo proximal en los 12 cm distales del esófago y solicita el procedimiento con mayor tasa de control del dolor torácico y la disfagia. ¿Qué opción terapéutica le recomiendas y qué seguimiento posprocedimiento debes advertirle?",
                            "respuesta": "Se recomienda POEM (miotomía endoscópica peroral) porque permite una miotomía larga calibrada a medida del segmento espástico de 12 cm, superando al Heller estándar en acalasia tipo III. Debe advertirse el riesgo elevado de ERGE pos-POEM y la probable necesidad de inhibidores de bomba de protones y control endoscópico.",
                        },
                    },
                    {
                        "titulo": "Divertículo de Zenker: anatomía del triángulo de Killian y manejo",
                        "rotulos": [
                            "Triángulo de Killian",
                            "Clínica y signo de Boyce",
                            "Abordaje abierto cervical",
                            "Septotomía endoscópica y Z-POEM",
                        ],
                        "puntos": [
                            "El divertículo de Zenker es un pseudodivertículo (formado por mucosa y submucosa sin capa muscular propia) originado por pulsión en el triángulo de Killian, una zona de debilidad anatómica posterior situada entre las fibras oblicuas del músculo constrictor faríngeo inferior (tirofaríngeo) por arriba y las fibras transversales del músculo cricofaríngeo por debajo, secundaria a falta de relajación o hipertensión del esfínter esofágico superior.",
                            "Afecta característicamente a adultos mayores de 65 años y se manifiesta con disfagia orofaríngea de transferencia, regurgitación tardía de alimentos no digeridos, halitosis marcada, tos nocturna y neumonías por broncoaspiración; ocasionalmente se palpa una masa cervical izquierda fluctuante con gorjeo a la compresión (signo de Boyce). El diagnóstico de elección es el esofagograma baritado con proyecciones laterales dinámicas, evitando endoscopía a ciegas por riesgo de perforación del fondo diverticular.",
                            "Todo tratamiento quirúrgico eficaz debe incluir obligatoriamente la miotomía completa del músculo cricofaríngeo para eliminar la obstrucción funcional que originó el saco. En el abordaje abierto por cervicotomía lateral izquierda a lo largo del borde anterior del esternocleidomastoideo (protegiendo el nervio laríngeo recurrente), los sacos pequeños (<2 cm) pueden tratarse con cricofaringomiotomía sola, los medianos con diverticulopexia y los grandes con diverticulectomía con engrapadora lineal más miotomía.",
                            "Las técnicas endoscópicas mínimamente invasivas —diverticulotomía rígida con engrapadora lineal (técnica de Collard) o septotomía flexible y Z-POEM— dividen el tabique común entre el divertículo y la luz esofágica (que contiene al músculo cricofaríngeo), creando una cavidad continua que drena libremente. Ofrecen recuperación muy rápida y baja morbilidad en divertículos de 2 a 5 cm, mientras el abordaje abierto conserva ventaja en divertículos muy grandes, exposición cervical difícil o recurrencias.",
                        ],
                    },
                    {
                        "titulo": "Divertículos del cuerpo esofágico: epifrénicos y por tracción",
                        "rotulos": [
                            "Divertículo epifrénico",
                            "Trastorno motor asociado",
                            "Tríada quirúrgica obligada",
                            "Divertículos medioesofágicos",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-perioperatorio-mins",
                            "Vigilancia perioperatoria estrecha tras cirugía esofágica para detección temprana de fuga, mediastinitis y complicaciones cardiopulmonares.",
                        ),
                        "puntos": [
                            "Los divertículos epifrénicos son pseudodivertículos por pulsión localizados en los 10 cm distales del esófago —con predominio hacia la pared posterolateral derecha— que se asocian en más del 75 a 90 % de los casos a un trastorno motor esofágico subyacente como acalasia, espasmo esofágico distal o esófago hipercontráctil. Por esta razón el estudio preoperatorio debe incluir siempre esofagograma, endoscopía y manometría de alta resolución.",
                            "Los divertículos epifrénicos pequeños y verdaderamente asintomáticos no requieren cirugía, pues su tasa anual de progresión o complicaciones es baja frente a la morbilidad no despreciable de la resección esofágica. La intervención se indica en pacientes con disfagia significativa, regurgitación frecuente, pérdida ponderal o broncoaspiración recurrente atribuible al divertículo y al trastorno motor concomitante.",
                            "El estándar quirúrgico laparoscópico transhiatal (o toracoscópico derecho si es muy alto) sigue una tríada irrenunciable: diverticulectomía con engrapadora lineal calibrada sobre bujía (evitando estenosis esofágica), miotomía longitudinal larga del esófago distal extendida al cardias en la pared contralateral a la línea de grapas (habitualmente anterior) y funduplicatura parcial de Dor o Toupet. Omitir la miotomía eleva las tasas de fuga de la línea de grapas hasta 20–30 % por persistencia de alta presión intraluminal.",
                            "En contraste, los divertículos del tercio medio esofágico suelen ser divertículos verdaderos (todas las capas de la pared) producidos por tracción inflamatoria de ganglios mediastinales cicatrizados por tuberculosis o histoplasmosis; generalmente son asintomáticos y rara vez ameritan cirugía salvo fístula broncoesofágica, hemorragia o obstrucción confirmada.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Subtipos de acalasia (Chicago v4.0) y selección terapéutica",
                    "columnas": ["Subtipo Chicago v4.0", "Hallazgo manométrico clave", "Respuesta esperada", "Tratamiento de primera línea"],
                    "filas": [
                        ["Tipo I (clásica)", "IRP alta + 100 % aperistalsis sin presurización", "Alta (~80–85 %)", "Heller + Dor/Toupet o POEM (dilatación neumática alternativa)"],
                        ["Tipo II (panesofágica)", "IRP alta + presurización panesofágica >=20 %", "La más alta (~90–95 %)", "Heller + Dor/Toupet, POEM o dilatación neumática graduada"],
                        ["Tipo III (espástica)", "IRP alta + >=20 % contracciones prematuras (DL <4.5 s)", "Menor con Heller estándar", "POEM (permite miotomía proximal larga a medida del espasmo)"],
                    ],
                },
                "banderas_rojas": [
                    "Diagnosticar acalasia idiopática sin endoscopía con retroflexión del cardias (y TC/USE si >55 años o evolución <6 meses), pasando por alto una pseudoacalasia maligna.",
                    "Realizar una funduplicatura de Nissen 360° tras miotomía de Heller en un esófago aperistáltico, provocando disfagia obstructiva severa.",
                    "Omitir la funduplicatura parcial tras una miotomía de Heller laparoscópica o no advertir el riesgo de reflujo crónico tras un POEM.",
                    "Resecar un divertículo de Zenker o un divertículo epifrénico sin realizar la miotomía muscular acompañante, lo cual dispara las fugas anastomóticas y recurrencias.",
                    "Introducir una sonda nasogástrica o un endoscopio a ciegas en un paciente con sospecha clínica de divertículo de Zenker por riesgo de perforación cervical.",
                ],
                "perlas": [
                    "En Chicago v4.0, la acalasia tipo II (presurización panesofágica) posee el mejor pronóstico terapéutico y la tipo III (espástica) responde mejor a POEM.",
                    "Un puntaje de Eckardt igual o menor a 3 define la remisión clínica exitosa después de cualquier tratamiento de la acalasia.",
                    "La miotomía de Heller debe extenderse al menos 6 cm en el esófago distal y 2–3 cm sobre el estómago para seccionar las fibras en cabestrillo del cardias.",
                    "La funduplicatura anterior de Dor (180°) es especialmente útil tras Heller porque además sirve de parche biológico si hubo una microperforación mucosa.",
                    "El divertículo de Zenker emerge en el triángulo de Killian (entre los músculos tirofaríngeo y cricofaríngeo) y siempre exige cricofaringomiotomía.",
                    "En un divertículo epifrénico sintomático la regla de oro es triple: diverticulectomía + miotomía contralateral larga + funduplicatura parcial.",
                ],
            },
            "guion": {
                "entrada": "En este segundo tema de Cirugía General R2 analizaremos los trastornos motores del esófago y los divertículos por pulsión: desde la clasificación de Chicago versión cuatro y el puntaje de Eckardt hasta la decisión entre cardiomiotomía de Heller, miotomía endoscópica peroral y el manejo de los divertículos de Zenker y epifrénicos.",
                "puentes": [
                    "Empecemos revisando la fisiopatología de la acalasia, cómo descartar pseudoacalasia maligna y cómo interpretar los tres subtipos de Chicago versión cuatro.",
                    "Avancemos al quirófano para detallar la técnica de cardiomiotomía laparoscópica de Heller, su extensión hacia el cardias y la elección entre Dor y Toupet.",
                    "Comparemos ahora la miotomía endoscópica peroral frente a la cirugía laparoscópica, la dilatación neumática graduada y el papel limitado de la toxina botulínica.",
                    "Revisemos los trastornos espásticos, la obstrucción de la unión esofagogástrica y las estrategias de rescate cuando falla una miotomía previa o existe megaesófago.",
                    "Subamos al cuello para estudiar el divertículo de Zenker en el triángulo de Killian y contrastar la cervicotomía abierta frente a la septotomía endoscópica.",
                    "Concluiremos con los divertículos epifrénicos y su regla quirúrgica indivisible: resecar el saco, practicar miotomía contralateral y proteger con funduplicatura parcial.",
                ],
                "cierre": "Recordar que tanto en la acalasia como en los divertículos por pulsión el problema primario reside en una obstrucción muscular funcional te garantiza planear siempre la miotomía adecuada y evitar recurrencias o fugas prevenibles.",
            },
            "tarjetas": [
                card("¿Qué lesión histopatológica en el plexo mientérico de Auerbach origina la acalasia idiopática?", "La degeneración selectiva de neuronas inhibitorias nitrinérgicas y productoras de VIP, provocando falla de relajación del EEI y aperistalsis esofágica."),
                card("¿Qué signos de alarma clínica obligan a descartar pseudoacalasia maligna antes de tratar una acalasia aparente?", "Edad mayor de 55 años, evolución rápida menor de 6 meses y pérdida de peso marcada, exigiendo endoscopía con retroflexión y TC o ultrasonido endoscópico."),
                card("En la clasificación de Chicago v4.0, ¿qué caracteriza a la acalasia tipo II y cuál es su importancia pronóstica?", "IRP elevada + 100 % aperistalsis con presurización panesofágica en >=20 % de las degluciones; es el subtipo con la mejor tasa de respuesta terapéutica."),
                card("¿Qué criterio manométrico define a la acalasia tipo III en Chicago v4.0 y cuál es su terapia de primera línea?", "IRP elevada con >=20 % de contracciones prematuras/espásticas (latencia distal <4.5 s); el POEM es preferido porque permite una miotomía proximal larga a medida."),
                card("¿Qué cuatro síntomas integra el puntaje de Eckardt y qué valor define remisión clínica tras tratamiento?", "Disfagia, regurgitación, dolor torácico y pérdida de peso (0–3 puntos cada uno, máximo 12); un puntaje <=3 define remisión clínica exitosa."),
                card("¿Cuál es la extensión anatómica recomendada de la cardiomiotomía laparoscópica de Heller?", "Al menos 6 cm sobre el esófago distal y de 2 a 3 cm sobre el estómago proximal para dividir completamente las fibras oblicuas del cardias."),
                card("¿Por qué se añade una funduplicatura parcial (Dor 180° o Toupet 270°) y nunca un Nissen 360° tras la miotomía de Heller?", "La funduplicatura parcial controla el reflujo posmiotomía sin obstruir un esófago aperistáltico, mientras un Nissen 360° genera disfagia severa."),
                card("¿Cuál es el principal efecto adverso a mediano plazo del POEM en comparación con la miotomía de Heller con funduplicatura parcial?", "Una incidencia significativamente mayor de enfermedad por reflujo gastroesofágico objetivo y esofagitis erosiva (30–45 %) al no incluir barrera antirreflujo."),
                card("¿En qué pacientes con acalasia se reserva hoy la inyección endoscópica de toxina botulínica en el EEI?", "Exclusivamente en pacientes ancianos o con alto riesgo quirúrgico no candidatos a Heller, POEM ni dilatación neumática, pues su efecto dura solo 3–6 meses."),
                card("¿Cuáles son los límites musculares anatómicos del triángulo de Killian donde se origina el divertículo de Zenker?", "Por arriba las fibras oblicuas del músculo tirofaríngeo (constrictor faríngeo inferior) y por debajo las fibras transversales del músculo cricofaríngeo."),
                card("¿Qué gesto quirúrgico es indispensable en cualquier abordaje del divertículo de Zenker (abierto o endoscópico)?", "La cricofaringomiotomía completa (sección del músculo cricofaríngeo) para eliminar la obstrucción funcional del esfínter esofágico superior y evitar recurrencia o fuga."),
                card("¿Cuál es la tríada quirúrgica estándar para un divertículo epifrénico sintomático asociado a trastorno motor?", "Diverticulectomía calibrada sobre bujía + miotomía esofágica larga en la pared contralateral (extendida al cardias) + funduplicatura parcial antirreflujo."),
            ],
            "preguntas": [
                preg(
                    "Un hombre de 64 años consulta por disfagia progresiva a sólidos y líquidos de 4 meses de evolución acompañada de pérdida de 11 kg. El esofagograma muestra estrechamiento distal en pico de pájaro. ¿Cuál es el paso diagnóstico prioritario inmediato?",
                    [
                        "Programar directamente dilatación neumática de 40 mm sin endoscopía",
                        "Realizar endoscopía digestiva alta con retroflexión del cardias y TC/USE para descartar pseudoacalasia neoplásica",
                        "Iniciar toxina botulínica intramuscular como prueba terapéutica",
                        "Indicar una funduplicatura laparoscópica de Nissen urgente",
                    ],
                    1,
                    "Edad >55 años, evolución corta (<6 meses) y pérdida ponderal severa obligan a descartar adenocarcinoma de la unión esofagogástrica (pseudoacalasia) antes de asumir acalasia idiopática.",
                ),
                preg(
                    "De acuerdo con la clasificación de Chicago v4.0, un paciente con IRP elevada, 100 % de peristalsis fallida y presurización panesofágica en el 65 % de las degluciones corresponde a:",
                    [
                        "Acalasia tipo II, subtipo con la mejor tasa de respuesta terapéutica",
                        "Acalasia tipo I clásica",
                        "Acalasia tipo III espástica",
                        "Esófago hipercontráctil en martillo neumático",
                    ],
                    0,
                    "La presurización panesofágica en >=20 % de las degluciones con IRP alta y aperistalsis define la acalasia tipo II, que alcanza las mayores tasas de remisión clínica.",
                ),
                preg(
                    "¿Cuál de las siguientes intervenciones cuenta con recomendación preferencial en las guías SAGES y ACG para un paciente sano con acalasia tipo III (espástica)?",
                    [
                        "Inyección anual de toxina botulínica en los cuatro cuadrantes del cardias",
                        "Miotomía laparoscópica de Heller limitada a 3 cm sin funduplicatura",
                        "Miotomía endoscópica peroral (POEM) con miotomía proximal larga a medida",
                        "Esofagectomía subtotal de primera intención",
                    ],
                    2,
                    "El POEM permite extender la miotomía hacia arriba a lo largo del segmento espástico del cuerpo esofágico, logrando mejores tasas de éxito en acalasia tipo III que el Heller abdominal estándar.",
                ),
                preg(
                    "Un paciente operado hace un año de cardiomiotomía laparoscópica de Heller + Dor refiere persistencia de disfagia (Eckardt 6) y el esofagograma minutado muestra estasis a los 5 minutos con estrechamiento justo en el cardias. ¿Cuál es la causa técnica más frecuente de falla tras Heller?",
                    [
                        "Miotomía demasiado larga hacia el esófago torácico superior",
                        "Preservación del nervio vago posterior durante la disección hiatal",
                        "Uso de funduplicatura anterior de Dor en lugar de Nissen 360°",
                        "Extensión insuficiente de la miotomía sobre la vertiente gástrica (<2 cm), dejando fibras en cabestrillo intactas",
                    ],
                    3,
                    "Una miotomía gástrica corta (<2 cm) deja fibras oblicuas residuales del cardias y representa la causa más común de disfagia persistente o recurrente tras Heller.",
                ),
                preg(
                    "Un paciente de 74 años presenta disfagia orofaríngea, regurgitación de alimentos sin digerir horas después de comer, halitosis intensa y neumonías basales repetidas. ¿Dónde se localiza exactamente el defecto anatómico de su patología más probable?",
                    [
                        "En el triángulo de Killian, entre el músculo tirofaríngeo y el músculo cricofaríngeo",
                        "En la pared anterior del esófago medio a nivel de la carina traqueal",
                        "En la curvatura menor gástrica a 6 cm de la unión esofagogástrica",
                        "En el triángulo de Laimer por encima del músculo tirofaríngeo",
                    ],
                    0,
                    "El cuadro clásico corresponde a un divertículo de Zenker, pseudodivertículo por pulsión originado en el triángulo de Killian entre el constrictor inferior (tirofaríngeo) y el cricofaríngeo.",
                ),
                preg(
                    "¿Cuál es el estudio diagnóstico inicial de elección cuando se sospecha clínicamente un divertículo de Zenker?",
                    [
                        "Manometría esofágica con sonda rígida sin fluoroscopía",
                        "Esofagograma baritado dinámico con proyecciones laterales",
                        "Colocación diagnóstica de sonda nasogástrica de calibración 18 Fr",
                        "pHmetría esofágica ambulatoria de 24 horas",
                    ],
                    1,
                    "El esofagograma baritado demuestra el saco posterior, su cuello y la barra cricofaríngea con seguridad; instrumentar a ciegas conlleva riesgo de perforar el divertículo.",
                ),
                preg(
                    "Un varón de 58 años presenta un divertículo epifrénico derecho de 5.5 cm con disfagia y regurgitación graves; la manometría revela acalasia subyacente. ¿Qué estrategia quirúrgica minimiza el riesgo de fuga de la línea de grapas?",
                    [
                        "Diverticulectomía laparoscópica aislada sin tocar el EEI",
                        "Funduplicatura de Nissen 360° sin resecar el divertículo",
                        "Diverticulectomía sobre bujía + miotomía larga en la pared contralateral + funduplicatura parcial (Dor o Toupet)",
                        "Observación con inhibidores de bomba de protones únicamente",
                    ],
                    2,
                    "Omitir la miotomía en un divertículo epifrénico mantiene alta presión distal y dispara la tasa de fuga en la línea de grapas; la miotomía contralateral más funduplicatura parcial es obligatoria.",
                ),
                preg(
                    "¿Qué diferencia histológica distingue a los divertículos de Zenker y epifrénicos frente a los divertículos medioesofágicos clásicos por tracción?",
                    [
                        "Zenker y epifrénicos son neoplasias quísticas submucosas benignas",
                        "Los divertículos por tracción contienen solo mucosa sin capa muscular",
                        "Todos los divertículos esofágicos carecen por completo de recubrimiento epitelial",
                        "Zenker y epifrénicos son pseudodivertículos por pulsión (mucosa y submucosa), mientras los de tracción son divertículos verdaderos (todas las capas)",
                    ],
                    3,
                    "Los divertículos por pulsión hernian mucosa y submucosa a través de la muscular; los de tracción arrastran toda el espesor parietal por fibrosis ganglionar mediastinal.",
                ),
            ],
            "caso": {
                "titulo": "Decisión quirúrgica en acalasia y divertículo esofágico",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 46 años con disfagia a sólidos y líquidos desde hace 2 años, regurgitación frecuente y pérdida de 6 kg (Eckardt 8). El esofagograma muestra dilatación esofágica de 4.5 cm con estrechamiento distal en pico de pájaro. ¿Cuál es tu secuencia diagnóstica obligatoria antes de ofrecer tratamiento?",
                        "opciones": [
                            {"t": "Endoscopía digestiva alta con retroflexión del cardias para descartar pseudoacalasia y manometría esofágica de alta resolución (Chicago v4.0)", "ok": True, "ir": "n2", "fb": "Exacto: descartas lesiones estructurales/neoplásicas y clasificas el subtipo de Chicago v4.0 para personalizar la terapia."},
                            {"t": "Llevarla directamente a miotomía de Heller basándote solo en el esofagograma baritado", "ok": False, "ir": "n1", "fb": "Incorrecto: el esofagograma no descarta un cáncer submucoso del cardias ni distingue entre acalasia tipo II y tipo III espástica."},
                            {"t": "Indicar toxina botulínica inmediata en consultorio sin manometría", "ok": False, "ir": "n1", "fb": "La toxina botulínica no está indicada en una paciente joven y sana, y además genera fibrosis que complica una miotomía posterior."},
                        ],
                    },
                    "n2": {
                        "texto": "La endoscopía descarta neoplasia y la manometría confirma acalasia tipo II (IRP 29 mmHg, 100 % aperistalsis, presurización panesofágica en 80 %). La paciente te pregunta qué opción le ofrece alivio duradero con la menor probabilidad de reflujo ácido posoperatorio crónico. ¿Cuál es tu recomendación?",
                        "opciones": [
                            {"t": "Cardiomiotomía laparoscópica de Heller (6 cm esófago + 2–3 cm estómago) combinada con funduplicatura parcial de Dor 180° o Toupet 270°", "ok": True, "ir": "n3", "fb": "Excelente orientación basada en SAGES/ACG: en tipo II, Heller + funduplicatura parcial logra eficacia comparable a POEM pero con tasas mucho menores de ERGE."},
                            {"t": "Cardiomiotomía laparoscópica de Heller combinada con funduplicatura total de Nissen 360°", "ok": False, "ir": "n2", "fb": "Error técnico grave: un Nissen de 360 grados en un esófago aperistáltico provoca disfagia obstructiva persistente."},
                            {"t": "Miotomía endoscópica peroral garantizándole que no existe riesgo de reflujo gastroesofágico", "ok": False, "ir": "n2", "fb": "Incorrecto: aunque el POEM es altamente eficaz en tipo II, conlleva tasas de ERGE objetivo de 30–45 % que deben informarse con claridad."},
                        ],
                    },
                    "n3": {
                        "texto": "Durante la cardiomiotomía de Heller identificas que la mucosa distal queda intacta tras extender la miotomía 2.5 cm hacia el estómago. Al mes de evolución la paciente refiere comer sólidos blandos sin dolor ni regurgitación, con puntaje de Eckardt de 1. ¿Cómo interpretas su resultado y qué seguimiento planteas?",
                        "opciones": [
                            {"t": "Falla terapéutica porque el puntaje de Eckardt debe ser obligatoriamente cero", "ok": False, "ir": "n3", "fb": "No es falla: un puntaje de Eckardt <=3 define remisión clínica exitosa tras el tratamiento de la acalasia."},
                            {"t": "Remisión clínica exitosa (Eckardt <=3); mantener vigilancia clínica periódica, evaluación de síntomas de reflujo y control endoscópico según evolución a largo plazo", "ok": True, "ir": "fin", "fb": "Correcto: el éxito clínico se valida con Eckardt <=3 y la acalasia requiere seguimiento a largo plazo por riesgo de recurrencia tardía, reflujo o neoplasia esofágica."},
                            {"t": "Indicar dilatación neumática profiláctica de 40 mm en el mes 2 aunque esté asintomática", "ok": False, "ir": "n3", "fb": "Contraindicado: dilatar a una paciente en remisión expone innecesariamente a perforación esofágica."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Aplicaste la clasificación de Chicago v4.0, elegiste la técnica de Heller con funduplicatura parcial según la prioridad de la paciente y evaluaste la remisión con el puntaje de Eckardt.",
                    },
                },
            },
            "guias": [
                {"nombre": "Chicago Classification v4.0 — Esophageal Motility Disorders on High-Resolution Manometry", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/33595162/"},
                {"nombre": "ACG — Clinical Guidelines: Diagnosis and Management of Achalasia", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32773454/"},
                {"nombre": "SAGES — Guidelines for the Use of Peroral Endoscopic Myotomy (POEM) for the Treatment of Achalasia", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/33564964/"},
                {"nombre": "SAGES — Guidelines for the Surgical Treatment of Esophageal Achalasia", "anio": 2012, "url": "https://www.sages.org/publications/guidelines/guidelines-for-the-surgical-treatment-of-esophageal-achalasia/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b1-patologia-gastrica-benigna",
            "numero": 3,
            "anio": "R2",
            "bloque": 1,
            "titulo": "Patología gástrica benigna y complicaciones",
            "subtitulo": "Úlcera péptica refractaria (Johnson I–V), perforación y parche de Graham, estenosis pilórica, bezoares y síndrome de Rapunzel, vólvulo gástrico (Borchardt) y gastrostomía/yeyunostomía",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Clasificación de Johnson I–V, parche de Graham con biopsia gástrica, estenosis pilórica, síndrome de Rapunzel, tríada de Borchardt y técnicas de Stamm, Witzel y PEG",
            "preguntaInicial": "Ingresa a urgencias un hombre de 62 años con dolor epigástrico súbito en puñalada, abdomen en tabla y neumoperitoneo subdiafragmático, y en la cama contigua una mujer de 71 años con hernia paraesofágica conocida que presenta dolor epigástrico agudo, arcadas improductivas e imposibilidad para pasar una sonda nasogástrica: ¿cómo cambian la táctica operatoria, las biopsias obligatorias y la reconstrucción en cada escenario de patología gástrica benigna?",
            "resumen": {
                "intro": "Aunque los inhibidores de bomba de protones y la erradicación de Helicobacter pylori han reducido la cirugía electiva ácido-péptica, el cirujano R2 enfrenta continuamente las complicaciones mayores de la patología gástrica benigna: perforación libre, estenosis pilórica, úlceras refractarias, bezoares obstructivos, vólvulo gástrico agudo y creación de accesos enterales. Dominar la clasificación de Johnson, las reglas de biopsia oncológica, la desvolvulación urgente y las variantes de gastrostomía y yeyunostomía evita complicaciones prevenibles.",
                "secciones": [
                    {
                        "titulo": "Úlcera péptica refractaria y clasificación modificada de Johnson",
                        "rotulos": [
                            "Causa de refractariedad",
                            "Johnson tipos I, IV y V",
                            "Johnson tipos II y III",
                            "Cirugía electiva actual",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b1-svg-patologia-gastrica",
                            "Visión integrada de la patología gástrica benigna quirúrgica: Johnson I–V, perforación, obstrucción, vólvulo y accesos enterales.",
                        ),
                        "puntos": [
                            "Una úlcera péptica refractaria no cicatriza tras 8 a 12 semanas de inhibidores de bomba de protones optimizados. Antes de plantear cirugía electiva se debe descartar Helicobacter pylori persistente, consumo oculto de AINE o ácido acetilsalicílico, tabaquismo, malignidad mediante biopsias múltiples y síndrome de Zollinger-Ellison (gastrina en ayuno >1,000 pg/mL con pH gástrico <2, o prueba de secretina).",
                            "La clasificación de Johnson vincula localización y fisiopatología ácida: la tipo I aparece en la curvatura menor a nivel de la incisura angularis con secreción ácida normal o baja (falla defensiva mucosa); la tipo IV se ubica en la curvatura menor alta junto a la unión esofagogástrica también con acidez baja o normal; y la tipo V puede surgir en cualquier zona gástrica por uso crónico de AINE.",
                            "Por el contrario, las úlceras de Johnson tipo II (úlcera gástrica combinada con úlcera duodenal) y tipo III (prepilórica dentro de los 2–3 cm proximales al píloro) cursan con hipersecreción ácida franca, por lo que toda cirugía electiva dirigida a ellas exige control ácido definitivo.",
                            "En refractariedad verdadera sin malignidad, la técnica sigue el tipo de Johnson: en tipos II y III se realiza antrectomía con vagotomía troncular o vagotomía altamente selectiva; en tipo I basta resección distal o en cuña con la úlcera sin vagotomía; y en tipo IV alta se practica resección en cuña o gastrectomía distal tipo Pauchet preservando la unión esofagogástrica.",
                        ],
                    },
                    {
                        "titulo": "Perforación gástrica y duodenal: reanimación, parche de Graham y biopsia",
                        "rotulos": [
                            "Cuadro y reanimación WSES",
                            "Parche de Graham",
                            "Biopsia en úlcera gástrica",
                            "Úlcera gigante y control",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Asepsia estricta, lavado peritoneal cuadrante por cuadrante y manejo técnico de laparoscopía o laparotomía en perforación gástrica.",
                        ),
                        "puntos": [
                            "La perforación libre produce dolor epigástrico súbito, abdomen en tabla y neumoperitoneo en radiografía de pie o tomografía contrastada. Según las guías WSES, la prioridad inmediata es reanimación con cristaloides balanceados, sonda nasogástrica, inhibidores de bomba de protones IV y antibióticos de amplio espectro con cobertura gramnegativa y anaerobia (añadiendo antifúngico en peritonitis prolongada o inmunosupresión).",
                            "En pacientes estables con perforación pequeña (<1–2 cm) duodenal anterior o prepilórica, la laparoscopía es de elección: lavado peritoneal de los cuatro cuadrantes y reparación con parche de epiplón pediculado (parche de Graham modificado con cierre primario y epiplón sin tensión, o Graham clásico cuando los bordes friables no admiten sutura directa).",
                            "Regla oncológica irrenunciable: hasta 10–15 % de las úlceras gástricas perforadas ocultan adenocarcinoma. Toda úlcera gástrica perforada exige biopsias de los cuatro cuadrantes de sus bordes —o resección en cuña si el paciente está estable—, mientras las úlceras duodenales perforadas rara vez son malignas y no requieren biopsia rutinaria.",
                            "En úlceras duodenales gigantes (>2 cm) con pérdida tisular extensa puede requerirse parche seroso yeyunal, duodenostomía controlada o exclusión pilórica. Tras el alta es obligatorio erradicar Helicobacter pylori, suspender AINE y realizar endoscopía de control a las 6–8 semanas en toda úlcera gástrica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una laparoscopía de urgencia en un varón estable de 65 años hallas una perforación de 1.2 cm con bordes indurados en la curvatura menor del antro gástrico y peritonitis purulenta moderada. ¿Qué paso adicional al cierre y parche de epiplón es estrictamente obligatorio antes de concluir la operación?",
                            "respuesta": "Tomar biopsias múltiples de los bordes de la úlcera gástrica (o resecar en cuña la lesión si la anatomía y estabilidad lo permiten) para descartar adenocarcinoma gástrico, además de planear erradicación de H. pylori y endoscopía de vigilancia en 6 a 8 semanas.",
                        },
                    },
                    {
                        "titulo": "Obstrucción y estenosis pilórica benigna",
                        "rotulos": [
                            "Alcalosis hipoclorémica",
                            "Corrección hidroelectrolítica",
                            "Endoscopía y biopsias",
                            "Dilatación vs. cirugía",
                        ],
                        "puntos": [
                            "La obstrucción del tracto de salida gástrico de origen benigno suele derivar de edema agudo y fibrosis cicatricial por enfermedad ulcerosa péptica pilórica o duodenal crónica (otras causas son enfermedad de Crohn, pancreatitis o cáusticos). El cuadro típico incluye vómitos posprandiales tardíos de contenido alimentario no biliar, saciedad temprana, pérdida de peso y chapoteo gástrico en la exploración física.",
                            "La pérdida prolongada de jugo gástrico rico en hidrogeniones, cloro y potasio produce la alteración metabólica clásica: alcalosis metabólica hipoclorémica e hipokalémica con hipovolemia. Para conservar sodio y volumen, el túbulo distal renal reabsorbe sodio intercambiándolo por hidrogeniones ante la depleción de potasio, generando el fenómeno fisiológico conocido como aciduria paradójica.",
                            "El manejo inicial nunca es quirúrgico inmediato: exige ayuno, descompresión prolongada con sonda nasogástrica gruesa para recuperar el tono de un estómago atónico, inhibidores de bomba de protones intravenosos y reposición agresiva con solución salina al 0.9 % suplementada con cloruro de potasio una vez asegurada la diuresis, pues sin reponer cloro y potasio el riñón no puede excretar el exceso de bicarbonato.",
                            "Superada la corrección metabólica se practica endoscopía digestiva alta con biopsias múltiples para descartar neoplasia gástrica o pancreatoduodenal (primera causa de obstrucción pilórica en adultos mayores). Confirmada la etiología benigna, la dilatación endoscópica escalonada con balón más erradicación de H. pylori resuelve más del 70–80 % de los casos; si persiste estenosis fibrosa refractaria tras dos o tres sesiones se indica cirugía mediante gastroyeyunoanastomosis o antrectomía con vagotomía.",
                        ],
                    },
                    {
                        "titulo": "Bezoares gástricos y síndrome de Rapunzel",
                        "rotulos": [
                            "Fitobezoares y factores",
                            "Disolución y endoscopía",
                            "Tricobezoar y Rapunzel",
                            "Extracción por gastrotomía",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-hemorragia-gi",
                            "Abordaje diagnóstico endoscópico y manejo intervencionista de lesiones gástricas benignas, úlceras y cuerpos extraños obstructivos.",
                        ),
                        "puntos": [
                            "Los bezoares son conglomerados intraluminales de material ingerido no digerible que se forman principalmente en el estómago cuando existe hipomotilidad, gastroparesia diabética, antecedente de vagotomía o cirugía gástrica previa (pérdida de la función trituradora del antro y del píloro). Los fitobezoares —los más comunes— están compuestos por celulosa, lignina y taninos de fibras vegetales como caqui (diospirobezoar), apio o cítricos.",
                            "La mayoría de los fitobezoares no complicados se tratan de forma conservadora y endoscópica combinando lavado o administración de agentes disolutivos (celulasa o bebida de cola carbonatada por su acidez y efecto mucolítico) seguidos de fragmentación mecánica endoscópica con asas o litotriptores; la cirugía se reserva para bezoares pétreos gigantes, sangrado ulceroso persistente u obstrucción intestinal distal por migración.",
                            "Los tricobezoares consisten en masas densas y compactas de cabello humano observadas predominantemente en adolescentes y mujeres jóvenes con trastornos psiquiátricos subyacentes (tricotilomanía y tricofagia). Cuando el tricobezoar gástrico proyecta una cola larga que atraviesa el píloro y se extiende hacia el duodeno, yeyuno o incluso íleon recibe el nombre de síndrome de Rapunzel, con riesgo alto de obstrucción intestinal, necrosis por presión, perforación o intususcepción.",
                            "A diferencia de los fitobezoares, los tricobezoares son sumamente resistentes a la disolución química y a la fragmentación endoscópica (que incluso puede desencadenar perforación o migración de fragmentos obstructivos). El tratamiento definitivo suele ser la extracción en bloque mediante gastrotomía anterior (abierta o laparoscópica asistida) revisando todo el intestino delgado en busca de fragmentos satélites y asegurando seguimiento psiquiátrico multidisciplinario para prevenir recurrencias.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 17 años con antecedente de tricotilomanía ingresa con masa epigástrica firme, vómitos biliosos y tomografía que muestra una masa heterogénea con burbujas de aire atrapadas llenando el estómago con prolongación hacia el yeyuno proximal. ¿Cuál es el diagnóstico y la vía terapéutica definitiva?",
                            "respuesta": "Se trata de un tricobezoar con síndrome de Rapunzel. El tratamiento definitivo es la extracción quirúrgica completa mediante gastrotomía anterior (protegiendo la pared abdominal y revisando el intestino delgado distal), seguida de manejo psiquiátrico para evitar recidiva.",
                        },
                    },
                    {
                        "titulo": "Vólvulo gástrico agudo y tríada de Borchardt",
                        "rotulos": [
                            "Organoaxial vs. mesenteroaxial",
                            "Tríada de Borchardt",
                            "Riesgo de isquemia gástrica",
                            "Cirugía de emergencia",
                        ],
                        "puntos": [
                            "El vólvulo gástrico es la rotación anormal del estómago mayor de 180 grados que produce obstrucción en asa cerrada con compromiso vascular progresivo. El subtipo organoaxial (rotación alrededor del eje longitudinal que une cardias y píloro) representa dos tercios de los casos adultos, se asocia estrechamente a hernias paraesofágicas o defectos diafragmáticos y conlleva el mayor riesgo de estrangulación y necrosis.",
                            "El subtipo mesenteroaxial (rotación alrededor del eje transversal entre curvatura mayor y menor, con ascenso del antro por encima de la unión esofagogástrica) ocurre con mayor frecuencia por laxitud ligamentosa idiopática en pacientes pediátricos o jóvenes y suele producir cuadros intermitentes, aunque también puede estrangularse si la torsión supera 180 grados.",
                            "El diagnóstico clínico clásico del vólvulo gástrico agudo se sospecha mediante la tríada de Borchardt (presente en cerca del 70 % de los casos): dolor epigástrico súbito e intenso con distensión superior, arcadas violentas improductivas sin vómito efectivo e imposibilidad técnica para avanzar una sonda nasogástrica hacia el estómago. La tomografía toracoabdominal contrastada confirma la torsión, la hernia asociada y signos de isquemia como neumatosis parietal o falta de realce.",
                            "El vólvulo gástrico agudo constituye una verdadera emergencia quirúrgica cuya mortalidad supera el 30–50 % si evoluciona a gangrena y perforación. Tras reanimación rápida y antibióticos se procede a laparoscopía o laparotomía urgente: descompresión y desvolvulación cuidadosa, inspección minuciosa de la viabilidad gástrica (resección en cuña o gastrectomía parcial si hay necrosis transmural), reparación del defecto hiatal/diafragmático y gastropexia anterior definitiva (o funduplicatura en pacientes estables) para impedir la revolvulación.",
                        ],
                    },
                    {
                        "titulo": "Técnicas de gastrostomía (PEG, Stamm, Witzel) y yeyunostomía",
                        "rotulos": [
                            "PEG técnica pull",
                            "Gastrostomía Stamm y Witzel",
                            "Yeyunostomía Witzel y aguja",
                            "Complicaciones de accesos",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Técnica meticulosa de doble jareta en Stamm, túnel seroso de Witzel y fijación parietal sin tensión para accesos enterales seguros.",
                        ),
                        "puntos": [
                            "Cuando se anticipa soporte nutricional enteral por más de 4 semanas y el tracto digestivo es funcional, la gastrostomía endoscópica percutánea (PEG) mediante la técnica 'pull' de Ponsky-Gauderer es el método de primera elección por su rapidez y baja morbilidad, exigiendo profilaxis antibiótica preprocedimiento (cefazolina dosis única). Sus contraindicaciones principales son imposibilidad de transiluminación o indentación digital, obstrucción faringoesofágica infranqueable, ascitis masiva, carcinomatosis peritoneal, coagulopatía incorregible y várices gástricas extensas.",
                            "Cuando la PEG es inviable o se requiere acceso durante una cirugía abdominal, las técnicas quirúrgicas clásicas de gastrostomía son Stamm y Witzel. La gastrostomía de Stamm confecciona dos jaretas concéntricas seromusculares en la cara anterior del cuerpo gástrico alrededor de una sonda con balón o hongo (18–24 Fr) y fija firmemente el estómago al peritoneo parietal anterior para crear un trayecto adherido y evitar fuga intraperitoneal.",
                            "La gastrostomía de Witzel añade un túnel seromuscular longitudinal de 4 a 6 cm suturado sobre la sonda antes de exteriorizarla a la pared abdominal, aportando una válvula antirreflujo que reduce el escape cutáneo de contenido gástrico. En el intestino delgado —indicada tras esofagectomía, gastrectomía total, pancreatoduodenectomía, gastroparesia severa o riesgo elevado de broncoaspiración— se emplea la yeyunostomía de Witzel a 20–30 cm del ángulo de Treitz fijando el asa yeyunal proximal y distal a la pared para evitar vólvulo.",
                            "Una alternativa ampliamente utilizada al término de cirugía mayor supramesocólica es la yeyunostomía con catéter de aguja (needle catheter jejunostomy), que crea un túnel subseroso oblicuo de calibre fino con mínimo traumatismo intestinal, aunque obliga a infundir fórmulas líquidas elementales o poliméricas diluidas por mayor tendencia a la obstrucción. Toda sonda recién colocada cuyo trayecto no ha madurado (<4 semanas) no debe reinsertarse a ciegas si se desplaza por alto riesgo de perforación y peritonitis química.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Clasificación modificada de Johnson para úlcera gástrica y táctica quirúrgica",
                    "columnas": ["Tipo Johnson", "Localización anatómica", "Secreción ácida", "Enfoque quirúrgico si refractaria"],
                    "filas": [
                        ["Tipo I", "Curvatura menor en incisura angularis (más frecuente)", "Normal o baja", "Resección distal/cuña con la úlcera (sin vagotomía obligada)"],
                        ["Tipo II", "Cuerpo gástrico + úlcera duodenal concomitante", "Alta", "Antrectomía + vagotomía troncular (control ácido necesario)"],
                        ["Tipo III", "Región prepilórica (2–3 cm proximales al píloro)", "Alta", "Antrectomía + vagotomía troncular (comportamiento duodenal)"],
                        ["Tipo IV", "Curvatura menor alta cerca de unión esofagogástrica", "Normal o baja", "Resección en cuña o Pauchet preservando la unión esofagogástrica"],
                        ["Tipo V", "Cualquier localización gástrica inducida por AINE", "Variable", "Suspender AINE + IBP; biopsia/cuña si perfora o no cicatriza"],
                    ],
                },
                "banderas_rojas": [
                    "Cerrar una úlcera gástrica perforada con parche de Graham sin tomar biopsias de sus bordes, omitiendo hasta un 10–15 % de adenocarcinomas gástricos.",
                    "Llevar a quirófano una estenosis pilórica benigna antes de corregir la alcalosis metabólica hipoclorémica hipokalémica y sin biopsia endoscópica previa.",
                    "Intentar fragmentar endoscópicamente un tricobezoar gigante con síndrome de Rapunzel en lugar de extraerlo de forma segura por gastrotomía.",
                    "Retrasar la intervención quirúrgica en un paciente con tríada de Borchardt por vólvulo gástrico agudo, permitiendo necrosis y perforación gástrica.",
                    "Reinsertar a ciegas en urgencias una sonda de gastrostomía o yeyunostomía desplazada con menos de 4 semanas de colocación (trayecto inmaduro).",
                    "Omitir la endoscopía de seguimiento a las 6–8 semanas en pacientes tratados por úlcera gástrica perforada o refractaria.",
                ],
                "perlas": [
                    "Solo las úlceras de Johnson tipos II (gástrica + duodenal) y III (prepilórica) se asocian a hipersecreción ácida; las tipos I y IV cursan con ácido normal o bajo.",
                    "Toda úlcera gástrica perforada exige biopsia de sus bordes (o resección en cuña) durante la cirugía de urgencia y endoscopía de control a las 6–8 semanas.",
                    "En la obstrucción pilórica crónica la reposición de cloro con NaCl 0.9 % y potasio es indispensable para revertir la alcalosis metabólica y la aciduria paradójica.",
                    "Mientras los fitobezoares suelen resolverse con disolución y endoscopía, los tricobezoares y el síndrome de Rapunzel requieren extracción quirúrgica por gastrotomía.",
                    "La tríada de Borchardt (dolor epigástrico severo, arcadas improductivas e imposibilidad de pasar SNG) define la urgencia quirúrgica del vólvulo gástrico agudo.",
                    "En la yeyunostomía de Witzel, fijar el asa yeyunal en dos puntos a la pared abdominal (proximal y distal al túnel) previene el vólvulo alrededor de la sonda.",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al tercer tema de Cirugía General R2 para dominar la patología gástrica benigna y sus emergencias quirúrgicas: desde las úlceras refractarias de Johnson y la perforación tratada con parche de Graham hasta la estenosis pilórica, el síndrome de Rapunzel, el vólvulo gástrico agudo y los accesos enterales.",
                "puentes": [
                    "Iniciemos analizando la úlcera péptica refractaria, cómo descartar gastrinoma o malignidad y por qué la clasificación de Johnson dicta la táctica operatoria.",
                    "Abordemos ahora la perforación gástrica y duodenal: reanimación según guías internacionales, técnica laparoscópica de parche de Graham y la regla obligatoria de biopsia gástrica.",
                    "Revisemos la fisiopatología metabólica de la estenosis pilórica benigna, su alcalosis hipoclorémica con aciduria paradójica y el escalonamiento entre dilatación y cirugía.",
                    "Distingamos luego el abordaje de fitobezoares frente a tricobezoares y el síndrome de Rapunzel que exige extracción en bloque por gastrotomía.",
                    "En quinto lugar estudiaremos el vólvulo gástrico agudo, la tríada de Borchardt y los pasos salvadores de vida en quirófano de urgencias.",
                    "Cerraremos revisando indicaciones, técnica y cuidado seguro de gastrostomía endoscópica percutánea, Stamm, Witzel y yeyunostomía de alimentación.",
                ],
                "cierre": "La cirugía gástrica benigna premia la disciplina metódica: reanimar y corregir electrolitos antes de cortar cuando el tiempo lo permite, biopsiar toda úlcera gástrica perforada, actuar sin demora ante la tríada de Borchardt y fijar con precisión cada acceso enteral.",
            },
            "tarjetas": [
                card("En la clasificación modificada de Johnson, ¿qué dos tipos de úlcera gástrica se asocian con hipersecreción ácida?", "Los tipos II (úlcera en cuerpo gástrico asociada a úlcera duodenal) y III (úlcera prepilórica dentro de los 2–3 cm proximales al píloro)."),
                card("¿Dónde se localiza una úlcera de Johnson tipo I y cuál es su perfil fisiopatológico de secreción ácida?", "En la curvatura menor a nivel de la incisura angularis; cursa con secreción ácida normal o disminuida por falla en los mecanismos defensivos mucosos."),
                card("¿Qué estudio bioquímico descarta síndrome de Zollinger-Ellison en un paciente con úlcera péptica refractaria múltiple?", "Gastrina sérica en ayuno sin IBP (diagnóstica si >1,000 pg/mL con pH gástrico <2) o prueba de estimulación con secretina si está en rango intermedio."),
                card("¿Qué gesto intraoperatorio es obligatorio al reparar una úlcera gástrica perforada que no suele requerirse en una úlcera duodenal perforada?", "Tomar biopsias de los cuatro cuadrantes de sus bordes (o resección en cuña), ya que hasta 10–15 % de las úlceras gástricas perforadas son adenocarcinoma."),
                card("¿Qué trastorno hidroelectrolítico y ácido-base caracteriza a la obstrucción pilórica benigna crónica y por qué aparece aciduria paradójica?", "Alcalosis metabólica hipoclorémica e hipokalémica; al agotarse el potasio e intentarse conservar sodio en el túbulo distal, el riñón excreta hidrogeniones."),
                card("¿Por qué la solución salina al 0.9 % con KCl es fundamental antes de intervenir una estenosis pilórica crónica?", "Porque reponer volumen, cloro y potasio permite al riñón excretar el exceso de bicarbonato y corregir la alcalosis metabólica antes de la endoscopía o cirugía."),
                card("¿Cuál es la diferencia fundamental en el manejo terapéutico entre un fitobezoar gástrico no complicado y un tricobezoar?", "El fitobezoar suele responder a disolución (bebida de cola/celulasa) y fragmentación endoscópica; el tricobezoar es resistente y requiere extracción quirúrgica por gastrotomía."),
                card("¿Qué define anatómicamente al síndrome de Rapunzel y qué complicaciones quirúrgicas puede desencadenar?", "Un tricobezoar gástrico cuya cola se extiende a través del píloro hacia el duodeno o intestino delgado, causando obstrucción, ulceración, perforación o intususcepción."),
                card("¿Cuáles son los tres componentes de la tríada clínica de Borchardt en el vólvulo gástrico agudo?", "Dolor epigástrico severo con distensión, arcadas violentas improductivas e imposibilidad para pasar una sonda nasogástrica hacia el estómago."),
                card("¿Cuál es el tipo anatómico más frecuente de vólvulo gástrico en adultos y a qué patología suele asociarse?", "El vólvulo organoaxial (rotación sobre el eje cardias-píloro), fuertemente asociado a hernias paraesofágicas grandes y con mayor riesgo de estrangulación."),
                card("¿En qué se diferencian técnicamente la gastrostomía quirúrgica de Stamm y la gastrostomía de Witzel?", "Stamm emplea dos jaretas concéntricas y fijación a la pared abdominal; Witzel añade además un túnel seromuscular longitudinal suturado sobre la sonda como válvula antirreflujo."),
                card("¿Qué conducta es obligatoria si una sonda de PEG o gastrostomía quirúrgica se sale accidentalmente a los 10 días de su colocación?", "No reinsertarla a ciegas porque el trayecto gastrocutáneo aún es inmaduro (<4 semanas); dejar en ayuno, dar antibióticos y confirmar o recolocar bajo guía endoscópica/radiológica o quirúrgica."),
            ],
            "preguntas": [
                preg(
                    "Un paciente de 54 años con antecedente de uso prolongado de antiinflamatorios presenta una úlcera prepilórica refractaria a 12 semanas de inhibidores de bomba de protones con biopsias benignas y sin Helicobacter pylori. Según la clasificación modificada de Johnson, ¿cómo se clasifica esta lesión y cuál es su estado secretor ácido?",
                    [
                        "Johnson tipo III, asociada a hipersecreción ácida similar a la úlcera duodenal",
                        "Johnson tipo I, asociada a hipoclorhidria marcada",
                        "Johnson tipo IV, situada junto al cardias con ácido normal",
                        "Johnson tipo II, localizada exclusivamente en el fondo gástrico",
                    ],
                    0,
                    "Las úlceras prepilóricas (2–3 cm proximales al píloro) corresponden a Johnson tipo III y cursan con hipersecreción ácida igual que las úlceras duodenales.",
                ),
                preg(
                    "Un hombre de 67 años ingresa con neumoperitoneo libre por perforación de 1 cm en la cara anterior del antro gástrico. Está estable hemodinámicamente tras reanimación inicial. ¿Cuál es la conducta quirúrgica más apropiada?",
                    [
                        "Colocar únicamente un drenaje percutáneo sin explorar el estómago",
                        "Laparoscopía con lavado peritoneal, biopsias de bordes (o resección en cuña) y reparación con parche de epiplón (Graham) más endoscopía de control en 6–8 semanas",
                        "Cierre primario simple sin biopsia porque el paciente niega pérdida de peso",
                        "Gastrectomía total con linfadenectomía D2 de urgencia sin confirmación histológica",
                    ],
                    1,
                    "En úlceras gástricas perforadas en paciente estable es obligatorio descartar neoplasia mediante biopsias de bordes o resección en cuña además del parche de epiplón y control endoscópico.",
                ),
                preg(
                    "Un paciente de 58 años con historia de úlcera duodenal crónica acude por 10 días de vómitos abundantes de alimentos retenidos no biliosos. Sus laboratorios muestran Na+ 134 mEq/L, K+ 2.6 mEq/L, Cl- 84 mEq/L, HCO3- 38 mEq/L, pH arterial 7.53 y pH urinario de 5.2. ¿Cuál es la prioridad inmediata?",
                    [
                        "Administrar acetazolamida IV y llevar de inmediato a cirugía antes de reponer electrolitos",
                        "Infundir bicarbonato de sodio hipertónico para corregir la orina ácida",
                        "Colocar sonda nasogástrica de descompresión y reponer volumen, cloro y potasio con NaCl 0.9 % + KCl IV antes de realizar endoscopía con biopsia",
                        "Iniciar nutrición enteral por sonda nasoyeyunal sin corregir el potasio",
                    ],
                    2,
                    "La estenosis pilórica causa alcalosis metabólica hipoclorémica hipokalémica con aciduria paradójica; descompresión + NaCl 0.9 % + KCl corrigen el defecto antes de la endoscopía.",
                ),
                preg(
                    "Una adolescente de 16 años con tricotilomanía presenta dolor abdominal, vómito bilioso y tomografía que revela un tricobezoar ocupando el estómago y extendiéndose en forma de cola hasta el yeyuno proximal. ¿Cómo se denomina este cuadro y cuál es su tratamiento definitivo?",
                    [
                        "Fitobezoar simple tratado con bebida de cola por sonda nasogástrica",
                        "Síndrome de Bouveret resuelto exclusivamente mediante CPRE",
                        "Síndrome de Boerhaave tratado con prótesis esofágica autoexpandible",
                        "Síndrome de Rapunzel tratado mediante extracción quirúrgica por gastrotomía y revisión del intestino delgado",
                    ],
                    3,
                    "El síndrome de Rapunzel corresponde a un tricobezoar con prolongación transpilórica al intestino delgado y requiere extracción quirúrgica por gastrotomía.",
                ),
                preg(
                    "Una mujer de 74 años con hernia paraesofágica conocida ingresa con dolor epigástrico agudo lancinante, arcadas continuas sin expulsión de contenido e imposibilidad para pasar una sonda nasogástrica tras dos intentos suaves. ¿Qué diagnóstico y qué conducta inmediata corresponden?",
                    [
                        "Vólvulo gástrico agudo (tríada de Borchardt); reanimación urgente y cirugía de emergencia para desvolvulación, evaluación de viabilidad y gastropexia/reparación hiatal",
                        "Gastritis erosiva leve; alta con inhibidores de bomba de protones orales",
                        "Acalasia incipiente; programar manometría ambulatoria en cuatro semanas",
                        "Pancreatitis crónica agudizada; manejo expectante por 72 horas sin imagen",
                    ],
                    0,
                    "La tríada de Borchardt es altamente específica de vólvulo gástrico agudo, una emergencia quirúrgica por el alto riesgo de estrangulación y necrosis gástrica.",
                ),
                preg(
                    "¿Cuál de las siguientes situaciones representa una contraindicación para realizar una gastrostomía endoscópica percutánea (PEG) estándar mediante técnica pull?",
                    [
                        "Disfagia neurológica secundaria a evento vascular cerebral de 6 semanas",
                        "Ausencia de transiluminación abdominal por interposición de colon transverso o ascitis masiva tensa",
                        "Necesidad de soporte enteral durante radioterapia por cáncer laríngeo con paso endoscópico permeable",
                        "Paciente sin cirugías abdominales previas con coagulación normal",
                    ],
                    1,
                    "La falta de aposición gástrica segura (sin transiluminación ni indentación digital por interposición colónica o ascitis masiva) contraindica la PEG estándar por riesgo de lesión visceral o fuga.",
                ),
                preg(
                    "Durante una esofagectomía por cáncer se decide confeccionar una yeyunostomía de alimentación tipo Witzel. ¿Cuál es el objetivo principal del túnel seromuscular suturado sobre el catéter y la fijación en dos puntos a la pared abdominal?",
                    [
                        "Aumentar la secreción de gastrina antral en el posoperatorio",
                        "Permitir administrar alimentos sólidos triturados desde el primer día",
                        "Crear un mecanismo antirreflujo que minimice fugas cutáneas y evitar que el asa yeyunal se volvule alrededor de la sonda",
                        "Sustituir por completo la anastomosis esofagogástrica",
                    ],
                    2,
                    "El túnel de Witzel previene la fuga periostomal y la fijación parietal proximal y distal (puntería antirrotación) evita el vólvulo del intestino delgado sobre el punto de entrada.",
                ),
                preg(
                    "Un paciente sometido hace 9 días a gastrostomía abierta de Stamm se arranca accidentalmente la sonda durante un episodio de delirio nocturno. ¿Cuál es la conducta segura en urgencias?",
                    [
                        "Reinsertar inmediatamente a ciegas una sonda Foley más gruesa e iniciar dieta enteral sin estudios",
                        "Cerrar el orificio cutáneo con pegamento tisular y dar de alta sin valoración quirúrgica",
                        "Infundir 200 mL de solución salina por el orificio cutáneo para verificar permeabilidad",
                        "Mantener en ayuno, no reinsertar a ciegas por trayecto inmaduro (<4 semanas), vigilar signos peritoneales y reubicar bajo guía endoscópica, fluoroscópica o quirúrgica",
                    ],
                    3,
                    "Antes de las 4 semanas el tracto gastrocutáneo no está maduro y el estómago puede separarse de la pared; reinsertar a ciegas puede liberar fórmula enteral directamente al peritoneo.",
                ),
            ],
            "caso": {
                "titulo": "Guardia R2 de urgencias: doble reto gástrico benigno",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Te llaman a urgencias por una paciente de 72 años con hernia paraesofágica conocida que llegó hace 3 horas con dolor epigástrico súbito, taquicardia de 114 lpm, distensión en hemiabdomen superior y arcadas constantes sin vómito. El interno intentó suavemente colocar una sonda nasogástrica y encontró tope absoluto en el esófago distal. ¿Cuál es tu sospecha diagnóstica inmediata?",
                        "opciones": [
                            {"t": "Vólvulo gástrico agudo (tríada de Borchardt) sobre hernia paraesofágica con riesgo inminente de estrangulación", "ok": True, "ir": "n2", "fb": "Reconocimiento oportuno: dolor epigástrico severo, arcadas improductivas e imposibilidad de pasar SNG integran la tríada de Borchardt."},
                            {"t": "Cólico biliar simple tratable con analgésico intramuscular y alta domiciliaria", "ok": False, "ir": "n1", "fb": "Error peligroso: ignorar la tríada de Borchardt en una hernia paraesofágica puede conducir a necrosis gástrica fatal."},
                            {"t": "Forzar repetidamente la sonda nasogástrica con guía metálica rígida para vencer la obstrucción", "ok": False, "ir": "n1", "fb": "Contraindicado: forzar una sonda contra un cardias torsionado provoca perforación esofágica o gástrica iatrogénica."},
                        ],
                    },
                    "n2": {
                        "texto": "Reanimas con cristaloides, solicitas laboratorios y obtienes una tomografía urgente que confirma vólvulo gástrico organoaxial intratorácico con distensión marcada y líquido perigástrico, sin aire libre aún. ¿Cuál es la conducta definitiva?",
                        "opciones": [
                            {"t": "Observación hospitalaria por 72 horas con inhibidores de bomba de protones únicamente", "ok": False, "ir": "n2", "fb": "Inaceptable: el vólvulo agudo es una obstrucción en asa cerrada con progresión rápida a isquemia transmural."},
                            {"t": "Cirugía de urgencia (laparoscopía o laparotomía) para reducción, desvolvulación, verificación de viabilidad parietal, reparación hiatal y gastropexia anterior", "ok": True, "ir": "n3", "fb": "Conducta de libro: liberas la estrangulación, evalúas viabilidad para resecar si hubiese necrosis y fijas el estómago para evitar recurrencia."},
                            {"t": "Indicar una prueba de tránsito con bario oral antes de consultar a quirófano", "ok": False, "ir": "n2", "fb": "Retrasa la intervención y el bario oral conlleva riesgo grave de broncoaspiración o mediastinitis si el estómago se perfora."},
                        ],
                    },
                    "n3": {
                        "texto": "En quirófano reduces la hernia y desvolvulas el estómago, el cual recupera coloración rosada y perfusión normal sin zonas necróticas. Sin embargo, al terminar la guardia te piden apoyo con otro paciente de 61 años con perforación de 1 cm en la curvatura menor gástrica: además del parche de Graham, ¿qué gesto técnico no puede faltar?",
                        "opciones": [
                            {"t": "Omitir biopsias porque la mayoría de las úlceras perforadas son benignas", "ok": False, "ir": "n3", "fb": "Riesgoso: hasta 10–15 % de las úlceras gástricas perforadas ocultan carcinoma gástrico."},
                            {"t": "Realizar una esofagectomía total de urgencia sin biopsia previa", "ok": False, "ir": "n3", "fb": "Completamente desproporcionado e injustificado sin diagnóstico histológico."},
                            {"t": "Tomar biopsias de los cuatro cuadrantes de la úlcera gástrica perforada (o resección en cuña) antes de cerrar con epiplón y programar endoscopía de control en 6–8 semanas", "ok": True, "ir": "fin", "fb": "Excelente criterio quirúrgico R2: resuelves ambas urgencias gástricas sin omitir seguridad vascular ni oncológica."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste el reconocimiento urgente de la tríada de Borchardt en vólvulo gástrico con las reglas oncológicas de reparación en úlcera gástrica perforada.",
                    },
                },
            },
            "guias": [
                {"nombre": "WSES — Perforated and Bleeding Peptic Ulcer Guidelines", "anio": 2020, "url": "https://doi.org/10.1186/s13017-019-0283-9"},
                {"nombre": "ESGE — Endoscopic Management of Enteral Tubes in Adult Patients, Part 1: Definitions and Indications", "anio": 2021, "url": "https://doi.org/10.1055/a-1303-7449"},
                {"nombre": "ESGE — Endoscopic Management of Enteral Tubes in Adult Patients, Part 2: Peri- and Post-Procedural Management", "anio": 2021, "url": "https://doi.org/10.1055/a-1331-8080"},
                {"nombre": "ACG — Clinical Guideline: Upper Gastrointestinal and Ulcer Bleeding", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/33929377/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b1-cirugia-bariatrica-metabolica",
            "numero": 4,
            "anio": "R2",
            "bloque": 1,
            "titulo": "Principios de cirugía bariátrica y metabólica",
            "subtitulo": "Criterios ASMBS/IFSO 2022, fisiología neurohormonal (grelina, GLP-1, PYY, ácidos biliares) de manga gástrica y bypass en Y de Roux, complicaciones agudas/tardías y déficits nutricionales",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Criterios ASMBS/IFSO 2022, fisiología de grelina y GLP-1 en manga gástrica frente a bypass en Y de Roux, fugas, hernia de Petersen y déficit de tiamina",
            "preguntaInicial": "Una paciente de 38 años operada hace 72 horas de manga gástrica laparoscópica presenta frecuencia cardiaca sostenida de 128 lpm, taquipnea de 24 rpm y ansiedad con abdomen blando difícil de valorar por su panículo adiposo: ¿por qué nunca debes tranquilizarte ante un abdomen aparentemente blando y qué algoritmo diagnóstico-terapéutico aplicas en complicaciones agudas y tardías de cirugía bariátrica?",
            "resumen": {
                "intro": "La cirugía bariátrica y metabólica es el tratamiento más eficaz y duradero para la obesidad grave y la remisión de diabetes tipo 2, hipertensión, dislipidemia y apnea obstructiva del sueño. Para el cirujano R2 resulta indispensable dominar los criterios ASMBS/IFSO 2022, la fisiología neurohormonal de la manga gástrica y el bypass en Y de Roux, y la detección precoz en guardia de urgencias letales como fuga anastomótica, hernia interna de Petersen, úlcera marginal y encefalopatía de Wernicke.",
                "secciones": [
                    {
                        "titulo": "Criterios de selección ASMBS/IFSO 2022 y evaluación multidisciplinaria",
                        "rotulos": [
                            "Umbrales ASMBS/IFSO 2022",
                            "Ajuste en población asiática",
                            "Equipo multidisciplinario",
                            "Contraindicaciones y preop",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b1-svg-bariatrica-metabolica",
                            "Guía clínica de cirugía bariátrica y metabólica: criterios ASMBS/IFSO 2022, fisiología hormonal, alertas de fuga y déficits.",
                        ),
                        "puntos": [
                            "Las guías conjuntas ASMBS/IFSO 2022 actualizaron los criterios del NIH de 1991: recomiendan cirugía metabólica y bariátrica con IMC >=35 kg/m² independientemente de la presencia o gravedad de comorbilidades asociadas, reconociendo la obesidad como enfermedad crónica de alto riesgo cardiometabólico.",
                            "También recomiendan considerar cirugía metabólica con IMC de 30 a 34.9 kg/m² en pacientes con diabetes mellitus tipo 2 o comorbilidades sin respuesta durable a manejo no quirúrgico. En población asiática el umbral se reduce: obesidad clínica desde IMC >=25 kg/m² y oferta quirúrgica desde >=27.5 kg/m².",
                            "Todo candidato requiere evaluación multidisciplinaria por cirugía, nutrición, psicología o psiquiatría, medicina interna y anestesiología. La preparación incluye tamizaje de apnea obstructiva del sueño (STOP-BANG y CPAP si procede), corrección de déficits basales (vitamina D, hierro, B12), cese tabáquico >=6 semanas antes y endoscopía alta para detectar hernia hiatal, esófago de Barrett o Helicobacter pylori.",
                            "Contraindican la cirugía la psicosis o depresión grave no estabilizada, abuso activo de sustancias, trastornos alimentarios severos no tratados, incapacidad de seguimiento nutricional y riesgo anestésico prohibitivo. Los protocolos ERAS bariátricos suman dieta hepática corta preoperatoria, tromboprofilaxis ajustada al peso y deambulación el mismo día.",
                        ],
                    },
                    {
                        "titulo": "Fisiología neurohormonal: grelina, GLP-1, PYY y ácidos biliares",
                        "rotulos": [
                            "Caída de grelina en LSG",
                            "Pico de GLP-1 y PYY",
                            "Ácidos biliares y microbiota",
                            "Remisión precoz de DM2",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-nutricion-realimentacion-bariatrica",
                            "Fisiología enteroendocrina, ejes metabólicos y vigilancia nutricional crítica tras procedimientos bariátricos.",
                        ),
                        "puntos": [
                            "Más allá de la restricción mecánica, la manga gástrica laparoscópica (LSG) y el bypass gástrico en Y de Roux (BGYR) reconfiguran señales enteroendocrinas sobre el hipotálamo y el páncreas. En la LSG, resecar el fondo gástrico elimina el reservorio principal de células X/A productoras de grelina —hormona orexigénica—, reduciendo drásticamente el apetito.",
                            "El vaciamiento acelerado en la LSG y el arribo rápido de nutrientes al íleon distal en el BGYR ('hindgut hypothesis') estimulan a las células L ileales para secretar GLP-1, péptido YY (PYY) y oxintomodulina, promoviendo saciedad central, supresión de glucagón y secreción insulínica dependiente de glucosa.",
                            "En el BGYR se suman la exclusión duodenal ('foregut hypothesis') y un incremento en ácidos biliares circulantes que activan receptores FXR y TGR5 en hígado, enterocitos y tejido adiposo, mejorando la sensibilidad insulínica y modificando favorablemente la microbiota.",
                            "Esta reprogramación explica por qué muchos diabéticos tipo 2 normalizan glucemias y reducen o suspenden insulina días después de un BGYR, antes de perder peso significativo; menor duración de diabetes y buena reserva de células beta predicen remisión duradera.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente de 47 años con IMC de 37 kg/m², diabetes tipo 2 de 4 años de evolución e historia de esófago de Barrett sin displasia con hernia hiatal de 4 cm acude a valoración bariátrica. ¿Qué procedimiento eliges (LSG o BGYR) y por qué?",
                            "respuesta": "El bypass gástrico laparoscópico en Y de Roux (BGYR) con reparación crural concomitante. Además de ofrecer la mayor tasa de remisión de DM2 por efecto incretina (GLP-1/PYY/ácidos biliares), es el procedimiento antirreflujo de elección en obesidad; la manga gástrica está relativamente contraindicada en Barrett por agravar severamente el ERGE.",
                        },
                    },
                    {
                        "titulo": "Anatomía quirúrgica comparada: manga gástrica (LSG) vs. bypass (BGYR)",
                        "rotulos": [
                            "Técnica de LSG",
                            "Riesgo de ERGE en LSG",
                            "Técnica de BGYR",
                            "Selección individualizada",
                        ],
                        "puntos": [
                            "La manga gástrica laparoscópica (LSG) es hoy el procedimiento bariátrico más realizado a nivel mundial por su perfil técnico directo y preservación de la continuidad gastrointestinal y acceso endoscópico a la vía biliar. Consiste en liberar la curvatura mayor dividiendo los vasos gastroepiploicos y vasos cortos hasta exponer el pilar izquierdo y resecar el 75 a 80 % del estómago sobre una bujía calibradora de 36 a 40 Fr, iniciando el engrapado a 4–6 cm proximales al píloro y evitando estrechar la incisura angularis.",
                            "La principal limitación de la manga gástrica es que transforma al estómago en un tubo cilíndrico de alta presión intraluminal y destruye parcialmente las fibras en cabestrillo del ángulo de His, lo que puede empeorar un reflujo preexistente o inducir ERGE de novo y esófago de Barrett hasta en 15–30 % de los operados a mediano plazo, requiriendo vigilancia endoscópica periódica.",
                            "El bypass gástrico laparoscópico en Y de Roux (BGYR) crea un pequeño reservorio gástrico proximal de 15 a 30 mL basado en la curvatura menor (separado del remanente gástrico excluido), confecciona una gastroyeyunoanastomosis calibrada con un asa alimentaria (de Roux) de 100 a 150 cm y una yeyunoyeyunoanastomosis distal con un asa biliopancreática de 50 a 100 cm, cerrando meticulosamente los defectos mesentéricos con sutura no absorbible.",
                            "Al comparar ambos procedimientos, el BGYR logra pérdida de peso ligeramente superior y mayor durabilidad metabólica en diabetes severa, constituyendo el estándar indiscutible ante ERGE grave, hernia hiatal grande o esófago de Barrett; en contraste, la LSG se prefiere en pacientes con enfermedad de Crohn, necesidad crónica de AINE o esteroides (por riesgo de úlcera marginal en BGYR), adherencias extensas del intestino delgado o necesidad futura de acceso por CPRE.",
                        ],
                    },
                    {
                        "titulo": "Complicaciones agudas tempranas: fuga, sangrado y tromboembolia",
                        "rotulos": [
                            "Taquicardia >120 lpm",
                            "Manejo de fugas agudas",
                            "Sangrado intra y extraluminal",
                            "Embolia pulmonar y profilaxis",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-perioperatorio-mins",
                            "Vigilancia hemodinámica temprana en el posoperatorio bariátrico: detección precoz de fuga, sangrado oculto y eventos tromboembólicos.",
                        ),
                        "puntos": [
                            "La fuga de línea de grapas o anastomosis (1–2 %) es la urgencia quirúrgica temprana más temida. En la LSG ocurre >80 % cerca de la unión esofagogástrica o ángulo de His por alta presión y menor perfusión; en el BGYR predomina en la gastroyeyunoanastomosis. Como el panículo adiposo enmascara signos peritoneales, una taquicardia sostenida >120 lpm con taquipnea, fiebre o dolor en hombro izquierdo es el marcador clínico más sensible.",
                            "Ante sospecha de fuga inicia reanimación, ayuno y antibióticos de amplio espectro. Si hay inestabilidad o sepsis franca, pasa directo a laparoscopía de urgencia para lavado y drenaje amplio; en pacientes estables la TC con contraste hidrosoluble guía el manejo escalonado combinando drenaje percutáneo/laparoscópico con terapia endoscópica (stent cubierto, doble pigtail o vacío endoscópico).",
                            "El sangrado temprano (1–3 %) puede ser intraluminal (hematemesis, melena y caída progresiva de hemoglobina desde la línea de grapas o gastroyeyunoanastomosis) o extraluminal (taquicardia, hipotensión, débito hemático o hematoma en tomografía). Muchos sangrados intraluminales autolimitados responden a suspender anticoagulación, reanimar y terapia endoscópica con clips o adrenalina, mientras el sangrado extraluminal con inestabilidad exige reexploración laparoscópica pronta.",
                            "La tromboembolia pulmonar continúa siendo la principal causa individual de mortalidad en los primeros 30 días posbariátricos; su prevención sistemática exige compresión neumática intermitente desde la inducción, deambulación temprana el mismo día, hidratación adecuada y heparina de bajo peso molecular ajustada al IMC, manteniendo alto índice de sospecha ante disnea súbita, hipoxemia o taquicardia inexplicable.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 44 años en día 3 posoperatorio de bypass gástrico en Y de Roux presenta FC 132 lpm, FR 26 rpm, temperatura 38.2 °C, hipotensión 88/54 mmHg que responde parcialmente a fluidos y dolor referido al hombro izquierdo sin rigidez abdominal franca. ¿Cuál es tu conducta inmediata?",
                            "respuesta": "Sospechar fuga de la gastroyeyunoanastomosis con sepsis temprana: iniciar reanimación con cristaloides, antibióticos IV de amplio espectro con cobertura anaerobia y llevar al paciente sin retraso a laparoscopía diagnóstica de urgencia para lavado peritoneal, drenaje dirigido y control del foco (no perder tiempo en TC si persiste inestable).",
                        },
                    },
                    {
                        "titulo": "Complicaciones subagudas y tardías: estenosis, hernia interna y úlcera marginal",
                        "rotulos": [
                            "Estenosis e incisura",
                            "Hernia interna de Petersen",
                            "Úlcera marginal pos-BGYR",
                            "Dumping e hipoglucemia",
                        ],
                        "puntos": [
                            "La estenosis de la gastroyeyunoanastomosis tras BGYR (2–5 %) o la estenosis/torsión a nivel de la incisura angularis en la LSG se manifiestan con náusea persistente, intolerancia progresiva a sólidos y luego a líquidos y sialorrea semanas después de la cirugía. El diagnóstico se confirma por endoscopía o serie contrastada; la mayoría de las estenosis anastomóticas responden a dilatación endoscópica neumática graduada, mientras las torsiones severas de manga pueden requerir conversión a BGYR.",
                            "La hernia interna representa la causa más peligrosa de obstrucción intestinal en asa cerrada tras un bypass gástrico en Y de Roux, ocurriendo principalmente a través del espacio de Petersen (entre el mesocolon transverso y el mesenterio del asa alimentaria) o el defecto mesentérico de la yeyunoyeyunoanastomosis. Se sospecha ante dolor abdominal cólico posprandial recurrente o agudo intenso; aunque la TC puede mostrar el 'signo del remolino mesentérico', tiene hasta 20–30 % de falsos negativos, por lo que una sospecha clínica fuerte exige laparoscopía exploradora temprana para reducir el intestino y cerrar los defectos con sutura no absorbible.",
                            "La úlcera marginal se desarrolla en la vertiente yeyunal de la gastroyeyunoanastomosis (1–5 %) y sus factores precipitantes más potentes son tabaquismo, consumo de AINE, infección por Helicobacter pylori, reservorio gástrico grande con exceso de ácido, fístula gastrogástrica e isquemia local. Debuta con dolor epigástrico urente, sangrado o perforación aguda; el tratamiento inicial es IBP en dosis altas (cápsulas abiertas o solubles), sucralfato y eliminación absoluta de tabaco y AINE, reservando revisión quirúrgica para perforación, fístula o refractariedad.",
                            "El síndrome de dumping temprano (15–30 min tras ingesta de carbohidratos simples, mediado por desplazamiento osmótico con taquicardia, diaforesis y diarrea) y la hipoglucemia hiperinsulinémica posbariátrica o dumping tardío (1–3 horas después por respuesta exagerada de GLP-1 e insulina) se controlan principalmente con comidas pequeñas, ricas en proteína y fibra, restringiendo azúcares simples y separando líquidos de sólidos.",
                        ],
                    },
                    {
                        "titulo": "Deficiencias nutricionales críticas: tiamina, B12 y micronutrientes",
                        "rotulos": [
                            "Urgencia por tiamina (B1)",
                            "Vitamina B12 y hierro",
                            "Calcio, vitamina D y hueso",
                            "Vigilancia vitalicia",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "Seguimiento clínico-nutricional longitudinal para prevenir encefalopatía de Wernicke, anemia y enfermedad ósea metabólica.",
                        ),
                        "puntos": [
                            "La deficiencia aguda de tiamina (vitamina B1) constituye una verdadera emergencia neurológica en cirugía bariátrica porque las reservas hepáticas se agotan en apenas 2 a 3 semanas ante vómito persistente, estenosis o baja ingesta. Puede precipitar encefalopatía de Wernicke (confusión, ataxia y oftalmoplejía/nistagmo) o beriberi húmedo/seco; en todo paciente bariátrico que acude a urgencias con vómito prolongado es obligatorio administrar tiamina intravenosa (200–500 mg) ANTES de cualquier infusión de soluciones con dextrosa.",
                            "La deficiencia de vitamina B12 (especialmente tras BGYR por disminución del ácido clorhídrico y del factor intrínseco en el reservorio pequeño) provoca anemia megaloblástica y neuropatía periférica o degeneración combinada subaguda medular. De manera similar, la exclusión del duodeno y yeyuno proximal (sitio principal de absorción férrica) junto con menor acidez gástrica ocasiona anemia ferropénica frecuente, sobre todo en mujeres en edad fértil.",
                            "La malabsorción de calcio (preferentemente absorbido como citrato de calcio que no depende del ácido gástrico) y vitamina D induce hiperparatiroidismo secundario con osteopenia acelerada y mayor riesgo de fracturas a largo plazo; asimismo, la deficiencia de cobre y zinc puede generar anemia refractaria al hierro, neutropenia y mieloneuropatía atáxica en pacientes con malabsorción o suplementación desbalanceada.",
                            "Todo paciente operado de LSG o BGYR requiere suplementación multivitamínica diaria de por vida (multivitamínico completo, vitamina B12 oral de alta dosis o intramuscular, citrato de calcio con vitamina D, hierro separado del calcio y meta proteica de 60 a 80 g/día) acompañada de vigilancia bioquímica periódica (cada 3–6 meses el primer año y anualmente de por vida) para evitar secuelas irreversibles.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparación operativa: Manga gástrica laparoscópica (LSG) vs. Bypass en Y de Roux (BGYR)",
                    "columnas": ["Dimensión", "Manga gástrica (LSG)", "Bypass gástrico en Y de Roux (BGYR)"],
                    "filas": [
                        ["Anatomía y técnica", "Resección 75–80 % gástrica (fondo incluido) sobre bujía 36–40 Fr", "Reservorio 15–30 mL + asa alimentaria 100–150 cm + biliopancreática 50–100 cm"],
                        ["Fisiología hormonal", "Caída marcada de grelina + aumento moderado de GLP-1/PYY", "Pico intenso de GLP-1/PYY + exclusión duodenal + ácidos biliares (FXR/TGR5)"],
                        ["Relación con ERGE", "Puede empeorar ERGE o generar Barrett de novo", "Procedimiento antirreflujo de elección en obesidad y Barrett"],
                        ["Complicaciones clave", "Fuga en ángulo de His, estenosis en incisura, ERGE", "Fuga gastroyeyunal, hernia interna (Petersen), úlcera marginal, dumping"],
                        ["Perfil nutricional", "Menor malabsorción (vigilar B1, B12, D, hierro)", "Mayor riesgo de déficit de B12, hierro, calcio/D, tiamina y cobre"],
                    ],
                },
                "banderas_rojas": [
                    "Descartar una fuga anastomótica o de línea de grapas porque el paciente bariátrico presenta un abdomen blando pese a taquicardia sostenida >120 lpm.",
                    "Administrar soluciones intravenosas con dextrosa a un paciente posbariátrico con vómito persistente antes de infundir tiamina IV, precipitando encefalopatía de Wernicke.",
                    "Confiar ciegamente en una tomografía normal para descartar hernia interna en un paciente con BGYR y dolor cólico posprandial intenso.",
                    "Prescribir AINE crónicos o tolerar tabaquismo activo tras un bypass gástrico en Y de Roux, principales detonantes de úlcera marginal perforada o sangrante.",
                    "Realizar manga gástrica laparoscópica en un paciente con esófago de Barrett o ERGE erosivo severo en lugar de ofrecer BGYR.",
                ],
                "perlas": [
                    "Las guías ASMBS/IFSO 2022 recomiendan cirugía bariátrica desde IMC >=35 kg/m² sin requerir comorbilidad y la consideran en IMC 30–34.9 con DM2 (asiáticos >=27.5).",
                    "La taquicardia persistente >120 lpm es el signo clínico temprano más sensible de fuga posbariátrica; en la LSG más del 80 % ocurren cerca del ángulo de His.",
                    "En el BGYR la remisión temprana de la diabetes tipo 2 ocurre días después de operar gracias al pico de GLP-1, PYY y ácidos biliares antes de la pérdida ponderal.",
                    "Los dos sitios clásicos de hernia interna tras BGYR son el espacio de Petersen y el defecto mesentérico de la yeyunoyeyunoanastomosis; ante duda clínica haz laparoscopía.",
                    "En un paciente bariátrico con vómito prolongado las reservas de tiamina se agotan en 2–3 semanas: administra tiamina IV antes de cualquier glucosa.",
                    "El calcio posbariátrico debe suplementarse como citrato de calcio (absorción independiente del pH ácido) y separarse al menos 2 horas de la toma de hierro.",
                ],
            },
            "guion": {
                "entrada": "En este cuarto tema de Cirugía General R2 exploramos los principios modernos de la cirugía bariátrica y metabólica: criterios actuales de selección, fisiología neurohormonal que explica la remisión temprana de la diabetes, comparación entre manga gástrica y bypass en ye de Roux, y reconocimiento oportuno de urgencias posbariátricas.",
                "puentes": [
                    "Empecemos revisando los umbrales actualizados de las sociedades bariátricas internacionales de dos mil veintidós y los pilares de la evaluación multidisciplinaria.",
                    "Pasemos a la fisiología neurohormonal para entender cómo grelina, péptido similar al glucagón tipo uno, péptido doble ye y ácidos biliares reprograman el metabolismo.",
                    "Comparemos ahora la arquitectura técnica, ventajas y contraindicaciones relativas entre manga gástrica laparoscópica y bypass gástrico en ye de Roux.",
                    "Entremos al escenario de guardia para detectar a tiempo las complicaciones tempranas más graves: fuga con taquicardia sostenida, hemorragia y embolia pulmonar.",
                    "Revisemos después las complicaciones subagudas y tardías que todo cirujano general debe reconocer: estenosis, hernia interna de Petersen y úlcera marginal.",
                    "Cerraremos con la vigilancia nutricional vitalicia y la regla urgente de administrar tiamina intravenosa antes de dextrosa ante vómito posbariátrico.",
                ],
                "cierre": "Aunque no te dediques exclusivamente a cirugía bariátrica, recibirás pacientes operados en cualquier guardia de urgencias: respetar una taquicardia mayor de ciento veinte, sospechar hernia interna ante dolor cólico tras bypass y dar tiamina antes de glucosa salva vidas y cerebros.",
            },
            "tarjetas": [
                card("Según las guías ASMBS/IFSO 2022, ¿cuáles son los umbrales generales de IMC para recomendar o considerar cirugía bariátrica y metabólica?", "Se recomienda con IMC >=35 kg/m² independientemente de comorbilidades, y se considera en IMC 30–34.9 kg/m² con DM2 o enfermedad metabólica refractaria (asiáticos >=27.5)."),
                card("¿Qué cambio hormonal clave se produce inmediatamente tras resecar el fondo gástrico en la manga gástrica laparoscópica (LSG)?", "Un descenso pronunciado de la grelina (hormona orexigénica producida principalmente por células X/A del fondo gástrico), disminuyendo el apetito."),
                card("¿Qué hormonas enteroendocrinas explican la remisión temprana de la diabetes tipo 2 días después de un bypass gástrico en Y de Roux?", "El pico posprandial de GLP-1, PYY y oxintomodulina liberados por células L ileales, junto con la elevación de ácidos biliares que activan FXR y TGR5."),
                card("¿Qué procedimiento bariátrico es de elección en un paciente con obesidad severa y ERGE erosivo grave o esófago de Barrett?", "El bypass gástrico laparoscópico en Y de Roux (BGYR), ya que controla eficazmente el reflujo mientras la manga gástrica suele agravarlo."),
                card("¿Cuál es el signo clínico temprano más sensible de una fuga de línea de grapas o anastomosis en el posoperatorio bariátrico?", "La taquicardia persistente >120 lpm (frecuentemente acompañada de taquipnea, ansiedad o dolor referido al hombro izquierdo), incluso con abdomen blando."),
                card("¿En qué localización anatómica ocurre con mayor frecuencia la fuga de la línea de grapas tras una manga gástrica laparoscópica?", "En el tercio proximal cerca de la unión esofagogástrica o ángulo de His, por mayor presión intraluminal y menor vascularización relativa."),
                card("¿Cuál es la causa individual más frecuente de mortalidad temprana (primeros 30 días) tras cirugía bariátrica?", "La tromboembolia pulmonar (TEP), lo que hace obligatorias la profilaxis mecánica, la deambulación temprana y la HBPM ajustada por peso."),
                card("¿Cuáles son los dos defectos anatómicos clásicos donde ocurre una hernia interna tras bypass gástrico en Y de Roux?", "El espacio de Petersen (entre mesocolon transverso y mesenterio del asa alimentaria) y el defecto mesentérico de la yeyunoyeyunoanastomosis."),
                card("En un paciente con BGYR y dolor abdominal cólico intenso posprandial, ¿una TC normal descarta por completo una hernia interna?", "No; la TC tiene hasta 20–30 % de falsos negativos (aunque puede mostrar el signo del remolino mesentérico), por lo que la sospecha clínica fuerte exige laparoscopía exploradora."),
                card("¿Cuáles son los principales factores de riesgo modificables de úlcera marginal en la gastroyeyunoanastomosis de un BGYR?", "El tabaquismo activo, el uso de antiinflamatorios no esteroideos (AINE) y la infección persistente por Helicobacter pylori."),
                card("¿Qué emergencia neurológica amenaza a un paciente bariátrico con vómito persistente >2 semanas y qué regla IV es obligatoria?", "La encefalopatía de Wernicke por agotamiento de tiamina (vitamina B1); es obligatorio administrar tiamina IV (200–500 mg) ANTES de infundir soluciones con dextrosa."),
                card("¿Qué presentación química de calcio se prefiere tras un bypass gástrico en Y de Roux y por qué?", "El citrato de calcio, porque su absorción no requiere acidez gástrica (a diferencia del carbonato de calcio) y debe separarse al menos 2 horas del hierro."),
            ],
            "preguntas": [
                preg(
                    "Según las guías conjuntas ASMBS/IFSO 2022, ¿cuál de los siguientes pacientes cumple criterio formal de recomendación o consideración para cirugía bariátrica y metabólica?",
                    [
                        "Adulto con IMC de 36 kg/m² sin diabetes ni hipertensión que ha intentado control ponderal",
                        "Adulto no asiático con IMC de 26 kg/m² sin comorbilidades metabólicas",
                        "Paciente con psicosis activa no tratada e IMC de 42 kg/m²",
                        "Adulto con IMC de 28 kg/m² sin diabetes ni dislipidemia",
                    ],
                    0,
                    "Las guías ASMBS/IFSO 2022 eliminaron el requisito de comorbilidades para IMC >=35 kg/m² y recomiendan cirugía directamente a partir de ese umbral.",
                ),
                preg(
                    "Un paciente de 45 años sometido a bypass gástrico en Y de Roux reduce sus requerimientos de insulina en un 70 % apenas al quinto día posoperatorio, antes de perder peso significativo. ¿Cuál es el mecanismo fisiopatológico principal?",
                    [
                        "Destrucción quirúrgica directa de las células alfa pancreáticas",
                        "Llegada acelerada de nutrientes al íleon distal con pico de GLP-1/PYY, exclusión duodenal y señalización de ácidos biliares (FXR/TGR5)",
                        "Malabsorción total de agua libre y deshidratación hiperosmolar",
                        "Supresión completa de la secreción de hormona tiroidea",
                    ],
                    1,
                    "El efecto incretina mediado por GLP-1, PYY y cambios en ácidos biliares mejora de inmediato la sensibilidad insulínica y la respuesta de células beta antes de la pérdida ponderal.",
                ),
                preg(
                    "Una mujer de 39 años en su día 2 posoperatorio de manga gástrica laparoscópica desarrolla FC sostenida de 128 lpm, FR 24 rpm y dolor referido al hombro izquierdo; el abdomen se palpa blando y sin rebote. ¿Cuál es la interpretación más segura?",
                    [
                        "Dolor posoperatorio normal por neumoperitoneo que solo amerita aumentar opioides sin más estudios",
                        "Descartar fuga porque la ausencia de abdomen en tabla excluye peritonitis",
                        "Alta sospecha de fuga proximal en el ángulo de His; iniciar reanimación/antibióticos y realizar estudio inmediato o laparoscopía diagnóstica si se inestabiliza",
                        "Indicar dieta sólida blanda temprana para comprobar la integridad de la manga",
                    ],
                    2,
                    "La taquicardia >120 lpm es el marcador temprano más sensible de fuga bariátrica; el panículo adiposo enmascara con frecuencia la irritación peritoneal clásica.",
                ),
                preg(
                    "Un hombre de 41 años operado hace 18 meses de bypass gástrico en Y de Roux acude a urgencias por dolor epigástrico cólico severo posprandial de 8 horas de evolución y náuseas. Sus laboratorios son normales y la tomografía reporta 'discreto giro de vasos mesentéricos sin dilatación franca'. ¿Cuál es la conducta de elección?",
                    [
                        "Egresar con antiespasmódicos orales y cita abierta en consulta externa",
                        "Realizar únicamente dilatación neumática endoscópica de la gastroyeyunoanastomosis",
                        "Iniciar alimentación enteral agresiva para estimular la motilidad intestinal",
                        "Realizar laparoscopía exploradora temprana para descartar y reducir una hernia interna (espacio de Petersen o brecha mesentérica) y cerrar los defectos",
                    ],
                    3,
                    "La hernia interna tras BGYR es una obstrucción en asa cerrada con riesgo rápido de necrosis intestinal; la TC no excluye el diagnóstico y el signo del remolino exige laparoscopía temprana.",
                ),
                preg(
                    "Una paciente de 34 años con antecedente de bypass gástrico en Y de Roux hace 2 años acude por dolor epigástrico urente de 3 semanas y melena reciente; refiere haber retomado el tabaquismo y tomar ibuprofeno por lumbalgia. ¿Qué lesión debes buscar prioritariamente en la endoscopía?",
                    [
                        "Úlcera marginal en la vertiente yeyunal de la gastroyeyunoanastomosis",
                        "Divertículo de Zenker cervical perforado",
                        "Vólvulo gástrico mesenteroaxial del remanente excluido",
                        "Acalasia tipo III de reciente inicio",
                    ],
                    0,
                    "El tabaquismo y el uso de AINE son los factores de riesgo más potentes para desarrollar úlcera marginal en la gastroyeyunoanastomosis tras BGYR.",
                ),
                preg(
                    "Una mujer de 32 años con estenosis pos-LSG lleva 3 semanas con vómitos diarios y acude a urgencias somnolienta, con marcha atáxica y nistagmo horizontal. Antes de iniciar soluciones intravenosas con glucosa al 5 %, ¿qué medicamento es estrictamente obligatorio administrar?",
                    [
                        "Sulfato ferroso intravenoso en infusión rápida",
                        "Tiamina (vitamina B1) intravenosa a dosis alta (200–500 mg) para tratar y frenar encefalopatía de Wernicke",
                        "Vitamina K intramuscular como antídoto inmediato",
                        "Carbonato de calcio en bolo intravenoso",
                    ],
                    1,
                    "Administrar dextrosa sin tiamina previa agota las últimas reservas de vitamina B1 como cofactor de la piruvato deshidrogenasa y precipita o agrava de forma irreversible la encefalopatía de Wernicke.",
                ),
                preg(
                    "¿En cuál de los siguientes pacientes con obesidad grado II (IMC 38 kg/m²) resulta preferible indicar una manga gástrica laparoscópica (LSG) en lugar de un bypass gástrico en Y de Roux (BGYR)?",
                    [
                        "Paciente con esófago de Barrett largo y esofagitis grado D de Los Ángeles",
                        "Paciente con diabetes tipo 2 de difícil control y hernia hiatal tipo III sintomática",
                        "Paciente sin ERGE que padece enfermedad de Crohn intestinal y requiere vigilancia endoscópica y preservación de continuidad intestinal",
                        "Paciente con regurgitación ácida nocturna refractaria a doble dosis de IBP",
                    ],
                    2,
                    "En enfermedad inflamatoria intestinal (Crohn), adherencias extensas del intestino delgado o necesidad crónica de AINE sin ERGE grave, la LSG evita anastomosis intestinales y úlceras marginales.",
                ),
                preg(
                    "Al realizar una manga gástrica laparoscópica calibrada sobre bujía 36–40 Fr, ¿qué error técnico a nivel de la incisura angularis ocasiona con mayor frecuencia obstrucción funcional, vómitos persistentes y aumento de riesgo de fuga proximal?",
                    [
                        "Dividir completamente los vasos gástricos cortos hasta visualizar el pilar izquierdo",
                        "Iniciar el primer disparo de engrapadora a 5 cm proximal al píloro",
                        "Revisar la hemostasia con elevación de la presión arterial antes de concluir",
                        "Estrechar o angular excesivamente la línea de grapas sobre la incisura angularis creando una estenosis funcional",
                    ],
                    3,
                    "Una estenosis o torsión en la incisura angularis eleva drásticamente la presión intraluminal del tubo gástrico proximal, provocando intolerancia oral y predisponiendo a fuga en el ángulo de His.",
                ),
            ],
            "caso": {
                "titulo": "Urgencias bariátricas R2: dos complicaciones tiempo-dependientes",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en urgencias a una mujer de 36 años operada de manga gástrica laparoscópica hace 4 días. Refiere malestar general, dolor en hombro izquierdo y ansiedad. Signos vitales: PA 112/70 mmHg, FC 126 lpm persistente tras analgesia, FR 24 rpm, T 37.9 °C. El abdomen es globoso por obesidad y blando a la palpación. ¿Qué decides hacer primero?",
                        "opciones": [
                            {"t": "Darla de alta porque el abdomen está blando y la presión arterial es normal", "ok": False, "ir": "n1", "fb": "Error potencialmente mortal: la taquicardia >120 lpm con taquipnea y dolor referido al hombro izquierdo es la presentación clásica de una fuga proximal en el ángulo de His."},
                            {"t": "Sospechar fuga de línea de grapas: dejar en ayuno, reanimar con cristaloides, iniciar antibióticos IV de amplio espectro y realizar TC contrastada con contraste hidrosoluble urgente (preparando quirófano si deteriora)", "ok": True, "ir": "n2", "fb": "Excelente manejo: como está hemodinámicamente compensada, estabilizas, inicias antibióticos y obtienes TC contrastada inmediata sin perder de vista la opción de laparoscopía."},
                            {"t": "Administrar betabloqueador IV para bajar la frecuencia cardiaca y observar 24 horas", "ok": False, "ir": "n1", "fb": "Enmascarar la taquicardia sin tratar su causa oculta la progresión a choque séptico."},
                        ],
                    },
                    "n2": {
                        "texto": "La TC demuestra una pequeña fuga contenida cerca del ángulo de His con una colección perigástrica de 4.5 cm sin peritonitis difusa y la paciente permanece normotensa. ¿Cuál es la estrategia terapéutica moderna más adecuada?",
                        "opciones": [
                            {"t": "Resección gástrica total inmediata de urgencia en paciente estable", "ok": False, "ir": "n2", "fb": "Excesivamente mórbido en una fuga contenida manejable de forma escalonada."},
                            {"t": "Control de foco escalonado: drenaje percutáneo o laparoscópico de la colección, antibióticos, soporte nutricional enteral distal/parenteral y terapia endoscópica (stent, drenaje interno pigtail o endovac)", "ok": True, "ir": "n3", "fb": "Correcto: el manejo multimodal (drenaje + antibióticos + endoscopía terapéutica + nutrición) logra altas tasas de cierre sin resecciones mutilantes."},
                            {"t": "Sutura simple laparoscópica del defecto friable sin dejar drenaje ni soporte nutricional", "ok": False, "ir": "n2", "fb": "En tejido inflamado y friable del día 4 una sutura aislada suele fracasar y perpetúa la sepsis."},
                        ],
                    },
                    "n3": {
                        "texto": "Tres semanas después acude a tu misma guardia otro paciente con antecedente de BGYR hace 1 año que lleva 20 días con vómitos por estenosis anastomótica y ahora presenta confusión, ataxia y nistagmo. Enfermería preparó una solución con dextrosa al 5 %. ¿Qué ordenas antes de abrir la venoclisis?",
                        "opciones": [
                            {"t": "Infundir primero un litro de dextrosa al 5 % rápido para descartar hipoglucemia", "ok": False, "ir": "n3", "fb": "Grave error: la glucosa sin tiamina previa precipita necrosis neuronal aguda en la encefalopatía de Wernicke."},
                            {"t": "Detener la dextrosa, administrar tiamina 500 mg IV inmediatamente (repetida cada 8 horas) y solo después reponer líquidos/glucosa y programar dilatación endoscópica", "ok": True, "ir": "fin", "fb": "Decisión salvadora: preveniste un daño neurológico irreversible por déficit agudo de tiamina antes de corregir la estenosis."},
                            {"t": "Dar una tableta oral de multivitamínico y diferir estudios a consulta externa", "ok": False, "ir": "n3", "fb": "Inútil e inseguro en un paciente con vómito incoercible y déficit neurológico agudo que exige tiamina intravenosa inmediata."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Dominaste la detección temprana de fuga pos-LSG por taquicardia >120 lpm, su manejo multimodal escalonado y la urgencia de tiamina IV antes de dextrosa.",
                    },
                },
            },
            "guias": [
                {"nombre": "ASMBS / IFSO — Indications for Metabolic and Bariatric Surgery", "anio": 2022, "url": "https://www.asmbs.org/resources/2022-american-society-for-metabolic-and-bariatric-surgery-asmbs-and-international-federation-for-the-surgery-of-obesity-and-metabolic-disorders-ifso-indications-for-metabolic-and-bariatric-surgery/"},
                {"nombre": "ERAS Society — Guidelines for Perioperative Care in Bariatric Surgery: 2021 Update", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/34984504/"},
                {"nombre": "ASMBS — Integrated Health Nutritional Guidelines for the Surgical Weight Loss Patient", "anio": 2017, "url": "https://asmbs.org/resources/integrated-health-nutritional-guidelines"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b1-hemorragia-digestiva-gist",
            "numero": 5,
            "anio": "R2",
            "bloque": 1,
            "titulo": "Hemorragia digestiva de origen quirúrgico y tumores estromales (GIST)",
            "subtitulo": "Falla endoscópica y clasificación de Forrest, ligadura en 3 puntos de arteria gastroduodenal, resección en cuña, Dieulafoy, fístula aortoentérica y manejo oncoquirúrgico de GIST gástrico",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Clasificación de Forrest, ligadura en 3 puntos de la arteria gastroduodenal, lesión de Dieulafoy, fístula aortoentérica y resección R0 de GIST gástrico con imatinib",
            "preguntaInicial": "Un paciente de 68 años con úlcera duodenal posterior Forrest Ia vuelve a presentar hematemesis masiva y choque tras un segundo intento endoscópico terapéutico, mientras en quirófano contiguo operas a una mujer de 59 años con un tumor submucoso gástrico de 6 cm positivo a CD117 y DOG1: ¿cuáles son las maniobras hemostáticas definitivas en hemorragia digestiva quirúrgica y qué principios rigen la resección R0 y el imatinib en GIST?",
            "resumen": {
                "intro": "Aunque más del 85 % de las hemorragias digestivas altas no variceales se controlan con inhibidores de bomba de protones y endoscopía moderna, los casos que llegan a quirófano concentran la mayor gravedad y mortalidad. Paralelamente, los tumores del estroma gastrointestinal (GIST) gástricos debutan frecuentemente con sangrado digestivo y obedecen a principios oncoquirúrgicos muy distintos al adenocarcinoma. Este tema integra el rescate hemostático y la cirugía oncológica R0 con imatinib para el R2.",
                "secciones": [
                    {
                        "titulo": "Estratificación de riesgo, clasificación de Forrest y falla endoscópica",
                        "rotulos": [
                            "Reanimación y escalas",
                            "Clasificación de Forrest",
                            "Terapia dual y reintento",
                            "Criterios de rescate quirúrgico",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b1-svg-hemorragia-gist",
                            "Algoritmo quirúrgico en hemorragia digestiva alta refractaria y principios oncoquirúrgicos en tumores estromales (GIST).",
                        ),
                        "puntos": [
                            "El manejo inicial de la hemorragia digestiva alta (HDA) no variceal incluye estabilización ABC, dos accesos gruesos, puntaje de Glasgow-Blatchford (0–1 permite manejo ambulatorio) y transfusión restrictiva (Hb <7 g/dL en pacientes estables sin isquemia miocárdica, o transfusión masiva si hay choque), junto con IBP IV, eritromicina preendoscópica si hay coágulos abundantes y endoscopía en <24 horas.",
                            "La clasificación de Forrest predice resangrado y dicta terapia: Ia (chorro arterial) y Ib (babeo activo) conllevan riesgo >55–80 %; IIa (vaso visible) ~40–50 %; IIb (coágulo adherido) ~20–30 %; mientras IIc (mancha plana) y III (base limpia) presentan riesgo <5–10 % y no requieren terapia endoscópica.",
                            "Las lesiones Forrest Ia, Ib y IIa exigen terapia endoscópica dual (adrenalina combinada con método térmico o clips/OTSC, nunca adrenalina sola) más 72 horas de IBP en dosis altas. Ante un primer resangrado se recomienda un segundo intento endoscópico terapéutico antes de escalar.",
                            "Las guías WSES, ACG y ESGE indican rescate invasivo (embolización arterial transcatéter —TAE— si hay disponibilidad y estabilidad, o cirugía urgente si no hay TAE o existe choque) ante falla de 2 intentos endoscópicos, inestabilidad refractaria, requerimiento continuo >4–6 unidades en 24 horas, perforación concomitante o neoplasia sangrante.",
                        ],
                    },
                    {
                        "titulo": "Técnica quirúrgica en úlcera duodenal posterior y úlcera gástrica sangrante",
                        "rotulos": [
                            "Duodenotomía y exposición",
                            "Ligadura en 3 puntos (AGD)",
                            "Piloroplastia y control ácido",
                            "Cuña en úlcera gástrica",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-hemorragia-gi",
                            "Correlación endoscópica de estigmas de Forrest y transición oportuna hacia embolización o hemostasia quirúrgica definitiva.",
                        ),
                        "puntos": [
                            "Las úlceras duodenales quirúrgicas suelen situarse en la pared posterior del bulbo duodenal, donde erosionan directamente la arteria gastroduodenal (AGD) —rama de la arteria hepática común— provocando sangrado arterial torrencial. Tras realizar una maniobra de Kocher amplia para movilizar el duodeno hacia adelante, se practica una piloroduodenotomía longitudinal centrada sobre el píloro para evacuar coágulos y exponer el cráter posterior.",
                            "Una sutura simple en figura de ocho suele fallar por el flujo bidireccional de la arteria gastroduodenal y su rama posterior profunda (arteria pancreatoduodenal transversa). La técnica hemostática definitiva es la ligadura en 3 puntos (sutura en U) con hilo no absorbible resistente calibre 0 o 2-0: punto craneal, punto caudal y tercer punto profundo en U en la vertiente medial cuidando de no lesionar el colédoco distal.",
                            "Confirmada la hemostasia seca, la piloroduodenotomía se cierra transversalmente como piloroplastia de Heineke-Mikulicz para prevenir estenosis. Gracias a los IBP y la erradicación de Helicobacter pylori, la vagotomía troncular se reserva hoy para úlceras refractarias o pacientes incapaces de cumplir terapia antisecretora.",
                            "En úlceras gástricas sangrantes refractarias, la operación de elección en pacientes estables es la resección en cuña (wedge resection) incluyendo la úlcera para lograr hemostasia definitiva y descartar malignidad (o antrectomía si hay compromiso antral extenso); en pacientes in extremis se admite gastrotomía con sutura transfixiante y biopsia.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una laparotomía de urgencia por úlcera duodenal posterior Forrest Ia refractaria a dos endoscopías, colocas un punto superior y uno inferior en la arteria gastroduodenal pero persiste sangrado pulsátil desde el fondo del cráter. ¿Qué vaso explica esa hemorragia persistente y cómo la controlas?",
                            "respuesta": "El sangrado proviene de la arteria pancreatoduodenal transversa (rama posterior profunda que ingresa por la cara medial de la arteria gastroduodenal). Se controla colocando el tercer punto profundo en U en la vertiente medial del cráter (completando la ligadura en 3 puntos), verificando no atrapar el colédoco.",
                        },
                    },
                    {
                        "titulo": "Lesión de Dieulafoy, fístula aortoentérica y otras hemorragias quirúrgicas",
                        "rotulos": [
                            "Lesión de Dieulafoy",
                            "Fístula aortoentérica",
                            "Sangrado centinela y angio-TC",
                            "Hemobilia y hemosuccus",
                        ],
                        "puntos": [
                            "La lesión de Dieulafoy es una arteria submucosa anómala de calibre persistente que sangra por un defecto mucoso diminuto (<3 mm) sin úlcera, ubicada >75 % en la curvatura menor proximal a <=6 cm de la UEG. Primera línea: clips, bandas o OTSC; si fracasa, gastrotomía con sutura transfixiante o resección en cuña tras tatuaje.",
                            "La fístula aortoentérica secundaria aparece meses o años tras reparación aórtica protésica (abierta o endovascular) por erosión o infección del injerto y afecta clásicamente la tercera porción duodenal (D3), situada inmediatamente anterior a la aorta infrarrenal.",
                            "Todo paciente con injerto aórtico y sangrado digestivo tiene fístula aortoentérica hasta demostrar lo contrario. Debuta con 'sangrado centinela' previo a hemorragia catastrófica: en estables realizar angio-TC urgente (gas periprotésico, pérdida del plano aortoduodenal); en choque, control aórtico inmediato, reparación duodenal y reconstrucción vascular con antibióticos prolongados.",
                            "En el diagnóstico diferencial quirúrgico destacan la hemobilia (tríada de Quincke: dolor en hipocondrio derecho, ictericia y HDA) y el hemosuccus pancreaticus (pseudoaneurisma arterial hacia el conducto de Wirsung en pancreatitis crónica), ambos diagnosticados por angio-TC y tratados preferentemente con embolización arterial.",
                        ],
                    },
                    {
                        "titulo": "Biología molecular, inmunohistoquímica y diagnóstico de los GIST gástricos",
                        "rotulos": [
                            "Células de Cajal y clínica",
                            "CD117 (c-KIT) y DOG1",
                            "Genotipo KIT y PDGFRA",
                            "Imagen y regla de biopsia",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Principios de sutura hemostática vascular en úlcera duodenal y manipulación atraumática sin ruptura en resección gástrica de GIST.",
                        ),
                        "puntos": [
                            "Los tumores del estroma gastrointestinal (GIST) son las neoplasias mesenquimales más frecuentes del tubo digestivo y se originan en las células intersticiales de Cajal (marcapasos gastrointestinales). Su localización predilecta es el estómago (~60 %), seguido por el intestino delgado (~30 %) y colon/recto/esófago (<10 %). Clínicamente debutan con hemorragia digestiva alta por ulceración mucosa central, anemia crónica, saciedad temprana o como hallazgo incidental en endoscopía o tomografía.",
                            "El diagnóstico anatomopatológico se basa en inmunohistoquímica altamente específica: aproximadamente el 95 % expresan CD117 (receptor tirosina cinasa c-KIT) y alrededor del 70 % expresan CD34. El marcador DOG1 ('Discovered on GIST-1') posee sensibilidad y especificidad cercanas al 95–98 % y resulta esencial para confirmar GIST en el 5 % de tumores CD117 negativos.",
                            "La secuenciación mutacional de KIT y PDGFRA es hoy un estándar obligatorio antes de iniciar terapia sistémica según NCCN y ESMO: las mutaciones en el exón 11 de KIT (~70 %) confieren excelente sensibilidad a dosis estándar de imatinib (400 mg/día); las del exón 9 (~10 %, más comunes en intestino delgado) requieren dosis doble de imatinib (800 mg/día); y la mutación puntual D842V en el exón 18 de PDGFRA (frecuente en GIST gástricos epitelioides) produce resistencia primaria a imatinib pero responde específicamente a avapritinib.",
                            "La estadificación incluye tomografía contrastada de tórax, abdomen y pelvis (buscando metástasis hepáticas o peritoneales; las pulmonares y ganglionares son muy raras) y ultrasonido endoscópico (USE) en lesiones gástricas submucosas pequeñas (<2 cm pueden vigilarse si no tienen rasgos de alto riesgo como bordes irregulares, ulceración o espacios quísticos). Si una masa gástrica típica es claramente resecable de entrada, se evita la biopsia percutánea transabdominal por el riesgo de romper la cápsula y sembrar células tumorales en el peritoneo.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un GIST gástrico resecado de 7.5 cm con 8 mitosis por 5 mm² resulta CD117 negativo pero DOG1 intensamente positivo, y el análisis molecular detecta mutación D842V en el exón 18 del gen PDGFRA. ¿Está indicado administrar imatinib adyuvante?",
                            "respuesta": "No. La mutación PDGFRA exón 18 D842V confiere resistencia primaria prácticamente absoluta al imatinib; en enfermedad metastásica o irresecable el inhibidor específico de elección es avapritinib, mientras que en el escenario adyuvante tras resección R0 se prefiere vigilancia estrecha sin imatinib.",
                        },
                    },
                    {
                        "titulo": "Estratificación de riesgo y cirugía curativa R0 del GIST gástrico",
                        "rotulos": [
                            "Cuatro variables de riesgo",
                            "Resección en cuña R0",
                            "Sin linfadenectomía rutinaria",
                            "Cero ruptura capsular",
                        ],
                        "puntos": [
                            "El comportamiento biológico del GIST no se clasifica simplemente como 'benigno o maligno', sino en un espectro de riesgo de recurrencia (criterios de Miettinen-Lasota/AFIP y NIH modificados) definido por cuatro variables críticas: tamaño tumoral en centímetros, índice mitótico (mitosis por 5 mm² o 50 campos de gran aumento), localización anatómica (los GIST gástricos tienen pronóstico significativamente más favorable que los de intestino delgado o recto a igual tamaño y mitosis) y presencia de ruptura tumoral.",
                            "La cirugía completa R0 (márgenes microscópicos negativos) constituye el único tratamiento curativo del GIST localizado. Dado que el crecimiento es habitualmente expansivo y no infiltrativo submucoso extenso como el adenocarcinoma, en el estómago la operación estándar es la resección en cuña gástrica con margen macroscópico limpio de 1 a 2 cm —frecuentemente ejecutable mediante engrapadora lineal por vía laparoscópica en lesiones favorables (<5–8 cm) de curvatura mayor o pared anterior— reservando resecciones anatómicas para lesiones grandes o vecinas a cardias/píloro.",
                            "Una diferencia oncoquirúrgica cardinal frente al cáncer gástrico epitelial es que los GIST presentan metástasis linfáticas en menos del 2 % de los casos (diseminan por vía hematógena al hígado y por siembra peritoneal). Por lo tanto, NO está indicada la linfadenectomía rutinaria, salvo sospecha macroscópica directa de ganglios patológicos o en el raro subtipo de GIST deficiente en succinato deshidrogenasa (SDH) propio de pacientes jóvenes.",
                            "La regla técnica absoluta al manipular un GIST en quirófano es evitar a toda costa la ruptura de su frágil pseudocápsula: jamás tomar el tumor directamente con pinzas laparoscópicas, traccionar siempre del tejido gástrico sano circundante y extraer invariablemente la pieza dentro de una bolsa impermeable. La ruptura tumoral espontánea o iatrogénica convierte el caso en alto riesgo de recurrencia peritoneal casi universal y obliga a terapia adyuvante prolongada.",
                        ],
                    },
                    {
                        "titulo": "Terapia dirigida con imatinib neoadyuvante y adyuvante",
                        "rotulos": [
                            "Imatinib adyuvante 3 años",
                            "Imatinib neoadyuvante",
                            "Criterios de respuesta Choi",
                            "Seguimiento oncológico",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "Oncología de precisión con inhibidores de tirosina cinasa (imatinib) integrada a la cirugía curativa del GIST de alto riesgo.",
                        ),
                        "puntos": [
                            "Con base en el ensayo aleatorizado SSG XVIII/AIO y las guías NCCN/ESMO, los pacientes con GIST localizado resecado R0 clasificados como alto riesgo de recurrencia (o aquellos con ruptura tumoral intraoperatoria) y con genotipo sensible deben recibir terapia adyuvante con imatinib 400 mg diarios durante al menos 3 años (lo cual demostró mejorar tanto la supervivencia libre de recurrencia como la supervivencia global frente a 1 año).",
                            "El imatinib neoadyuvante (preoperatorio durante 6 a 12 meses hasta alcanzar meseta de máxima respuesta) está indicado en GIST gástricos localmente avanzados, muy grandes o en localizaciones anatómicas críticas —como la unión esofagogástrica, la curvatura menor alta o el antro/duodeno— donde reducir el tamaño tumoral permite convertir una gastrectomía total o pancreatoduodenectomía mutilante en una resección preservadora de órgano R0 con mucho menor riesgo de ruptura capsular. Siempre requiere biopsia endoscópica/USE y análisis mutacional previo para confirmar sensibilidad antes de retrasar la cirugía.",
                            "Al evaluar la respuesta radiológica al imatinib en la tomografía contrastada, los criterios clásicos RECIST basados solo en diámetro pueden subestimar el beneficio inicial porque un GIST en respuesta suele sufrir necrosis quística o mixoide con caída marcada de densidad (unidades Hounsfield) antes de encogerse o incluso con aumento transitorio aparente; por ello los criterios de Choi (descenso >=10 % del tamaño o >=15 % de la densidad tumoral) reflejan mejor la respuesta real.",
                            "En enfermedad metastásica irresecable o progresión bajo imatinib, el tratamiento secuencial dirigido emplea sunitinib en segunda línea, regorafenib en tercera y ripretinib en cuarta línea (y avapritinib en PDGFRA D842V), mientras el seguimiento tras cirugía curativa de riesgo intermedio/alto combina TC abdominopélvica cada 3 a 6 meses durante los primeros años porque la mayoría de las recaídas aparecen dentro de los primeros 2 a 3 años tras finalizar el imatinib.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo: HDA quirúrgica refractaria y principios oncoquirúrgicos del GIST",
                    "columnas": ["Escenario clínico", "Hallazgo o marcador clave", "Táctica quirúrgica / intervencionista", "Error crítico a evitar"],
                    "filas": [
                        ["Úlcera duodenal posterior (Forrest Ia–IIa refractaria)", "Falla de 2 endoscopías o choque; erosión de AGD", "Piloroduodenotomía + ligadura en 3 puntos (U-stitch) + piloroplastia", "Punto simple en 8 omitiendo rama pancreatoduodenal transversa"],
                        ["Úlcera gástrica sangrante refractaria", "Sangrado activo persistente + riesgo oncológico", "Resección en cuña incluyendo la úlcera (o antrectomía) con histología", "Ligadura simple sin biopsia en paciente estable"],
                        ["Fístula aortoentérica secundaria", "Injerto aórtico previo + sangrado centinela (D3)", "Angio-TC urgente / control aórtico + reparación duodenal y vascular", "Confiarse en una endoscopía negativa que solo llega a D2"],
                        ["GIST gástrico localizado resecable", "CD117 (c-KIT) +, DOG1 +, genotipo KIT/PDGFRA", "Resección en cuña R0 (margen 1–2 cm) sin linfadenectomía + bolsa", "Romper la pseudocápsula o hacer biopsia percutánea innecesaria"],
                    ],
                },
                "banderas_rojas": [
                    "Retrasar la embolización arterial o la cirugía de urgencia intentando un tercer o cuarto procedimiento endoscópico en un paciente inestable tras 2 intentos fallidos.",
                    "Colocar únicamente suturas superior e inferior en una úlcera duodenal posterior sangrante olvidando el tercer punto profundo sobre la rama pancreatoduodenal transversa.",
                    "Descartar una fístula aortoentérica en un paciente con prótesis aórtica y sangrado centinela solo porque una endoscopía estándar no encontró lesiones en estómago ni D2.",
                    "Manipular directamente con pinzas o perforar la pseudocápsula de un GIST gástrico durante una resección laparoscópica, sembrando el peritoneo.",
                    "Realizar una linfadenectomía gástrica D2 sistemática innecesaria en un GIST gástrico típico que carece de ganglios patológicos.",
                    "Prescribir imatinib neoadyuvante o adyuvante sin confirmar previamente el genotipo KIT/PDGFRA, pasando por alto una mutación D842V resistente.",
                ],
                "perlas": [
                    "La falla de 2 intentos endoscópicos terapéuticos o el choque hemorrágico refractario indican rescate inmediato mediante embolización arterial (TAE) o cirugía.",
                    "En la úlcera duodenal posterior penetrada a la arteria gastroduodenal, la ligadura en 3 puntos (superior, inferior y medial en U) controla también la rama transversa posterior.",
                    "Ante un paciente con injerto aórtico abdominal previo y hemorragia digestiva ('sangrado centinela'), sospecha siempre fístula aortoentérica en la tercera porción duodenal.",
                    "La lesión de Dieulafoy es una arteria submucosa persistente típica de la curvatura menor proximal (a <=6 cm de la UEG) sin úlcera circundante.",
                    "En el GIST gástrico, los cuatro principios quirúrgicos son: resección en cuña R0 (margen 1–2 cm), cero ruptura capsular, extracción en bolsa y sin linfadenectomía rutinaria.",
                    "El imatinib adyuvante durante 3 años mejora la supervivencia en GIST de alto riesgo sensibles (KIT exón 11), mientras PDGFRA D842V es resistente a imatinib.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el primer bloque de Cirugía General R2 reuniendo dos escenarios decisivos en el estómago y duodeno: el rescate quirúrgico de la hemorragia digestiva alta cuando fracasa la endoscopía, y el manejo oncoquirúrgico moderno de los tumores estromales gastrointestinales integrando cirugía R0 e imatinib.",
                "puentes": [
                    "Comencemos revisando la estratificación de riesgo, la clasificación endoscópica de Forrest y los criterios exactos que definen cuándo intervenir quirúrgicamente o embolizar.",
                    "Pasemos a la mesa quirúrgica para dominar la ligadura en tres puntos de la arteria gastroduodenal en la úlcera duodenal posterior y la resección en cuña en la úlcera gástrica.",
                    "Exploremos las etiologías quirúrgicas especiales que exigen alto índice de sospecha: lesión de Dieulafoy, fístula aortoentérica con sangrado centinela, hemobilia y hemosuccus.",
                    "Cambiemos de foco hacia los tumores estromales gastrointestinales: células de Cajal, marcadores CD117 y DOG1, mutaciones en KIT o PDGFRA y reglas de biopsia segura.",
                    "Analicemos ahora la estratificación de riesgo y los principios intocables de la cirugía del GIST gástrico: margen R0 en cuña, cero ruptura capsular y ausencia de linfadenectomía rutinaria.",
                    "Finalizaremos integrando el papel del imatinib adyuvante por tres años, la neoadyuvancia preservadora de órgano y los criterios de respuesta radiológica.",
                ],
                "cierre": "Tanto en la hemorragia arterial refractaria como en el tumor estromal gástrico, tu ventaja como cirujano R2 reside en ejecutar la maniobra exacta en el momento justo: tres puntos firmes sobre la gastroduodenal cuando el duodeno sangra y una cuña limpia sin ruptura cuando el GIST es resecable.",
            },
            "tarjetas": [
                card("En la clasificación de Forrest, ¿qué categorías se consideran de alto riesgo de resangrado y exigen terapia endoscópica dual?", "Forrest Ia (hemorragia en chorro), Ib (babeo activo) y IIa (vaso visible no sangrante), además de valoración terapéutica en IIb (coágulo adherido); nunca usar adrenalina sola."),
                card("¿Cuáles son las indicaciones clásicas de rescate invasivo (TAE o cirugía) en hemorragia digestiva alta por úlcera péptica?", "Falla de 2 intentos endoscópicos terapéuticos, inestabilidad hemodinámica refractaria, transfusión continua >4–6 unidades en 24 h sin control o perforación concomitante."),
                card("En una úlcera duodenal posterior sangrante, ¿qué vaso principal se erosiona y por qué se realiza una ligadura en 3 puntos (U-stitch)?", "Se erosiona la arteria gastroduodenal; además de los puntos craneal y caudal, el tercer punto profundo medial controla la arteria pancreatoduodenal transversa posterior."),
                card("¿Por qué la resección en cuña (wedge resection) supera a la ligadura simple en una úlcera gástrica sangrante en un paciente estable?", "Porque logra hemostasia definitiva con menor tasa de resangrado y proporciona la pieza completa para histopatología descartando adenocarcinoma gástrico oculto."),
                card("¿Qué es una lesión de Dieulafoy y cuál es su localización anatómica clásica en el estómago?", "Una arteria submucosa anómala de calibre persistente que sangra por un defecto mucoso diminuto sin úlcera; >75 % se ubican en la curvatura menor proximal a <=6 cm de la UEG."),
                card("¿Qué presentación clínica clásica y qué porción intestinal caracterizan a la fístula aortoentérica secundaria?", "Un paciente con antecedente de injerto aórtico abdominal que presenta 'sangrado centinela' seguido de hemorragia catastrófica, afectando clásicamente la tercera porción duodenal (D3)."),
                card("¿Cuáles son los dos marcadores inmunohistoquímicos cardinales para el diagnóstico anatomopatológico de un tumor GIST?", "CD117 (receptor tirosina cinasa c-KIT, positivo en ~95 %) y DOG1 (sensibilidad ~95–98 %, fundamental para confirmar GIST CD117 negativos)."),
                card("¿Qué implicación terapéutica tiene identificar la mutación PDGFRA exón 18 D842V en un GIST gástrico?", "Confiere resistencia primaria casi absoluta al imatinib; en enfermedad avanzada o irresecable el inhibidor específico indicado es avapritinib."),
                card("¿Qué cuatro variables definen la estratificación del riesgo de recurrencia en un GIST localizado (Miettinen-Lasota / NIH modificado)?", "Tamaño tumoral, índice mitótico (por 5 mm² o 50 CGA), localización anatómica (gástrico tiene mejor pronóstico que intestino delgado) y presencia de ruptura tumoral."),
                card("¿Cuál es la extensión oncoquirúrgica estándar de un GIST gástrico localizado resecable respecto a márgenes y ganglios linfáticos?", "Resección en cuña R0 con márgenes macroscópicos limpios de 1–2 cm, evitando estrictamente la ruptura capsular y SIN linfadenectomía rutinaria (metástasis ganglionares <2 %)."),
                card("¿Cuál es la duración recomendada del imatinib adyuvante tras resección R0 de un GIST de alto riesgo con genotipo sensible?", "Al menos 3 años de imatinib 400 mg/día (ensayo SSG XVIII/AIO), demostrando mejoría en supervivencia libre de recurrencia y supervivencia global."),
                card("¿Cuándo está indicado administrar imatinib neoadyuvante (preoperatorio) en un paciente con GIST gástrico localizado?", "En tumores localmente avanzados o en sitios críticos (unión esofagogástrica, antro/duodeno) para reducir tamaño, evitar resección mutilante y disminuir el riesgo de ruptura capsular."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 66 años ingresa por hematemesis secundaria a úlcera duodenal posterior Forrest Ia. Tras un primer control endoscópico con adrenalina y clips resangra a las 10 horas, se intenta una segunda endoscopía terapéutica que no logra detener la hemorragia pulsátil y la PA cae a 82/48 mmHg pese a transfusión masiva. ¿Cuál es la conducta inmediata?",
                    [
                        "Programar un tercer intento endoscópico en 12 horas tras doblar la dosis de IBP",
                        "Llevar de inmediato a laparotomía de urgencia para piloroduodenotomía y ligadura en 3 puntos de la arteria gastroduodenal con cierre tipo piloroplastia",
                        "Administrar únicamente ácido tranexámico oral y observar en piso",
                        "Realizar esofagectomía distal con ascenso gástrico urgente",
                    ],
                    1,
                    "La falla de dos intentos endoscópicos con inestabilidad hemodinámica refractaria es indicación absoluta de cirugía de urgencia para controlar la arteria gastroduodenal mediante ligadura en 3 puntos.",
                ),
                preg(
                    "En la clasificación endoscópica de Forrest para hemorragia por úlcera péptica, ¿cuál de los siguientes hallazgos NO requiere terapia hemostática endoscópica por su bajo riesgo de resangrado (<5 %)?",
                    [
                        "Forrest III (úlcera de base limpia cubierta por fibrina)",
                        "Forrest Ia (hemorragia arterial en chorro activo)",
                        "Forrest Ib (hemorragia en babeo activo continuo)",
                        "Forrest IIa (vaso visible no sangrante sobresaliendo del cráter)",
                    ],
                    0,
                    "Las úlceras Forrest IIc y III tienen riesgo mínimo de resangrado y se manejan con inhibidores de bomba de protones orales sin terapia hemostática endoscópica.",
                ),
                preg(
                    "Un paciente de 71 años con antecedente de reparación protésica abierta de aneurisma de aorta abdominal hace 4 años acude a urgencias tras un episodio de hematemesis y melena autolimitada ('sangrado centinela'). Actualmente está estable con PA 118/72 mmHg. ¿Cuál es el estudio diagnóstico prioritario?",
                    [
                        "Colonoscopía electiva en dos semanas tras preparación oral",
                        "Manometría esofágica de alta resolución con impedancia",
                        "Angio-TC abdominopélvica urgente para descartar fístula aortoentérica en la tercera porción duodenal",
                        "Prueba de aliento para Helicobacter pylori y alta domiciliaria",
                    ],
                    2,
                    "En todo paciente con prótesis aórtica y sangrado digestivo debe descartarse de inmediato una fístula aortoentérica mediante angio-TC urgente antes de que ocurra una hemorragia fatal.",
                ),
                preg(
                    "Un varón de 56 años presenta hematemesis arterial recurrente; en la endoscopía se observa un chorro pulsátil brotando de un defecto mucoso puntiforme de 2 mm en la curvatura menor gástrica a 4 cm de la unión esofagogástrica sin úlcera ni masa circundante. ¿Cuál es el diagnóstico?",
                    [
                        "Síndrome de Mallory-Weiss en el esófago distal",
                        "Úlcera de Johnson tipo III prepilórica",
                        "Tumor GIST exofítico ulcerado de alto grado",
                        "Lesión vascular submucosa de Dieulafoy",
                    ],
                    3,
                    "La lesión de Dieulafoy es una arteria submucosa persistente que sangra a través de un diminuto defecto mucoso sin úlcera, localizada clásicamente a <=6 cm de la UEG en curvatura menor.",
                ),
                preg(
                    "Un hombre de 60 años presenta un tumor submucoso gástrico bien delimitado de 5.5 cm en la curvatura mayor del cuerpo gástrico compatible con GIST en TC y USE, sin metástasis a distancia ni adenopatías. ¿Cuál es la conducta quirúrgica más adecuada?",
                    [
                        "Resección en cuña gástrica laparoscópica R0 (margen 1–2 cm) sin linfadenectomía rutinaria, manipulando tejido sano y extrayendo en bolsa sin romper la cápsula",
                        "Biopsia percutánea guiada por TC seguida de gastrectomía total con linfadenectomía D2 obligatoria",
                        "Enucleación submucosa rompiendo la cápsula tumoral para preservar al máximo la serosa gástrica",
                        "Radioterapia externa radical como única modalidad curativa",
                    ],
                    0,
                    "El estándar curativo en GIST gástrico localizado resecable es una resección en cuña R0 atraumática evitando ruptura capsular, sin biopsia percutánea innecesaria ni linfadenectomía rutinaria.",
                ),
                preg(
                    "¿Cuál de los siguientes hallazgos moleculares en un GIST gástrico predice resistencia primaria al imatinib y obliga a elegir avapritinib en enfermedad avanzada?",
                    [
                        "Mutación por deleción en el exón 11 del gen KIT",
                        "Mutación puntual D842V en el exón 18 del gen PDGFRA",
                        "Positividad simultánea de CD117 y DOG1 en la inmunohistoquímica",
                        "Sobreexpresión aislada del marcador CD34 en células fusiformes",
                    ],
                    1,
                    "La mutación PDGFRA exón 18 D842V altera conformacionalmente el dominio cinasa impidiendo la unión de imatinib; avapritinib es su inhibidor dirigido de elección.",
                ),
                preg(
                    "Una mujer de 55 años se somete a resección R0 íntegra de un GIST gástrico de 11 cm con 12 mitosis por 5 mm² y mutación en el exón 11 de KIT (riesgo alto de recurrencia). De acuerdo con el ensayo SSG XVIII/AIO y guías NCCN/ESMO, ¿cuál es el tratamiento adyuvante recomendado?",
                    [
                        "Quimioterapia citotóxica sistémica con fluorouracilo y oxaliplatino por 6 meses",
                        "Vigilancia exclusiva sin terapia sistémica por haberse obtenido márgenes R0",
                        "Imatinib oral 400 mg/día durante al menos 3 años",
                        "Imatinib oral 400 mg/día durante exactamente 6 meses",
                    ],
                    2,
                    "En GIST de alto riesgo de recurrencia con mutación sensible (KIT exón 11), 3 años de imatinib adyuvante mejoran la supervivencia libre de recurrencia y la supervivencia global.",
                ),
                preg(
                    "Un paciente de 63 años presenta un GIST gástrico de 12 cm positivo a KIT exón 11 en la unión esofagogástrica cuya resección inmediata requeriría una esofagogastrectomía proximal altamente mórbida. ¿Cuál es la estrategia multidisciplinaria de elección?",
                    [
                        "Proceder inmediatamente a gastrectomía total con esplenectomía y pancreatectomía distal",
                        "Indicar únicamente vigilancia tomográfica anual sin biopsia ni tratamiento",
                        "Realizar ablación endoscópica superficial con argón plasma",
                        "Iniciar imatinib neoadyuvante (6–12 meses con vigilancia por TC/criterios de Choi) para reducir el tumor y lograr posteriormente una resección R0 preservadora de órgano",
                    ],
                    3,
                    "En GIST localmente avanzados sensibles a imatinib en localizaciones críticas, la neoadyuvancia reduce volumen tumoral, disminuye riesgo de ruptura y permite cirugías preservadoras de órgano.",
                ),
            ],
            "caso": {
                "titulo": "Quirófano R2: del choque por úlcera duodenal al GIST gástrico R0",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Te avisan desde endoscopía por un hombre de 69 años con úlcera duodenal posterior de 1.8 cm (Forrest Ia) que resangró masivamente 6 horas después del primer procedimiento. Durante el segundo intento endoscópico persiste sangrado arterial en chorro no controlable, PA 78/46 mmHg y FC 132 lpm pese a 5 unidades de concentrado eritrocitario. No cuentas con sala de radiología intervencionista disponible. ¿Cuál es tu decisión?",
                        "opciones": [
                            {"t": "Solicitar un tercer intento endoscópico en 4 horas y duplicar la infusión de omeprazol", "ok": False, "ir": "n1", "fb": "Demora fatal: fallaron 2 intentos endoscópicos y el paciente está en choque hemorrágico refractario; requiere cirugía inmediata."},
                            {"t": "Activar protocolo de transfusión masiva 1:1:1 y trasladar de inmediato a quirófano para piloroduodenotomía longitudinal y ligadura en 3 puntos de la arteria gastroduodenal", "ok": True, "ir": "n2", "fb": "Decisión exacta: reconociste la indicación absoluta de rescate quirúrgico y la técnica hemostática definitiva sobre la arteria gastroduodenal."},
                            {"t": "Indicar una angio-TC ambulatoria antes de alertar a anestesiología", "ok": False, "ir": "n1", "fb": "Inseguro en choque hemorrágico activo con sitio de sangrado ya identificado endoscópicamente."},
                        ],
                    },
                    "n2": {
                        "texto": "En quirófano realizas maniobra de Kocher, piloroduodenotomía longitudinal y colocas sutura en U de 3 puntos (craneal, caudal y medial profundo) logrando hemostasia seca, y cierras transversalmente tipo Heineke-Mikulicz. Al día siguiente valoras en consulta un caso electivo: mujer de 57 años con masa submucosa gástrica de 6 cm en curvatura mayor compatible con GIST por USE, sin metástasis en TC. ¿Cómo planificas su manejo?",
                        "opciones": [
                            {"t": "Solicitar primero biopsia percutánea guiada por TC para confirmar CD117 antes de operar", "ok": False, "ir": "n2", "fb": "Contraindicado en un GIST gástrico resecable típico por el riesgo de romper la pseudocápsula y provocar siembra peritoneal."},
                            {"t": "Programar resección en cuña gástrica laparoscópica R0 (margen 1–2 cm) sin linfadenectomía rutinaria, manipulando tejido sano y extrayendo en bolsa sin ruptura capsular", "ok": True, "ir": "n3", "fb": "Manejo oncoquirúrgico ejemplar: obtienes curación R0 con mínima morbilidad y proteges integralmente la cápsula tumoral."},
                            {"t": "Realizar gastrectomía subtotal con linfadenectomía D2 extensa de manera rutinaria", "ok": False, "ir": "n2", "fb": "Excesivo e innecesario: los GIST casi nunca dan metástasis ganglionares (<2 %) y no requieren linfadenectomía sistemática."},
                        ],
                    },
                    "n3": {
                        "texto": "La pieza de resección R0 se extrajo intacta en bolsa y patología reporta GIST gástrico de 6.2 cm, CD117 (+), DOG1 (+), 9 mitosis por 5 mm² (alto riesgo de recurrencia) y mutación en el exón 11 de KIT. ¿Qué indicación oncológica posoperatoria corresponde?",
                        "opciones": [
                            {"t": "Iniciar imatinib adyuvante 400 mg/día durante al menos 3 años con seguimiento tomográfico periódico", "ok": True, "ir": "fin", "fb": "Excelente: en GIST de alto riesgo con mutación sensible en KIT exón 11, 3 años de imatinib adyuvante aumentan significativamente la supervivencia libre de recurrencia y global."},
                            {"t": "Indicar radioterapia adyuvante abdominal total y suspender vigilancia", "ok": False, "ir": "n3", "fb": "Los GIST son tumores radiorresistentes y la radioterapia adyuvante no tiene indicación tras resección R0."},
                            {"t": "No dar adyuvancia porque los márgenes fueron R0 y no hubo ruptura capsular", "ok": False, "ir": "n3", "fb": "Insuficiente: por tamaño >5 cm e índice mitótico >5/5 mm² clasifica como alto riesgo de recaída y se beneficia claramente de 3 años de imatinib."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Bloque 1 de Cirugía General R2 completado con excelencia. Dominaste la hemostasia quirúrgica de rescate en HDA refractaria y la oncoquirurgia de precisión en tumores GIST.",
                    },
                },
            },
            "guias": [
                {"nombre": "WSES — Perforated and Bleeding Peptic Ulcer Guidelines", "anio": 2020, "url": "https://doi.org/10.1186/s13017-019-0283-9"},
                {"nombre": "ESGE — Endoscopic Diagnosis and Management of Nonvariceal Upper Gastrointestinal Hemorrhage (NVUGIH) Update", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/33567467/"},
                {"nombre": "ACG — Clinical Guideline: Upper Gastrointestinal and Ulcer Bleeding", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/33929377/"},
                {"nombre": "ESMO–EURACAN–GENTURIS — Clinical Practice Guidelines for Gastrointestinal Stromal Tumours (GIST)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/34560242/"},
                {"nombre": "NCCN — Clinical Practice Guidelines in Oncology: Gastrointestinal Stromal Tumors (GIST)", "anio": 2024, "url": "https://www.nccn.org/guidelines/category_1"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(1, build_lessons(), anio="R2")
