"""Generador de Cirugía General R4 Bloque 2: Cirugía Mínimamente Invasiva Avanzada y Robótica.
Produce apps/study/galeria/cx-r4-b2.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,880–2,050 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r4-b2-svg-cirugia-robotica",
        "Principios de cirugía robótica en Cirugía General",
        "Maestro-esclavo · 7 grados de libertad · Docking · Háptica visual · Evidencia · Desacoplamiento",
        [
            (
                "ARQUITECTURA",
                "Consola ergonómica, carro de paciente y visión 3D",
                "Instrumentos articulados con 7 grados de libertad, filtración de temblor y escalamiento de movimiento; visión 3D inmersiva de alta definición.",
            ),
            (
                "DOCKING Y TRÓCARES",
                "Separación de puertos y alineación para evitar colisión",
                "Distanciar trócares 7–8 cm (mínimo 6 cm), centro remoto en aponeurosis, alinear eje óptico al cuadrante blanco y evitar brazos cruzados.",
            ),
            (
                "EVIDENCIA CLÍNICA",
                "Pared abdominal, pelvis estrecha, bariátrica y HPB",
                "Ventaja más clara en reconstrucción retromuscular compleja y disección mesorrectal pélvica; beneficio discreto en hernia intraperitoneal simple.",
            ),
            (
                "EMERGENCIA",
                "Desacoplamiento rápido y rol del asistente en mesa",
                "Ante sangrado mayor: compresión inmediata por asistente, retiro de instrumentos bajo visión, desenganche de brazos y conversión ordenada.",
            ),
        ],
        nota="Sin retroalimentación háptica clásica, la tensión tisular y deformación sustituyen al tacto directo.",
    )
    write_clinical_svg(
        "cx-r4-b2-svg-laparoscopia-organo-solido",
        "Laparoscopía avanzada de órgano sólido y esófago",
        "IWATE · PVC baja y Pringle · Warshaw/Kimura/RAMPS · LEOPARD · TIME/MIRO · Control de sangrado",
        [
            (
                "HEPATECTOMÍA",
                "Selección IWATE, hemodinamia y control vascular",
                "Score IWATE (1–12) gradúa dificultad. Mantener PVC <5 mmHg con neumoperitoneo 12–14 mmHg, vigilar embolia de CO2 y usar Pringle intracorpóreo.",
            ),
            (
                "PÁNCREAS DISTAL",
                "Warshaw, Kimura, RAMPS y evidencia LEOPARD",
                "Benignas: preservar bazo (Kimura mantiene vasos esplénicos; Warshaw vasos cortos). Malignas: RAMPS con margen posterior. LEOPARD: recuperación rápida.",
            ),
            (
                "ESOFAGECTOMÍA MIE",
                "Abordaje híbrido vs. total (Ivor Lewis y McKeown)",
                "TIME (total) y MIRO (híbrida) redujeron infecciones pulmonares y morbilidad grave frente a la cirugía abierta con equivalencia oncológica.",
            ),
            (
                "SANGRADO MAYOR",
                "Compresión inmediata, hemostasia y conversión segura",
                "Comprimir con gasa o pinza atraumática, ajustar presión, aspiración selectiva, sutura hemostática y convertir sin ego ante descontrol.",
            ),
        ],
        nota="La conversión oportuna ante hemorragia o margen amenazado es una decisión de seguridad, no un fracaso.",
    )
    write_clinical_svg(
        "cx-r4-b2-svg-tamis-lecs-icg",
        "Cirugía endoscópica y transanal avanzada",
        "TAMIS · TaTME · LECS gástrico · Fluorescencia con verde de indocianina (ICG)",
        [
            (
                "TAMIS",
                "Escisión local de espesor total y cierre hermético",
                "Adenomas irresecables y T1 de bajo riesgo (Sm1, bien diferenciados, sin invasión linfovascular) a >=4–15 cm del margen anal; cerrar el defecto.",
            ),
            (
                "TaTME",
                "Abordaje bottom-up en pelvis estrecha y sus riesgos",
                "Recto bajo masculino u obeso. Vigilar lesión uretral, embolia de CO2 y recurrencia multifocal si falla la jareta o se fragmenta la pieza.",
            ),
            (
                "LECS",
                "Cirugía combinada laparo-endoscópica gástrica",
                "Indicada en GIST y lesiones submucosas cercanas a unión esofagogástrica o píloro: margen R0 exacto minimizando resección de pared sana.",
            ),
            (
                "FLUORESCENCIA ICG",
                "Perfusión, colangiografía y mapeo segmentario",
                "Perfusión anastomótica colorrectal (0.1–0.2 mg/kg IV), anatomía biliar extrahepática y marcaje linfático o de segmentos hepáticos.",
            ),
        ],
        nota="En TaTME exigir jareta hermética, equipo entrenado y auditoría prospectiva de resultados oncológicos.",
    )
    write_clinical_svg(
        "cx-r4-b2-svg-bariatrica-sadis",
        "Bariátrica de alta complejidad y reintervenciones",
        "BPD-DS vs. SADI-S · Asa común >=250–300 cm · Fístula crónica pos-LSG · Desnutrición severa",
        [
            (
                "SADI-S Y BPD-DS",
                "Anatomía hipoabsortiva y longitud de asa común",
                "BPD-DS: dos anastomosis (asa alimentaria + común ~100 cm). SADI-S: una anastomosis duodeno-ileal con asa común >=250–300 cm y píloro intacto.",
            ),
            (
                "FÍSTULA CRÓNICA",
                "Descartar estenosis de incisura y drenar hacia la luz",
                "Pos-LSG: corregir torsión o estenosis distal. Opciones: drenaje interno doble pigtail, septotomía, terapia de vacío endoluminal o BGYR/fístulo-yeyuno.",
            ),
            (
                "DESNUTRICIÓN",
                "Déficit proteico-calórico y micronutrientes críticos",
                "Hipoalbuminemia, edema y falla hepática; vigilar vitaminas liposolubles (A, D, E, K), hierro, zinc, cobre, tiamina y B12 con controles periódicos.",
            ),
            (
                "REVISIÓN TRÓFICA",
                "Elongación de asa común y reversión anatómica",
                "Indicada en desnutrición proteica refractaria, diarrea intratable o hepatopatía progresiva tras fracaso de soporte nutricional intensivo.",
            ),
        ],
        nota="Nunca intentar cerrar una fístula crónica gástrica sin resolver antes la estenosis distal de la manga.",
    )
    write_clinical_svg(
        "cx-r4-b2-svg-nuevas-tecnologias",
        "Evaluación crítica de nuevas tecnologías quirúrgicas",
        "Curvas CUSUM · ICER/QALY · Marco IDEAL · COFEPRIS/NOM-240 · LFPDPPP · Credencialización",
        [
            (
                "CURVA CUSUM",
                "Fases de adquisición, competencia y maestría",
                "Suma acumulada de desviaciones que detecta tempranamente deterioro de desempeño y define casos necesarios antes de práctica autónoma.",
            ),
            (
                "COSTO-UTILIDAD",
                "ICER, QALY y costos ocultos de capital e insumos",
                "Integrar adquisición, mantenimiento, desechables y tiempo de quirófano frente a ahorro real en estancia, complicaciones y reingresos.",
            ),
            (
                "EVIDENCIA REAL",
                "Marco IDEAL frente al entusiasmo comercial prematuro",
                "Comparar plataformas robóticas, energía avanzada, engrapadoras e IA con ensayos independientes y desenlaces centrados en el paciente.",
            ),
            (
                "SEGURIDAD Y ÉTICA",
                "Tecnovigilancia, privacidad y privilegios clínicos",
                "Notificar incidentes (NOM-240/COFEPRIS), proteger datos (LFPDPPP), declarar conflictos de interés y exigir credencialización por volumen.",
            ),
        ],
        nota="Innovar con ética significa exigir evaluación rigurosa, transparencia financiera y supervisión progresiva.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b2-cirugia-robotica-general",
            "numero": 1,
            "anio": "R4",
            "bloque": 2,
            "titulo": "Principios de cirugía robótica en Cirugía General",
            "subtitulo": "Arquitectura maestro-esclavo, ergonomía en consola, instrumentos articulados, acoplamiento seguro, compensación de falta de háptica, evidencia por especialidad y protocolo de desacoplamiento de emergencia",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Arquitectura maestro-esclavo, 7 grados de libertad, docking y separación de trócares, claves visuales sin háptica, evidencia en pared abdominal/colorrectal/bariátrica/HPB y desacoplamiento de emergencia",
            "preguntaInicial": "Un residente R4 inicia su primera disección mesorrectal pélvica asistida por robot en un varón con pelvis estrecha: ¿cómo posiciona los trócares para evitar colisión externa de brazos, qué señales visuales compensan la ausencia de tacto directo y qué secuencia exacta ejecuta el equipo si surge una hemorragia presacra súbita?",
            "resumen": {
                "intro": "La cirugía robótica ha dejado de ser una curiosidad tecnológica para integrarse en la práctica diaria de centros de Cirugía General de alto volumen. Sin embargo, el robot no opera solo ni reemplaza el juicio anatómico: es una interfaz maestro-esclavo que potencia la destreza en espacios confinados cuando el equipo domina la geometría de trócares, la ergonomía, las claves visuales que sustituyen al tacto y el protocolo de emergencia. Para el cirujano R4, comprender qué indicaciones ofrecen beneficio clínico real evita sobreindicación, falsas expectativas y costos hospitalarios innecesarios. Además, dominar la comunicación entre consola y mesa quirúrgica reduce errores evitables durante fases críticas.",
                "secciones": [
                    {
                        "titulo": "Arquitectura maestro-esclavo, ergonomía y mecánica de instrumentos articulados",
                        "rotulos": [
                            "Consola y carro de paciente",
                            "Siete grados de libertad",
                            "Filtración y escalamiento",
                            "Ergonomía cervical y lumbar",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b2-svg-cirugia-robotica",
                            "Esquema operativo de cirugía robótica: arquitectura maestro-esclavo, reglas de docking, evidencia por área anatómica y protocolo de emergencia.",
                        ),
                        "puntos": [
                            "Las plataformas telemanipuladas contemporáneas integran tres componentes: la consola del cirujano, el carro de paciente con brazos robóticos y la torre de visión e integración energética. El operador nunca toca directamente los instrumentos; sus movimientos digitales son digitalizados, filtrados y reproducidos en tiempo real en el campo estéril. Asimismo, un embrague de pie permite recentrar las manos sin desplazar las puntas activas ni perder el ángulo de disección.",
                            "La principal ventaja biomecánica frente a la laparoscopía rígida son los instrumentos articulados de extremo distal con siete grados de libertad (tres de traslación, tres de orientación y apertura/cierre), que eliminan el efecto fulcro en la pared abdominal y replican la pronosupinación e inclinación de la muñeca humana dentro de espacios estrechos. Esto facilita suturas intracorpóreas en techos aponeuróticos, anastomosis biliares finas y disección pélvica profunda con ángulos antes inalcanzables.",
                            "El sistema añade visión estereoscópica tridimensional de alta definición con cámara estable controlada por el propio cirujano, filtración electrónica del temblor fisiológico y escalamiento del movimiento (por ejemplo, relaciones 3:1 o 5:1). Así, un desplazamiento amplio en consola se traduce en una disección milimétrica junto a vasos mayores o nervios autonómicos. La cámara puede acercarse a pocos milímetros con gran profundidad de foco y mínima fatiga visual.",
                            "La ergonomía en consola reduce la fatiga osteomuscular crónica frecuente en laparoscopía prolongada si se ajusta correctamente: apoya la frente sin hiperextensión cervical, reposa ambos antebrazos a 90 grados en la barra, nivela los pedales y realiza pausas breves cada 90 minutos. Una mala postura en consola igualmente provoca cervicalgia y dolor lumbar. Conviene verificar también la alineación neutra de las muñecas y el apoyo plantar estable antes de iniciar casos largos.",
                        ],
                    },
                    {
                        "titulo": "Acoplamiento (docking), posicionamiento de trócares y prevención de colisiones",
                        "rotulos": [
                            "Alineación al órgano blanco",
                            "Separación entre puertos",
                            "Centro remoto en fascia",
                            "Posición de mesa y brazos",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Control estricto de la esterilidad del campo quirúrgico, fundas de brazos robóticos y zona de acoplamiento durante el docking en quirófano.",
                        ),
                        "puntos": [
                            "Una cirugía robótica fluida se gana o se pierde antes del primer corte. El carro de paciente debe orientarse hacia la anatomía blanco manteniendo una línea directa entre la columna vertebral del brazo óptico, el puerto de cámara y el campo quirúrgico, de modo que las articulaciones externas dispongan de rango completo sin chocar con los hombros o muslos. En plataformas modernas con pluma giratoria superior se facilita el acceso multicuadrante sin recolocar toda la base rodante.",
                            "Como regla geométrica práctica, los trócares robóticos se colocan separados entre 7 y 8 centímetros (mínimo 6 centímetros en plataformas modernas y hasta 10 en sistemas antiguos) en una línea suave o arco dirigido al órgano diana. Puertos demasiado cercanos causan colisión externa de brazos; puertos muy alejados limitan el alcance interno. En pacientes muy delgados o con abdomen corto resulta prudente medir la distancia tras completar la insuflación total del neumoperitoneo.",
                            "El punto de pivote denominado centro remoto debe alojarse exactamente en el plano aponeurótico de la pared abdominal para minimizar el torque tisular, el dolor posoperatorio y el enfisema subcutáneo. El cirujano nunca debe reposicionar la mesa quirúrgica mientras los brazos estén acoplados, salvo en sistemas sincronizados con movimiento integrado aprobado. Durante la colocación conviene vigilar con cámara que cada trócar cruce perpendicularmente el peritoneo sin arrastrar epiplón ni perforar vasos epigástricos.",
                            "El puerto auxiliar laparoscópico de 5 a 12 milímetros se sitúa habitualmente triangulado fuera del eje robótico —por lo general en el lado contrario al carro— para que el asistente introduzca gasas, clips, suturas y aspiración sin quedar atrapado entre los brazos externos ni lesionar su antebrazo durante maniobras rápidas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una colectomía sigmoidea robótica observas choque repetido entre el brazo izquierdo y el brazo de la cámara al descender hacia la pelvis. ¿Cuál es la causa geométrica más probable y cómo se corrige?",
                            "respuesta": "Suele deberse a una separación insuficiente (<6–7 cm) entre trócares o a una orientación oblicua errónea del carro. Se corrige desacoplando los brazos afectados, verificando el centro remoto, ampliando el abanico externo de los codos y reorientando el carro hacia la pelvis.",
                        },
                    },
                    {
                        "titulo": "Ausencia de retroalimentación háptica y claves visuales compensatorias",
                        "rotulos": [
                            "Riesgo de exceso de fuerza",
                            "Deformación tisular visual",
                            "Control de suturas finas",
                            "Visión fuera de campo",
                        ],
                        "puntos": [
                            "La mayoría de las plataformas robóticas instaladas carecen aún de retroalimentación háptica real de fuerza, lo que impide percibir directamente la firmeza de un tumor, la resistencia de un nudo o la tensión excesiva sobre un meso frágil. La curva inicial registra con frecuencia rupturas de suturas finas y desgarros inadvertidos. También aumenta el riesgo de lesión térmica o de tracción cuando un brazo estático mantiene presión sostenida fuera de la zona iluminada.",
                            "La compensación exige entrenar lo que se conoce como háptica visual: la capacidad de inferir fuerza a partir del blanqueamiento capilar, el estiramiento lineal del tejido, la deflexión de la vaina del instrumento, la angulación de la aguja y el cambio en la geometría de un nudo al apretarlo. En cirugía oncológica, esta misma lectura visual permite sospechar infiltración tumoral fija comparando la deformabilidad de planos vecinos bajo tracción suave.",
                            "Durante el anudado intracorpóreo conviene mantener ambos portaagujas completamente visibles, ejercer tracción simétrica y observar el asentamiento de la lazada hasta que se aplana sin tensar en exceso los bordes. Los materiales monofilamento delgados se fracturan silenciosamente si se sujetan por la zona trabajada con la mandíbula metálica. Utilizar suturas barbadas adecuadamente tensionadas reduce la necesidad de nudos repetidos, pero exige no sobretraccionar el tejido friable.",
                            "Todo instrumento que sale del campo visual pierde control seguro y puede perforar asas o vasos por tracción ciega. Es regla disciplinaria mantener las puntas activas siempre dentro del monitor tridimensional, retirar accesorios en línea recta bajo visión directa y estacionar los brazos inactivos en postura neutra cerca de la pared. Además, los pedales de corte y coagulación se verifican antes de cada activación para prevenir quemaduras inadvertidas fuera del eje óptico.",
                        ],
                    },
                    {
                        "titulo": "Aplicaciones con mayor evidencia en Cirugía General",
                        "rotulos": [
                            "Pared abdominal compleja",
                            "Colorrectal y pelvis estrecha",
                            "Bariátrica y reintervenciones",
                            "Hepato-pancreato-biliar",
                        ],
                        "puntos": [
                            "En pared abdominal, la ventaja ergonómica brilla especialmente en la reconstrucción retromuscular compleja (técnica de Rives-Stoppa y liberación lateral del transverso del abdomen), donde suturar ambas vainas aponeuróticas en el techo abdominal resulta agotador por laparoscopía. En cambio, en hernias ventrales pequeñas con malla intraperitoneal, el ensayo PROVE-IT no demostró menos dolor ni mejores desenlaces frente a laparoscopía.",
                            "En cirugía colorrectal, los resultados en cáncer de recto medio y bajo sugieren beneficios concretos en anatomía difícil. Mientras el ensayo ROLARR no halló diferencia significativa en conversión global, el estudio multicéntrico REAL reportó menor tasa de margen circunferencial positivo, menor conversión y mejor recuperación posoperatoria temprana en centros expertos.",
                            "En cirugía bariátrica primaria, el robot muestra tasas similares de fuga y mortalidad frente a la laparoscopía pero con mayor costo y tiempo de acoplamiento inicial. Su mayor nicho radica en anastomosis manuales calibradas (bypass gástrico y switch duodeno-ileal) y en reintervenciones complejas con adherencias densas o superobesidad extrema.",
                            "En cirugía hepato-pancreato-biliar, las disecciones biliares finas, las anastomosis pancreatoyeyunales y hepaticoyeyunales de pequeño calibre y las resecciones de segmentos posterosuperiores aprovechan la estabilidad y articulación distal. Aun así, en series aleatorizadas no se demuestra superioridad automática si el cirujano no domina primero la anatomía abierta y laparoscópica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tu hospital propone sustituir todas las reparaciones de hernia umbilical e incisional pequeña (<5 cm) con malla intraperitoneal por vía robótica para 'reducir dolor'. ¿Qué responde la evidencia del ensayo PROVE-IT?",
                            "respuesta": "PROVE-IT no mostró diferencias en dolor reportado, calidad de vida, estancia ni complicaciones entre abordaje robótico y laparoscópico, pero sí mayor tiempo operatorio y mayor costo con el robot; por ello su uso se justifica selectivamente en reconstrucciones complejas.",
                        },
                    },
                    {
                        "titulo": "Papel del cirujano asistente en mesa y comunicación de circuito cerrado",
                        "rotulos": [
                            "Asistencia en campo estéril",
                            "Seguridad del intercambio",
                            "Comunicación estandarizada",
                            "Manejo de energía y humo",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-vestido-quirurgico",
                            "Disciplina de vestido quirúrgico, coordinación del cirujano asistente en el campo estéril y mantenimiento de la barrera aséptica junto a la consola remota.",
                        ),
                        "puntos": [
                            "Debido a que el cirujano titular permanece físicamente separado en la consola no estéril, el asistente en mesa constituye los ojos y manos directas en el paciente. Debe vigilar externamente la excursión de los brazos, alertar ante compresión de extremidades o piel, y confirmar la estabilidad de los trócares durante cada fase.",
                            "El intercambio de instrumentos robóticos requiere seguridad absoluta: ningún brazo se retira ni avanza si el titular no lo autoriza, y la inserción de pinzas nuevas se realiza bajo visión directa de la cámara o siguiendo la memoria de profundidad guiada, jamás a ciegas sobre un vaso o víscera hueca.",
                            "La separación espacial exige comunicación en circuito cerrado con órdenes breves, audibles y confirmadas (por ejemplo: 'pido aspiración en cuadrante izquierdo', 'recibido, entrando aspirador'). El silencio prolongado o los comandos ambiguos multiplican el riesgo de activar energía monopolar o disparar engrapadoras fuera de momento.",
                            "El asistente gestiona además la evacuación de humo quirúrgico, el suministro ordenado de gasas radiopacas —contadas en voz alta al entrar y salir—, la retracción auxiliar y el uso de clips o engrapadoras laparoscópicas. Un asistente experto acorta drásticamente los tiempos muertos y sostiene la seguridad ante eventos críticos.",
                        ],
                    },
                    {
                        "titulo": "Protocolo de desacoplamiento de emergencia (emergency undocking) y fallas técnicas",
                        "rotulos": [
                            "Criterios de activación",
                            "Secuencia cronometrada",
                            "Recuperación ante fallas",
                            "Simulacros periódicos",
                        ],
                        "puntos": [
                            "El desacoplamiento de emergencia debe activarse de inmediato ante hemorragia mayor incontrolable por vía robótica, lesión vascular o de vía aérea con deterioro hemodinámico, pérdida de neumoperitoneo con inestabilidad, paro cardiorrespiratorio o falla eléctrica crítica irrecuperable del sistema que impida controlar el campo quirúrgico.",
                            "La secuencia sigue pasos rígidos: primero, si es seguro, el titular controla el sangrado con pinza o compresión y anuncia en voz alta 'desacoplamiento de emergencia'; segundo, se abren las mandíbulas de las pinzas y se retiran todos los instrumentos bajo visión antes de desenganchar los brazos; tercero, se liberan los adaptadores y se aparta el carro.",
                            "Mientras el equipo de enfermería retira la consola auxiliar y prepara instrumental abierto previamente solicitado en sala, el cirujano en consola cambia rápidamente a lavado quirúrgico o releva al asistente quien mantiene presión hemostática directa o taponamiento laparoscópico. La meta operativa en equipos entrenados oscila entre 30 y 60 segundos.",
                            "Ante bloqueos de software o fallas de energía localizadas, existen protocolos de reinicio parcial o liberación mecánica manual con llaves de emergencia integradas en el carro. Ningún programa robótico es seguro si el equipo completo (cirujanos, anestesiología, circulantes y técnicos) no practica simulacros cronometrados periódicos al menos semestralmente.",
                        ],
                        "ejercicio": {
                            "pregunta": "En una pancreatectomía robótica se lesiona la vena porta causando sangrado profuso que oscurece la cámara y la presión arterial cae a 72/40 mmHg. ¿Qué error fatal debe evitarse al desacoplar los brazos?",
                            "respuesta": "Desenganchar o jalar hacia atrás el carro con instrumentos todavía cerrados o insertados dentro del abdomen. Primero debe mantenerse compresión por el asistente, abrir mandíbulas, retirar cada instrumento en eje y luego liberar y retirar el carro para convertir de inmediato.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo de cirugía robótica en Cirugía General",
                    "columnas": ["Dominio", "Parámetro / hallazgo", "Estándar práctico", "Riesgo si se omite"],
                    "filas": [
                        ["Trócares", "Separación entre puertos", "7–8 cm (mínimo 6 cm) en arco al blanco", "Colisión externa y pérdida de movilidad"],
                        ["Pared abdominal", "Centro remoto del trócar", "Exactamente en el plano aponeurótico", "Dolor, desgarro fascial y enfisema"],
                        ["Visualización", "Ausencia de háptica", "Inferir tensión por blanqueamiento y deflexión", "Ruptura de suturas y desgarros tisulares"],
                        ["Evidencia", "Hernia ventral simple vs. compleja", "Mayor valor en retromuscular compleja (Rives/liberación)", "Sobrecosto sin mejora (PROVE-IT)"],
                        ["Emergencia", "Desacoplamiento rápido", "Retirar pinzas en eje, liberar brazos, meta 30–60 s", "Lesión visceral o retardo en laparotomía"],
                    ],
                },
                "banderas_rojas": [
                    "Reposicionar la mesa quirúrgica mientras los brazos robóticos siguen acoplados en sistemas sin sincronización aprobada.",
                    "Empujar o intercambiar un instrumento robótico fuera del campo visual de la cámara tridimensional.",
                    "Arrastrar el carro de paciente en una emergencia sin retirar previamente las pinzas del abdomen ni abrir sus mandíbulas.",
                    "Justificar sistemáticamente el robot en procedimientos básicos con resultados equivalentes y mayor costo sin beneficio clínico claro.",
                    "Iniciar un programa robótico sin protocolos de comunicación en circuito cerrado ni simulacros semestrales de desacoplamiento.",
                ],
                "perlas": [
                    "El éxito robótico depende más de una geometría exacta de trócares y del docking que de la velocidad en consola.",
                    "Siete grados de libertad eliminan el efecto fulcro laparoscópico y facilitan suturas complejas en espacios confinados.",
                    "La háptica visual sustituye al tacto: vigila el estiramiento, la palidez capilar y el aplanamiento progresivo del nudo.",
                    "El ensayo REAL respaldó menor conversión y mejor margen circunferencial en recto bajo frente a laparoscopía en centros expertos.",
                    "El asistente en mesa es la salvaguarda física del paciente y sostiene el control inicial durante una crisis hemorrágica.",
                    "Entrenar el desacoplamiento de emergencia hasta completarlo en menos de 60 segundos salva vidas en hemorragias mayores.",
                ],
            },
            "guion": {
                "entrada": "Arrancamos el segundo bloque de Cirugía General R4 dedicado a cirugía mínimamente invasiva avanzada y robótica. En este primer tema revisaremos los principios reales que gobiernan una plataforma robótica: arquitectura maestro-esclavo, geometría de acoplamiento, compensación visual de la falta de háptica, evidencia actual por subespecialidad y desacoplamiento de emergencia.",
                "puentes": [
                    "Empecemos revisando cómo funciona la arquitectura maestro-esclavo, los siete grados de libertad y la ergonomía correcta en consola.",
                    "Veamos ahora las reglas geométricas del docking y la separación de trócares para evitar colisiones externas y dolor posoperatorio.",
                    "Abordemos la ausencia de retroalimentación háptica clásica y cómo entrenar la háptica visual en disecciones y suturas delicadas.",
                    "Revisemos la evidencia clínica real en pared abdominal, colorrectal, bariátrica y HPB sin confundir entusiasmo tecnológico con superioridad.",
                    "Analicemos el papel irremplazable del cirujano asistente en mesa y la disciplina de comunicación en circuito cerrado.",
                    "Cerraremos con el protocolo cronometrado de desacoplamiento de emergencia y los simulacros necesarios ante hemorragia o falla técnica.",
                ],
                "cierre": "El robot amplifica al cirujano competente pero castiga la improvisación geométrica. Planifica el docking, opera dentro del campo visual, interpreta la tensión con tus ojos y ensaya el desacoplamiento de emergencia con todo tu equipo.",
            },
            "tarjetas": [
                card("¿Cuántos grados de libertad ofrecen los instrumentos robóticos articulados frente a la laparoscopía rígida convencional?", "Siete grados de libertad (tres de traslación, tres de orientación y apertura/cierre de mandíbula), eliminando el efecto fulcro parietal."),
                card("¿Qué tres componentes físicos integran una plataforma quirúrgica robótica maestro-esclavo estándar?", "La consola remota del cirujano, el carro de paciente con brazos articulados y la torre de visión, energía e integración."),
                card("¿Qué separación mínima y óptima se recomienda entre trócares robóticos para evitar colisión externa de brazos?", "Óptimamente de 7 a 8 centímetros (mínimo 6 cm en plataformas modernas y hasta 10 cm en sistemas previos), dispuestos en arco hacia el blanco."),
                card("¿Dónde debe ubicarse exactamente el centro remoto (punto de pivote) de cada cánula robótica en la pared abdominal?", "En el plano aponeurótico, para minimizar el torque tisular, el desgarro muscular, el enfisema subcutáneo y el dolor posoperatorio."),
                card("¿Por qué está contraindicado mover la inclinación de la mesa quirúrgica con los brazos robóticos acoplados?", "Porque los ejes de rotación quedan fijos en la pared y desplazar la mesa provoca desgarro fascial, lesión visceral o desacoplamiento violento (salvo mesas sincronizadas aprobadas)."),
                card("¿Qué señales componen la 'háptica visual' que compensa la falta de retroalimentación táctil directa en consola?", "Deformación y blanqueamiento tisular, tensión lineal, deflexión de la vaina del instrumento, angulación de la aguja y aplanamiento de la lazada."),
                card("¿Qué demostró el ensayo aleatorizado PROVE-IT al comparar hernia ventral pequeña robótica frente a laparoscópica con malla intraperitoneal?", "Ausencia de diferencias en dolor posoperatorio, calidad de vida o complicaciones, pero mayor tiempo quirúrgico y mayor costo con el robot."),
                card("¿Qué ventaja oncológica y técnica reportó el ensayo multicéntrico REAL en cirugía robótica de recto medio y bajo?", "Menor positividad de margen circunferencial, menor tasa de conversión y mejor recuperación temprana frente a la laparoscopía convencional."),
                card("¿Qué función crítica cumple el cirujano asistente en mesa cuando el cirujano principal está sentado en la consola?", "Vigilar colisiones externas, ejecutar intercambios seguros de instrumentos, evacuar humo, administrar gasas/clips, retraer y contener sangrados inicialmente."),
                card("¿Cuál es la regla de oro para introducir o retirar instrumentos robóticos durante la intervención?", "Nunca mover ni intercambiar instrumentos fuera del campo visual directo de la cámara sin autorización expresa y alineación con el eje de la cánula."),
                card("¿Qué paso debe anteceder obligatoriamente a desenganchar los brazos y retirar el carro en un desacoplamiento de emergencia?", "Mantener hemostasia o compresión si es posible, abrir todas las mandíbulas y retirar completamente los instrumentos del abdomen antes de apartar el carro."),
                card("¿Cuál es la meta de tiempo habitual para completar un desacoplamiento robótico de emergencia en un equipo entrenado?", "Entre 30 y 60 segundos desde el anuncio verbal hasta la liberación total del carro para iniciar la laparotomía de control."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Durante el acoplamiento de un sistema robótico para una gastrectomía, notas que los trócares 2 y 3 quedaron a 4 cm uno del otro y que el centro remoto está 3 cm por fuera de la piel. ¿Qué complicación intraoperatoria es más probable?",
                    [
                        ("Colisión externa constante de brazos y aumento del torque sobre la pared abdominal con dolor y posible enfisema subcutáneo", True, "Exacto: la separación insuficiente provoca choque externo y un centro remoto externo transmite fuerzas de palanca lesivas a la pared."),
                        ("Embolia gaseosa cerebral instantánea por interferencia electromagnética", False, "La posición geométrica de los trócares no genera interferencia electromagnética."),
                        ("Pérdida automática de la visión tridimensional por bloqueo del pedal", False, "El sistema óptico no se desconecta por proximidad de cánulas."),
                        ("Desactivación inmediata del filtrador de temblor fisiológico", False, "La filtración de temblor depende del procesamiento interno de consola, no de la distancia intertrócar."),
                    ],
                ),
                preg(
                    2,
                    "Un cirujano en consola intenta anudar una sutura monofilamento 4-0 en una anastomosis pancreatoyeyunal y rompe repetidamente el hilo sin sentir resistencia. ¿Qué concepto explica el problema y cómo se previene?",
                    [
                        ("Exceso de escalamiento 5:1; se corrige aumentando la fuerza de agarre", False, "Aumentar la fuerza agrava la fractura del monofilamento."),
                        ("Ausencia de retroalimentación háptica clásica; se compensa observando la deformación tisular, la tensión del hilo y evitando pinzar el segmento trabajado", True, "Correcto: en ausencia de tacto directo, las claves visuales de deformación y tensión sustituyen la percepción de fuerza."),
                        ("Falla del sistema de coagulación monopolar; se corrige desconectando la placa neutra", False, "No guarda relación mecánica con la ruptura por tracción del hilo."),
                        ("Efecto fulcro aumentado propio de la cámara de 30 grados", False, "La muñeca articulada elimina el efecto fulcro; la causa es la falta de háptica."),
                    ],
                ),
                preg(
                    3,
                    "En una sesión de comité quirúrgico se evalúa en qué pacientes de Cirugía General priorizar el acceso limitado a consola robótica. De acuerdo con la evidencia disponible, ¿cuál escenario ofrece la ventaja técnica más sólida?",
                    [
                        ("Apendicectomía laparoscópica simple en adulto joven sin comorbilidades", False, "Incrementa costos y tiempos sin beneficio clínico relevante."),
                        ("Reparación de hernia umbilical de 2 cm con cierre primario simple", False, "La cirugía abierta o convencional ofrece resultados equivalentes a mínima fracción del costo."),
                        ("Disección mesorrectal de cáncer de recto bajo en pelvis masculina estrecha o reconstrucción ventral retromuscular compleja", True, "Exacto: tanto en pelvis profunda (evidencia del ensayo REAL) como en sutura retromuscular de techo abdominal se aprovechan los 7 grados de libertad."),
                        ("Biopsia ganglionar cervical superficial ambulatoria", False, "No es indicación de telemanipulación laparoscópica."),
                    ],
                ),
                preg(
                    4,
                    "A mitad de una colectomía robótica, el anestesiólogo solicita elevar urgentemente la inclinación de Trendelenburg 15 grados más. ¿Cuál es la conducta segura en un sistema sin sincronización integrada de mesa?",
                    [
                        ("Inclinar la mesa rápidamente mientras el cirujano sigue disecando el uréter", False, "Riesgo grave de desgarro parietal, perforación visceral y lesión ureteral."),
                        ("Desactivar solamente la cámara manteniendo los instrumentos sujetos a la vena mesentérica", False, "Mantener pinzas ancladas durante un movimiento de mesa causa tracción y desgarro vascular."),
                        ("Suspender la energía pero mantener los brazos acoplados mientras enfermería empuja la mesa", False, "El acoplamiento rígido impide acompañar el cambio geométrico de la pared."),
                        ("Pausar la disección, retirar instrumentos bajo visión, desacoplar los brazos, reposicionar la mesa y volver a acoplar", True, "Correcto: solo los sistemas explícitamente sincronizados con la mesa permiten moverla estando acoplada."),
                    ],
                ),
                preg(
                    5,
                    "Durante una hepatectomía robótica se produce una hemorragia venosa masiva con caída súbita de la presión arterial a 65/35 mmHg y el titular anuncia desacoplamiento de emergencia. ¿Cuál es la secuencia correcta?",
                    [
                        ("Compresión inmediata por el asistente si es posible, abrir mandíbulas y retirar instrumentos en eje bajo visión, liberar adaptadores, apartar el carro e iniciar conversión abierta", True, "Exacto: protege las vísceras y vasos frente a tirones mecánicos y permite una conversión ordenada en 30 a 60 segundos."),
                        ("Empujar hacia atrás el carro rodante a toda velocidad con las pinzas aún sujetas al hígado", False, "Puede desgarrar el parénquima y la vena cava generando un desastre vascular."),
                        ("Apagar la torre eléctrica de inmediato sin abrir las mandíbulas ni retirar accesorios", False, "Deja instrumentos bloqueados dentro del abdomen y retrasa peligrosamente el control."),
                        ("Pedir al cirujano titular que abandone la consola primero antes de ordenar la retirada de los brazos activos", False, "La retirada de instrumentos se coordina de inmediato en el campo estéril manteniendo hemostasia provisional."),
                    ],
                ),
                preg(
                    6,
                    "Respecto al ensayo aleatorizado ROLARR frente al ensayo REAL en cáncer de recto, ¿cuál interpretación crítica es más precisa para un residente R4?",
                    [
                        ("Ambos ensayos demostraron que el robot duplica la mortalidad posoperatoria", False, "Falso: la mortalidad fue baja y comparable en ambos estudios."),
                        ("ROLARR no halló diferencia significativa en conversión global, mientras REAL mostró menor positividad de margen circunferencial y menor conversión en centros expertos con cirujanos ya entrenados", True, "Correcto: la experiencia del cirujano y el control de la curva de aprendizaje explican en gran medida las diferencias entre ambos ensayos."),
                        ("REAL excluyó tumores de recto medio y bajo y solo incluyó apendicectomías", False, "REAL evaluó específicamente cáncer de recto medio y bajo."),
                        ("ROLARR concluyó que la cirugía robótica está prohibida en varones obesos", False, "Al contrario, los subgrupos de varones y pacientes obesos sugirieron tendencia favorable."),
                    ],
                ),
                preg(
                    7,
                    "El cirujano titular pide al asistente en mesa introducir un clipador laparoscópico por el puerto auxiliar mientras la cámara enfoca la cara anterior del bazo. ¿Qué regla de seguridad debe cumplir el asistente?",
                    [
                        ("Avanzar el dispositivo a máxima velocidad sin esperar a que el titular lo enfoque", False, "Introducir instrumentos a ciegas es causa clásica de perforación vascular o intestinal."),
                        ("Apagar el insuflador de CO2 antes de abrir la válvula del trócar auxiliar", False, "Colapsa abruptamente el campo quirúrgico y empeora la visibilidad."),
                        ("Confirmar verbalmente la solicitud, introducir el instrumento bajo visión directa o guiado a profundidad segura y notificar su llegada en circuito cerrado", True, "Exacto: la comunicación confirmada y el control visual permanente previenen lesiones inadvertidas."),
                        ("Desconectar temporalmente el brazo óptico para usarlo como mango del clipador", False, "Manipulación improcedente y peligrosa del brazo óptico."),
                    ],
                ),
                preg(
                    8,
                    "Un cirujano con experiencia en laparoscopía básica inicia consola robótica y refiere cervicalgia y parestesias en antebrazos tras sesiones de tres horas. ¿Qué ajuste ergonómico es correcto?",
                    [
                        ("Separar los codos de la barra de apoyo y trabajar con los hombros elevados hacia las orejas", False, "Sobrecarga el trapecio y acelera la fatiga muscular."),
                        ("Bajar el visor muy por debajo del horizonte obligando a flexión cervical extrema", False, "Empeora directamente la cervicalgia y la tensión paravertebral."),
                        ("Aumentar el tiempo continuo sin descansos a cinco horas para acostumbrar la musculatura", False, "Agrava el riesgo de lesiones musculoesqueléticas y errores por fatiga."),
                        ("Alinear altura de visor para mirada neutra sin hiperextensión, apoyar ambos antebrazos en la barra a 90 grados, acercar pedales y realizar micropausas regulares", True, "Correcto: la ergonomía óptima en consola es una de las mayores ventajas de la plataforma cuando se ajusta adecuadamente."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Planeación de docking y crisis vascular en cirugía robótica pélvica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Vas a realizar una resección anterior baja robótica en un varón de 64 años con IMC 33 y tumor rectal a 6 cm del margen anal. Antes de acoplar el carro, observas que dos trócares robóticos quedaron separados apenas 4.5 cm entre sí. ¿Qué decides?",
                        "opciones": [
                            {"t": "Recolocar o redistribuir los puertos asegurando 7–8 cm de separación, centro remoto en la aponeurosis y alineación directa hacia la pelvis", "ok": True, "ir": "n2", "fb": "Excelente disciplina geométrica: previenes colisiones externas durante la parte más profunda de la disección mesorrectal."},
                            {"t": "Acoplar igual porque los instrumentos articulados corrigen la proximidad externa", "ok": False, "ir": "n1", "fb": "Error técnico: la muñeca interna no evita que los brazos externos choquen fuera del abdomen."},
                            {"t": "Dejar el centro remoto 4 cm fuera de la piel para ahorrar espacio interno", "ok": False, "ir": "n1", "fb": "Incorrecto: el centro remoto fuera de la fascia incrementa torque, dolor y enfisema subcutáneo."},
                        ],
                    },
                    "n2": {
                        "texto": "Ya en el plano pélvico posterior, realizas tracción para exponer la fascia presacra cuando ocurre un sangrado venoso agudo que inunda la pelvis y la presión cae a 70/40 mmHg. No logras controlar el sitio por vía robótica. ¿Qué ordenas primero?",
                        "opciones": [
                            {"t": "Retirar el carro rodante bruscamente sin quitar las pinzas robóticas", "ok": False, "ir": "n2", "fb": "Error crítico: jalar el carro con instrumentos cerrados dentro del paciente puede desgarrar vasos ilíacos."},
                            {"t": "Anunciar 'desacoplamiento de emergencia', compresión provisional por el asistente, abrir mandíbulas, retirar instrumentos bajo visión, desenganchar brazos y apartar el carro para laparotomía", "ok": True, "ir": "n3", "fb": "Manejo ejemplar: ejecutas una conversión segura y coordinada protegiendo la anatomía pélvica."},
                            {"t": "Aumentar la energía monopolar a ciegas dentro del charco de sangre", "ok": False, "ir": "n2", "fb": "Peligroso e ineficaz: aumenta el riesgo de lesión ureteral, nerviosa y quemadura intestinal."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras controlar la hemorragia con éxito y completar la resección con margen libre, el jefe de servicio pregunta qué mejora implementarías en el programa. ¿Cuál recomendación se alinea mejor con la evidencia?",
                        "opciones": [
                            {"t": "Prohibir definitivamente la laparoscopía y usar el robot incluso en hernias umbilicales simples", "ok": False, "ir": "n3", "fb": "Desproporcionado y contrario a la evidencia de costo-beneficio como PROVE-IT."},
                            {"t": "Eliminar la presencia del asistente en mesa para ahorrar personal", "ok": False, "ir": "n3", "fb": "Inseguro: el asistente en mesa es indispensable para el intercambio y el manejo de crisis."},
                            {"t": "Instaurar simulacros semestrales cronometrados de desacoplamiento, comunicación en circuito cerrado y priorización de casos complejos (pelvis estrecha y pared retromuscular)", "ok": True, "ir": "fin", "fb": "Conclusión de nivel R4: integras seguridad operativa, trabajo en equipo y selección basada en evidencia."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Tema completado. Dominas arquitectura maestro-esclavo, docking seguro, háptica visual, evidencia clínica por subespecialidad y desacoplamiento de emergencia.",
                    },
                },
            },
            "guias": [
                {"nombre": "Herron DM, Marohn M — SAGES-MIRA Consensus Document on Robotic Surgery", "anio": 2008, "url": "https://doi.org/10.1007/s00464-007-9727-5"},
                {"nombre": "Jayne D et al. — ROLARR Randomized Clinical Trial (Robotic vs. Laparoscopic Rectal Cancer)", "anio": 2017, "url": "https://doi.org/10.1001/jama.2017.7219"},
                {"nombre": "Feng Q et al. — REAL Trial (Robotic vs. Laparoscopic Middle and Low Rectal Cancer)", "anio": 2022, "url": "https://doi.org/10.1016/S2468-1253(22)00248-5"},
                {"nombre": "Petro CC et al. — PROVE-IT Randomized Clinical Trial (Robotic vs. Laparoscopic Ventral Hernia)", "anio": 2021, "url": "https://doi.org/10.1001/jamasurg.2020.4569"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b2-laparoscopia-organo-solido-esofago",
            "numero": 2,
            "anio": "R4",
            "bloque": 2,
            "titulo": "Cirugía laparoscópica avanzada de órgano sólido y esófago",
            "subtitulo": "Hepatectomía laparoscópica e IWATE, hemodinamia con PVC baja y Pringle intracorpóreo, pancreatectomía distal (Warshaw, Kimura, RAMPS y LEOPARD), esofagectomía MIE (TIME y MIRO) y control de sangrado mayor",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Score IWATE, PVC baja vs neumoperitoneo y Pringle intracorpóreo, Warshaw vs Kimura vs RAMPS, MIE híbrida/total (TIME/MIRO) y algoritmo de control de sangrado mayor laparoscópico",
            "preguntaInicial": "Un paciente cirrótico Child A presenta un hepatocarcinoma de 3.2 cm en el segmento VII adyacente a la vena suprahepática derecha: ¿cómo clasifica su complejidad el sistema IWATE, qué interacción hemodinámica entre PVC baja y neumoperitoneo protege contra hemorragia sin provocar embolia de CO2 y cuándo debes convertir sin dudar ante sangrado?",
            "resumen": {
                "intro": "Abordar por vía laparoscópica órganos sólidos hipervascularizados y el esófago toracoabdominal representa el escalón superior de la cirugía mínimamente invasiva en Cirugía General. El margen entre excelencia técnica y catástrofe intraoperatoria depende de la selección gradual por dificultad, la fisiología cardiopulmonar del neumoperitoneo, el respeto oncológico estricto y una estrategia disciplinada para contener hemorragias mayores sin permitir que el ego postergue una conversión oportuna. En todos estos procedimientos, la integración temprana con anestesiología, radiología intervencionista y endoscopía terapéutica determina la supervivencia final.",
                "secciones": [
                    {
                        "titulo": "Hepatectomía laparoscópica: Louisville, Morioka, Southampton y criterios IWATE",
                        "rotulos": [
                            "Evolución de consensos",
                            "Criterios IWATE (1–12)",
                            "Segmentos anterolaterales",
                            "Cirrosis y resección R0",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b2-svg-laparoscopia-organo-solido",
                            "Mapa técnico de cirugía laparoscópica avanzada en hígado, páncreas distal y esófago, integrando control de sangrado mayor.",
                        ),
                        "puntos": [
                            "El desarrollo de la hepatectomía laparoscópica se consolidó a través de tres hitos internacionales: Louisville en 2008 (introducción segura en lesiones pequeñas periféricas), Morioka en 2015 (estandarización como opción válida en resecciones menores y en fase de evaluación para mayores) y Southampton en 2018 (directrices europeas completas sobre selección, entrenamiento e implementación hospitalaria). Estos consensos coincidieron en exigir experiencia simultánea en cirugía hepatobiliar abierta y en laparoscopía avanzada antes de escalar complejidad.",
                            "Para objetivar la complejidad antes de operar y ordenar la progresión del cirujano se emplean los criterios IWATE (puntaje de 1 a 12), que integran seis variables: localización segmentaria, tamaño tumoral (<3 cm frente a >=3 cm), proximidad a vasos mayores, extensión de la resección, uso de asistencia manual y función hepática según Child-Pugh. Su validación multicéntrica demostró correlación directa con tiempo operatorio, sangrado, tasa de conversión y complicaciones posoperatorias mayores.",
                            "Los niveles IWATE bajos (1–3) corresponden a resecciones periféricas o lateral izquierda (segmentos II y III), ideales para adquisición inicial; los intermedios (4–6) y avanzados (7–9) abarcan resecciones mayores o segmentos posterosuperiores (I, IVa, VII y VIII); mientras los niveles expertos (10–12) exigen equipos consolidados de cirugía hepatobiliar. En lesiones posterosuperiores suelen requerirse puertos intercostales o posición de decúbito lateral izquierdo para exponer con seguridad las venas suprahepáticas.",
                            "Incluso en pacientes con cirrosis compensada (Child A), la resección laparoscópica reduce ascitis posoperatoria, sangrado e insuficiencia hepática al preservar la colateralidad venosa de la pared abdominal. Sin embargo, nunca debe sacrificarse el margen oncológico ni omitirse la ecografía intraoperatoria para localizar relaciones venosas ocultas. También deben descartarse lesiones satélites no detectadas en tomografía o resonancia trifásica previa.",
                        ],
                    },
                    {
                        "titulo": "Hemodinamia hepática: neumoperitoneo, PVC baja, embolia de CO2 y Pringle intracorpóreo",
                        "rotulos": [
                            "Presión de CO2 y PVC",
                            "Embolia gaseosa de CO2",
                            "Maniobra de Pringle",
                            "Energía y transección",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-masld-fibrosis-hepatica",
                            "Evaluación del parénquima hepático subyacente (esteatosis, fibrosis o cirrosis), reserva funcional y riesgo de sangrado durante resecciones mínimamente invasivas.",
                        ),
                        "puntos": [
                            "El sangrado parenquimatoso venoso es el mayor enemigo durante la transección hepática. El neumoperitoneo a 12–14 mmHg actúa como un taponamiento venoso favorable al equilibrar la presión intraabdominal con la presión de las venas suprahepáticas; combinado con presión venosa central (PVC) anestésica baja (<5 mmHg) y posición de Trendelenburg invertido, minimiza el reflujo retrógrado.",
                            "La contrapartida peligrosa ocurre cuando se abre una rama venosa suprahepática o cava con PVC negativa y neumoperitoneo alto: el gradiente invertido puede succionar gas hacia la circulación pulmonar generando embolia gaseosa por CO2. Aunque el CO2 es más soluble que el aire, una caída brusca del CO2 espirado (ETCO2), hipotensión o arritmia exigen bajar la presión, colocar decúbito lateral izquierdo y avisar a anestesiología.",
                            "La maniobra de Pringle intracorpórea (oclusión intermitente del pedículo hepático con cinta umbilical y torniquete o pinza vascular laparoscópica) debe dejarse preparada al inicio de resecciones anatómicas o profundas. Los ciclos estándar aplican 15 minutos de pinzamiento por 5 minutos de reperfusión en hígado sano (10/5 en cirrótico) para reducir hemorragia sin necrosis isquémica.",
                            "Durante la transección del parénquima, los dispositivos ultrasónicos o bipolares sellan conductos pequeños y las engrapadoras vasculares lineales controlan pedículos glissonianos o venas suprahepáticas mayores. El uso rutinario de ecografía laparoscópica orienta el plano exacto de corte y evita desvascularizar segmentos remanentes.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la disección de la vena suprahepática derecha por vía laparoscópica (neumoperitoneo 14 mmHg, PVC 1 mmHg) el ETCO2 cae súbitamente de 36 a 17 mmHg con hipotensión. ¿Cuál es el diagnóstico y la primera acción?",
                            "respuesta": "Probable embolia gaseosa por CO2. Se debe informar inmediatamente a anestesiología, liberar neumoperitoneo (o bajarlo bruscamente), comprimir el defecto venoso para cerrar la puerta de entrada, colocar al paciente en posición de Durant (decúbito lateral izquierdo con Trendelenburg) y dar soporte hemodinámico.",
                        },
                    },
                    {
                        "titulo": "Pancreatectomía distal mínimamente invasiva: Warshaw, Kimura, RAMPS y LEOPARD",
                        "rotulos": [
                            "Ensayo LEOPARD",
                            "Conservación: Kimura",
                            "Conservación: Warshaw",
                            "RAMPS en malignidad",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-pancreatitis-anatomia",
                            "Anatomía quirúrgica del cuerpo y cola del páncreas, vasos esplénicos y relaciones retroperitoneales esenciales para elegir Kimura, Warshaw o RAMPS.",
                        ),
                        "puntos": [
                            "El ensayo multicéntrico aleatorizado LEOPARD demostró que la pancreatectomía distal mínimamente invasiva acorta de manera significativa el tiempo hasta la recuperación funcional (4 frente a 6 días), reduce el sangrado operatorio y disminuye el vaciamiento gástrico retardado en comparación con la vía abierta, sin incrementar la tasa de fístula pancreática clínicamente relevante. Estos beneficios se obtuvieron manteniendo calidad de resección comparable dentro de protocolos estructurados de recuperación acelerada.",
                            "En lesiones benignas o premalignas de cuerpo y cola (como neoplasias mucinosas pequeñas o tumores neuroendocrinos bien delimitados), suele preferirse la preservación esplénica para evitar infecciones por encapsulados y trombocitosis. La técnica de Kimura preserva tanto la arteria como la vena esplénicas disecando cuidadosamente las ramas tributarias hacia el páncreas. Requiere paciencia hemostática con clips finos o selladores avanzados porque las pequeñas venas esplénicas se desgarran con facilidad.",
                            "Cuando existe fibrosis o adherencia que impide liberar los vasos esplénicos con seguridad en patología benigna, la técnica de Warshaw secciona la arteria y vena esplénicas preservando la irrigación del bazo mediante los vasos gástricos cortos y la arteria gastroepiploica izquierda. Conlleva mayor riesgo de infarto esplénico segmentario y várices gástricas perisplénicas tardías. Por ello, durante el seguimiento debe vigilarse cualquier dolor persistente en hipocondrio izquierdo o hemorragia digestiva alta.",
                            "Ante adenocarcinoma ductal de cuerpo o cola, la conservación esplénica está contraindicada: se ejecuta una pancreatectomía distal radical anterógrada modular con esplenectomía (RAMPS). Su principio consiste en disección medial a lateral con control precoz del eje esplénico, linfadenectomía regional y resección de la fascia de Gerota (RAMPS anterior) o glándula suprarrenal izquierda (posterior) para maximizar margen R0. El cierre del muñón pancreático con engrapadora reforzada requiere compresión lenta y gradual para minimizar fístulas.",
                        ],
                    },
                    {
                        "titulo": "Esofagectomía mínimamente invasiva (MIE): híbrida frente a total y ensayos TIME/MIRO",
                        "rotulos": [
                            "Ensayo TIME (total)",
                            "Ensayo MIRO (híbrida)",
                            "Ivor Lewis vs. McKeown",
                            "Morbilidad pulmonar",
                        ],
                        "puntos": [
                            "La esofagectomía abierta transtorácica se asocia históricamente a una elevada carga de neumonía, atelectasia y dolor parietal por la toracotomía. Dos ensayos aleatorizados transformaron el estándar: TIME (2012) comparó esofagectomía totalmente mínimamente invasiva contra abierta, demostrando reducción drástica de infecciones pulmonares tempranas (9 frente a 29 %) sin comprometer ganglios cosechados ni márgenes. Además, los pacientes presentaron menor pérdida sanguínea, menor afonía posoperatoria y mejor calidad de vida respiratoria a corto plazo.",
                            "Posteriormente, el ensayo MIRO (2019) evaluó la esofagectomía híbrida (laparoscopía abdominal más toracotomía derecha abierta) contra la totalmente abierta, observando una reducción sustancial de complicaciones intraoperatorias y posoperatorias mayores grado II o superior (36 frente a 64 %), especialmente respiratorias, manteniendo supervivencia oncológica comparable a largo plazo. Esta opción resulta valiosa durante la transición técnica cuando el equipo consolida la disección toracoscópica mediastinal.",
                            "En la modalidad totalmente mínimamente invasiva, el abordaje Ivor Lewis realiza movilización abdominal y linfadenectomía por laparoscopía seguida de toracoscopía para construir una anastomosis intratorácica, preferida en tumores distales y unión esofagogástrica. El abordaje McKeown añade cervicotomía izquierda con anastomosis cervical, útil en tumores medios o proximales pese a mayor riesgo de lesión laríngea recurrente. En centros expertos, la anastomosis intratorácica suele asociar menor fuga clínica pero mayor severidad si ocurre mediastinitis.",
                            "Ambas estrategias exigen intubación selectiva (o decúbito prono toracoscópico que separa el pulmón por gravedad sin colapso completo), preservación cuidadosa de los nervios laríngeos recurrentes en el surco traqueoesofágico y confección meticulosa de un tubo gástrico vascularizado por la arteria gastroepiploica derecha para minimizar fuga mediastinal. El monitoreo estricto de presión arterial media evita isquemia del extremo proximal del conducto gástrico.",
                        ],
                    },
                    {
                        "titulo": "Manejo de complicaciones y control de sangrado mayor laparoscópico",
                        "rotulos": [
                            "Compresión inmediata",
                            "Preparación del campo",
                            "Sutura hemostática",
                            "Regla de conversión",
                        ],
                        "puntos": [
                            "Ante un sangrado mayor laparoscópico (lesión de vena cava, suprahepática, porta, vasos esplénicos o ácigos), el impulso de succionar vigorosamente empeora el escenario porque colapsa el neumoperitoneo y oscurece la cámara. La primera maniobra universal es compresión focal firme con una gasa enrollada radiopaca o con el dorso de una pinza atraumática.",
                            "Ganados unos segundos de hemostasia provisional se notifica en voz alta al anestesiólogo, se solicita sangre cruzada y se ajusta el entorno: elevar transitoriamente el neumoperitoneo a 15–18 mmHg si la hemodinamia lo tolera (en sangrado venoso sin sospecha de embolia), introducir un trócar adicional para tracción y tener suturas monofilamento 4-0 o 5-0 precortadas.",
                            "Una vez expuesto el defecto mediante aspiración intermitente selectiva y buena triangulación, se coloca un clamp vascular laparoscópico o se aplica sutura hemostática intracorpórea precisa en ocho o surgete continuo. Los hemostáticos tópicos (celulosa oxidada, matriz de trombina o sellantes de fibrina) sirven como adyuvantes, jamás para ocultar un chorro arterial activo.",
                            "La seguridad del paciente gobierna la regla de conversión sin ego: se convierte de inmediato a cirugía abierta ante inestabilidad hemodinámica persistente, pérdida sanguínea rápida que impide visión limpia tras dos intentos ordenados de control, duda anatómica severa sobre estructuras vasculares críticas o imposibilidad técnica de lograr un margen oncológico R0 seguro.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una hepatectomía laparoscópica se desgarra una tributaria de 5 mm de la vena hepática media y en 20 segundos hay 300 mL de sangre oscura. ¿Por qué no debes activar el aspirador de forma continua antes de comprimir?",
                            "respuesta": "La aspiración continua evacua el neumoperitoneo, hace perder el efecto de taponamiento venoso y colapsa la visibilidad, agravando el sangrado. Primero se comprime directamente con gasa o pinza atraumática, se estabiliza la exposición y luego se aspira intermitentemente para suturar.",
                        },
                    },
                    {
                        "titulo": "Criterios de selección, recuperación mejorada y centralización en centros de alto volumen",
                        "rotulos": [
                            "Volumen y mortalidad",
                            "Protocolos de recuperación",
                            "Vigilancia de fístulas",
                            "Auditoría prospectiva",
                        ],
                        "puntos": [
                            "Tanto en hepatectomías complejas como en pancreatectomías y esofagectomías mínimamente invasivas, la relación entre volumen institucional y supervivencia es indiscutible. La mortalidad de rescate (failure to rescue) ante fístula anastomótica o hemorragia posoperatoria cae drásticamente en centros con radiología intervencionista, endoscopía terapéutica y cuidados intensivos las 24 horas.",
                            "Los protocolos de recuperación acelerada complementan el abordaje mínimamente invasivo: optimización nutricional preoperatoria y prehabilitación pulmonar, analgesia multimodal ahorradora de opioides, deambulación desde el primer día y retiro temprano de drenajes según niveles de amilasa o gasto seroso sin evidencia de fuga.",
                            "Debe vigilarse proactivamente la morbilidad específica de cada órgano: en hígado, colección biliar e insuficiencia hepática poshepatectomía; en páncreas distal, fístula pancreática (evaluada por amilasa en drenaje al tercer día >3 veces el límite sérico); y en esófago, neumonía, fuga cervical/mediastinal, necrosis del conducto gástrico y quilotórax.",
                            "El cirujano R4 que proyecta desarrollarse en laparoscopía avanzada debe registrar prospectivamente sus indicaciones, grado IWATE, conversión, márgenes y complicaciones en bases auditadas. La madurez quirúrgica se mide por la selección prudente del primer caso tanto como por la capacidad de pedir apoyo o convertir a tiempo.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 62 años tiene una masa sólida de 2.8 cm en cola de páncreas con sospecha de adenocarcinoma ductal (CA 19-9 elevado y dilatación ductal). ¿Debes proponer técnica de Kimura laparoscópica?",
                            "respuesta": "No. En sospecha de adenocarcinoma ductal pancreático la preservación esplénica está contraindicada; se requiere esplenopancreatectomía distal radical con linfadenectomía siguiendo principios RAMPS (vía mínimamente invasiva solo si garantiza margen R0 en centro experto).",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa de procedimientos avanzados de órgano sólido y esófago",
                    "columnas": ["Procedimiento", "Herramienta / ensayo clave", "Decisión técnica central", "Riesgo crítico a vigilar"],
                    "filas": [
                        ["Hepatectomía laparoscópica", "IWATE / Morioka / Southampton", "PVC <5 mmHg + Pringle intracorpóreo preparado", "Embolia gaseosa de CO2 y sangrado suprahepático"],
                        ["Pancreatectomía distal benigna", "Ensayo LEOPARD", "Kimura (preserva vasos) vs. Warshaw (vasos cortos)", "Infarto esplénico y várices gástricas en Warshaw"],
                        ["Pancreatectomía distal maligna", "Principios RAMPS", "Esplenectomía + linfadenectomía + plano Gerota", "Margen retroperitoneal positivo y fístula"],
                        ["Esofagectomía MIE", "Ensayos TIME y MIRO", "Ivor Lewis (distal) o McKeown (medio/proximal)", "Fuga anastomótica, lesión laríngea y neumonía"],
                        ["Sangrado mayor laparoscópico", "Control hemostático ordenado", "Comprimir primero, no aspirar en continuo", "Conversión tardía con coagulopatía e hipotermia"],
                    ],
                },
                "banderas_rojas": [
                    "Activar aspiración continua ante hemorragia venosa mayor en vez de comprimir primero el foco sangrante.",
                    "Intentar conservación esplénica (Kimura o Warshaw) en un adenocarcinoma ductal de cuerpo o cola de páncreas.",
                    "Ignorar una caída brusca de ETCO2 con hipotensión durante resección suprahepática por no sospechar embolia de CO2.",
                    "Aferrarse a terminar por laparoscopía un tumor con sangrado descontrolado o riesgo inminente de margen R1 por orgullo técnico.",
                    "Realizar hepatectomías posterosuperiores (IWATE >=7) sin ecografía intraoperatoria ni cinta de Pringle lista en el campo.",
                ],
                "perlas": [
                    "Los criterios IWATE ordenan objetivamente la dificultad hepática y protegen al paciente durante la curva de aprendizaje.",
                    "La tríada de seguridad hepática combina PVC <5 mmHg, neumoperitoneo regulado y maniobra de Pringle intermitente preparada.",
                    "LEOPARD consolidó la pancreatectomía distal mínimamente invasiva por recuperación funcional más rápida con igual tasa de fístula.",
                    "Kimura conserva los vasos esplénicos y evita infartos; Warshaw es una alternativa útil en benignas pero genera várices perigástricas.",
                    "TIME (MIE total) y MIRO (híbrida) demostraron menos infecciones y morbilidad pulmonar sin sacrificar resultados oncológicos.",
                    "Ante un sangrado mayor: comprime, estabiliza, pide ayuda, controla y convierte sin ego si la visión o la hemodinamia fallan.",
                ],
            },
            "guion": {
                "entrada": "En este segundo tema subimos al nivel más exigente de la laparoscopía abdominal y toracoabdominal: resecciones de hígado, páncreas distal y esófago. Revisaremos los criterios IWATE, el equilibrio hemodinámico con PVC baja, el ensayo LEOPARD, los ensayos TIME y MIRO y la regla de conversión segura ante sangrado mayor.",
                "puentes": [
                    "Iniciemos con hepatectomía laparoscópica y cómo Louisville, Morioka, Southampton e IWATE guían la selección segura de cada paciente.",
                    "Pasemos a la fisiología crítica del neumoperitoneo frente a la PVC baja, el riesgo de embolia de CO2 y el Pringle intracorpóreo.",
                    "Comparemos ahora la pancreatectomía distal: conservación esplénica por Kimura o Warshaw frente a RAMPS en malignidad y el ensayo LEOPARD.",
                    "Analicemos la esofagectomía mínimamente invasiva híbrida y total con la evidencia de TIME y MIRO en morbilidad pulmonar.",
                    "Revisemos la coreografía exacta para controlar un sangrado mayor laparoscópico y cuándo convertir a cirugía abierta sin dudar.",
                    "Terminaremos con la importancia del volumen hospitalario, los protocolos de recuperación y la auditoría prospectiva de resultados.",
                ],
                "cierre": "La laparoscopía avanzada de órgano sólido se apoya en tres pilares: selección anatómica rigurosa, fisiología cardiopulmonar precisa y humildad quirúrgica para comprimir y convertir antes de que la hemorragia dicte el desenlace.",
            },
            "tarjetas": [
                card("¿Qué rango de puntuación y qué variables integran el sistema IWATE para estratificar la hepatectomía laparoscópica?", "De 1 a 12 puntos; considera localización segmentaria, tamaño tumoral, cercanía a vasos mayores, extensión de resección, asistencia manual y clase Child-Pugh."),
                card("¿Qué diferencia esencial aportaron los consensos de Louisville (2008), Morioka (2015) y Southampton (2018)?", "Louisville impulsó resecciones periféricas seguras, Morioka evaluó resecciones mayores como opción en desarrollo y Southampton emitió guías europeas completas de implementación."),
                card("¿Qué presión venosa central (PVC) meta suele solicitarse al anestesiólogo durante la transección parenquimatosa hepática laparoscópica?", "Una PVC baja menor de 5 mmHg para reducir el sangrado venoso retrógrado, equilibrada con neumoperitoneo de 12 a 14 mmHg."),
                card("¿Qué signos intraoperatorios hacen sospechar embolia gaseosa por CO2 durante la disección de una vena suprahepática?", "Caída súbita del CO2 espirado (ETCO2), hipotensión aguda, desaturación o arritmia tras abrir una vena grande con PVC baja y presión positiva."),
                card("¿Cuál es la posición clásica de rescate junto a compresión venosa ante sospecha de embolia gaseosa masiva?", "Posición de Durant: decúbito lateral izquierdo con Trendelenburg, además de reducir o liberar neumoperitoneo y dar soporte hemodinámico."),
                card("¿Qué tiempos de isquemia y reperfusión se utilizan habitualmente en la maniobra de Pringle intracorpórea intermitente?", "15 minutos de oclusión por 5 minutos de reperfusión en hígado sano, y ciclos más cortos (10/5 minutos) en hígado cirrótico o con esteatosis grave."),
                card("¿Qué hallazgo principal demostró el ensayo aleatorizado LEOPARD en pancreatectomía distal mínimamente invasiva?", "Menor tiempo de recuperación funcional (4 vs. 6 días), menor sangrado y menor vaciamiento gástrico retardado frente a vía abierta, con similar fístula pancreática."),
                card("¿En qué se diferencian las técnicas de Kimura y Warshaw en la pancreatectomía distal con preservación esplénica?", "Kimura preserva arteria y vena esplénicas; Warshaw las secciona y mantiene el bazo perfundido mediante vasos gástricos cortos y arteria gastroepiploica izquierda."),
                card("¿Qué técnica está indicada en adenocarcinoma ductal de cuerpo o cola pancreática en vez de la preservación esplénica?", "La pancreatectomía distal radical anterógrada modular con esplenectomía (RAMPS), incluyendo fascia de Gerota y/o suprarrenal izquierda para asegurar margen posterior R0."),
                card("¿Qué demostraron los ensayos aleatorizados TIME (2012) y MIRO (2019) en esofagectomía mínimamente invasiva?", "Ambos redujeron significativamente las infecciones pulmonares y la morbilidad mayor posoperatoria frente a la vía abierta, preservando resultados oncológicos equivalentes."),
                card("¿Qué maniobra inicial está contraindicada ante un sangrado venoso mayor laparoscópico y cuál debe ejecutarse primero?", "Está contraindicado aspirar de forma continua antes de controlar; primero se realiza compresión directa con gasa radiopaca o pinza atraumática."),
                card("¿En qué consiste el criterio de 'conversión segura sin ego' en cirugía mínimamente invasiva avanzada?", "Convertir oportunamente a vía abierta ante inestabilidad hemodinámica, pérdida visual sostenida, duda anatómica crítica o riesgo de margen oncológico comprometido."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Un paciente con cirrosis Child A requiere resección de un carcinoma hepatocelular de 4 cm en el segmento VIII junto a la vena suprahepática derecha. Según el sistema IWATE, ¿cómo se clasifica esta cirugía?",
                    [
                        ("Dificultad baja (1–3 puntos), apropiada como primer caso laparoscópico de un residente", False, "Los niveles bajos corresponden a resecciones periféricas pequeñas o segmentos II–III."),
                        ("Dificultad avanzada/experta debido al segmento posterosuperior, tamaño >=3 cm, proximidad vascular y hepatopatía de base", True, "Exacto: el segmento VIII cercano a vena suprahepática mayor eleva sustancialmente el puntaje IWATE."),
                        ("Contraindicación absoluta para cirugía oncológica incluso abierta", False, "En Child A compensado la resección sigue siendo una opción curativa en centros expertos."),
                        ("Resección equivalente a una cuña periférica del borde inferior del segmento V", False, "El segmento VIII es posterosuperior y técnicamente mucho más demandante."),
                    ],
                ),
                preg(
                    2,
                    "Durante una hepatectomía derecha laparoscópica con PVC de 2 mmHg y neumoperitoneo de 14 mmHg se abre la cara anterior de la vena hepática media; en segundos el ETCO2 baja de 35 a 16 mmHg y la TA cae a 68/40 mmHg. ¿Cuál es la primera medida?",
                    [
                        ("Aumentar el neumoperitoneo a 20 mmHg para empujar el coágulo dentro del corazón", False, "Empeoraría masivamente la entrada de gas venoso y podría provocar colapso fatal."),
                        ("Sentar al paciente en posición semi-Fowler de 60 grados", False, "Aumenta el gradiente negativo venoso y facilita mayor aspiración de gas."),
                        ("Comprimir el defecto venoso, liberar neumoperitoneo, colocar en decúbito lateral izquierdo con Trendelenburg (Durant) y alertar a anestesiología para soporte", True, "Correcto: cierra la puerta de entrada del gas y atrapa la burbuja lejos del tracto de salida pulmonar."),
                        ("Administrar un bolo de diurético de asa y seguir disecando el parénquima", False, "No resuelve la embolia gaseosa aguda y agrava la hipotensión."),
                    ],
                ),
                preg(
                    3,
                    "Una mujer de 46 años tiene un cistoadenoma mucinoso de 3 cm en cola de páncreas sin invasión vascular ni datos de malignidad. Deseas preservar el bazo, pero la vena esplénica está firmemente adherida al quiste sin plano claro. ¿Qué alternativa técnica es válida?",
                    [
                        ("Realizar técnica de Warshaw preservando vasos gástricos cortos y arteria gastroepiploica izquierda, vigilando infarto esplénico o várices tardías", True, "Exacto: ante adherencia en lesión benigna, Warshaw permite conservar el bazo con menor sangrado, aunque con mayor riesgo de infarto segmentario."),
                        ("Efectuar resección RAMPS posterior con nefrectomía izquierda en bloque", False, "Completamente excesivo para una lesión benigna localizada."),
                        ("Seccionar todos los vasos gástricos cortos y la arteria esplénica dejando el bazo sin irrigación", False, "Provocaría infarto y necrosis total del bazo."),
                        ("Abandonar la cirugía y realizar biopsia abierta en un segundo tiempo", False, "Innecesario cuando se dispone de técnicas seguras de preservación esplénica."),
                    ],
                ),
                preg(
                    4,
                    "Según los resultados del ensayo aleatorizado LEOPARD sobre pancreatectomía distal mínimamente invasiva versus abierta, ¿qué desenlace clínico primario mejoró significativamente?",
                    [
                        ("Erradicación completa (0 %) de la fístula pancreática posoperatoria", False, "La tasa de fístula pancreática clínicamente relevante fue similar en ambos grupos."),
                        ("Mayor supervivencia a 15 años en adenocarcinoma metastásico", False, "LEOPARD incluyó principalmente lesiones benignas o premalignas y evaluó recuperación funcional temprana."),
                        ("Menor tiempo hasta la recuperación funcional completa (4 frente a 6 días), acompañado de menor pérdida hemática", True, "Correcto: aceleró la recuperación posoperatoria sin elevar la morbilidad mayor."),
                        ("Reducción de la necesidad de vacunación antineumocócica tras esplenectomía", False, "La inmunización pos-esplenectomía sigue siendo obligatoria independientemente del abordaje."),
                    ],
                ),
                preg(
                    5,
                    "Al comparar la esofagectomía totalmente mínimamente invasiva (ensayo TIME) y la híbrida (ensayo MIRO) frente a la abierta tradicional, ¿qué conclusión coincide con ambos estudios?",
                    [
                        ("Las técnicas mínimamente invasivas aumentan la mortalidad respiratoria por el neumoperitoneo", False, "Demostraron exactamente lo contrario."),
                        ("La vía híbrida requiere obligatoriamente resección traqueal profiláctica", False, "La toracotomía derecha del abordaje híbrido no incluye resección traqueal."),
                        ("Ambos ensayos obligaron a suspender la esofagectomía abierta por pérdida total de ganglios", False, "La abierta mantuvo validez oncológica; la ventaja fue la menor morbilidad pulmonar."),
                        ("Redujeron de forma significativa las infecciones pulmonares y complicaciones posoperatorias mayores manteniendo equivalencia oncológica", True, "Exacto: evitar la agresión parietal combinada disminuye el trauma ventilatorio y la tasa de neumonía."),
                    ],
                ),
                preg(
                    6,
                    "En una esplenopancreatectomía distal laparoscópica se lesiona la arteria esplénica cerca de su origen y aparece hemorragia pulsátil activa. ¿Cuál es la conducta inmediata más segura?",
                    [
                        ("Aspirar sin parar con el succionador de 10 mm para ver mejor la aorta", False, "Colapsa el neumoperitoneo y precipita choque hemorrágico en segundos."),
                        ("Compresión inmediata focal con gasa o pinza atraumática, estabilizar equipo y sangre, aspiración intermitente y clip/sutura o conversión inmediata si no hay visión", True, "Correcto: compresión antes de succión y preparación paralela de conversión salvan al paciente."),
                        ("Aplicar únicamente celulosa oxidada seca sin comprimir ni suturar", False, "Un hemostático tópico jamás controla un sangrado arterial pulsátil de gran calibre."),
                        ("Inyectar verde de indocianina para visualizar la rama sangrante", False, "Inapropiado en una hemorragia arterial aguda descontrolada."),
                    ],
                ),
                preg(
                    7,
                    "Un paciente de 68 años presenta un adenocarcinoma de esófago medio a 26 cm de los arcos dentarios candidato a esofagectomía mínimamente invasiva tras neoadyuvancia. ¿Qué abordaje suele preferirse para asegurar margen proximal?",
                    [
                        ("Esofagectomía transhiatal con anastomosis infradiafragmática", False, "No permite linfadenectomía mediastinal media adecuada ni margen proximal en tercio medio."),
                        ("Resección gástrica en cuña por LECS", False, "Indicación exclusiva de lesiones submucosas gástricas benignas o GIST pequeños."),
                        ("Esofagectomía tipo McKeown (tres campos) con anastomosis cervical izquierda", True, "Exacto: en tumores medios o proximales ofrece mejor margen proximal y linfadenectomía mediastinal completa, aunque con mayor riesgo sobre el nervio laríngeo recurrente."),
                        ("Miomectomía esofágica distal tipo Heller con funduplicatura", False, "Procedimiento para acalasia, no para carcinoma invasor."),
                    ],
                ),
                preg(
                    8,
                    "En un paciente sometido a hepatectomía laparoscópica con cirrosis compensada (Child A), ¿cuál esquema intermitente de maniobra de Pringle protege mejor contra sangrado sin lesionar el hígado remanente?",
                    [
                        ("Pinzamiento continuo de 60 minutos sin reperfusión", False, "Alto riesgo de isquemia grave e insuficiencia hepática en parénquima cirrótico."),
                        ("Ciclos breves de 10 minutos de oclusión seguidos de 5 minutos de reperfusión", True, "Correcto: los hígados cirróticos o esteatósicos toleran peor la isquemia caliente y requieren ciclos más cortos que los 15/5 habituales del hígado sano."),
                        ("No colocar nunca cinta de Pringle en cirugía laparoscópica", False, "Tenerla preparada permite control inmediato de la afluencia portal ante hemorragia."),
                        ("Oclusión definitiva del pedículo portal izquierdo con engrapadora antes de localizar el tumor", False, "Error catastrófico si no se corresponde con la resección anatómica planeada."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Resección hepática compleja y lesión venosa intraoperatoria",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Presentas en sesión a un hombre de 65 años con cirrosis Child A y hepatocarcinoma de 3.5 cm en el segmento VII adyacente a la vena hepática derecha. El equipo cuenta con experiencia inicial en resecciones IWATE bajas. ¿Qué decides?",
                        "opciones": [
                            {"t": "Operarlo tú solo sin ecografía intraoperatoria ni Pringle preparado", "ok": False, "ir": "n1", "fb": "Alto riesgo: es un nivel IWATE avanzado/experto que exige equipo hepatobiliar y control vascular listo."},
                            {"t": "Reconocer dificultad IWATE avanzada, preparar cinta de Pringle intracorpórea, ecografía laparoscópica y colaboración de cirujano hepatobiliar experimentado (o vía abierta segura)", "ok": True, "ir": "n2", "fb": "Criterio R4 maduro: la progresión escalonada y la planeación salvan vidas."},
                            {"t": "Realizar una pancreatectomía distal tipo Kimura en su lugar", "ok": False, "ir": "n1", "fb": "Sin relación anatómica con un tumor hepático."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante la transección profunda (PVC 2 mmHg, neumoperitoneo 14 mmHg), se abre una rama venosa mayor: aparece sangrado venoso activo y, acto seguido, el ETCO2 desciende bruscamente de 35 a 18 mmHg con hipotensión. ¿Cuál es tu reacción?",
                        "opciones": [
                            {"t": "Comprimir de inmediato con gasa, bajar/liberar neumoperitoneo, pedir posición de Durant (decúbito lateral izquierdo con Trendelenburg) y coordinar anestesia", "ok": True, "ir": "n3", "fb": "Actuación perfecta ante sospecha de embolia gaseosa de CO2 combinada con sangrado venoso."},
                            {"t": "Subir la insuflación a 20 mmHg y aspirar de manera continua", "ok": False, "ir": "n2", "fb": "Potencialmente mortal: fuerza más CO2 a la circulación derecha y colapsa el campo."},
                            {"t": "Aplicar sellante tópico sin detener la entrada de aire", "ok": False, "ir": "n2", "fb": "Ineficaz con presión positiva y defecto abierto."},
                        ],
                    },
                    "n3": {
                        "texto": "La hemodinamia se recupera, pero al reevaluar el campo el sangrado venoso persiste cerca de la raíz de la vena hepática derecha sin visión limpia tras dos intentos ordenados. ¿Qué conducta adoptas?",
                        "opciones": [
                            {"t": "Insistir otras dos horas por laparoscopía para no 'perder' la estadística del caso", "ok": False, "ir": "n3", "fb": "Error de ego: la hipotermia y coagulopatía disparan la mortalidad."},
                            {"t": "Suspender el procedimiento y cerrar sin controlar la vena", "ok": False, "ir": "n3", "fb": "Inaceptable ante una hemorragia venosa activa."},
                            {"t": "Convertir de forma ordenada a cirugía abierta manteniendo compresión hasta completar hemostasia definitiva y asegurar margen R0", "ok": True, "ir": "fin", "fb": "Excelente juicio clínico: la conversión oportuna protege la vida y el resultado oncológico."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Tema completado. Integraste criterios IWATE, PVC baja, prevención de embolia de CO2, evidencia LEOPARD/TIME/MIRO y conversión segura ante hemorragia mayor.",
                    },
                },
            },
            "guias": [
                {"nombre": "Wakabayashi G et al. — Second International Consensus Conference on Laparoscopic Liver Resections (Morioka)", "anio": 2015, "url": "https://doi.org/10.1097/SLA.0000000000001184"},
                {"nombre": "Abu Hilal M et al. — Southampton Consensus Guidelines for Laparoscopic Liver Surgery", "anio": 2018, "url": "https://doi.org/10.1097/SLA.0000000000002524"},
                {"nombre": "Krenzien F / Tanaka S — Validation of Index-Based IWATE Criteria for Laparoscopic Liver Resection", "anio": 2019, "url": "https://doi.org/10.1016/j.surg.2018.11.010"},
                {"nombre": "de Rooij T et al. — LEOPARD Randomized Trial (Minimally Invasive vs. Open Distal Pancreatectomy)", "anio": 2019, "url": "https://doi.org/10.1097/SLA.0000000000002783"},
                {"nombre": "Mariette C et al. — MIRO Trial (Hybrid Minimally Invasive Esophagectomy, NEJM)", "anio": 2019, "url": "https://doi.org/10.1056/NEJMoa1805101"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b2-endoscopica-transanal-tamis-lecs",
            "numero": 3,
            "anio": "R4",
            "bloque": 2,
            "titulo": "Cirugía endoscópica y transanal avanzada",
            "subtitulo": "TAMIS para adenomas y cáncer T1 de bajo riesgo, TaTME en recto bajo y sus riesgos específicos, cirugía combinada laparo-endoscópica (LECS) en GIST gástricos y fluorescencia con verde de indocianina (ICG)",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Indicaciones y cierre en TAMIS, TaTME en recto bajo masculino/obeso y riesgos uretrales/oncológicos, LECS gástrico cerca de UEG/píloro y fluorescencia ICG colorrectal/biliar/linfática",
            "preguntaInicial": "Un varón de 60 años presenta un adenocarcinoma rectal T1 bien diferenciado de 2.2 cm a 7 cm del margen anal sin ganglios en resonancia: ¿cumple criterios estrictos para resección TAMIS de espesor total, qué factores de anatomía patológica obligarían a completar escisión mesorrectal después y cómo difiere este escenario del debate actual sobre seguridad y recurrencia multifocal en TaTME?",
            "resumen": {
                "intro": "La convergencia entre endoscopía flexible terapéutica, plataformas transanales de puerto único y navegación óptica por fluorescencia ha transformado la preservación de órgano en el tubo digestivo. Técnicas como TAMIS, TaTME y LECS permiten resecar lesiones difíciles con menor agresión quirúrgica, mientras el verde de indocianina (ICG) añade información funcional en tiempo real sobre perfusión, vía biliar y drenaje linfático. Sin embargo, cada innovación introduce riesgos anatómicos y oncológicos propios que exigen selección estricta, aprendizaje supervisado y auditoría prospectiva rigurosa para no sacrificar curabilidad.",
                "secciones": [
                    {
                        "titulo": "Resección transanal mínimamente invasiva (TAMIS): indicaciones y técnica",
                        "rotulos": [
                            "Criterios adenoma y T1",
                            "Plataforma y neumorecto",
                            "Escisión de espesor total",
                            "Patología y rescate",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b2-svg-tamis-lecs-icg",
                            "Síntesis de plataformas transanales (TAMIS/TaTME), cirugía cooperada laparo-endoscópica (LECS) y aplicaciones del verde de indocianina.",
                        ),
                        "puntos": [
                            "La cirugía transanal mínimamente invasiva (TAMIS) adapta un puerto desechable blando de acceso único con instrumental laparoscópico convencional para resecar lesiones rectales habitualmente entre 4 y 15 cm del margen anal. Está indicada en adenomas sésiles grandes no resecables por endoscopía, tumores neuroendocrinos pequeños de bajo grado y adenocarcinomas T1 seleccionados de bajo riesgo. Frente a la microcirugía endoscópica transanal rígida, ofrece menor costo inicial y rápida adaptación para cirujanos laparoscopistas.",
                            "Para considerar un cáncer T1 apto para manejo conservador se requieren criterios estrictos en estadificación preoperatoria con resonancia magnética pélvica y ultrasonido endoanal: tamaño menor de 3 cm, afección circunferencial menor al 30–40 %, diferenciación buena o moderada, invasión submucosa superficial (Sm1), ausencia de invasión linfovascular o perineural y ganglios negativos. El ultrasonido endoanal destaca en distinguir T1 de T2 mientras la resonancia define el mesorrecto y los ganglios distantes.",
                            "Durante la técnica se utiliza insuflación estabilizada (idealmente con evacuación constante de humo) para evitar el vaivén parietal o 'fuelleo'. Se marca un margen radial de 1 cm alrededor de lesiones neoplásicas y se realiza resección de espesor total hasta la grasa perirrectal evitando fragmentar la pieza, la cual se orienta y fija en corcho para patología. Conviene colocar al paciente según la ubicación del tumor para que el lecho quirúrgico quede en la posición más ergonómica posible.",
                            "Es fundamental informar previamente que la escisión local depende del estudio definitivo: si el reporte histopatológico revela invasión profunda Sm2–Sm3, budding tumoral alto, invasión linfovascular, mala diferenciación, tumor >=T2 o margen positivo (<1 mm), el riesgo ganglionar exige completar resección radical con escisión total del mesorrecto o protocolo de adyuvancia según riesgo. También se vigila la posible dificultad técnica si una cicatriz fibrótica altera el plano mesorrectal durante un rescate futuro.",
                        ],
                    },
                    {
                        "titulo": "Cierre del defecto, manejo de perforación peritoneal y vigilancia pos-TAMIS",
                        "rotulos": [
                            "Cierre transversal hermético",
                            "Apertura intraperitoneal",
                            "Sangrado y estenosis",
                            "Vigilancia endoscópica",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Principios de sutura intracorpórea sin tensión, afrontamiento seguro de bordes rectales y cierre transversal tras resección transanal de espesor total.",
                        ),
                        "puntos": [
                            "Aunque algunos defectos extraperitoneales pequeños pueden dejarse abiertos selectivamente, el cierre transversal primario del defecto con sutura barbada o puntos continuos absorbibles reduce sangrado tardío, dolor y formación de abscesos perirrectales, además de evitar estenosis circunferencial de la luz.",
                            "Cuando la lesión se ubica en la cara anterior o lateral del recto alto (por encima de la reflexión peritoneal), la resección de espesor total puede abrir la cavidad peritoneal. Esto no obliga siempre a conversión si el neumorecto está limpio: se coloca en Trendelenburg para alejar asas, se cierra herméticamente en dos planos si es posible y se agrega laparoscopía verificadora si hay fuga aérea o duda.",
                            "Las complicaciones inmediatas más frecuentes son el sangrado rectal posoperatorio (habitualmente manejado con endoscopía hemostática), la retención urinaria refleja y la dehiscencia parcial de la sutura que rara vez provoca sepsis pélvica si se drena o maneja conservadoramente con antibióticos dirigidos.",
                            "La vigilancia tras TAMIS de un adenocarcinoma T1 de bajo riesgo combina examen digital/endoscopía y rectoscopía periódica cada 3 a 6 meses los primeros dos años junto con resonancia magnética pélvica y determinación de antígeno carcinoembrionario para detectar tempranamente recurrencia local mientras aún es rescatable.",
                        ],
                        "ejercicio": {
                            "pregunta": "Se completa un TAMIS por una lesión rectal sospechosa de adenoma de 3 cm y patología reporta adenocarcinoma T1 con invasión Sm3 e invasión linfovascular positiva en borde profundo libre. ¿Cuál es la conducta recomendada?",
                            "respuesta": "Recomendar resección oncológica radical de rescate con escisión total del mesorrecto, ya que la invasión submucosa profunda (Sm3) y la invasión linfovascular elevan el riesgo de metástasis ganglionares pélvicas por encima del 15–20 %.",
                        },
                    },
                    {
                        "titulo": "Escisión total del mesorrecto transanal (TaTME): indicaciones y riesgos específicos",
                        "rotulos": [
                            "Pelvis estrecha y obeso",
                            "Lesión uretral iatrogénica",
                            "Embolia y jareta hermética",
                            "Curva y recurrencia local",
                        ],
                        "puntos": [
                            "La escisión total del mesorrecto transanal (TaTME) combina un equipo abdominal laparoscópico con una disección retrógrada bottom-up transanal. Su indicación más aceptada son los adenocarcinomas de recto medio y bajo en varones con pelvis estrecha, obesidad visceral, tumores voluminosos o margen distal exigente donde la engrapadora abdominal resulta difícil. La coordinación simultánea de dos equipos reduce el tiempo operatorio y permite encuentros anatómicos guiados desde arriba y desde abajo.",
                            "A pesar de facilitar la visualización del margen distal, TaTME acarrea complicaciones únicas. La más temida es la lesión de la uretra membranosa (hasta 1–2 % en series iniciales), ocasionada por entrar en un plano anterior demasiado profundo bajo la próstata. Identificar el músculo rectouretral y los haces neurovasculares de Walsh evita este desastre. También es vital no abrir inadvertidamente las vesículas seminales ni la pared vaginal posterior durante la disección anterior.",
                            "También se ha descrito embolia masiva de CO2 al abrir plexos venosos presacros o prostáticos bajo neumopélvis continuo de presión elevada. En el plano oncológico, la alerta internacional surgió tras cohortes que detectaron un patrón temprano y multifocal de recurrencia local atribuido a contaminación celular por falla o apertura de la jareta rectal distal bajo insuflación. Esto motivó moratorias temporales en algunos países y protocolos estrictos de calidad en registros multicéntricos.",
                            "Por consiguiente, las guías europeas UEG/EAES exigen que TaTME se restrinja a equipos de alto volumen que hayan superado entrenamiento formal en cadáver y mentoría estructurada (la curva de aprendizaje ronda 40 a 50 casos). La confección de una jareta distal hermética, el lavado rectocitocida y el registro auditado son requisitos innegociables. Asimismo, debe informarse al paciente sobre las alternativas laparoscópica y robótica consolidadas antes de elegir el abordaje.",
                        ],
                    },
                    {
                        "titulo": "Cirugía combinada laparo-endoscópica (LECS) en GIST y lesiones submucosas gástricas",
                        "rotulos": [
                            "UEG y píloro",
                            "Incisión guiada interna",
                            "Variantes no expuestas",
                            "Prevención de estenosis",
                        ],
                        "puntos": [
                            "Los tumores del estroma gastrointestinal (GIST) gástricos y otras lesiones submucosas de tamaño pequeño a intermedio (habitualmente <=5 cm) no requieren linfadenectomía, pero su resección laparoscópica en cuña a ciegas puede sacrificar tejido sano excesivo y deformar o estenosar la unión esofagogástrica o el antro/píloro. El crecimiento predominantemente intraluminal vuelve difícil precisar los bordes tumorales desde la serosa sin apoyo endoscópico simultáneo.",
                            "La cirugía cooperada laparo-endoscópica (LECS) integra simultáneamente un endoscopista experto y un cirujano laparoscopista: el primero delimita desde la luz los bordes exactos de la lesión y realiza disección submucosa/mucosal alrededor del tumor, mientras el cirujano completa la resección seromuscular mínima y cierra el defecto con sutura o engrapadora sin estrechar el lumen. El uso de un insuflador de CO2 endoscópico evita distensión intestinal persistente que dificulte la visión laparoscópica.",
                            "La limitación del LECS clásico es la exposición transitoria de la cavidad peritoneal al contenido gástrico y al tumor si existe ulceración mucosa, con riesgo potencial de siembra peritoneal. Para evitarlo se desarrollaron técnicas 'no expuestas' como CLEAN-NET, NEWS o closed-LECS, en las que la pieza se invierte y se extrae por vía oral antes o después del sellado seromuscular. Seleccionar cada variante depende del tamaño, la ubicación gástrica y la presencia de úlcera activa.",
                            "Nunca debe realizarse enucleación ni manipulación forzada de la pseudocápsula de un GIST; la pieza debe extraerse protegida en bolsa y verificarse inmediatamente la permeabilidad del cardias o píloro con insuflación endoscópica y prueba neumática bajo agua para descartar fugas o torsión. Finalmente, el índice mitótico y el genotipo molecular definirán la necesidad posterior de imatinib adyuvante.",
                        ],
                    },
                    {
                        "titulo": "Fluorescencia con verde de indocianina (ICG): perfusión, vía biliar y mapeo linfático",
                        "rotulos": [
                            "Perfusión anastomótica",
                            "Colangiografía fluorescente",
                            "Mapeo ganglionar",
                            "Segmentación hepática",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "Integración de imagen molecular y navegación intraoperatoria dirigida en oncología digestiva para delimitar resecciones R0 y territorios linfáticos.",
                        ),
                        "puntos": [
                            "El verde de indocianina (ICG) es un fluoróforo hidrosoluble unido a proteínas plasmáticas que se excreta exclusivamente por la bilis sin circulación enterohepática. Al excitarse con luz infrarroja cercana (~805 nm) emite fluorescencia verde observable con cámaras específicas, brindando mapas vasculares y biliares sin radiación ionizante. Su vida media plasmática breve de pocos minutos permite evaluaciones repetidas si es necesario durante una misma intervención.",
                            "Su aplicación mejor respaldada es la evaluación de perfusión anastomótica colorrectal (dosis típica de 0.1 a 0.2 mg/kg intravenoso tras liberar el meso): permite detectar segmentos marginalmente isquémicos en tiempo real y reubicar el nivel de transección antes del engrapado, reduciendo la tasa de fuga anastomótica en series y ensayos recientes. Aunque la valoración sigue siendo mayoritariamente cualitativa, la latencia hasta el brillo homogéneo aporta información valiosa.",
                            "En colecistectomía difícil, la colangiografía fluorescente (administrando 2.5 mg IV 45 a 60 minutos antes o varias horas preoperatorias para reducir fondo hepático) delinea la confluencia cístico-colédoco sin punción ductal ni contraste radiológico, apoyando la visión crítica de seguridad sin sustituir la disección meticulosa. En obesidad extrema o fibrosis gruesa su penetración tisular superficial limita la señal profunda y requiere precaución.",
                            "En oncología hepática y digestiva, el ICG facilita tanto la tinción negativa/positiva de segmentos hepáticos (respetando territorios portales exactos durante hepatectomías laparoscópicas) como la visualización de vías linfáticas y ganglio centinela en cáncer gástrico o colorrectal. Debe evitarse ante alergia grave al yoduro de sodio o al propio fármaco.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una resección anterior baja inyectas ICG intravenoso y notas demarcación isquémica 3 cm proximal al sitio planeado de corte cólico. ¿Cuál es el cambio táctico correcto?",
                            "respuesta": "Extender la movilización proximal (incluyendo ángulo esplénico si es necesario) y reubicar la línea de sección hacia un segmento con fluorescencia homogénea y rápida, verificando además ausencia de tensión anastomótica antes de engrapar.",
                        },
                    },
                    {
                        "titulo": "Seguridad, auditoría oncológica y selección equilibrada entre abordajes",
                        "rotulos": [
                            "Junta multidisciplinaria",
                            "Criterios de exclusión",
                            "Registro de resultados",
                            "Entrenamiento progresivo",
                        ],
                        "puntos": [
                            "Ninguna plataforma transanal o cooperada reemplaza la discusión en junta multidisciplinaria. La decisión entre polipectomía avanzada, disección submucosa endoscópica, TAMIS, TaTME o resección anterior robótica debe sustentarse en resonancia pélvica de alta calidad, estadificación toracoabdominal y preferencias informadas del paciente.",
                            "Es prudente reconocer sus límites: no se debe ofrecer TAMIS como terapia definitiva en tumores ulcerados profundos, ganglios mesorrectales sospechosos ni invasión del esfínter externo; tampoco indicar LECS clásico en GIST >5 cm ulcerados con alto riesgo de derrame tumoral al peritoneo.",
                            "Antes de adoptar TaTME de rutina, los servicios deben auditar prospectivamente la integridad del mesorrecto (escala de Quirke), el margen circunferencial, la tasa de lesión uretral, la fuga anastomótica y el patrón de recurrencia local a dos y tres años, comparándolos con la vía abdominal laparoscópica o robótica.",
                            "La transición del cirujano R4 hacia la endoscopía quirúrgica avanzada se construye sobre simulación en modelos sintéticos/cadáver, mentoría presencial en los primeros casos, estrecha alianza con gastroenterólogos intervencionistas y respeto absoluto por las reglas básicas de seguridad tisular y oncológica.",
                        ],
                        "ejercicio": {
                            "pregunta": "A un varón con adenocarcinoma de recto bajo cT3N1 se le realiza TaTME, pero durante la disección anterior pierdes la uretra membranosa de vista y notas una pared fibrosa tubular blanquecina junto a la próstata. ¿Qué debes hacer antes de cortar?",
                            "respuesta": "Detenerse inmediatamente, reevaluar referencias con el equipo abdominal (rendez-vous), palpar la sonda vesical o utilizar transiluminación/fluorescencia ureteral-uretral si se dispone, y jamás disecar hacia el plano anterior profundo sin confirmar el plano mesorrectal.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía comparativa de técnicas endoscópicas, transanales e ICG",
                    "columnas": ["Técnica", "Indicación óptima", "Requisito crítico", "Riesgo específico"],
                    "filas": [
                        ["TAMIS", "Adenoma irresecable o T1 bajo riesgo (4–15 cm)", "RM pélvica + resección en bloque + cierre", "Invasión Sm2–3/LVI que obliga a rescate radical"],
                        ["TaTME", "Recto bajo en varón obeso / pelvis estrecha", "Jareta hermética + 2 equipos + curva 40–50 casos", "Lesión uretral, embolia CO2 y recurrencia multifocal"],
                        ["LECS", "GIST / lesión submucosa <=5 cm en UEG o píloro", "Sin ruptura capsular; preferir no expuesto si úlcera", "Estenosis luminar o siembra peritoneal"],
                        ["ICG perfusión", "Anastomosis colorrectal de alto riesgo", "0.1–0.2 mg/kg IV tras liberar meso", "Subjetividad de lectura y alergia a yodo"],
                        ["ICG biliar", "Colecistectomía difícil / anomalía biliar", "2.5 mg IV previo (45 min a horas antes)", "Exceso de señal hepática si dosis/tiempo inadecuado"],
                    ],
                },
                "banderas_rojas": [
                    "Mantener vigilancia exclusiva tras un TAMIS con histología T1 de alto riesgo (Sm2–Sm3, invasión linfovascular o margen positivo).",
                    "Realizar TaTME sin jareta distal hermética ni entrenamiento formal supervisado, elevando el riesgo de recurrencia multifocal y lesión uretral.",
                    "Ejecutar LECS abierto en un GIST gástrico ulcerado voluminoso exponiendo células tumorales a la cavidad peritoneal.",
                    "Confiar en que el ICG biliar reemplaza la obtención rigurosa de la visión crítica de seguridad en la colecistectomía.",
                    "Omitir la alergia grave conocida al yoduro de sodio o al verde de indocianina antes de inyectarlo por vía intravenosa.",
                ],
                "perlas": [
                    "TAMIS permite preservar el recto en adenomas y T1 de bajo riesgo, pero siempre exige pieza intacta y patología definitiva.",
                    "Un T1 con invasión Sm2–3, budding alto o invasión linfovascular tras escisión local obliga a completar escisión mesorrectal.",
                    "En TaTME, el trío de riesgos propios incluye lesión de la uretra membranosa, embolia venosa de CO2 y recurrencia local multifocal.",
                    "LECS combina exactitud endoluminal y cierre laparoscópico para salvar el cardias o el píloro en GIST gástricos difíciles.",
                    "Las variantes no expuestas de LECS previenen contaminación gástrica y siembra tumoral cuando el tumor submucoso está ulcerado.",
                    "El verde de indocianina (ICG) se excreta 100 % por bilis y guía en tiempo real perfusión anastomótica, anatomía biliar y segmentos hepáticos.",
                ],
            },
            "guion": {
                "entrada": "En este tercer tema exploramos la frontera donde se unen endoscopía y cirugía mínimamente invasiva. Revisaremos las indicaciones estrictas de TAMIS, el balance crítico entre ventajas y riesgos de TaTME, el rescate preservador de órgano con LECS en GIST gástricos y las tres grandes aplicaciones del verde de indocianina.",
                "puentes": [
                    "Arranquemos con TAMIS: qué lesiones rectales califican, cómo lograr neumorecto estable y qué hallazgos patológicos obligan a cirugía radical.",
                    "Veamos ahora el cierre transversal del defecto, qué hacer ante una apertura intraperitoneal y cómo vigilar un cáncer T1.",
                    "Pasemos a TaTME en recto bajo difícil y por qué las guías exigen cautela ante lesión uretral, embolia de CO2 y recurrencia multifocal.",
                    "Revisemos la cirugía combinada laparo-endoscópica (LECS) y sus variantes no expuestas para GIST cercanos a la unión esofagogástrica o píloro.",
                    "Abordemos la fluorescencia con verde de indocianina en perfusión colorrectal, colangiografía fluorescente y mapeo linfático o hepático.",
                    "Concluyamos con las reglas de selección en comité multidisciplinario, auditoría oncológica y progresión supervisada.",
                ],
                "cierre": "La preservación de órgano nunca debe negociarse a costa de la curación oncológica. Selecciona rigurosamente para TAMIS, respeta la curva y jareta de TaTME, protege la cápsula en LECS y utiliza el ICG como brújula complementaria.",
            },
            "tarjetas": [
                card("¿Qué distancia desde el margen anal suele abarcar con mayor comodidad la plataforma transanal TAMIS?", "Lesiones rectales localizadas habitualmente entre 4 y 15 centímetros del margen anal, donde las técnicas convencionales pierden exposición."),
                card("¿Qué hallazgos histopatológicos en un adenocarcinoma T1 resecado por TAMIS obligan a completar cirugía radical?", "Invasión submucosa profunda (Sm2–Sm3), invasión linfovascular o perineural, mala diferenciación, tumor budding alto, pT2 o margen <1 mm."),
                card("¿Por qué conviene cerrar de forma transversal un defecto rectal grande tras escisión local TAMIS?", "Para disminuir el sangrado posoperatorio tardío, el riesgo de absceso pélvico y evitar estenosis circunferencial de la luz rectal."),
                card("¿Qué conducta se indica si una resección TAMIS en la cara anterior del recto alto abre accidentalmente la cavidad peritoneal?", "Colocar en Trendelenburg, mantener limpieza, cerrar herméticamente el defecto (preferiblemente en dos planos) y confirmar por laparoscopía si hay duda de hermeticidad o fuga."),
                card("¿Cuál es la lesión anatómica iatrogénica más específica asociada al plano anterior profundo de un TaTME?", "La lesión de la uretra membranosa por disecar demasiado anterior bajo la próstata antes de reconocer el plano mesorrectal correcto."),
                card("¿A qué mecanismo se atribuye principalmente el patrón temprano y multifocal de recurrencia local reportado en cohortes de TaTME?", "A contaminación tumoral celular por apertura o falla de la jareta rectal distal bajo presión continua de neumopélvis o fragmentación de la pieza."),
                card("¿Qué volumen aproximado de casos se reconoce en guías como curva de aprendizaje inicial para realizar TaTME con seguridad?", "Aproximadamente de 40 a 50 casos bajo auditoría prospectiva, tras formación formal en modelos y mentoría estructurada."),
                card("¿Cuál es la principal ventaja de la cirugía combinada laparo-endoscópica (LECS) frente a una cuña laparoscópica estándar en GIST gástricos?", "Permite delimitar con precisión el borde interno tumoral para obtener margen R0 sacrificando mínima pared sana y evitando deformar o estenosar UEG o píloro."),
                card("¿Por qué existen variantes 'no expuestas' de LECS (como CLEAN-NET o NEWS) para lesiones submucosas ulceradas?", "Para evitar la apertura directa del estómago hacia la cavidad peritoneal, previniendo contaminación bacteriana y siembra tumoral."),
                card("¿Cuál es la vía exclusiva de eliminación del verde de indocianina (ICG) y en qué longitud de onda infrarroja se excita?", "Se excreta al 100 % por la bilis sin circulación enterohepática y se excita con luz infrarroja cercana alrededor de 805 nm."),
                card("¿Qué dosis intravenosa típica de ICG se emplea para evaluar la perfusión vascular en una anastomosis colorrectal?", "Aproximadamente 0.1 a 0.2 mg/kg por vía intravenosa en bolo tras completar la liberación mesentérica y antes del engrapado."),
                card("¿Qué antecedente clínico constituye una contraindicación relativa o absoluta para administrar verde de indocianina intravenoso?", "Antecedente de alergia grave o anafilaxia al yoduro de sodio o al propio verde de indocianina."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 59 años tiene una lesión sésil de 2.5 cm a 9 cm del margen anal biopsiada como adenoma velloso con displasia de alto grado; la resonancia pélvica no muestra invasión muscular ni ganglios sospechosos. ¿Qué abordaje es más apropiado?",
                    [
                        ("Escisión local de espesor total mediante TAMIS con cierre del defecto y orientación de la pieza en corcho", True, "Exacto: TAMIS ofrece resección en bloque de alta precisión preservando el recto y la función esfinteriana."),
                        ("Resección abdominoperineal inmediata con colostomía definitiva", False, "Completamente desproporcionado en un adenoma sin invasión demostrada."),
                        ("Quimiorradioterapia neoadyuvante seguida de esofagectomía", False, "Esquema incorrecto para patología rectal adenomatosa."),
                        ("Colectomía total profiláctica con reservorio en J", False, "No está indicada en ausencia de síndrome de poliposis hereditaria."),
                    ],
                ),
                preg(
                    2,
                    "Se recibe la patología definitiva tras TAMIS de una lesión rectal: adenocarcinoma pT1 con invasión submucosa Sm3, invasión linfovascular positiva y margen lateral libre de 4 mm. ¿Qué paso sigue?",
                    [
                        ("Vigilancia únicamente con antígeno carcinoembrionario anual", False, "El riesgo ganglionar pélvico es demasiado alto para vigilancia exclusiva."),
                        ("Realizar una segunda escisión TAMIS aún más amplia del mismo lecho", False, "No trata los ganglios mesorrectales potencialmente afectados."),
                        ("Completar resección oncológica radical con escisión total del mesorrecto por alto riesgo de metástasis ganglionares", True, "Correcto: Sm3 e invasión linfovascular convierten al T1 en alto riesgo y exigen tratamiento mesorrectal completo."),
                        ("Administrar erradicación de Helicobacter pylori", False, "Sin relación con adenocarcinoma rectal."),
                    ],
                ),
                preg(
                    3,
                    "Un equipo quirúrgico discute adoptar TaTME para tumores de recto bajo. Según el consenso europeo UEG/EAES, ¿cuál afirmación resume mejor su seguridad y curva de aprendizaje?",
                    [
                        ("Puede iniciarse sin mentoría porque su plano anatómico es idéntico a la hemorroidectomía", False, "La orientación anatómica retrógrada es completamente distinta y propicia errores graves."),
                        ("Es totalmente segura y elimina el riesgo de lesión uretral y de recurrencia local", False, "Justamente lesión uretral, embolia de CO2 y recurrencia multifocal son sus riesgos más debatidos."),
                        ("Solo está indicada en cáncer de colon ascendente", False, "TaTME se reserva para recto medio y bajo en pelvis difícil."),
                        ("Debe limitarse a centros expertos con entrenamiento estructurado, jareta hermética, auditoría prospectiva y volumen suficiente (~40–50 casos de curva)", True, "Exacto: el control estricto de la jareta y la capacitación formal son esenciales para mitigar complicaciones."),
                    ],
                ),
                preg(
                    4,
                    "Durante la disección transanal anterior en un TaTME de un varón obeso, notas una estructura tubular blanquecina firme que se curva bajo la sínfisis púbica al tiempo que ves la sonda vesical muy superficial. ¿Qué estructura está en peligro inminente?",
                    [
                        ("El colédoco distal intrapancreático", False, "Está en el abdomen superior, lejos de la pelvis."),
                        ("La uretra membranosa", True, "Correcto: un plano demasiado anterior bajo la próstata lesiona la uretra membranosa, complicación clásica de TaTME."),
                        ("El conducto torácico retrocrural", False, "Ubicado en el mediastino posterior."),
                        ("La arteria mesentérica superior", False, "Localizada en la raíz del mesenterio abdominal alto."),
                    ],
                ),
                preg(
                    5,
                    "Un paciente de 55 años tiene un GIST gástrico submucoso de 3.2 cm sin úlcera situado en la pared posterior a solo 1.5 cm de la unión esofagogástrica. ¿Qué estrategia preserva mejor la anatomía logrando margen R0?",
                    [
                        ("Gastrectomía total con disección D2 obligatoria", False, "GIST no requiere disección ganglionar y la gastrectomía total es innecesaria si cabe preservación."),
                        ("Enucleación ciega con pinza bipolar desgarrando la pseudocápsula", False, "Romper la pseudocápsula dispara el riesgo de siembra peritoneal y recurrencia."),
                        ("Cirugía cooperada laparo-endoscópica (LECS) para resecar la lesión con margen mínimo y verificar permeabilidad del cardias", True, "Exacto: LECS equilibra margen R0 y mínima resección gástrica evitando estenosis de la unión esofagogástrica."),
                        ("Biopsia quirúrgica abierta dejando el tumor sin resecar", False, "Un GIST de 3.2 cm requiere resección curativa completa cuando es resecable."),
                    ],
                ),
                preg(
                    6,
                    "En una mujer con un GIST gástrico ulcerado de 4 cm sangrante, un cirujano propone LECS clásico con apertura amplia de la cavidad gástrica al peritoneo. ¿Qué preocupación oncológica justifica elegir una variante 'no expuesta'?",
                    [
                        ("Aumentar deliberadamente el derrame ácido hacia la vena porta", False, "No es el motivo ni existe tal riesgo fisiológico."),
                        ("Impedir la excreción biliar del verde de indocianina", False, "No guarda relación con la vía biliar."),
                        ("Destruir innecesariamente los ganglios perigástricos N1", False, "Los GIST habitualmente no metastatizan por vía linfática."),
                        ("Evitar la contaminación bacteriana intraperitoneal y el riesgo de diseminación o siembra de células tumorales desde el lecho ulcerado", True, "Correcto: técnicas como CLEAN-NET o NEWS mantienen la integridad gástrica cerrada evitando exposición tumoral."),
                    ],
                ),
                preg(
                    7,
                    "Tras realizar una sigmoidectomía laparoscópica, inyectas 0.15 mg/kg de ICG intravenoso y la porción distal del colon descendente permanece oscura mientras el segmento proximal ilumina con verde intenso a los 25 segundos. ¿Qué decisión reduce el riesgo de fuga?",
                    [
                        ("Realizar la anastomosis en el borde oscuro confiando en que mejorará al día siguiente", False, "Una anastomosis sobre colon hipoperfundido tiene altísimo riesgo de dehiscencia."),
                        ("Resecar el segmento oscuro hasta obtener fluorescencia brillante y homogénea sin tensión antes de construir la anastomosis", True, "Exacto: reubicar la línea de transección guiada por ICG disminuye las fugas por isquemia subclínica."),
                        ("Administrar doble dosis de ICG hasta que el segmento necrótico brille", False, "El tinte no revasculariza un segmento sin irrigación arterial."),
                        ("Colocar dos drenos y no modificar la línea de corte", False, "El drenaje no previene una dehiscencia isquémica grave."),
                    ],
                ),
                preg(
                    8,
                    "Respecto a la colangiografía fluorescente con verde de indocianina durante una colecistectomía laparoscópica compleja, ¿qué enunciado es correcto?",
                    [
                        ("Exige puncionar directamente el colédoco para inyectar el colorante", False, "Se inyecta por vía intravenosa periférica y se excreta espontáneamente en bilis."),
                        ("Sustituye por completo la disección del triángulo hepatocístico y la visión crítica de seguridad", False, "Es un complemento óptico, nunca un reemplazo de la visión crítica de seguridad."),
                        ("Expone al paciente a radiación ionizante equivalente a una tomografía abdominal", False, "Utiliza luz infrarroja cercana sin radiación ionizante."),
                        ("Permite delimitar la anatomía biliar extrahepática en tiempo real sin contraste yodado radiográfico ni punción ductal, tras administrarlo previamente por vía IV", True, "Correcto: facilita la identificación anatómica segura sin radiación ni manipulación invasiva de la vía biliar."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Decisión transanal y rescate óptico con fluorescencia ICG",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un hombre de 62 años con tumor rectal T1 bien diferenciado de 2 cm a 8 cm del margen anal sin ganglios sospechosos en RM pélvica. Solicita preservar el recto si es seguro. ¿Cuál es tu propuesta inicial?",
                        "opciones": [
                            {"t": "TAMIS de espesor total en bloque con cierre transversal, advirtiendo que el manejo definitivo depende del reporte patológico completo", "ok": True, "ir": "n2", "fb": "Plan óptimo: cumples criterios de selección inicial y mantienes consentimiento honesto ante posible hallazgo de alto riesgo."},
                            {"t": "Garantizar por escrito que jamás necesitará otra cirugía pase lo que pase en patología", "ok": False, "ir": "n1", "fb": "Error ético y oncológico: si reporta Sm2–3 o invasión linfovascular se indicará rescate radical."},
                            {"t": "Hacer directamente una resección abdominoperineal sin evaluar escisión local", "ok": False, "ir": "n1", "fb": "Excesivo para una lesión candidata a preservación de órgano."},
                        ],
                    },
                    "n2": {
                        "texto": "La patología reporta pT1 Sm3 con invasión linfovascular positiva. Se programa resección anterior baja en un paciente con pelvis estrecha y se debate TaTME frente a abordaje abdominal experto. ¿Qué condición mínima exigirías si se considera TaTME?",
                        "opciones": [
                            {"t": "Que lo realice cualquier equipo nuevo sin experiencia en pelvis estrecha", "ok": False, "ir": "n2", "fb": "Inaceptable: eleva el riesgo de lesión uretral y recurrencia multifocal."},
                            {"t": "Prescindir de la jareta rectal distal para trabajar más rápido", "ok": False, "ir": "n2", "fb": "Error grave: la jareta hermética es indispensable para evitar diseminación tumoral."},
                            {"t": "Equipo de alto volumen con mentoría formal, jareta distal hermética, protección de la uretra membranosa y auditoría prospectiva de resultados", "ok": True, "ir": "n3", "fb": "Criterio de excelencia alineado con las guías europeas UEG/EAES."},
                        ],
                    },
                    "n3": {
                        "texto": "Antes de disparar la engrapadora circular para la anastomosis colorrectal baja aplicas ICG IV (0.15 mg/kg) y observas 2.5 cm del extremo cólico proximal sin fluorescencia adecuada. ¿Qué haces?",
                        "opciones": [
                            {"t": "Continuar con la anastomosis en la zona oscura para no perder tiempo", "ok": False, "ir": "n3", "fb": "Expone al paciente a una fuga anastomótica pélvica catastrófica."},
                            {"t": "Movilizar proximalmente y resecar hasta encontrar un segmento con fluorescencia homogénea y sin tensión antes de anastomosar", "ok": True, "ir": "fin", "fb": "Excelente aplicación práctica de ICG para prevenir dehiscencia isquémica."},
                            {"t": "Repetir una dosis triple de ICG hasta forzar brillo en el tejido isquémico", "ok": False, "ir": "n3", "fb": "Fisiológicamente absurdo: no restaura la perfusión arterial."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Tema completado. Integraste criterios estrictos de TAMIS, alertas de seguridad de TaTME, preservación orgánica con LECS y uso práctico del ICG.",
                    },
                },
            },
            "guias": [
                {"nombre": "SAGES Guidelines Committee — TransAnal Minimally Invasive Surgery (TAMIS) Spotlight Review", "anio": 2017, "url": "https://doi.org/10.1007/s00464-017-5636-4"},
                {"nombre": "Milone M et al. — UEG and EAES Rapid Guideline on TaTME for Rectal Cancer", "anio": 2022, "url": "https://doi.org/10.1007/s00464-022-09090-4"},
                {"nombre": "EAES Consensus on Indocyanine Green (ICG) Fluorescence-Guided Surgery", "anio": 2023, "url": "https://doi.org/10.1007/s00464-023-09928-5"},
                {"nombre": "ESMO/EURACAN/GENTURIS — Gastrointestinal Stromal Tumours Clinical Practice Guidelines", "anio": 2022, "url": "https://doi.org/10.1016/j.annonc.2021.09.005"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b2-bariatrica-alta-complejidad-sadis",
            "numero": 4,
            "anio": "R4",
            "bloque": 2,
            "titulo": "Cirugía bariátrica de alta complejidad y reintervenciones",
            "subtitulo": "Switch duodenal clásico (BPD-DS) frente a SADI-S, rescate endoscópico y quirúrgico de fístulas gástricas crónicas pos-LSG, desnutrición proteico-calórica y micronutrientes críticos e indicaciones de elongación o reversión",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Anatomía BPD-DS vs SADI-S (asa común >=250–300 cm), manejo escalonado de fístula crónica pos-LSG (estenosis, doble pigtail, septotomía, vacío endoluminal, BGYR/fístulo-yeyuno), déficits nutricionales y elongación/reversión",
            "preguntaInicial": "Un varón con IMC inicial de 56 kg/m² y diabetes tipo 2 refractaria presenta reganancia severa cuatro años después de una manga gástrica laparoscópica sin reflujo; al mismo tiempo recibes a otra paciente con fístula proximal crónica pos-LSG de cuatro meses de evolución: ¿cómo eliges entre BPD-DS y SADI-S asegurando un asa común segura y por qué ninguna fístula gástrica crónica cierra sin tratar primero la estenosis distal de la incisura?",
            "resumen": {
                "intro": "La cirugía bariátrica de alta complejidad concentra los escenarios más desafiantes de metabolismo, endoscopía terapéutica y anatomía reconstructiva. Cuando la manga gástrica resulta insuficiente en obesidad supersevera, las derivaciones hipoabsortivas (BPD-DS y SADI-S) ofrecen potencia metabólica inigualable a costa de riesgo nutricional vitalicio. Paralelamente, las fístulas crónicas pos-LSG y la desnutrición proteico-calórica refractaria exigen estrategias escalonadas y altamente individualizadas para evitar sepsis, falla hepática o muerte. Ningún equipo debe indicar estas cirugías sin capacidad real de seguimiento multidisciplinario prolongado.",
                "secciones": [
                    {
                        "titulo": "Procedimientos hipoabsortivos avanzados: BPD-DS frente a SADI-S",
                        "rotulos": [
                            "Switch duodenal BPD-DS",
                            "Bypass SADI-S",
                            "Asa común >=250–300 cm",
                            "Indicaciones selectivas",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b2-svg-bariatrica-sadis",
                            "Arquitectura BPD-DS vs. SADI-S, escalera endoscópico-quirúrgica para fístula crónica pos-LSG y manejo de desnutrición severa.",
                        ),
                        "puntos": [
                            "La derivación biliopancreática con switch duodenal clásico (BPD-DS) combina una manga gástrica calibrada con preservación pilórica, sección duodenal pospilórica y reconstrucción en Y de Roux con dos anastomosis: duodeno-ileal e ileo-ileal. Suele dejar un asa alimentaria de 150 cm y un asa común muy corta de 75 a 100 cm, logrando máxima malabsorción lipídica y proteica. Es el procedimiento bariátrico de mayor remisión sostenida de diabetes tipo 2 y pérdida ponderal, pero también el más demandante nutricionalmente.",
                            "El bypass duodeno-ileal de una anastomosis con gastrectomía en manga (SADI-S) simplifica el switch clásico eliminando la enteroenteroanastomosis distal. Tras seccionar el duodeno más allá del píloro se anastomosa en asa (omega) directamente a un segmento ileal medido en sentido retrógrado desde la válvula ileocecal, conservando el píloro para disminuir vaciamiento rápido y reflujo biliar severo. Reducir de dos a una anastomosis disminuye el tiempo operatorio, la hernia interna mesentérica y el riesgo de fuga entérica.",
                            "La diferencia de seguridad radica en la longitud del asa común: dado que en SADI-S toda la mezcla alimentaria y biliopancreática transita por el mismo canal común, la mayoría de las guías IFSO y ASMBS exigen medirla cuidadosamente desde el ciego dejando al menos 250 a 300 cm (con frecuencia 300 cm en mayor riesgo nutricional). Asas menores de 200 cm disparan diarrea severa y desnutrición proteica. Durante la medición debe estirarse el íleon suavemente sin sobretraccionar el borde antimesentérico.",
                            "Ambas técnicas se reservan para obesidad extrema (IMC >=50 kg/m²), síndrome metabólico o diabetes tipo 2 refractaria y como segundo tiempo tras respuesta subóptima de una manga gástrica sin reflujo gastroesofágico grave ni Barrett. Se requiere selección psicológica estricta y compromiso demostrado de seguimiento analítico y suplementación de por vida. En centros con experiencia, el abordaje en dos etapas (primero manga y luego duodeno-ileal) reduce morbimortalidad en superobesos.",
                        ],
                    },
                    {
                        "titulo": "Evaluación preoperatoria y contraindicaciones en conversiones de alta complejidad",
                        "rotulos": [
                            "Adherencia y red social",
                            "Descartar ERGE y Barrett",
                            "Mapeo endoscópico previo",
                            "Optimización nutricional",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "Evaluación multidisciplinaria preoperatoria indispensable antes de conversiones bariátricas hipoabsortivas: estado nutricional, endoscopía y adherencia.",
                        ),
                        "puntos": [
                            "Antes de indicar una conversión a SADI-S o BPD-DS debe completarse un estudio integral que excede la báscula: esofagogastroduodenoscopía para descartar esofagitis grave, hernia hiatal grande o esófago de Barrett (donde es preferible bypass gástrico en Y de Roux), y evaluación radiológica o tomográfica para revisar calibre, torsión y anatomía de la manga previa.",
                            "El paciente debe demostrar adherencia documentada durante al menos varios meses a visitas multidisciplinarias, toma regular de vitaminas y dieta hiperproteica. El bajo nivel de seguimiento, el tabaquismo activo, el consumo riesgoso de alcohol o la patología psiquiátrica descompensada constituyen barreras firmes porque multiplican el riesgo de desnutrición letal y úlceras.",
                            "Cuando existe enfermedad inflamatoria intestinal severa, enteropatía perdedora de proteínas, cirrosis descompensada o diarrea crónica de base, los procedimientos marcadamente hipoabsortivos están contraindicados. También conviene corregir anemia ferropénica, déficit de vitamina D, calcio y tiamina antes de llevar al paciente a quirófano.",
                            "Si la manga gástrica previa se ha dilatado notablemente o presenta un fondo residual grande que favorece reganancia, durante la conversión a SADI-S puede evaluarse una recalibración prudente o simplemente el componente duodeno-ileal según el grado de hipertrofia y la seguridad vascular del engrapado.",
                        ],
                    },
                    {
                        "titulo": "Fisiopatología y manejo endoscópico de fístulas gástricas crónicas pos-LSG",
                        "rotulos": [
                            "Estenosis en incisura",
                            "Drenaje doble pigtail",
                            "Septotomía endoscópica",
                            "Terapia de vacío endoluminal",
                        ],
                        "puntos": [
                            "Más del 85 % de las fístulas pos-LSG nacen en el tercio proximal junto al ángulo de His, donde confluyen alta presión intraluminal, pared gástrica delgada e hipoperfusión relativa cerca del último disparo de engrapadora. Una fístula aguda que persiste más de 6 a 12 semanas suele epitelizarse y formar una cavidad perigástrica crónica refractaria a antibióticos y cierres simples. El control inicial de sepsis con drenaje percutáneo, antibióticos dirigidos y nutrición distal siempre precede a cualquier reparación.",
                            "El principio fisiopatológico capital es que ninguna fístula proximal cicatriza si existe obstrucción distal funcional o anatómica —típicamente estenosis, torsión o acodamiento en la incisura angularis—. Por tanto, el primer paso diagnóstico y terapéutico es identificar y dilatar con balón neumático o endoprótesis la estenosis distal para reducir la presión del tubo gástrico. Las series contrastadas dinámicas y la tomografía oral resultan esenciales para mapear el calibre real.",
                            "En pacientes estables con colección localizada, el drenaje endoscópico interno mediante catéteres plásticos doble pigtail colocados a través del orificio fistuloso mantiene descompresión continua hacia la luz gástrica, colapsa el absceso extraluminal y favorece granulación gradual mientras permite nutrición oral o enteral distal. La septotomía endoscópica complementa el drenaje dividiendo el tabique fibroso entre la manga y la cavidad crónica. Este cambio de paradigma redujo drásticamente los retiros precoces por fístula persistente.",
                            "Otra herramienta sumamente eficaz es la terapia de vacío endoluminal (esponja de poliuretano conectada a aspiración negativa continua intracavitaria o intraluminal), que remueve detritos, reduce edema, estimula tejido de granulación y cierra cavidades infectadas complejas con cambios programados cada 3 a 5 días bajo control endoscópico. Requiere acceso hospitalario frecuente, pero alcanza tasas notables de éxito cuando otras endoprótesis migran o fracasan.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente con fístula crónica en el ángulo de His 14 semanas pos-LSG acude tras fracasar dos intentos de clip metálico endoscópico; la fluoroscopía muestra paso lento en la incisura angularis. ¿Por qué fallaron los clips?",
                            "respuesta": "Porque existe una estenosis o acodamiento funcional en la incisura que mantiene elevada la presión intragástrica y empuja secreciones continuamente hacia la fístula, además de tratarse de bordes crónicos fibróticos donde los clips no logran sellado hermético.",
                        },
                    },
                    {
                        "titulo": "Rescate quirúrgico de fístulas crónicas refractarias pos-LSG",
                        "rotulos": [
                            "Conversión a BGYR",
                            "Fístulo-yeyunoanastomosis",
                            "Gastrectomía total rara",
                            "Control nutricional previo",
                        ],
                        "puntos": [
                            "Cuando las estrategias endoscópicas fracasan tras varios meses en una fístula crónica estable o coexiste estenosis rígida irreductible en la incisura, se plantea el rescate quirúrgico definitivo. Jamás debe operarse de forma electiva sobre sepsis no controlada ni desnutrición severa sin antes optimizar drenajes y soporte nutricional enteral o parenteral. La colocación previa de una sonda yeyunal distal permite recuperar masa magra y albúmina antes de afrontar una disección compleja.",
                            "La conversión a bypass gástrico en Y de Roux (seccionando el estómago distal a la zona estrecha y anastomosando a un asa alimentaria en Y) transforma la manga de alta presión en un reservorio de baja presión, elimina el obstáculo de la incisura y permite el cierre progresivo de la fístula proximal. Suele asociarse a resección del trayecto fistuloso o cobertura con epiplón vascularizado cuando los tejidos lo permiten.",
                            "Cuando el orificio fistuloso es amplio, fibrótico y rodeado de adherencias densas al bazo o diafragma que hacen peligroso resecar el ángulo de His, la fístulo-yeyunoanastomosis en Y de Roux constituye una alternativa excelente: une un asa yeyunal desfuncionalizada directamente al defecto crónico para derivar sus secreciones sin arriesgar lesión esofágica. Su tasa de éxito en series terciarias supera el 80 % evitando procedimientos esofágicos mutilantes.",
                            "Solo excepcionalmente —ante necrosis extensa, múltiples defectos inseparables o fístula gastrobronquial/pleural incoercible refractaria a reconstrucción— se recurre a gastrectomía total con esofagoyeyunoanastomosis en Y de Roux en un centro terciario altamente especializado. Este rescate extremo exige equipo combinado de cirugía digestiva alta, anestesia experta y nutrición parenteral posoperatoria estrechamente vigilada.",
                        ],
                    },
                    {
                        "titulo": "Desnutrición proteico-calórica severa y déficits de micronutrientes críticos",
                        "rotulos": [
                            "Desnutrición proteica",
                            "Vitaminas A, D, E y K",
                            "Hierro, cobre y zinc",
                            "Tiamina y vitamina B12",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-nutricion-realimentacion-bariatrica",
                            "Monitoreo integral de macronutrientes, vitaminas liposolubles (A, D, E, K), elementos traza y tiamina en pacientes con derivaciones hipoabsortivas.",
                        ),
                        "puntos": [
                            "La desnutrición proteico-calórica grave es la complicación tardía más letal de BPD-DS y SADI-S con asa común demasiado corta o baja ingesta proteica (meta habitual >=80–120 g/día). Se manifiesta por hipoalbuminemia progresiva (<3.0 g/dL), anasarca, diarrea esteatorreica fétida, pérdida muscular acelerada, infecciones y esteatohepatitis o insuficiencia hepática aguda. Los controles analíticos trimestrales durante el primer año y semestrales o anuales posteriormente previenen presentaciones catastróficas silenciosas.",
                            "Las vitaminas liposolubles (A, D, E y K) dependen de la mezcla adecuada de bilis y enzimas pancreáticas con la grasa dietética, que se retrasa hasta el asa común. Su déficit ocasiona ceguera nocturna y xeroftalmía (A), osteomalacia e hiperparatiroidismo secundario con fracturas (D), neuropatía y ataxia espinocerebelosa (E) y coagulopatía con INR elevado (K). Suelen requerirse formulaciones miscibles en agua a dosis altas diseñadas específicamente para malabsorción severa.",
                            "La exclusión del duodeno y yeyuno proximal predispone a anemia ferropénica refractaria (que a menudo requiere hierro intravenoso), además de deficiencia de zinc (alopecia, disgeusia, lesiones periorificiales) y cobre (anemia sideroblástica, neutropenia y mielopatía posterior). Suplementar dosis altas prolongadas de zinc induce metalotioneína intestinal y desencadena déficit secundario de cobre. Por esta razón deben medirse ambos oligoelementos en paralelo cada vez que se ajusten las dosis.",
                            "Finalmente, cualquier cuadro de vómitos prolongados o intolerancia oral obliga a administrar tiamina intravenosa a dosis altas antes de soluciones glucosadas para prevenir encefalopatía de Wernicke irreversible, junto con reposición vitalicia de vitamina B12, ácido fólico y citrato de calcio separado del hierro al menos dos horas. En mujeres en edad fértil es imperativo planear el embarazo con reservas normales y seguimiento obstétrico especializado.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente 18 meses pos-SADI-S consulta por visión borrosa nocturna, equimosis espontáneas y albúmina de 2.4 g/dL con 8 evacuaciones esteatorreicas diarias. ¿Qué grupo vitamínico debes evaluar y reponer de forma prioritaria?",
                            "respuesta": "Las vitaminas liposolubles (especialmente vitamina A por ceguera nocturna y vitamina K por coagulopatía, junto con D y E), además de proteína intensiva, hierro, zinc/cobre y estudio anatómico urgente de la longitud real del asa común.",
                        },
                    },
                    {
                        "titulo": "Cuándo indicar elongación del asa común o reversión anatómica",
                        "rotulos": [
                            "Criterios de falla médica",
                            "Elongación del asa común",
                            "Reversión en casos extremos",
                            "Seguimiento posrevisión",
                        ],
                        "puntos": [
                            "Antes de reoperar a un paciente desnutrido tras BPD-DS o SADI-S se ensaya nutrición intensiva con suplementos hiperproteicos, enzimas pancreáticas cuando existe insuficiencia exocrina funcional, corrección parenteral dirigida de micronutrientes, antidiarreicos y exclusión de causas paralelas como sobrecrecimiento bacteriano, enfermedad celíaca o consumo alcohólico.",
                            "La reintervención trófica se indica ante desnutrición proteico-calórica refractaria (albúmina persistentemente <2.5–3.0 g/dL con edema o sarcopenia grave), hospitalizaciones repetidas por desequilibrio electrolítico, insuficiencia hepática o fibrosis en progresión, diarrea debilitante (>6–8 evacuaciones diarias) o neuropatías carenciales graves pese a adherencia nutricional.",
                            "En BPD-DS suele realizarse elongación del asa común avanzando proximalmente la ileo-ileoanastomosis hacia el asa alimentaria o biliopancreática hasta alcanzar 150–250 cm funcionales (manteniendo parte del efecto metabólico). En SADI-S se deshace la anastomosis duodeno-ileal para reconstruirla más proximalmente extendiendo el asa común (por ejemplo a 400 cm) o se convierte a BGYR si existe reflujo grave.",
                            "La reversión completa a anatomía más fisiológica se reserva para hepatopatía progresiva severa, embarazo de alto riesgo refractario con restricción fetal grave o desnutrición intratable tras fracaso de elongación. Conviene acompañar estas cirugías con soporte nutricional parenteral preoperatorio transitorio para reducir dehiscencia e infección.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente pos-BPD-DS con asa común de 75 cm ingresa por tercera vez en seis meses con anasarca, albúmina de 2.1 g/dL, elevación de transaminasas e incapacidad para caminar pese a nutrición hiperproteica documentada. ¿Cuál es la decisión quirúrgica correcta?",
                            "respuesta": "Optimizar transitoriamente con soporte nutricional intensivo (enteral o parenteral) y programar elongación quirúrgica del asa común (hasta >=200–250 cm) o conversión/reversión antes de que evolucione a insuficiencia hepática terminal.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen de bariátrica de alta complejidad y rescate",
                    "columnas": ["Escenario clínico", "Anatomía / causa central", "Intervención preferente", "Clave de seguridad"],
                    "filas": [
                        ["BPD-DS clásico", "Dos anastomosis, asa común 75–100 cm", "IMC >=50 o falla de LSG sin reflujo", "Máximo riesgo proteico y liposoluble"],
                        ["SADI-S", "Una anastomosis duodeno-ileal", "Asa común obligatoria >=250–300 cm", "No corrige reflujo grave ni Barrett"],
                        ["Fístula crónica pos-LSG", "Estenosis distal en incisura angularis", "Dilatación + doble pigtail/vacío/septotomía", "No cerrar sin descomprimir el tubo"],
                        ["Fístula refractaria", "Orificio epitelizado / estenosis rígida", "BGYR o fístulo-yeyunoanastomosis en Y", "Controlar sepsis y nutrir antes"],
                        ["Desnutrición severa", "Asa común insuficiente o hipoingesta", "Elongación de asa común o reversión", "Vigilar A, D, E, K, hierro, cobre y zinc"],
                    ],
                },
                "banderas_rojas": [
                    "Construir un SADI-S con asa común menor de 200 cm, disparando desnutrición proteica severa e insuficiencia hepática.",
                    "Intentar cerrar con clips o sutura una fístula proximal pos-LSG sin diagnosticar ni dilatar antes la estenosis distal en la incisura.",
                    "Indicar SADI-S o BPD-DS en un paciente sin adherencia comprobada, con esófago de Barrett o incapacidad de costear suplementos vitalicios.",
                    "Suplementar dosis crónicas elevadas de zinc sin vigilar cobre sérico, precipitando neutropenia y mielopatía irreversible.",
                    "Demorar la elongación del asa común en un paciente con anasarca, albúmina <2.5 g/dL y hepatopatía progresiva refractaria.",
                ],
                "perlas": [
                    "En SADI-S, medir retrógradamente desde el ciego un asa común >=250–300 cm equilibra potencia metabólica y seguridad nutricional.",
                    "La preservación pilórica en BPD-DS y SADI-S atenúa el vaciamiento rápido, pero no elimina el riesgo severo de malabsorción.",
                    "Toda fístula proximal pos-LSG tiene una estenosis distal en la incisura hasta demostrar lo contrario.",
                    "El drenaje interno con doble pigtail, la septotomía y el vacío endoluminal evitan cirugías mórbidas en fístulas crónicas estables.",
                    "Si el ángulo de His es inoperable por fibrosis, la fístulo-yeyunoanastomosis en Y de Roux salva la esofagogastrectomía.",
                    "Vigilar vitaminas A, D, E y K junto con hierro, cobre, zinc y proteína previene complicaciones neurológicas, óseas y hepáticas.",
                ],
            },
            "guion": {
                "entrada": "En este cuarto tema revisamos la cirugía bariátrica de alta complejidad y sus rescates más delicados: la anatomía de BPD-DS frente a SADI-S, el manejo endoscópico y quirúrgico de las fístulas gástricas crónicas posmanga, la vigilancia nutricional extrema y cuándo elongar o revertir un asa común.",
                "puentes": [
                    "Comparemos primero la anatomía de BPD-DS clásico y SADI-S, subrayando por qué la longitud del asa común define la seguridad.",
                    "Revisemos la evaluación multidisciplinaria preoperatoria y por qué no todo paciente califica para un procedimiento hipoabsortivo.",
                    "Entremos al manejo endoscópico de las fístulas crónicas posmanga: estenosis de incisura, doble pigtail, septotomía y vacío endoluminal.",
                    "Veamos cuándo escalar al rescate quirúrgico mediante bypass en Y de Roux, fístulo-yeyunoanastomosis o gastrectomía total excepcional.",
                    "Repasemos la desnutrición proteico-calórica severa y el panel crítico de vitaminas liposolubles, hierro, cobre, zinc y tiamina.",
                    "Cerraremos con los criterios precisos para indicar elongación de asa común o reversión anatómica en desnutrición refractaria.",
                ],
                "cierre": "La potencia metabólica exige respeto proporcional por la fisiología nutricional. Mide bien el asa común, resuelve siempre la estenosis antes que la fístula y elonga oportunamente antes de que la desnutrición dañe irreversiblemente el hígado.",
            },
            "tarjetas": [
                card("¿Qué longitud mínima de asa común se recomienda en un SADI-S para prevenir desnutrición proteico-calórica grave?", "Al menos 250 a 300 centímetros medidos en sentido retrógrado desde la válvula ileocecal (preferentemente 300 cm en mayor riesgo nutricional)."),
                card("¿Cuántas anastomosis entéricas requiere un BPD-DS clásico frente a un SADI-S?", "El BPD-DS clásico exige dos anastomosis (duodeno-ileal e ileo-ileal con asa común de 75–100 cm); el SADI-S simplifica a una sola anastomosis duodeno-ileal en asa."),
                card("¿Qué estructura anatómica preservan tanto BPD-DS como SADI-S a diferencia del bypass gástrico en Y de Roux?", "El esfínter pilórico, lo que regula el vaciamiento gástrico y atenúa el síndrome de vaciamiento rápido (dumping)."),
                card("¿Qué hallazgo esofágico contraindica elegir SADI-S en lugar de BGYR tras falla de manga gástrica?", "Reflujo gastroesofágico severo refractario, esofagitis avanzada o esófago de Barrett, escenarios donde el BGYR es superior."),
                card("¿Qué anomalía distal perpetúa la mayoría de las fístulas proximales crónicas del ángulo de His tras manga gástrica?", "Una estenosis, torsión o acodamiento en la incisura angularis que eleva la presión intragástrica y empuja secreciones hacia el defecto."),
                card("¿Cómo actúa el drenaje endoscópico interno con catéteres doble pigtail en una fístula crónica estable pos-LSG?", "Mantiene la cavidad perigástrica descomprimida hacia la luz, colapsa el absceso y permite granulación gradual sin necesidad inmediata de cirugía mayor."),
                card("¿En qué consiste la septotomía endoscópica para cavidades fistulosas crónicas posmanga gástrica?", "En dividir el tabique fibroso interpuesto entre el tubo gástrico y la cavidad crónica para transformar ambos en una sola cavidad ampliamente drenada."),
                card("¿Qué alternativa quirúrgica preserva el esófago cuando una fístula proximal crónica es demasiado fibrótica para resecar el ángulo de His?", "La fístulo-yeyunoanastomosis en Y de Roux, derivando directamente el orificio fistuloso hacia un asa yeyunal desfuncionalizada."),
                card("¿Qué cuatro vitaminas liposolubles presentan mayor riesgo de deficiencia en BPD-DS y SADI-S y sus signos típicos?", "A (ceguera nocturna), D (osteomalacia/fracturas), E (neuropatía/ataxia) y K (coagulopatía con INR prolongado)."),
                card("¿Qué meta diaria aproximada de ingesta proteica se recomienda tras procedimientos hipoabsortivos como BPD-DS o SADI-S?", "Habitualmente de 80 a 120 gramos de proteína diarios, vigilando albúmina y prealbúmina de forma seriada."),
                card("¿Qué deficiencia de oligoelemento se manifiesta con neutropenia, anemia y mielopatía cuando hay exceso prolongado de suplementos de zinc?", "Deficiencia de cobre, ya que el exceso de zinc induce metalotioneína intestinal que secuestra y bloquea la absorción de cobre."),
                card("¿Cuáles son las indicaciones principales para realizar elongación de asa común o reversión tras BPD-DS o SADI-S?", "Desnutrición proteico-calórica refractaria con hipoalbuminemia y edema, diarrea intratable, insuficiencia hepática progresiva o neuropatías carenciales graves."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Un hombre con IMC de 54 kg/m² y diabetes tipo 2 refractaria presenta reganancia severa cuatro años después de una manga gástrica sin reflujo ni Barrett, con adherencia demostrada al seguimiento. Se propone SADI-S. ¿Qué longitud de asa común es segura según las guías?",
                    [
                        ("75 a 100 cm medidos desde el ciego", False, "Longitud propia de BPD-DS con dos anastomosis; en SADI-S provoca desnutrición catastrófica."),
                        ("250 a 300 cm medidos retrógradamente desde la válvula ileocecal", True, "Exacto: en SADI-S toda la ingesta comparte el canal común y medir >=250–300 cm previene malnutrición proteica grave."),
                        ("120 cm medidos desde el ángulo de Treitz", False, "El conteo en SADI-S debe hacerse retrógradamente desde el ciego para conocer con exactitud el segmento absortivo."),
                        ("40 cm distales a la unión ileocecal", False, "Fisiológicamente letal y causante de síndrome de intestino corto severo."),
                    ],
                ),
                preg(
                    2,
                    "Una paciente presenta una fístula proximal en el ángulo de His 16 semanas después de una manga gástrica. La serie contrastada evidencia estenosis de 5 mm en la incisura angularis y una colección estable de 4 cm drenada hacia la luz. ¿Cuál es la prioridad terapéutica?",
                    [
                        ("Corregir la estenosis distal mediante dilatación/endoprótesis y drenar internamente la colección (doble pigtail, septotomía o vacío endoluminal)", True, "Correcto: descomprimir el tubo gástrico y mantener drenaje interno resuelve la mayoría de las fístulas crónicas estables."),
                        ("Colocar únicamente clips endoscópicos sobre el orificio proximal sin tocar la incisura", False, "Fracasará sistemáticamente mientras la estenosis distal mantenga presión intragástrica elevada."),
                        ("Indicar dieta oral sólida para ensanchar mecánicamente el paso", False, "Aumenta el escape hacia la fístula y desencadena sepsis."),
                        ("Ejecutar gastrectomía total inmediata de urgencia sin intentar endoscopía", False, "Desproporcionado en una paciente hemodinámicamente estable."),
                    ],
                ),
                preg(
                    3,
                    "Tras cinco meses de intentos endoscópicos fallidos en una paciente estable con fístula crónica proximal pos-LSG y estenosis rígida irreductible en la incisura, ¿qué intervención quirúrgica resuelve el problema mecánico cuando el ángulo de His es abordable?",
                    [
                        ("Realizar una segunda manga gástrica aún más estrecha", False, "Eleva más la presión intraluminal y agrava la fístula."),
                        ("Convertir a SADI-S conservando intacta la estenosis en la incisura", False, "SADI-S no descomprime el tubo gástrico proximal ni corrige la estenosis."),
                        ("Convertir a bypass gástrico en Y de Roux seccionando distalmente a la estenosis para crear un reservorio de baja presión (o fístulo-yeyunoanastomosis si fibrosis extrema)", True, "Exacto: ambos recursos en Y de Roux resuelven el gradiente de presión y logran curación definitiva."),
                        ("Retirar únicamente el puerto de drenaje abdominal y observar en domicilio", False, "Provoca recidiva del absceso y sepsis crónica."),
                    ],
                ),
                preg(
                    4,
                    "Un varón de 43 años operado de SADI-S hace dos años desarrolla debilidad progresiva en miembros inferiores, ceguera nocturna e INR de 2.3 sin tomar anticoagulantes. ¿Qué déficits explican este cuadro?",
                    [
                        ("Exceso tóxico de vitamina C y ácido fólico", False, "No provocan ceguera nocturna ni coagulopatía."),
                        ("Déficit de vitaminas liposolubles: vitamina A (ceguera nocturna), K (coagulopatía) y E (neuropatía/ataxia), habitualmente acompañado de déficit de D", True, "Correcto: los procedimientos hipoabsortivos retrasan la emulsificación biliar de grasas comprometiendo las cuatro vitaminas liposolubles."),
                        ("Hipercalcemia primaria por exceso de citrato de calcio", False, "No explica el cuadro visual ni la coagulopatía."),
                        ("Alergia tardía al material de titanio de las grapas", False, "No produce estos síndromes carenciales."),
                    ],
                ),
                preg(
                    5,
                    "Una paciente dos años después de un BPD-DS presenta tres hospitalizaciones en cinco meses por edema generalizado, albúmina de 2.2 g/dL, 10 evacuaciones esteatorreicas diarias y elevación de transaminasas pese a suplementación proteica oral supervisada. ¿Cuál es la conducta indicada?",
                    [
                        ("Acortar aún más el asa común a 40 cm para bajar la grasa", False, "Aceleraría la falla hepática y la muerte."),
                        ("Indicar solo loperamida y dar de alta sin cambios anatómicos", False, "No revierte la malabsorción proteica severa ni el daño hepático."),
                        ("Colocar una banda gástrica ajustable sobre la manga", False, "Disminuye aún más la ingesta proteica empeorando la desnutrición."),
                        ("Estabilizar con nutrición intensiva transitoria (enteral o parenteral) y realizar elongación quirúrgica del asa común o reversión", True, "Correcto: la desnutrición proteica refractaria con afectación hepática exige elongación trófica oportuna."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál es la ventaja fisiológica fundamental de conservar el píloro en el BPD-DS y el SADI-S frente a una gastroyeyunoanastomosis sin píloro?",
                    [
                        ("Elimina por completo la necesidad de tomar hierro o vitaminas liposolubles", False, "El riesgo de déficit nutricional continúa siendo muy alto."),
                        ("Permite ingerir cualquier volumen de líquidos azucarados sin efecto calórico", False, "Falso; la ingesta calórica líquida excesiva contribuye a reganancia."),
                        ("Regula el vaciamiento gástrico hacia el intestino y atenúa el síndrome de vaciamiento rápido (dumping) y las úlceras marginales", True, "Exacto: el píloro intacto mantiene control fisiológico del paso quimo-gástrico."),
                        ("Evita totalmente las complicaciones tromboembólicas posoperatorias", False, "La profilaxis tromboembólica sigue siendo igual de rigurosa."),
                    ],
                ),
                preg(
                    7,
                    "Una mujer pos-LSG con fístula crónica presenta gran fibrosis perigástrica adherida al diafragma y al bazo; el orificio fistuloso de 12 mm es maduro y no cede con terapia de vacío. ¿Qué técnica quirúrgica ofrece un rescate seguro sin arriesgar lesión esofágica?",
                    [
                        ("Esofagectomía total de urgencia en una sola etapa sin drenaje", False, "Morbimortalidad excesiva si puede emplearse una derivación conservadora."),
                        ("Sutura simple primaria con seda sin reforzar ni descomprimir", False, "Alto índice de dehiscencia recurrente en bordes fibrosos crónicos."),
                        ("Aplicar pegamento de cianoacrilato por vía percutánea", False, "No cura fístulas gástricas grandes con alta presión."),
                        ("Fístulo-yeyunoanastomosis en Y de Roux sobre el defecto crónico desfuncionalizado", True, "Correcto: anastomosa un asa yeyunal al orificio maduro para drenar con seguridad evitando disección peligrosa del ángulo de His."),
                    ],
                ),
                preg(
                    8,
                    "Un paciente pos-BPD-DS toma por su cuenta 100 mg diarios de zinc elemental durante un año para frenar la caída de cabello. Ahora desarrolla neutropenia, anemia y marcha atáxica. ¿Qué mecanismo fisiopatológico explica el cuadro?",
                    [
                        ("El zinc en exceso induce metalotioneína en el enterocito, la cual fija e impide la absorción intestinal de cobre", True, "Exacto: la deficiencia secundaria de cobre causa anemia, neutropenia y mielopatía posterior grave."),
                        ("El zinc bloquea la secreción de bilis hepática produciendo ictericia obstructiva", False, "No es el mecanismo de la ataxia y neutropenia por zinc."),
                        ("El zinc destruye las células parietales eliminando la pepsina gástrica", False, "El trastorno clásico es el bloqueo absortivo del cobre."),
                        ("El zinc convierte la tiamina en un metabolito tóxico cerebral", False, "Falso; el conflicto metabólico es específicamente con la absorción de cobre."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Fístula crónica posmanga y rescate en desnutrición hipoabsortiva",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una paciente de 41 años con fístula proximal de 10 mm tres meses después de una manga gástrica; ya está afebril y con colección de 3 cm contenida. La serie muestra clara estenosis de 5 mm en la incisura angularis. ¿Qué haces primero?",
                        "opciones": [
                            {"t": "Intentar cierre directo con clips metálicos sin evaluar la incisura", "ok": False, "ir": "n1", "fb": "Condenado al fracaso por la alta presión intragástrica proximal."},
                            {"t": "Dilatar la estenosis distal de la incisura y establecer drenaje endoscópico interno (doble pigtail, septotomía o vacío endoluminal) junto con soporte nutricional", "ok": True, "ir": "n2", "fb": "Excelente estrategia: resuelves el gradiente de presión que perpetúa la fístula antes de pensar en cirugía mayor."},
                            {"t": "Hacer directamente una gastrectomía total urgente", "ok": False, "ir": "n1", "fb": "Demasiado mórbido antes de agotar la vía endoscópica en paciente estable."},
                        ],
                    },
                    "n2": {
                        "texto": "Dos semanas después valoras en consulta a un paciente distinto: IMC previo 55, sin reflujo, ahora con reganancia pos-LSG y diabetes descontrolada; se plantea conversión a SADI-S. ¿Qué detalle técnico y qué compromiso son obligatorios?",
                        "opciones": [
                            {"t": "Construir un asa común de 90 cm sin exigir seguimiento de laboratorio", "ok": False, "ir": "n2", "fb": "Receta segura para desnutrición proteica letal."},
                            {"t": "Convertir a banda gástrica sobre la manga previa", "ok": False, "ir": "n2", "fb": "No aporta la potencia metabólica requerida y genera obstrucción."},
                            {"t": "Medir retrógradamente un asa común >=250–300 cm desde el ciego y exigir compromiso estricto de proteína y monitoreo vitalicio de A, D, E, K, hierro, cobre y zinc", "ok": True, "ir": "n3", "fb": "Criterio seguro y alineado con las guías IFSO/ASMBS."},
                        ],
                    },
                    "n3": {
                        "texto": "Por último, acude un paciente 20 meses pos-BPD-DS (asa común de 75 cm) con anasarca, albúmina de 2.1 g/dL, 10 evacuaciones esteatorreicas diarias e INR 2.1 pese a nutrición oral optimizada. ¿Cuál es tu decisión?",
                        "opciones": [
                            {"t": "Estabilizar con nutrición intensiva transitoria (incluida vitamina K y proteína) y programar elongación quirúrgica del asa común (o reversión si falla hepática progresiva)", "ok": True, "ir": "fin", "fb": "Conducta oportuna que previene falla hepática y muerte por desnutrición refractaria."},
                            {"t": "Esperar otros seis meses sin intervención quirúrgica", "ok": False, "ir": "n3", "fb": "Alto riesgo de insuficiencia hepática irreversible y sepsis."},
                            {"t": "Acortar el asa común para mejorar la absorción", "ok": False, "ir": "n3", "fb": "Error anatómico grave: acortarla empeora la malabsorción."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Tema completado. Dominas anatomía BPD-DS/SADI-S, escalera endoscópico-quirúrgica para fístula crónica pos-LSG y manejo de desnutrición severa.",
                    },
                },
            },
            "guias": [
                {"nombre": "Eisenberg D et al. — ASMBS/IFSO 2022 Indications for Metabolic and Bariatric Surgery (SOARD)", "anio": 2022, "url": "https://doi.org/10.1016/j.soard.2022.08.013"},
                {"nombre": "Brown WA et al. — IFSO Position Statement Update on SADI-S/OADS", "anio": 2021, "url": "https://doi.org/10.1007/s11695-020-05134-7"},
                {"nombre": "Ponce de Leon-Ballesteros G et al. — IFSO Position Statement Update 2023 on SADI-S/SADS", "anio": 2024, "url": "https://doi.org/10.1007/s11695-024-07490-0"},
                {"nombre": "Surve A et al. — MBSAQIP Comparative Safety Analysis of SADI-S (SOARD)", "anio": 2022, "url": "https://doi.org/10.1016/j.soard.2022.08.016"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b2-evaluacion-nuevas-tecnologias",
            "numero": 5,
            "anio": "R4",
            "bloque": 2,
            "titulo": "Evaluación crítica de nuevas tecnologías quirúrgicas",
            "subtitulo": "Curvas de aprendizaje y análisis CUSUM, costo-efectividad y costo-utilidad (ICER y QALY), marco IDEAL frente al bombo comercial, tecnovigilancia COFEPRIS/NOM-240, privacidad LFPDPPP, conflictos de interés y credencialización hospitalaria",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Metodología CUSUM (adquisición/competencia/maestría), ICER y QALY con costos ocultos, marco IDEAL frente a mercadotecnia, tecnovigilancia NOM-240/COFEPRIS, privacidad LFPDPPP y credencialización",
            "preguntaInicial": "Un proveedor ofrece a tu hospital una plataforma de energía inteligente e inteligencia artificial intraoperatoria prometiendo 'cero fugas y menor estancia' con base en una serie patrocinada de 28 casos: ¿en qué fase del marco IDEAL se halla esa evidencia, cómo monitorearías tu curva de aprendizaje mediante CUSUM, qué costos incluirías en el ICER/QALY real y qué obligaciones éticas y regulatorias mexicanas deben cumplirse antes de adoptarla?",
            "resumen": {
                "intro": "El cirujano general del último año no solo se gradúa como ejecutor técnico: también debe actuar como guardián científico, financiero y ético de los recursos hospitalarios. Cada año emergen plataformas robóticas, dispositivos de energía, engrapadoras motorizadas y algoritmos de inteligencia artificial promovidos con mercadotecnia agresiva y evidencia prematura. Evaluar críticamente curvas de aprendizaje, costos reales, marcos metodológicos y regulación sanitaria protege tanto a los pacientes como la sostenibilidad de los sistemas de salud. Desarrollar este escepticismo constructivo evita modas costosas que desvían presupuestos esenciales de atención básica y segura.",
                "secciones": [
                    {
                        "titulo": "Curvas de aprendizaje quirúrgicas y metodología CUSUM",
                        "rotulos": [
                            "Tres fases de aprendizaje",
                            "Cálculo visual CUSUM",
                            "Ajuste por riesgo",
                            "Protección del paciente",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b2-svg-nuevas-tecnologias",
                            "Marco integral para evaluar innovación quirúrgica: CUSUM, ICER/QALY, fases IDEAL, tecnovigilancia COFEPRIS y credencialización.",
                        ),
                        "puntos": [
                            "Toda tecnología quirúrgica nueva introduce una curva de aprendizaje que atraviesa tres fases reconocibles: adquisición inicial (pendiente ascendente con tiempos largos, mayor conversión y mayor variabilidad técnica), competencia (meseta estable donde los desenlaces igualan al estándar) y maestría (capacidad de resolver casos complejos conservando seguridad óptima). La duración real difiere según la experiencia previa del operador, la complejidad anatómica y el volumen mensual del equipo.",
                            "Evaluar promedios simples por bloques de diez casos oculta picos peligrosos de complicaciones. La gráfica de suma acumulada (CUSUM) grafica caso por caso la diferencia entre el resultado observado y una meta estándar; cada complicación o retraso eleva la curva y cada éxito la desciende, permitiendo detectar precozmente desviaciones anómalas antes de acumular daño. Al definir límites de control estadísticos se activan revisiones oportunas de causa raíz sin esperar el informe anual.",
                            "Una variante indispensable es el CUSUM ajustado por riesgo (RA-CUSUM), porque evita penalizar injustamente al cirujano experto que asume pacientes de mayor complejidad (por ejemplo, IWATE altos o tumores localmente avanzados) y revela si un exceso de fugas realmente responde a falla técnica y no a la gravedad basal. Resulta igualmente útil para comparar equipos o sedes hospitalarias con perfiles poblacionales heterogéneos.",
                            "Reducir el impacto de la fase inicial sobre los pacientes requiere simulación estructurada, observación de casos, acompañamiento por un mentor (proctoring) y selección progresiva de complejidad. El consentimiento informado debe transparentar con honestidad la experiencia real del equipo con el nuevo dispositivo. Ocultar que se trata de un caso inicial vulnera la autonomía del paciente y mina la confianza institucional ante cualquier evento adverso.",
                        ],
                    },
                    {
                        "titulo": "Análisis económico: costo-efectividad, costo-utilidad, ICER y QALY",
                        "rotulos": [
                            "QALY y razón ICER",
                            "Costos de capital ocultos",
                            "Estancia y complicaciones",
                            "Perspectiva del pagador",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-farmacoeconomia-qaly",
                            "Principios de evaluación económica en salud: cálculo de razón de costo-efectividad incremental (ICER), años de vida ajustados por calidad (QALY) y umbral de pago.",
                        ),
                        "puntos": [
                            "Una tecnología clínicamente eficaz no es automáticamente eficiente. El análisis de costo-utilidad mide el beneficio en años de vida ajustados por calidad (QALY), combinando supervivencia y calidad funcional, mientras la razón de costo-efectividad incremental (ICER) divide el costo adicional de la nueva técnica entre los QALY ganados frente al comparador estándar. En cambio, el análisis de costo-efectividad simple suele expresarse en unidades clínicas directas como complicaciones evitadas o años de vida ganados.",
                            "El error contable más común consiste en comparar únicamente el precio del insumo inmediato. Un análisis riguroso contabiliza el costo de adquisición de capital amortizado por años de vida útil, contratos anuales de mantenimiento, capacitación del personal, consumibles desechables por caso, esterilización y minutos extra de ocupación de quirófano. También incluye costos de infraestructura eléctrica, adecuación arquitectónica y renovación periódica de software licenciado.",
                            "Estos costos se contraponen a los ahorros reales verificados por evidencia independiente —no por proyecciones comerciales—: menor estancia hospitalaria, menos reingresos, menor uso de cuidados intensivos y menos complicaciones mayores como fugas o infecciones. Si una tecnología cara solo ahorra 15 minutos de piel a piel sin cambiar desenlaces, su ICER suele superar el umbral aceptable. Conviene además realizar análisis de sensibilidad variando volumen anual de casos y precios de consumibles.",
                            "Además, importa definir la perspectiva económica: para el hospital público importa el presupuesto anual de operación; para el paciente, el gasto de bolsillo; y para el sistema social, el retorno laboral y la incapacidad. Una innovación debe demostrar sostenibilidad local, sobre todo en entornos con recursos limitados. Una tecnología costeable en un hospital de altísimo volumen puede resultar ruinosamente ineficiente en un centro comunitario pequeño.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una plataforma nueva cuesta $50,000 MXN adicionales por paciente respecto a laparoscopía y gana en promedio 0.05 QALY por caso. ¿Cuál es su ICER y qué implica críticamente?",
                            "respuesta": "ICER = $50,000 / 0.05 = $1,000,000 MXN por QALY ganado. Debe contrastarse contra el umbral local de disposición a pagar (habitualmente 1 a 3 PIB per cápita); si lo supera sin beneficios diferenciales adicionales, no resulta costo-efectiva.",
                        },
                    },
                    {
                        "titulo": "Evidencia de resultados a largo plazo frente al bombo comercial (marco IDEAL)",
                        "rotulos": [
                            "Cinco etapas IDEAL",
                            "Energía y engrapadoras",
                            "Inteligencia artificial",
                            "Sesgos de publicación",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b3-ia-cdss-sesgos",
                            "Evaluación crítica de sistemas de inteligencia artificial intraoperatoria, sesgos de entrenamiento, sobreajuste y necesidad de validación externa prospectiva.",
                        ),
                        "puntos": [
                            "El marco internacional IDEAL (Idea, Desarrollo, Exploración, Evaluación y Largo plazo) nació para frenar la adopción desordenada de innovaciones quirúrgicas. Exige que una técnica recién descrita (etapa 1–2a) se evalúe en registros prospectivos antes de saltar a estudios multicéntricos (etapa 2b), ensayos aleatorizados pragmáticos (etapa 3) y vigilancia tardía (etapa 4). Su actualización de 2019 extendió estos mismos principios a dispositivos implantables, plataformas robóticas y software clínico.",
                            "Gran parte del bombo comercial se apoya en series retrospectivas pequeñas con desenlaces sustitutos (sangrado de 20 mL menos o comodidad subjetiva). Al evaluar energía ultrasónica/bipolar avanzada, engrapadoras motorizadas o nuevas plataformas robóticas, el cirujano debe exigir resultados clínicamente relevantes a largo plazo: recurrencia oncológica, hernia incisional, estenosis, calidad de vida y reoperaciones. Un desenlace sustituto brillante no garantiza mejor supervivencia ni menor dolor meses después.",
                            "La inteligencia artificial intraoperatoria (por ejemplo, reconocimiento automático de la visión crítica de seguridad) promete reducir lesiones biliares, pero sufre riesgos específicos: sesgo de conjunto de entrenamiento (datos tomados solo en un país o equipo), sobreajuste, opacidad algorítmica y degradación de desempeño en anatomías inflamatorias o sangrado intenso. Ningún algoritmo debe actuar sin supervisión humana competente ni reemplazar la responsabilidad legal del cirujano tratante.",
                            "Antes de comprar equipos costosos conviene rastrear el sesgo de publicación (las series negativas rara vez se publican), el tamaño muestral real, la independencia del financiamiento y si existe replicación externa en hospitales similares al propio. La innovación genuina soporta escrutinio metodológico independiente. Asimismo, comparar contra el mejor estándar laparoscópico actual evita sesgos frente a controles abiertos obsoletos.",
                        ],
                    },
                    {
                        "titulo": "Seguridad tecnológica, ciberseguridad, privacidad LFPDPPP y tecnovigilancia COFEPRIS",
                        "rotulos": [
                            "Fallas y respaldo manual",
                            "Tecnovigilancia NOM-240",
                            "Ciberseguridad médica",
                            "Privacidad LFPDPPP",
                        ],
                        "puntos": [
                            "Ningún dispositivo complejo está exento de falla: atasco de engrapadoras, quemadura térmica por acoplamiento capacitivo, interrupción de software, pérdida de calibración óptica o falla de batería. Todo quirófano debe contar con planes de contingencia inmediata, respaldo instrumental convencional y verificación preoperatoria documentada. La capacitación técnica debe incluir resolución manual de atascos y desconexión segura bajo estrés.",
                            "En México, la tecnovigilancia de dispositivos médicos se rige por la NOM-240-SSA1-2012 bajo rectoría de COFEPRIS. Todo incidente adverso o cuasifalla relacionada con un equipo quirúrgico —aunque no haya causado muerte— debe preservarse (sin desechar el insumo defectuoso ni borrar registros) y notificarse al titular del registro y a la autoridad sanitaria. Esta trazabilidad permite alertas tempranas y retiros de lotes defectuosos que protegen a otros hospitales.",
                            "Los quirófanos conectados a la nube, los sistemas de grabación endoscópica y los asistentes de IA abren una nueva superficie de riesgo: ciberataques tipo secuestro de datos (ransomware), accesos remotos no autorizados y caídas de red durante procedimientos activos. El departamento de ingeniería biomédica y tecnologías de información debe auditar segmentación de red y actualizaciones. Todo quirófano moderno debe poder operar de forma segura incluso si pierde conectividad externa.",
                            "Adicionalmente, los videos quirúrgicos, imágenes anatómicas identificables y registros electrónicos contienen datos personales sensibles protegidos por la Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP) y normas del expediente clínico. Se exige consentimiento informado expreso, anonimización estricta y prohibición de subir videos de pacientes a servidores personales o redes sociales. El incumplimiento acarrea responsabilidad administrativa, civil y ética grave para el médico y el hospital.",
                        ],
                    },
                    {
                        "titulo": "Conflictos de interés de la industria y ética en la adopción tecnológica",
                        "rotulos": [
                            "Tipos de conflicto",
                            "Declaración transparente",
                            "Presión del paciente",
                            "Ética de la investigación",
                        ],
                        "puntos": [
                            "Los conflictos de interés financieros (honorarios por consultoría, pagos como conferencista o mentor de la industria, regalías por patentes, acciones o patrocinio de viajes) no invalidan automáticamente un estudio, pero influyen de forma documentada en conclusiones favorables y en la velocidad de adopción hospitalaria. Incluso incentivos indirectos como becas de viaje o préstamos gratuitos de demostración generan sesgos de reciprocidad difíciles de advertir sin transparencia externa.",
                            "Cualquier cirujano que integre comités de compras, redacta guías o promueve un nuevo equipo ante directivos o residentes debe realizar una declaración escrita y pública de conflictos de interés, absteniéndose de votar en la adquisición de productos comercializados por compañías con las que mantiene relación económica. Cuando la institución carece de esta regla, las decisiones presupuestarias terminan respondiendo a presión comercial antes que a necesidad epidemiológica.",
                            "El mercadeo directo al público suele crear expectativas irreales ('cirugía sin dolor, sin cicatriz y sin riesgos'). El profesional tiene el deber ético de contrarrestar ese sesgo durante el consentimiento informado, explicando alternativas probadas, incertidumbre sobre resultados tardíos y posibles costos adicionales de bolsillo. La confianza clínica se consolida ofreciendo siempre información balanceada y verificable.",
                            "Asimismo, si un cirujano propone una modificación técnica no estandarizada fuera de indicación aprobada, debe distinguir claramente entre innovación terapéutica excepcional y protocolo de investigación formal, sometiendo el proyecto al comité de ética en investigación con registro previo y monitoreo de eventos adversos. Solo así la innovación beneficia genuinamente al paciente y construye conocimiento reproducible para toda la especialidad.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una colectomía falla el disparo de una engrapadora motorizada dejando medio colon abierto y ocasionando contaminación peritoneal. Una vez resuelta la urgencia, ¿qué haces con el cartucho y el dispositivo defectuosos?",
                            "respuesta": "No desecharlos: resguardar el dispositivo, cartucho y empaque con número de lote, documentar objetivamente el incidente en el expediente y emitir reporte formal de tecnovigilancia interna y ante COFEPRIS conforme a la NOM-240-SSA1-2012.",
                        },
                    },
                    {
                        "titulo": "Credencialización, privilegios hospitalarios y mantenimiento de competencias",
                        "rotulos": [
                            "Privilegios basados en datos",
                            "Supervisión y proctoring",
                            "Recredencialización periódica",
                            "Rol del cirujano R4",
                        ],
                        "puntos": [
                            "La licencia médica general o el título de especialista no otorgan automáticamente privilegios para operar cualquier plataforma avanzada. Un programa de credencialización hospitalaria seguro distingue privilegios iniciales (tras curso certificado, simulación y mentoría presencial) de privilegios autónomos sostenidos en resultados auditados. Este filtro protege al paciente y respalda jurídicamente al hospital frente a controversias por impericia.",
                            "Para mantener privilegios activos en procedimientos complejos como cirugía robótica, TaTME o hepatectomía laparoscópica se exige un volumen anual mínimo documentado, revisión periódica de tasas de conversión, sangrado, reoperaciones y mortalidad, y cumplimiento de educación médica continua libre de sesgo comercial. La recertificación periódica evita la erosión silenciosa de destrezas poco practicadas.",
                            "Si un cirujano deja de realizar una técnica durante meses o su gráfica CUSUM evidencia deterioro sostenido de seguridad, el comité de credenciales debe suspender temporalmente la autonomía y activar un plan constructivo de acompañamiento o reentrenamiento, priorizando la cultura justa por encima de lo punitivo. Acompañar oportunamente al colega suele recuperar desempeño seguro sin expulsión innecesaria.",
                            "Al egresar como Cirujano General, adoptar nuevas tecnologías con espíritu crítico significa hacer siempre cinco preguntas: qué evidencia independiente la respalda, dónde estamos en la curva de aprendizaje, cuál es su ICER real, cómo protegemos seguridad y datos, y quién asume los conflictos de interés.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un colega que completó un curso de fin de semana patrocinado por el fabricante solicita privilegios autónomos inmediatos para realizar gastrectomías robóticas. ¿Qué postura debe adoptar el comité de credenciales?",
                            "respuesta": "Denegar privilegios autónomos inmediatos y exigir un proceso escalonado: formación en simulación, casos guiados por mentor certificado (proctoring), auditoría inicial de resultados y verificación de volumen mínimo antes de otorgar autonomía.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Lista de verificación crítica para evaluar tecnología quirúrgica",
                    "columnas": ["Dimensión", "Herramienta / norma", "Pregunta decisiva", "Bandera de cautela"],
                    "filas": [
                        ["Aprendizaje", "CUSUM / RA-CUSUM", "¿Cuántos casos y cuál es la desviación actual?", "Promedios globales que ocultan picos de daño"],
                        ["Economía", "ICER y QALY", "¿Incluye capital, mantenimiento y desechables?", "Evaluar solo 'estancia' con cifras del fabricante"],
                        ["Evidencia", "Marco IDEAL (1–4)", "¿Hay ensayos independientes a largo plazo?", "Series pequeñas patrocinadas sin comparador"],
                        ["Seguridad y datos", "NOM-240 / LFPDPPP", "¿Se notifican fallas y se anonimiza video?", "Tirar dispositivo defectuoso o subir video a redes"],
                        ["Gobernanza", "Credencialización", "¿Hay proctoring, volumen mínimo y COI declarado?", "Privilegios autónomos tras curso de fin de semana"],
                    ],
                },
                "banderas_rojas": [
                    "Adquirir tecnología de alto capital apoyándose únicamente en folletos o series retrospectivas financiadas por el fabricante.",
                    "Desechar un dispositivo quirúrgico defectuoso tras un incidente adverso omitiendo el reporte de tecnovigilancia COFEPRIS (NOM-240).",
                    "Compartir videos o fotografías intraoperatorias identificables en aplicaciones personales o redes sociales violando la LFPDPPP.",
                    "Participar en comités de compra de equipos sin declarar públicamente conflictos de interés ni abstenerse en la votación.",
                    "Otorgar privilegios autónomos en plataformas robóticas o transanales tras un curso breve sin mentoría ni auditoría CUSUM.",
                ],
                "perlas": [
                    "La curva CUSUM detecta en tiempo real deterioros de desempeño antes de que se acumulen complicaciones mayores.",
                    "Un análisis económico serio incluye capital amortizado, mantenimiento, desechables, tiempo de sala y ahorros clínicos reales.",
                    "Según el marco IDEAL, ninguna innovación debe masificarse antes de superar evaluación comparativa y vigilancia a largo plazo.",
                    "La inteligencia artificial intraoperatoria requiere validación externa en poblaciones reales para evitar sesgos y fallas por sobreajuste.",
                    "Resguardar el lote defectuoso y notificar bajo la NOM-240-SSA1-2012 protege a futuros pacientes a escala nacional.",
                    "La credencialización basada en simulación, mentoría y volumen auditado es la última línea de defensa frente al entusiasmo prematuro.",
                ],
            },
            "guion": {
                "entrada": "Concluimos el Bloque 2 de R4 con una competencia transversal indispensable: evaluar críticamente las nuevas tecnologías quirúrgicas. Aprenderemos a auditar curvas con CUSUM, calcular costo-utilidad real con ICER y QALY, aplicar el marco IDEAL, cumplir tecnovigilancia y privacidad en México, y gobernar privilegios hospitalarios sin sesgo comercial.",
                "puentes": [
                    "Empecemos midiendo el desempeño a través de las tres fases de la curva de aprendizaje y las gráficas CUSUM ajustadas por riesgo.",
                    "Pasemos a la evaluación económica honesta: qué son QALY e ICER y qué costos ocultos nunca deben olvidarse.",
                    "Analicemos cómo el marco IDEAL separa evidencia sólida de largo plazo del entusiasmo comercial en robótica, energía, engrapadoras e IA.",
                    "Revisemos la seguridad tecnológica, la ciberseguridad en quirófano, la tecnovigilancia NOM-240/COFEPRIS y la privacidad LFPDPPP.",
                    "Abordemos los conflictos de interés con la industria, el consentimiento informado honesto y los límites éticos de la innovación.",
                    "Terminaremos con credencialización, mentoría supervisada, volumen anual mínimo y recredencialización basada en resultados.",
                ],
                "cierre": "El mejor cirujano no es quien estrena primero cada aparato, sino quien distingue cuándo una innovación realmente mejora la vida del paciente con evidencia sólida, costos sostenibles y seguridad auditada.",
            },
            "tarjetas": [
                card("¿Qué tres fases sucesivas integran una curva de aprendizaje quirúrgica estándar?", "Fase de adquisición inicial (mayor tiempo y variabilidad), fase de competencia (meseta estable equivalente al estándar) y fase de maestría (casos complejos seguros)."),
                card("¿Qué ventaja ofrece la metodología CUSUM frente a calcular promedios simples cada diez casos?", "Detecta en tiempo real desviaciones o tendencias de deterioro acumulando caso a caso la diferencia entre el resultado observado y la meta esperada."),
                card("¿Para qué sirve ajustar una curva CUSUM por riesgo (RA-CUSUM) en un servicio quirúrgico?", "Para evitar penalizar falsamente a cirujanos que atienden pacientes de mayor complejidad basal y aislar los fallos atribuibles realmente a técnica."),
                card("¿Qué representan las siglas QALY e ICER en evaluación económica de tecnologías quirúrgicas?", "QALY: años de vida ajustados por calidad; ICER: razón de costo-efectividad incremental (costo adicional dividido entre los QALY ganados frente al estándar)."),
                card("¿Qué costos ocultos deben incluirse al evaluar financieramente una plataforma robótica más allá del insumo desechable?", "Adquisición de capital amortizada, contratos anuales de mantenimiento, capacitación del equipo, esterilización y minutos extra de ocupación de quirófano."),
                card("¿Qué cinco etapas componen el marco metodológico IDEAL para evaluar innovaciones quirúrgicas?", "Idea (1), Desarrollo (2a), Exploración (2b), Evaluación comparativa mediante ensayos (3) y Estudio a largo plazo/vigilancia (4)."),
                card("¿Qué riesgo metodológico principal amenaza a los algoritmos de inteligencia artificial intraoperatoria entrenados en un solo centro?", "Sesgo de datos y sobreajuste, provocando caída de desempeño al enfrentarse a anatomías inflamatorias, sangrado o equipos distintos."),
                card("¿Qué Norma Oficial Mexicana regula la tecnovigilancia y notificación de fallas de dispositivos médicos ante COFEPRIS?", "La NOM-240-SSA1-2012, que obliga a notificar incidentes adversos y cuasifallas preservando evidencia del dispositivo y número de lote."),
                card("¿Qué ley federal mexicana protege los datos personales sensibles contenidos en videos quirúrgicos o registros clínicos privados?", "La Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP), que exige consentimiento, anonimización y resguardo seguro."),
                card("¿Qué medida ética inmediata corresponde si un cirujano recibe honorarios de un fabricante cuya engrapadora vota su hospital comprar?", "Declarar por escrito el conflicto de interés de forma transparente y abstenerse de votar en el comité de adquisiciones."),
                card("¿Qué elementos mínimos debe exigir un comité de credenciales antes de otorgar privilegios autónomos en cirugía robótica?", "Formación teórica certificada, simulación, casos supervisados por mentor (proctoring) y auditoría favorable de desenlaces iniciales."),
                card("¿Cuál es la conducta correcta ante un dispositivo defectuoso que causó una complicación intraoperatoria una vez estabilizado el paciente?", "Resguardar el dispositivo, empaque y lote sin desecharlos, documentar los hechos objetivamente en el expediente y emitir reporte de tecnovigilancia."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Al monitorear la introducción de la pancreatectomía distal robótica en tu servicio, deseas detectar precozmente si la tasa de fístula supera el estándar del 15 % sin esperar al cierre anual. ¿Qué herramienta estadística es más adecuada?",
                    [
                        ("Gráfica de suma acumulada ajustada por riesgo (RA-CUSUM) evaluada caso por caso", True, "Exacto: detecta desviaciones tempranas ajustando según la complejidad basal del paciente."),
                        ("Calcular un único promedio retrospectivo después de cinco años", False, "Retrasa peligrosamente la detección de problemas de seguridad."),
                        ("Encuesta anónima de satisfacción al fabricante del equipo", False, "Carece de validez clínica y presenta sesgo comercial evidente."),
                        ("Contar únicamente el número total de casos sin registrar desenlaces", False, "El volumen por sí solo no mide seguridad ni competencia técnica."),
                    ],
                ),
                preg(
                    2,
                    "Una nueva engrapadora motorizada inteligente cuesta $12,000 MXN adicionales por caso frente al modelo convencional y genera una ganancia promedio de 0.01 QALY por paciente. ¿Cuál es su ICER?",
                    [
                        ("$120 MXN por QALY", False, "Error aritmético: dividir $12,000 entre 0.01 multiplica por 100."),
                        ("$12,000 MXN por QALY", False, "Ignora el denominador de utilidad ganada (0.01 QALY)."),
                        ("$1,200,000 MXN por QALY", True, "Correcto: ICER = 12,000 / 0.01 = $1,200,000 MXN por QALY, cifra que debe contrastarse críticamente contra el umbral de disposición a pagar."),
                        ("$1,200 MXN por QALY", False, "Error de tres órdenes de magnitud."),
                    ],
                ),
                preg(
                    3,
                    "Un representante comercial te muestra una serie de 20 pacientes consecutivos sin grupo control operados con un nuevo dispositivo de energía, afirmando que 'ya es el estándar mundial'. Según el marco IDEAL, ¿qué etapa refleja mejor ese nivel?",
                    [
                        ("Etapa 4 (vigilancia consolidada a largo plazo)", False, "Exige registros masivos tras demostrar eficacia en ensayos aleatorizados."),
                        ("Etapa 3 (evaluación definitiva mediante ensayo aleatorizado multicéntrico)", False, "Una serie pequeña sin comparador no constituye un ensayo clínico."),
                        ("Etapa 2a (Desarrollo), insuficiente para adopción masiva sin estudios comparativos independientes", True, "Exacto: una serie descriptiva temprana aún debe progresar a exploración multicéntrica y evaluación aleatorizada."),
                        ("Rechazo regulatorio automático sin opción de investigación", False, "La innovación temprana puede estudiarse éticamente bajo protocolo controlado."),
                    ],
                ),
                preg(
                    4,
                    "Durante una gastrectomía falla el mecanismo de corte de una engrapadora y causa un desgarro gástrico reparado con éxito en el acto. Una vez concluida la cirugía, ¿qué acción exige la NOM-240-SSA1-2012 en México?",
                    [
                        ("Preservar el dispositivo, cartucho y lote, documentarlo objetivamente en la nota y notificar al programa de tecnovigilancia/COFEPRIS", True, "Correcto: la tecnovigilancia oportuna identifica lotes defectuosos y evita lesiones en otros hospitales."),
                        ("Tirar el cartucho al contenedor rojo para evitar preguntas administrativas", False, "Destruye la trazabilidad y bloquea investigaciones sanitarias."),
                        ("Publicar una foto del órgano dañado en redes sociales etiquetando al fabricante", False, "Viola confidencialidad médica y no sustituye la notificación oficial."),
                        ("Guardar silencio porque el paciente salió estable a recuperación", False, "Las cuasifallas e incidentes reparados igualmente deben notificarse."),
                    ],
                ),
                preg(
                    5,
                    "Un residente quiere subir a un chat comercial en la nube un video sin editar de una colecistectomía robótica donde se distingue el nombre del paciente y su fecha de nacimiento para pedir opinión de un software de IA. ¿Qué riesgo legal viola?",
                    [
                        ("Exclusivamente el reglamento de estacionamiento hospitalario", False, "Se trata de datos personales sensibles de salud regulados por ley federal."),
                        ("La protección de datos personales sensibles contemplada en la LFPDPPP y las normas de confidencialidad del expediente clínico", True, "Correcto: se requiere anonimización rigurosa, consentimiento informado y canales institucionales seguros."),
                        ("Ninguno, porque los videos laparoscópicos no contienen información médica", False, "Los metadatos y rótulos visibles identifican inequívocamente al paciente."),
                        ("Únicamente una recomendación opcional aplicable en Europa", False, "En México rige de forma obligatoria la LFPDPPP para particulares y normativa pública equivalente."),
                    ],
                ),
                preg(
                    6,
                    "Un sistema de inteligencia artificial intraoperatoria entrenado exclusivamente con 500 videos de colecistectomías electivas no complicadas falla al identificar el conducto cístico en colecistitis aguda gangrenosa. ¿Cómo se denomina este problema?",
                    [
                        ("Curva de aprendizaje acelerada del anestesiólogo", False, "Es un defecto algorítmico de generalización, no del anestesiólogo."),
                        ("Falta de calibración del pedal bipolar", False, "No guarda relación con la energía electroquirúrgica."),
                        ("Validación clínica definitiva etapa IDEAL 4", False, "Al contrario, evidencia falta de validación externa robusta."),
                        ("Sesgo de conjunto de entrenamiento y pobre generalización externa fuera de la distribución original", True, "Exacto: los modelos de IA deben validarse externamente en casos inflamatorios, sangrado y poblaciones diversas antes de uso rutinario."),
                    ],
                ),
                preg(
                    7,
                    "Un miembro del comité hospitalario de adquisiciones recibe honorarios anuales como asesor de la marca que vende un nuevo robot quirúrgico. ¿Cuál es la conducta ética correcta al evaluarse la compra?",
                    [
                        ("Ocultar el vínculo para no retrasar la votación y defender entusiastamente la compra", False, "Falta ética grave que vicia el proceso institucional."),
                        ("Aumentar artificialmente el precio estimado de la competencia", False, "Práctica deshonesta e improcedente."),
                        ("Declarar públicamente por escrito su conflicto de interés y abstenerse de votar en la decisión de adquisición", True, "Correcto: la transparencia y abstención preservan la integridad del comité y la confianza pública."),
                        ("Aceptar financiar con su empresa el viaje de todo el comité para convencerlos", False, "Profundiza el conflicto de interés en lugar de mitigarlo."),
                    ],
                ),
                preg(
                    8,
                    "Un cirujano obtiene certificación básica en un taller robótico de dos días organizado por la industria y solicita al director médico permiso para operar pacientes complejos solo desde la semana siguiente. ¿Qué criterio debe aplicar el hospital?",
                    [
                        ("Conceder privilegios autónomos completos si firma una carta de responsabilidad", False, "Insuficiente para proteger la seguridad del paciente durante la fase inicial."),
                        ("Otorgar privilegios supervisados condicionados a simulación, mentoría presencial (proctoring) y auditoría de resultados iniciales antes de autonomía", True, "Exacto: la credencialización estructurada separa certificación básica de privilegios clínicos autónomos."),
                        ("Prohibir permanentemente la cirugía robótica en el hospital", False, "Excesivo; basta gobernar la adopción con rigor."),
                        ("Asignarle directamente casos IWATE 12 sin asistente", False, "Expone a los pacientes al punto más peligroso de la curva de aprendizaje."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Comité de nuevas tecnologías: evidencia, costo, seguridad y credenciales",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Integras el comité quirúrgico de tu hospital. Una empresa promueve una nueva plataforma de energía e IA prometiendo 'cero complicaciones' apoyada únicamente en 25 casos retrospectivos patrocinados, pidiendo compra urgente este mes. ¿Qué recomiendas?",
                        "opciones": [
                            {"t": "Aprobar compra inmediata porque el folleto promete ahorros millonarios", "ok": False, "ir": "n1", "fb": "Error crítico: compras evidencia etapa IDEAL 2a patrocinada sin validación independiente."},
                            {"t": "Solicitar evaluación independiente: etapa IDEAL actual, desenlaces a largo plazo, cálculo real de ICER/QALY incluyendo capital/mantenimiento/desechables y declaración de conflictos de interés", "ok": True, "ir": "n2", "fb": "Postura ejemplar de Cirujano General R4: aplicas escrutinio científico y económico antes de comprometer recursos."},
                            {"t": "Prohibir cualquier estudio piloto incluso bajo protocolo ético", "ok": False, "ir": "n1", "fb": "La postura científica evalúa bajo protocolo controlado, no rechaza a ciegas."},
                        ],
                    },
                    "n2": {
                        "texto": "Se autoriza un piloto supervisado bajo protocolo. El cirujano líder pregunta cómo vigilar la seguridad temprana de los casos y cuándo otorgar autonomía al resto del equipo. ¿Qué plan instauras?",
                        "opciones": [
                            {"t": "No medir complicaciones hasta cumplir 5 años para evitar estrés al equipo", "ok": False, "ir": "n2", "fb": "Inaceptable: impide detectar daño temprano."},
                            {"t": "Dar autonomía a todos tras ver un video comercial de 40 minutos", "ok": False, "ir": "n2", "fb": "Contradice todo estándar de credencialización hospitalaria."},
                            {"t": "Monitoreo caso a caso mediante curva RA-CUSUM, simulación previa, mentoría presencial (proctoring) y privilegios autónomos solo tras demostrar competencia auditada", "ok": True, "ir": "n3", "fb": "Excelente gobernanza clínica que protege a los pacientes durante la curva de aprendizaje."},
                        ],
                    },
                    "n3": {
                        "texto": "En el caso 14 falla un insumo desechable provocando sangrado controlado en el acto; además un becario pregunta si puede subir el video sin anonimizar a una app externa de análisis. ¿Qué indicas?",
                        "opciones": [
                            {"t": "Resguardar el lote defectuoso y notificar bajo NOM-240/COFEPRIS, y prohibir subir el video sin anonimizar ni consentimiento conforme a la LFPDPPP", "ok": True, "ir": "fin", "fb": "Cierre perfecto del Bloque 2: dominas tecnovigilancia, ciberseguridad y privacidad legal en México."},
                            {"t": "Desechar el dispositivo defectuoso y compartir el video en un grupo público de mensajería", "ok": False, "ir": "n3", "fb": "Doble falta grave: incumples tecnovigilancia NOM-240 y vulneras datos personales sensibles."},
                            {"t": "Omitir el reporte porque el sangrado se resolvió durante la cirugía", "ok": False, "ir": "n3", "fb": "Las fallas de dispositivo deben notificarse aunque el daño haya sido resuelto."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Bloque 2 de Cirugía General R4 completado con excelencia. Integraste robótica, órgano sólido y esófago, técnicas transanales/ICG, bariátrica de alta complejidad y evaluación crítica tecnológica.",
                    },
                },
            },
            "guias": [
                {"nombre": "McCulloch P et al. — No Surgical Innovation Without Evaluation: IDEAL Recommendations (Lancet)", "anio": 2009, "url": "https://doi.org/10.1016/S0140-6736(09)61116-8"},
                {"nombre": "Hirst A et al. — Evolution and Further Development of the IDEAL Framework (Annals of Surgery)", "anio": 2019, "url": "https://doi.org/10.1097/SLA.0000000000002794"},
                {"nombre": "NOM-240-SSA1-2012 — Instalación y operación de la tecnovigilancia (COFEPRIS / DOF)", "anio": 2012, "url": "https://dof.gob.mx/nota_detalle.php?codigo=5276295&fecha=30/10/2012"},
                {"nombre": "Cámara de Diputados — Leyes Federales Vigentes (marco LFPDPPP)", "anio": 2010, "url": "https://www.diputados.gob.mx/LeyesBiblio/index.htm"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(2, build_lessons(), anio="R4")
