"""Generador de Ginecología y Obstetricia R1 Bloque 5: Ultrasonido Obstétrico y Ginecológico Básico.
Produce apps/study/galeria/gyo-r1-b5.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en gyo.json (1,880–2,050 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gyo_helpers import card, fig_png, fig_svg, preg, save_gyo_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "gyo-r1-b5-svg-fisica-usg",
        "Principios físicos del ultrasonido en GyO",
        "Piezoeléctrico · Frecuencia vs penetración · Abdominal vs transvaginal · ALARA (TI/MI)",
        [
            (
                "TRANSDUCCIÓN",
                "Efecto piezoeléctrico y velocidad 1,540 m/s",
                "Cristales convierten pulsos eléctricos en ondas de 2–15 MHz y leen ecos reflejados según impedancia acústica; el gel elimina la interfaz de aire.",
            ),
            (
                "FRECUENCIA",
                "Equilibrio resolución frente a penetración",
                "Mayor frecuencia mejora resolución axial pero atenúa más rápido. Abdominal: 2–5 MHz (campo amplio); transvaginal: 5–10 MHz (detalle 6–8 cm).",
            ),
            (
                "SEGURIDAD ALARA",
                "Índices térmico (TI) y mecánico (MI)",
                "TIs <10 sem, TIb >10 sem; mantener TI <0.7 y MI <1.9 (ideal <0.7). Evitar Doppler pulsado en 1T salvo indicación y preferir modo M para FCF.",
            ),
            (
                "ORIENTACIÓN",
                "Convención espacial y artefactos útiles",
                "Sagital abdominal: marcador craneal a la izquierda; transversal: derecha materna a la izquierda. Reforzamiento confirma quiste; sombra sugiere hueso o gas.",
            ),
        ],
        nota="Ajusta ganancia, foco y profundidad antes de elevar potencia acústica; aplica desinfección de alto nivel a la sonda endocavitaria.",
    )
    write_clinical_svg(
        "gyo-r1-b5-svg-usg-1t",
        "Ultrasonido obstétrico del primer trimestre",
        "Hitos EIU · LCC y redatación ACOG CO 700 · SRU 2013 · Corionicidad · Ectópico y PUL",
        [
            (
                "HITOS DEL EIU",
                "Saco gestacional, vitelino y polo embrionario",
                "SG a las 4.5–5 sem, saco vitelino a las 5–5.5 sem (confirma EIU) y embrión con FCF a las 5.5–6 sem; evita confundir pseudosaco con embarazo real.",
            ),
            (
                "DATACIÓN LCC",
                "Longitud cráneo-caudal y ACOG CO 700",
                "Estándar entre 7+0 y 13+6 sem (±5–7 días). Redatar si discrepancia >5 d (<=8+6 sem) o >7 d (9+0–13+6 sem); en FIV la fecha es inamovible.",
            ),
            (
                "SRU 2013",
                "Criterios definitivos de pérdida temprana",
                "LCC >=7 mm sin FCF, DMS >=25 mm sin embrión, >=14 d tras SG sin SV o >=11 d tras SG con SV. Ante duda, repetir control en 7–10 días.",
            ),
            (
                "GEMELAR Y ANEXOS",
                "Lambda vs T y cuerpo lúteo vs ectópico",
                "Signo lambda indica dicoriónico; signo T indica monocoriónico (mayor vigilancia). El ectópico es extraovárico y móvil; el cuerpo lúteo es intraovárico.",
            ),
        ],
        nota="En embarazo de localización desconocida (PUL), integra hCG seriada cada 48 h y clínica antes de emitir un diagnóstico definitivo.",
    )
    write_clinical_svg(
        "gyo-r1-b5-svg-biometria-fetal",
        "Biometría fetal básica en 2T y 3T",
        "Planos estándar ISUOG · DBP, CC, CA y LF · Peso estimado Hadlock · Intervalo seriado",
        [
            (
                "CABEZA: DBP Y CC",
                "Plano axial transtálamico simétrico",
                "Cavum del septum pellucidum, línea media y tálamos sin cerebelo ni órbitas. DBP borde externo a interno; CC elipse externa (menos moldeamiento).",
            ),
            (
                "ABDOMEN: CA",
                "Plano circular del abdomen fetal superior",
                "Estómago, vena umbilical en «J» intrahepática y una sola costilla simétrica sin corazón ni riñones. Es la medida más sensible para RCIU y macrosomía.",
            ),
            (
                "FÉMUR: LF",
                "Diáfisis osificada perpendicular al haz",
                "Ángulo cercano a 90° sin incluir epífisis cartilaginosas ni trocánter mayor. Fórmula Hadlock IV estima peso fetal con margen de error ±10–15 %.",
            ),
            (
                "TIEMPOS Y REDATAR",
                "ACOG CO 700 e intervalo >=2–3 semanas",
                "Redatar solo sin 1T fiable (>10 d en 16–21+6 sem; >14 d en 22–27+6 sem; >21 d en >=28 sem). Crecimiento seriado requiere intervalo mínimo de 2–3 semanas.",
            ),
        ],
        nota="Fija la edad gestacional una sola vez; las biometrías ulteriores evalúan tendencia de crecimiento y percentiles, no recorren la FPP.",
    )
    write_clinical_svg(
        "gyo-r1-b5-svg-liquido-placenta",
        "Evaluación de líquido amniótico y placenta",
        "ILA frente a BVM · Previa vs inserción baja · Espectro acreta (PAS) · Perfil de Manning",
        [
            (
                "LÍQUIDO AMNIÓTICO",
                "ILA (5–23.9 cm) frente a BVM (2–7.9 cm)",
                "Oligohidramnios: ILA <5 cm o BVM <2 cm; polihidramnios: ILA >=24 cm o BVM >=8 cm. Prefiere BVM en gestación única y obligatorio por saco en gemelos.",
            ),
            (
                "PLACENTA Y OCI",
                "Previa frente a inserción baja (<20 mm)",
                "Previa cubre el orificio cervical interno; inserción baja queda a <20 mm sin cubrirlo. Vía transvaginal define distancia; reevaluar hacia las 32 semanas.",
            ),
            (
                "ESPECTRO ACRETA",
                "Banderas rojas en cesárea previa + previa",
                "Pérdida de zona clara retroplacentaria, lagunas en «queso suizo», miometrio <1 mm y vasos en puente hacia vejiga exigen referencia multidisciplinaria.",
            ),
            (
                "PERFIL BIOFÍSICO",
                "Cinco componentes de Manning (0 o 2 c/u)",
                "Respiración, movimiento grueso, tono, BVM >=2 cm y NST reactiva. 8–10/10 normal (salvo oligohidramnios); 6/10 equívoco; <=4/10 anormal crítico.",
            ),
        ],
        nota="No midas bolsillos con cordón umbilical en su interior; usa Doppler color si sospechas asas ocultas dentro del líquido.",
    )
    write_clinical_svg(
        "gyo-r1-b5-svg-usg-ginecologico",
        "Ultrasonido ginecológico básico",
        "Útero y posición · Grosor endometrial · Mapeo FIGO de miomas · O-RADS y fondo de saco",
        [
            (
                "ÚTERO Y POSICIÓN",
                "Tres diámetros ortogonales y ejes",
                "Mide longitud, anteroposterior y transversal en planos sagital y axial. Define flexión (cuerpo-cérvix) y versión (cérvix-vagina) y evalúa miometrio.",
            ),
            (
                "ENDOMETRIO",
                "Doble capa sagital media según etapa",
                "Premenopáusica varía de 1–4 mm (menstrual) a 7–16 mm (secretor). Posmenopáusica con sangrado <=4 mm tiene VPN >99 %; >4 mm amerita biopsia.",
            ),
            (
                "MIOMAS FIGO",
                "Clasificación 0–8 por relación anatómica",
                "Submucosos (0–2), contacto endometrial (3), intramural puro (4), subserosos (5–7) y otros (8). Distingue de pólipo focal y adenomiosis asimétrica.",
            ),
            (
                "OVARIO Y DOUGLAS",
                "Simple vs complejo (O-RADS) y líquido libre",
                "Quiste simple anecoico de pared lisa es benigno (O-RADS 2); tabiques gruesos, papilas o sólido vascular elevan riesgo. Líquido ecogénico sugiere sangre o pus.",
            ),
        ],
        nota="En sangrado posmenopáusico, una medición endometrial no concluyente o heterogénea exige evaluación histológica aunque parezca delgada.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b5-principios-fisicos-usg",
            "numero": 1,
            "anio": "R1",
            "bloque": 5,
            "titulo": "Principios físicos de ultrasonido pélvico y obstétrico",
            "subtitulo": "Efecto piezoeléctrico, relación frecuencia-resolución-penetración, abordaje abdominal frente a transvaginal, principio ALARA con límites de índices TI y MI, orientación espacial estándar y optimización de imagen con artefactos clínicos",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Física piezoeléctrica, compensación resolución-penetración, sondas curvilínea y endocavitaria, seguridad térmica y mecánica ALARA (TI/MI), convención de marcadores espaciales y artefactos básicos",
            "preguntaInicial": "Atiendes en urgencias ginecológicas a una mujer de 26 años con amenorrea de seis semanas y dolor pélvico leve; tras preparar el equipo, debes elegir sonda, preset de seguridad y orientación en pantalla para confirmar gestación intrauterina y frecuencia cardíaca: ¿por qué prefieres la vía transvaginal de alta frecuencia, cómo mantienes el principio ALARA y por qué evitas Doppler pulsado espectral de rutina?",
            "resumen": {
                "intro": "El ultrasonido constituye la herramienta diagnóstica fundamental en ginecología y obstetricia porque carece de radiación ionizante, ofrece evaluación en tiempo real y permite guiar procedimientos seguros. Para el residente de primer año, operar el equipo sin comprender sus bases físicas conduce a errores de orientación, diagnósticos falsos y exposición acústica innecesaria. Dominar la transducción piezoeléctrica, la selección de sonda, los índices térmicos y mecánicos bajo el principio ALARA y los artefactos básicos transforma cada exploración en un estudio preciso y reproducible.",
                "secciones": [
                    {
                        "titulo": "Física piezoeléctrica, impedancia acústica y formación de la imagen",
                        "rotulos": [
                            "Efecto piezoeléctrico bidireccional",
                            "Velocidad y ecuación de onda",
                            "Impedancia y reflexión en interfaces",
                            "Función indispensable del gel acústico",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b5-svg-fisica-usg",
                            "Resumen visual de física piezoeléctrica, equilibrio entre frecuencia y penetración, seguridad ALARA con TI y MI y orientación espacial estándar.",
                        ),
                        "puntos": [
                            "El transductor integra cristales piezoeléctricos que se deforman ante pulsos eléctricos y emiten ultrasonido mayor a 20 kilohercios (2 a 15 megahercios en clínica). Al escuchar, reconvierten los ecos reflejados en señal eléctrica para formar la imagen en modo B.",
                            "El equipo asume velocidad constante de 1,540 metros por segundo en tejidos blandos y calcula profundidad según el tiempo de ida y vuelta del eco. Como velocidad equivale a frecuencia por longitud de onda, subir la frecuencia acorta la onda y mejora la resolución axial.",
                            "La intensidad del eco depende de la diferencia de impedancia acústica (densidad por velocidad). Interfaces moderadas reflejan parte del haz y dejan avanzar el resto; aire y hueso cortical reflejan casi toda la energía y proyectan sombra posterior.",
                            "Como el aire tiene impedancia mínima frente a la piel, sin acoplamiento casi todo el pulso se reflejaría fuera del cuerpo. El gel acústico hidrosoluble desplaza esa interfaz; por la misma razón, el gas intestinal estorba en rastreo abdominal.",
                        ],
                    },
                    {
                        "titulo": "Frecuencia, resolución, penetración y selección de sonda",
                        "rotulos": [
                            "Compensación resolución frente a penetración",
                            "Transductor curvilíneo abdominal",
                            "Transductor endocavitario transvaginal",
                            "Preparación vesical e higiene de sondas",
                        ],
                        "puntos": [
                            "Toda exploración implica negociar entre nitidez y alcance: las frecuencias altas producen longitudes de onda cortas con excelente resolución axial y lateral, pero sufren mayor atenuación por absorción y dispersión en pocos centímetros. Por el contrario, las frecuencias bajas penetran con facilidad hacia planos profundos en el abdomen materno o en pacientes con índice de masa corporal elevado, a costa de perder detalle fino en estructuras milimétricas.",
                            "La sonda curvilínea o convexa abdominal trabaja típicamente entre 2 y 5 megahercios y ofrece un campo de visión amplio en forma de abanico profundo. Resulta el instrumento de elección para el segundo y tercer trimestre, la medición de líquido amniótico, la localización placentaria inicial, masas pélvicas grandes que rebasan el estrecho superior y la valoración abdominal general cuando el útero ya asciende fuera de la pelvis verdadera.",
                            "La sonda transvaginal o endocavitaria opera entre 5 y 10 megahercios, colocándose a escasos milímetros del útero, endometrio y ovarios gracias a su proximidad anatómica. Su penetración efectiva ronda seis a ocho centímetros, suficiente para delimitar con gran nitidez el saco vitelino, el embrión precoz, la longitud cervical, las capas endometriales y la arquitectura interna de los quistes ováricos sin interferencia del panículo adiposo.",
                            "En vía abdominal ginecológica se prefiere una vejiga moderadamente llena que funcione como ventana acústica y desplace asas intestinales llenas de gas; en cambio, la vía transvaginal exige vejiga recién vaciada para evitar que una vejiga repleta empuje el útero fuera del foco cercano. Toda sonda endocavitaria requiere cubierta protectora descartable más desinfección de alto nivel entre pacientes con agentes validados por control de infecciones.",
                        ],
                        "ejercicio": {
                            "pregunta": "Evalúas a una paciente con útero aumentado hasta la cicatriz umbilical por múltiples miomas y sospecha de anexo grande alto. Iniciaste con sonda transvaginal pero el polo superior se pierde en la parte distal del sector. ¿Qué cambio de transductor resuelve el problema y por qué?",
                            "respuesta": "Cambiar a la sonda curvilínea abdominal de baja frecuencia (2–5 MHz) con vejiga moderadamente llena. La menor frecuencia sufre menor atenuación y amplía el campo de visión para evaluar por completo lesiones que exceden los 6–8 cm de alcance útil del transductor endocavitario.",
                        },
                    },
                    {
                        "titulo": "Principio ALARA y bioefectos: índices térmico y mecánico",
                        "rotulos": [
                            "Filosofía práctica de ALARA",
                            "Índice térmico: TIs, TIb y TIc",
                            "Índice mecánico y cavitación",
                            "Restricción de Doppler en primer trimestre",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Uso seguro y focalizado del ultrasonido a la cabecera aplicando ajuste inicial de preset obstétrico, potencia mínima y tiempos breves bajo principio ALARA.",
                        ),
                        "puntos": [
                            "El principio ALARA (tan bajo como sea razonablemente posible) guía cada estudio obstétrico y exige obtener información diagnóstica confiable con la menor potencia acústica y el tiempo de exposición más corto posible. Antes de oprimir los botones de ganancia o incrementar la salida eléctrica, el operador debe seleccionar el preset obstétrico correcto, limitar la duración de la exploración y congelar la imagen mientras realiza mediciones y explica hallazgos.",
                            "El índice térmico (TI) estima en pantalla el incremento máximo potencial de temperatura tisular en grados Celsius en condiciones de peor escenario. El índice para tejidos blandos (TIs) se vigila durante las primeras diez semanas embrionarias cuando casi no hay hueso; el índice para hueso (TIb) es prioritario después de las diez semanas al aparecer osificación fetal; y el índice craneal (TIc) aplica cuando el hueso está junto a la sonda.",
                            "Como guía operativa de sociedades internacionales como BMUS y AIUM, mantener el índice térmico por debajo de 0.7 permite explorar sin límite estricto por calentamiento; entre 0.7 y 1.0 se acota el tiempo a 60 minutos, bajando a 30 minutos entre 1.0 y 1.5, cuatro minutos entre 2.0 y 2.5 y menos de un minuto entre 2.5 y 3.0. El índice mecánico (MI) mide el riesgo de cavitación no térmica y debe mantenerse bajo el límite regulatorio de 1.9, idealmente por debajo de 0.7.",
                            "Las modalidades de Doppler pulsado espectral concentran energía acústica elevada sobre un volumen focal pequeño y pueden elevar rápidamente el índice térmico local. Por ello, durante el primer trimestre deben evitarse de forma rutinaria para simplemente escuchar el latido embrionario; en su lugar, el modo M (movimiento) documenta con precisión y mínima energía la frecuencia cardíaca embrionaria, reservando Doppler solo ante indicaciones clínicas específicas y por segundos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante un rastreo de siete semanas de gestación deseas documentar la frecuencia cardíaca del embrión y observas que al activar Doppler pulsado el indicador TIs sube de 0.2 a 1.6. ¿Cuál es la conducta segura inmediata?",
                            "respuesta": "Desactivar de inmediato el Doppler pulsado y regresar al modo B combinado con modo M, que registra la actividad cardíaca embrionaria de forma objetiva con energía acústica y riesgo térmico sustancialmente menores, manteniendo el TIs idealmente bajo 0.7.",
                        },
                    },
                    {
                        "titulo": "Orientación espacial estándar en pantalla abdominal y transvaginal",
                        "rotulos": [
                            "Plano sagital abdominal",
                            "Plano transversal abdominal",
                            "Orientación endocavitaria consistente",
                            "Verificación de lateralidad anexial",
                        ],
                        "puntos": [
                            "Cada transductor posee una muesca o marca física que corresponde al marcador lateral superior en la pantalla del ecógrafo, normalmente ubicado a la izquierda del monitor. En el abordaje abdominal sagital o longitudinal, la muesca apunta hacia la cabeza de la paciente, de manera que el extremo craneal se proyecta a la izquierda de la pantalla, el caudal hacia la derecha, la pared anterior arriba y la columna materna abajo.",
                            "En el plano transversal abdominal, la muesca se orienta hacia la derecha de la paciente, reproduciendo la convención universal de la tomografía axial computarizada: la derecha anatómica materna aparece en el lado izquierdo del monitor, la izquierda materna a la derecha, lo anterior en la zona superior y lo posterior en la inferior. Mantener esta disciplina evita invertir masas anexiales, ubicaciones placentarias o anomalías de lateralidad.",
                            "En la vía transvaginal, el eje sagital se obtiene alineando la muesca hacia la región anterior o sínfisis del pubis (con la consola configurada en orientación ginecológica estándar, donde la vejiga sirve como brújula anterior en el sector superior o lateral izquierdo según convención institucional). Al rotar 90 grados en sentido antihorario se obtiene el plano coronal o transversal verdadero, manteniendo siempre el lado derecho de la paciente hacia la izquierda del observador.",
                            "Cuando exista duda espacial al rastrear un ovario o una masa móvil, conviene aplicar la regla del deslizamiento anatómico y confirmar con referencias fijas: el fondo vesical, los vasos ilíacos internos y la orientación del recto identifican claramente anterior y posterior. Rotular cada imagen guardada con la vía empleada, el plano anatómico y el lado evaluado asegura comunicación clínica inequívoca entre guardias y con cirugía.",
                        ],
                    },
                    {
                        "titulo": "Optimización práctica de la consola en escala de grises",
                        "rotulos": [
                            "Profundidad y campo útil",
                            "Ganancia global y TGC",
                            "Posición de zona focal",
                            "Rango dinámico y zoom de alta definición",
                        ],
                        "puntos": [
                            "El primer ajuste al apoyar la sonda es la profundidad: el órgano de interés debe ocupar dos tercios a tres cuartas partes de la pantalla vertical, dejando apenas margen inferior para artefactos posteriores. Una profundidad excesiva reduce tamaño anatómico y velocidad de fotogramas.",
                            "La ganancia total amplifica los ecos recibidos sin aumentar energía transmitida y debe ajustarse antes que la potencia acústica. La compensación tiempo-ganancia (TGC) corrige la atenuación por profundidad para mantener brillo homogéneo desde la pared abdominal hasta la cara posterior uterina.",
                            "La zona focal sitúa el punto más estrecho del haz donde la resolución lateral es máxima. Colocar el marcador focal exactamente al nivel del endometrio, embrión o quiste mejora la nitidez de bordes; usar dos focos reduce fotogramas en estudio dinámico.",
                            "El rango dinámico modula el contraste de grises entre miometrio y endometrio. El zoom de lectura de alta definición centra cráneo, abdomen o embrión ocupando más de la mitad del cuadro para disminuir errores al colocar calipers biométricos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Observas demasiado oscura la pared posterior del útero durante un estudio abdominal, aunque la cara anterior se ve brillante y bien definida. Sin incrementar la potencia acústica, ¿qué par de controles ajustas para equilibrar la imagen?",
                            "respuesta": "Aumentar los deslizadores profundos de la compensación tiempo-ganancia (TGC) para corregir la atenuación distal y posicionar la zona focal a la profundidad del endometrio o pared posterior, verificando que la profundidad total no sea excesiva.",
                        },
                    },
                    {
                        "titulo": "Artefactos ultrasonográficos frecuentes e interpretación clínica",
                        "rotulos": [
                            "Reforzamiento acústico posterior",
                            "Sombra acústica posterior",
                            "Reverberación y cola de cometa",
                            "Sombra de borde y lóbulo lateral",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b7-acceso-venoso-usg",
                            "Control de profundidad, foco, orientación y reconocimiento de artefactos acústicos (sombra, reforzamiento y reverberación) transferibles al rastreo pélvico.",
                        ),
                        "puntos": [
                            "El reforzamiento acústico posterior aparece como una banda más brillante detrás de estructuras llenas de líquido simple como la vejiga, el saco gestacional o un quiste ovárico anecoico. Se debe a que el líquido apenas atenúa la onda ultrasonográfica en comparación con el tejido sólido vecino, de modo que este artefacto actúa como aliado diagnóstico que confirma el contenido quístico y descarta ecogenicidad sólida engañosa.",
                            "La sombra acústica posterior ocurre cuando el haz choca contra una interfase altamente reflectiva o absorbente como la calota fetal, un hueso largo, un lito, una calcificación en un mioma antiguo o burbujas de gas intestinal. Aunque confirma calcificaciones o estructuras óseas y apoya la identificación del fémur, detrás de la sombra no existe señal diagnóstica y puede ocultar una lesión anexial si no se cambia de ventana.",
                            "La reverberación surge por rebotes repetidos del haz entre dos interfaces reflectivas paralelas, formando líneas equidistantes paralelas a la superficie cutánea o una imagen en cola de cometa cuando los reflectores están muy próximos, como microburbujas o cristales de colesterol. Con frecuencia se aprecia en la porción anterior de la vejiga o en la pared abdominal y no debe confundirse con coágulos, membranas o tabiques patológicos.",
                            "La sombra de borde o refracción se proyecta como líneas oscuras finas que descienden tangencialmente desde los bordes curvos de un quiste o de la cabeza fetal por desviación del haz acústico, simulando falsas masas o defectos. Por su parte, los artefactos de lóbulo lateral pueden introducir ecos grises fantasma dentro de la vejiga o de un saco amniótico anecoico, corrigiéndose al cambiar de ángulo de insonación o ajustar ganancia.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparación operativa: vía abdominal frente a transvaginal",
                    "columnas": ["Parámetro", "Sonda curvilínea abdominal", "Sonda endocavitaria transvaginal"],
                    "filas": [
                        ["Frecuencia típica", "2–5 MHz", "5–10 MHz"],
                        ["Penetración / resolución", "Profunda (~15–20 cm) / menor detalle", "Corta (~6–8 cm) / muy alta resolución"],
                        ["Preparación vesical", "Moderadamente llena (gineco); libre en 2T–3T", "Vejiga vacía obligatoria"],
                        ["Usos principales GyO", "2T–3T, líquido, placenta, masas grandes", "1T, cérvix, endometrio, ovario, ectópico"],
                        ["Seguridad y control", "Preset obstétrico, ALARA, limpieza externa", "Funda estéril/látex + desinfección alto nivel"],
                    ],
                },
                "banderas_rojas": [
                    "Aplicar Doppler pulsado espectral de rutina en primer trimestre solo para escuchar la frecuencia cardíaca embrionaria elevando innecesariamente el TIs.",
                    "Mantener la sonda activa sobre el mismo volumen embrionario con índice térmico superior a 1.0–1.5 sin cronometrar ni reducir la potencia de salida.",
                    "Realizar ultrasonido transvaginal sin funda protectora ni desinfección de alto nivel validada entre pacientes por riesgo de transmisión de patógenos.",
                    "Emitir reportes de lateralidad anexial o localización placentaria sin verificar la posición física de la muesca del transductor respecto a la pantalla.",
                    "Confundir ecos fantasma por artefacto de lóbulo lateral o reverberación vesical con tabiques complejos, membrana amniótica o hematomas reales.",
                ],
                "perlas": [
                    "A mayor frecuencia obtienes mejor resolución axial pero menor penetración; elige siempre la frecuencia más alta que alcance el órgano blanco.",
                    "El gel acústico elimina la interfaz aire-piel y evita la reflexión casi total del pulso antes de ingresar al tejido.",
                    "En obstetricia precoz (<10 semanas) vigila prioritariamente el TIs; después de las 10 semanas el TIb gana protagonismo por la osificación fetal.",
                    "Para documentar el latido cardíaco embrionario en el primer trimestre usa modo M, reservando Doppler espectral únicamente para indicaciones clínicas precisas.",
                    "La vía abdominal transversal sigue la convención de tomografía: la derecha de la paciente siempre se representa a la izquierda del monitor.",
                    "Aumenta la ganancia o ajusta la TGC antes de subir la potencia acústica, pues la ganancia amplifica ecos recibidos sin irradiar más energía.",
                ],
            },
            "guion": {
                "entrada": "Arrancamos el bloque cinco de Ginecología y Obstetricia R1 con los fundamentos físicos del ultrasonido. Entender cómo nace la imagen, cómo elegir la sonda correcta y cómo proteger al embrión bajo el principio ALARA evitará errores cotidianos desde tu primera guardia.",
                "puentes": [
                    "Empecemos por el cristal piezoeléctrico, la impedancia acústica y por qué una fina burbuja de aire arruina toda la ventana diagnóstica.",
                    "Ahora comparemos resolución frente a penetración para decidir con criterio entre el transductor curvilíneo abdominal y el endocavitario transvaginal.",
                    "Pasemos a la seguridad biológica: principio ALARA, índices térmico y mecánico y por qué en primer trimestre preferimos modo M sobre Doppler pulsado.",
                    "Revisemos la orientación espacial estándar en pantalla para no invertir jamás el lado de un anexo ni la ubicación placentaria.",
                    "A continuación optimicemos cuatro controles esenciales de la consola: profundidad, ganancia con TGC, zona focal y zoom diagnóstico.",
                    "Cerremos identificando los artefactos más comunes para aprovechar reforzamiento y sombra a tu favor sin caer en falsos positivos.",
                ],
                "cierre": "Cada gran imagen empieza con física clara: elige la frecuencia óptima, orienta la muesca con disciplina, respeta el principio ALARA y ajusta recepción antes que potencia para explorar con seguridad.",
            },
            "tarjetas": [
                card("¿Qué fenómeno físico permite que un transductor de ultrasonido emita ondas mecánicas y luego convierta ecos reflejados en señal eléctrica?", "El efecto piezoeléctrico bidireccional en cristales cerámicos del transductor, que se deforman ante voltaje eléctrico y generan voltaje al ser comprimidos por ecos."),
                card("¿Qué velocidad promedio de propagación en tejidos blandos asume el ecógrafo diagnóstico para calcular la profundidad?", "Aproximadamente 1,540 metros por segundo; la profundidad se obtiene midiendo el tiempo de ida y vuelta del pulso emitido y su eco reflejado."),
                card("Al incrementar la frecuencia del transductor de 3.5 a 8 MHz, ¿cómo cambian la longitud de onda, la resolución axial y la penetración?", "Disminuye la longitud de onda, mejora la resolución axial para distinguir estructuras cercanas y se reduce la penetración por mayor atenuación tisular."),
                card("¿Cuál es el rango típico de frecuencia y la preparación vesical requerida para una sonda endocavitaria transvaginal?", "Frecuencia de 5 a 10 MHz (penetración aproximada de 6 a 8 cm) con vejiga recién vaciada para acercar el útero y los anexos al campo focal."),
                card("¿Por qué el gel acústico resulta indispensable entre la sonda y la piel o mucosa durante una ecografía?", "Porque el aire posee una impedancia acústica extremadamente baja frente al tejido; el gel desplaza esa capa de aire evitando la reflexión casi total del pulso."),
                card("En seguridad obstétrica bajo principio ALARA, ¿qué diferencia operativa existe entre TIs y TIb?", "TIs estima calentamiento en tejidos blandos y es prioritario antes de las 10 semanas; TIb estima calentamiento en hueso y domina después de las 10 semanas al aparecer osificación."),
                card("¿Por qué se evita el Doppler pulsado espectral de rutina durante el primer trimestre y qué alternativa segura se emplea para la FCF?", "El Doppler pulsado concentra energía acústica alta y puede elevar el TI rápidamente; se prefiere el modo M (movimiento) para documentar frecuencia cardíaca embrionaria con mínima energía."),
                card("¿Cuál es el límite superior regulatorio habitual del índice mecánico (MI) y qué riesgo físico refleja?", "El límite regulatorio es 1.9 (idealmente mantenerlo por debajo de 0.7 en obstetricia/presencia de gas) y refleja el riesgo no térmico de cavitación inercial."),
                card("En el plano transversal abdominal estándar, ¿hacia dónde apunta la muesca del transductor y qué lado materno aparece a la izquierda de la pantalla?", "La muesca apunta hacia la derecha de la paciente; siguiendo la convención tipo tomografía, la derecha materna se proyecta a la izquierda del monitor."),
                card("Si la imagen profunda se ve demasiado oscura, ¿por qué conviene subir primero ganancia o TGC antes de aumentar la potencia acústica?", "Porque ganancia y TGC amplifican únicamente los ecos ya recibidos sin incrementar la energía sonora depositada en los tejidos maternos ni embrionarios."),
                card("¿Qué significa observar reforzamiento acústico posterior detrás de una lesión anexial redonda y anecoica?", "Confirma baja atenuación dentro de la lesión, característica clásica de contenido líquido simple como un quiste folicular o una vejiga llena."),
                card("¿Qué medida higiénica obligatoria se aplica a la sonda transvaginal entre cada paciente además de usar funda protectora?", "Retirar la funda, limpiar restos visibles y someter el transductor a desinfección de alto nivel validada para prevenir infecciones cruzadas."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una residente intenta evaluar un embarazo de seis semanas en una paciente con índice de masa corporal de 34 kg/m² usando sonda convexa abdominal y logra ver con poca nitidez el saco gestacional. ¿Qué cambio físico ofrece la mejor imagen?",
                    [
                        ("Cambiar a sonda transvaginal de 5–10 MHz con vejiga vacía para reducir distancia y mejorar resolución", True, "Exacto: la proximidad endocavitaria y la mayor frecuencia acortan la longitud de onda, ofreciendo resolución óptima dentro de 6–8 cm sin atravesar el panículo adiposo."),
                        ("Mantener la sonda abdominal subiendo la potencia acústica al 100 % y reduciendo la frecuencia a 1 MHz", False, "Incrementar potencia eleva el riesgo térmico bajo ALARA y reducir aún más la frecuencia empeora la resolución axial para ver estructuras milimétricas."),
                        ("Colocar menos gel acústico en la piel abdominal para disminuir reverberaciones", False, "Disminuir el gel deja aire entre la sonda y la piel, bloqueando la transmisión sonora por diferencia extrema de impedancia."),
                        ("Activar Doppler pulsado espectral continuo para localizar el saco mediante ruido acústico", False, "El Doppler pulsado no mejora la escala de grises y aumenta innecesariamente la exposición térmica embrionaria en primer trimestre."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál de los siguientes índices de seguridad acústica resulta prioritario vigilar durante una exploración obstétrica de ocho semanas de gestación?",
                    [
                        ("Índice térmico craneal (TIc)", False, "El TIc aplica cuando el hueso craneal superficial queda directamente adyacente al transductor, no en un embrión temprano intrauterino."),
                        ("Índice térmico en tejidos blandos (TIs)", True, "Correcto: antes de las 10 semanas la mineralización ósea fetal es mínima o nula, por lo que TIs estima mejor el calentamiento tisular potencial."),
                        ("Índice térmico óseo (TIb) exclusivamente porque ya existe calota madura", False, "El TIb se vuelve prioritario después de las 10 semanas cuando avanza la osificación fetal significativa."),
                        ("Únicamente la ganancia global en decibelios porque equivale a energía emitida", False, "La ganancia solo amplifica la señal recibida y no modifica la potencia acústica transmitida al embrión."),
                    ],
                ),
                preg(
                    3,
                    "Al realizar un rastreo ginecológico abdominal en plano transversal, colocas correctamente la muesca del transductor hacia la derecha de la paciente. Ves un quiste simple en el lado derecho de la pantalla. ¿A qué ovario corresponde?",
                    [
                        ("Al ovario derecho materno sin excepciones", False, "La derecha materna se proyecta a la izquierda del monitor en la convención transversal tipo tomografía."),
                        ("Al fondo uterino central proyectado lateralmente", False, "La orientación lateral del marcador no traslada el eje medial hacia el extremo derecho de la pantalla."),
                        ("Al ovario izquierdo materno", True, "Exacto: con el marcador orientado a la derecha de la paciente, la derecha anatómica queda a la izquierda de la pantalla y la izquierda anatómica a la derecha."),
                        ("Es imposible saberlo sin girar la consola al revés", False, "La convención internacional fija la orientación derecha-paciente a izquierda-pantalla precisamente para evitar ambigüedad."),
                    ],
                ),
                preg(
                    4,
                    "Durante una evaluación de primer trimestre, un compañero activa Doppler pulsado para escuchar los latidos embrionarios y el indicador TIs marca 1.8. ¿Cuál es el ajuste correcto según ALARA?",
                    [
                        ("Continuar por cinco minutos porque cualquier TI menor de 3.0 es inocuo sin límite", False, "Un TI de 1.5–2.0 debe restringirse estrictamente y en 1T no se justifica exposición Doppler prolongada sin indicación clínica."),
                        ("Mantener Doppler pulsado pero aumentar al máximo la profundidad para disipar el calor", False, "Cambiar profundidad no elimina la focalización energética del volumen de muestra espectral sobre el embrión."),
                        ("Subir la potencia eléctrica al máximo para obtener la curva en menos segundos", False, "Elevar la potencia incrementa todavía más el TI y contradice por completo el principio ALARA."),
                        ("Desactivar Doppler pulsado y documentar la frecuencia cardíaca embrionaria con modo M manteniendo TI <0.7", True, "Correcto: el modo M registra de manera objetiva la frecuencia cardíaca fetal con energía acústica y calentamiento mínimos."),
                    ],
                ),
                preg(
                    5,
                    "Al valorar el ovario derecho en una mujer delgada observas una estructura redonda, anecoica, de pared lisa y con una franja marcadamente más brillante detrás de ella. ¿Qué fenómeno explica esa franja brillante?",
                    [
                        ("Reforzamiento acústico posterior propio de un contenido líquido con baja atenuación", True, "Exacto: el líquido simple atenúa mucho menos el ultrasonido que el tejido sólido adyacente, generando brillo posterior que respalda benignidad quística."),
                        ("Sombra acústica posterior causada por calcificación densa en el interior", False, "Las calcificaciones producen oscuridad o sombra detrás de ellas, no una banda brillante."),
                        ("Reverberación de cola de cometa por metal o gas retenido en la trompa", False, "La cola de cometa aparece como múltiples ecos lineales finos que se atenúan hacia abajo, no un halo homogéneo posterior."),
                        ("Sombra de borde por refracción tangencial que indica malignidad sólida", False, "La refracción causa líneas oscuras laterales y no implica malignidad ni aumento de brillo posterior."),
                    ],
                ),
                preg(
                    6,
                    "¿Qué ajuste de consola incrementa la brillantez de toda la imagen ecográfica en escala de grises sin aumentar la exposición acústica de la paciente?",
                    [
                        ("Incrementar la potencia de salida (output power) al máximo disponible", False, "Aumentar la potencia eleva directamente la intensidad sonora emitida y los índices TI y MI."),
                        ("Aumentar la ganancia total y redistribuir los controles de TGC", True, "Correcto: ganancia y TGC solo procesan y amplifican la señal de eco ya recibida por los cristales sin emitir energía adicional."),
                        ("Mantener congelado el modo Doppler color en la zona de interés", False, "El modo Doppler color añade carga acústica y no mejora la escala de grises."),
                        ("Duplicar la frecuencia de repetición de pulsos del modo espectral", False, "Este ajuste corresponde a Doppler pulsado para evitar aliasing y aumenta la deposición energética."),
                    ],
                ),
                preg(
                    7,
                    "En una paciente con sospecha de miomatosis de gran tamaño (fondo uterino sobre el ombligo), ¿cuál combinación de preparación vesical y transductor facilita el mapa global inicial?",
                    [
                        ("Vejiga llena con sonda endocavitaria de 10 MHz para ver la cicatriz umbilical", False, "La vejiga llena empuja el útero fuera del alcance limitado (6–8 cm) de la sonda endocavitaria."),
                        ("Sin gel acústico y sonda lineal superficial de 15 MHz", False, "Sin gel no se transmite el ultrasonido y una sonda de 15 MHz solo penetra pocos centímetros."),
                        ("Vejiga moderadamente llena y sonda curvilínea abdominal de 2–5 MHz", True, "Exacto: la vejiga desplaza el gas intestinal creando ventana acústica y la baja frecuencia penetra toda la pelvis y abdomen medio."),
                        ("Vejiga completamente vacía con transductor abdominal de alta frecuencia de 12 MHz", False, "La falta de ventana vesical y una frecuencia tan alta impiden visualizar masas grandes profundas."),
                    ],
                ),
                preg(
                    8,
                    "Durante un estudio vesical y uterino observas finos ecos grises difusos suspendidos dentro del ángulo anterior de la vejiga que desaparecen cuando cambias ligeramente el ángulo de insonación. ¿A qué corresponden probablemente?",
                    [
                        ("Detritus infecciosos purulentos o hematuria masiva confirmada", False, "Un artefacto dependiente del ángulo que desaparece al insonar desde otra ventana no confirma infección ni coágulos."),
                        ("Proyección papilar neoplásica proveniente de la pared vesical anterior", False, "Las lesiones papilares sólidas persisten en distintos ángulos y suelen mostrar vascularidad o base fija."),
                        ("Sombra acústica posterior de un mioma calcificado en el fondo uterino", False, "La sombra es una banda oscura sin ecos, no ecos grises finos flotantes."),
                        ("Artefacto de lóbulo lateral o reverberación cercana que no debe sobreinterpretarse", True, "Correcto: los haces secundarios o rebotes superficiales generan ecos falsos que desaparecen al modificar ventana, ángulo o ganancia."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Ajuste seguro y orientación en urgencias obstétricas tempranas",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes a una paciente de 24 años con prueba de embarazo positiva, amenorrea de 6+3 semanas y dolor leve en fosa ilíaca izquierda. La consola está encendida con preset «Abdominal Adulto» y potencia al 100 %. ¿Qué paso haces primero antes de apoyar la sonda?",
                        "opciones": [
                            {"t": "Usar el preset actual y empezar con Doppler pulsado para ahorrar tiempo", "ok": False, "ir": "n1", "fb": "Error de seguridad: el preset abdominal adulto no limita la salida obstétrica y el Doppler pulsado en 1T dispara el TIs innecesariamente."},
                            {"t": "Cambiar al preset obstétrico de primer trimestre (potencia baja, ALARA), verificar vejiga vacía y preparar sonda transvaginal con funda y desinfección previa confirmada", "ok": True, "ir": "n2", "fb": "Excelente inicio: optimizas resolución cercana, bioseguridad ALARA y control de infecciones antes de tocar a la paciente."},
                            {"t": "Pedirle que tome un litro de agua y usar sonda lineal superficial de 14 MHz", "ok": False, "ir": "n1", "fb": "Una sonda lineal superficial no alcanza estructuras pélvicas profundas y la vejiga llena estorba en vía transvaginal."},
                        ],
                    },
                    "n2": {
                        "texto": "Colocas la sonda endocavitaria en plano sagital y logras ver un saco gestacional excéntrico con saco vitelino y pequeño polo fetal. La parte posterior se ve ligeramente oscura pero el embrión es poco visible por tamaño. ¿Cómo optimizas la imagen y documentas la frecuencia cardíaca?",
                        "opciones": [
                            {"t": "Subir potencia al 100 % y activar Doppler pulsado por dos minutos", "ok": False, "ir": "n2", "fb": "Exposición térmica injustificada en un embrión de seis semanas cuando existe modo M seguro."},
                            {"t": "Aumentar ganancia/TGC distal, ajustar profundidad y foco al embrión, aplicar zoom de alta definición y medir FCF en modo M", "ok": True, "ir": "n3", "fb": "Precisión técnica impecable: maximizas nitidez de recepción y documentas actividad cardíaca con mínima energía acústica."},
                            {"t": "Incrementar la profundidad a 20 cm para incluir toda la cavidad abdominal", "ok": False, "ir": "n2", "fb": "Alejar la profundidad empequeñece al embrión, reduce cuadros por segundo e impide medir con exactitud."},
                        ],
                    },
                    "n3": {
                        "texto": "Al rotar 90 grados para evaluar el plano transversal de los anexos, confirmas la muesca orientada correctamente y ves un quiste ovárico simple anecoico con banda brillante detrás en el lado derecho del monitor. ¿Cómo lo reportas?",
                        "opciones": [
                            {"t": "Lesión sólida en ovario derecho por la franja brillante posterior", "ok": False, "ir": "n3", "fb": "Confundes tanto la convención transversal como el artefacto de reforzamiento acústico posterior."},
                            {"t": "Masa indeterminada en útero por imposibilidad de conocer lateralidad en transversal", "ok": False, "ir": "n3", "fb": "La convención espacial y referencias pélvicas permiten reportar con seguridad la lateralidad."},
                            {"t": "Imagen quística simple en anexo izquierdo con reforzamiento acústico posterior compatible con cuerpo lúteo o quiste funcional benigno", "ok": True, "ir": "fin", "fb": "Dominaste el tema: integraste lateralidad correcta, reforzamiento posterior benigno y seguridad ALARA en un caso real de guardia."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la práctica de principios físicos del ultrasonido en GyO: selección de transductor según frecuencia y penetración, bioseguridad ALARA (TIs/TIb/MI y modo M en 1T), orientación espacial y lectura de artefactos.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Practice Bulletin No. 175 — Ultrasound in Pregnancy", "anio": 2016, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2016/12/ultrasound-in-pregnancy"},
                {"nombre": "ISUOG Clinical Resources — Guidelines & Safety Statements", "anio": 2024, "url": "https://www.isuog.org/clinical-resources/isuog-guidelines.html"},
                {"nombre": "AIUM Official Statements — ALARA, Thermal and Mechanical Indices", "anio": 2023, "url": "https://www.aium.org/resources/official-statements"},
                {"nombre": "BMUS Safety Guidelines for the Safe Use of Diagnostic Ultrasound", "anio": 2022, "url": "https://www.bmus.org/policies-statements-guidelines/safety-statements/"},
                {"nombre": "FDA — Ultrasound Imaging Bioeffects and Safety Overview", "anio": 2023, "url": "https://www.fda.gov/medical-devices/medical-imaging/ultrasound-imaging"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b5-usg-primer-trimestre",
            "numero": 2,
            "anio": "R1",
            "bloque": 5,
            "titulo": "Ultrasonido del primer trimestre",
            "subtitulo": "Confirmación de embarazo intrauterino e hitos embriológicos, datación por longitud cráneo-caudal (ACOG CO 700), criterios SRU 2013 de pérdida gestacional, corionicidad gemelar (lambda frente a T) y diferenciación entre cuerpo lúteo, ectópico y PUL",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Hitos transvaginales (saco gestacional, vitelino, polo fetal), LCC con umbrales ACOG CO 700, criterios definitivos SRU 2013, signos lambda y T en gemelares y cuerpo lúteo frente a ectópico o PUL",
            "preguntaInicial": "Acude una primigesta de 28 años con amenorrea incierta, leve manchado vaginal y ecografía transvaginal previa hace diez días que mostró saco gestacional con saco vitelino pero sin embrión; hoy observas un embrión con longitud cráneo-caudal de 6 milímetros sin latido cardíaco visible: ¿cumple criterios definitivos SRU 2013 de pérdida gestacional o debes esperar otro control, y cómo manejas la incertidumbre?",
            "resumen": {
                "intro": "El ultrasonido del primer trimestre resuelve las cinco preguntas críticas de la obstetricia temprana: si el embarazo es intrauterino, cuál es su edad gestacional real, si mantiene viabilidad, cuántos fetos existen con su corionicidad y si existe patología anexial como embarazo ectópico. En Ginecología y Obstetricia R1, aplicar con rigor los criterios SRU 2013 y los umbrales de datación de ACOG evita dos catástrofes opuestas: interrumpir por error una gestación viable deseada o demorar el diagnóstico de un embarazo ectópico roto.",
                "secciones": [
                    {
                        "titulo": "Confirmación de embarazo intrauterino e hitos embriológicos",
                        "rotulos": [
                            "Saco gestacional verdadero vs pseudosaco",
                            "Saco vitelino como confirmación de EIU",
                            "Embrión y frecuencia cardíaca temprana",
                            "Zona discriminatoria de hCG beta",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b5-svg-usg-1t",
                            "Algoritmo visual del primer trimestre: hitos de embarazo intrauterino, datación LCC según ACOG CO 700, criterios SRU 2013 y corionicidad gemelar.",
                        ),
                        "puntos": [
                            "El primer hallazgo visible por vía transvaginal hacia las 4.5 a 5 semanas es el saco gestacional intrauterino: una colección líquida redondeada anecoica rodeada de un anillo ecogénico trofoblástico e implantada excéntricamente dentro de la decidua. A diferencia de este, el pseudosaco del embarazo ectópico se ubica en la línea central endometrial, presenta bordes irregulares o aguzados, cambia de forma con contracciones y carece de doble decidual.",
                            "La visualización inequívoca del saco vitelino dentro del saco gestacional —hacia las 5 a 5.5 semanas, habitualmente cuando el diámetro medio del saco alcanza 8 a 10 milímetros— confirma definitivamente un embarazo intrauterino salvo el excepcional embarazo heterotópico. El saco vitelino normal luce como un anillo esférico delgado, liso y brillante cuyo diámetro interno suele mantenerse por debajo de 6 milímetros durante el primer trimestre.",
                            "El polo embrionario adyacente al saco vitelino aparece con actividad cardíaca visible por vía transvaginal entre las 5.5 y 6 semanas, cuando el diámetro medio del saco ronda 16 a 20 milímetros. La frecuencia cardíaca embrionaria asciende fisiológicamente desde aproximadamente 100 a 110 latidos por minuto a las 6 semanas hasta alcanzar una meseta de 150 a 175 latidos entre las 9 y 10 semanas.",
                            "La llamada zona discriminatoria de gonadotropina coriónica humana beta sirve únicamente como umbral de orientación y nunca como prueba aislada para descartar un embarazo viable. Aunque con niveles de 1,500 a 2,000 mUI/mL suele verse saco en transvaginal, ACOG recomienda elevar la cautela hasta alrededor de 3,510 mUI/mL antes de sospechar firmemente ausencia anómala en gestaciones deseadas y evitar interrupciones inadvertidas.",
                        ],
                    },
                    {
                        "titulo": "Datación por longitud cráneo-caudal y reglas ACOG CO 700",
                        "rotulos": [
                            "Técnica estandarizada ISUOG de LCC",
                            "Precisión máxima en primer trimestre",
                            "Umbrales de redatación ACOG CO 700",
                            "Excepción absoluta de fertilización in vitro",
                        ],
                        "puntos": [
                            "La longitud cráneo-caudal (LCC) constituye el parámetro más preciso para establecer la edad gestacional entre las 7+0 y las 13+6 semanas, con margen de error de apenas cinco a siete días. Se mide en un plano sagital medio estricto con el embrión o feto en posición neutra (ni hiperflexionado ni hiperextendido), ocupando al menos la mitad a tres cuartas partes de la pantalla, colocando calipers desde la coronilla hasta el extremo caudal sin incluir saco vitelino ni extremidades.",
                            "Cuando la longitud cráneo-caudal supera 84 milímetros (equivalente aproximado a 14+0 semanas), la variabilidad postural y el estiramiento fetal reducen la confiabilidad de la medida; a partir de ese momento se emplea la biometría cefálica (circunferencia cefálica y diámetro biparietal) junto con el resto de la biometría básica. Se recomienda tomar al menos tres mediciones limpias y conservar la mejor o el promedio consistente.",
                            "Según la Opinión de Comité 700 del ACOG, la edad gestacional por fecha de última menstruación segura se conserva salvo que la ecografía discrepe más de cinco días cuando la LCC corresponde a 8+6 semanas o menos, o más de siete días entre 9+0 y 13+6 semanas. Una vez asignada la fecha probable de parto definitiva con base en un primer trimestre confiable, no vuelve a modificarse en trimestres posteriores.",
                            "Una regla fundamental en medicina reproductiva es la excepción de la fertilización in vitro: cuando la gestación proviene de transferencia embrionaria documentada, la edad gestacional se calcula exclusivamente a partir de la fecha exacta de la transferencia y la edad del embrión (día tres o día cinco). Ninguna discrepancia ultrasonográfica en el primer trimestre ni en estudios ulteriores autoriza a redatar un embarazo concebido mediante reproducción asistida.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente asegura su fecha de última menstruación como confiable y calcula hoy 11+2 semanas; en el ultrasonido transvaginal obtienes una LCC de 54 mm equivalente a 12+1 semanas. ¿Mantienes la FPP por FUM o redatas según ACOG CO 700?",
                            "respuesta": "Se mantiene la FPP por FUM porque la diferencia entre 12+1 y 11+2 semanas es de 6 días, y entre 9+0 y 13+6 semanas ACOG CO 700 exige una discrepancia mayor de 7 días para redatar el embarazo.",
                        },
                    },
                    {
                        "titulo": "Criterios SRU 2013 de pérdida gestacional temprana",
                        "rotulos": [
                            "Criterios diagnósticos definitivos",
                            "Intervalos temporales tras saco previo",
                            "Hallazgos sospechosos no diagnósticos",
                            "Conducta segura ante duda clínica",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Verificación estricta con sonda transvaginal y congelación limpia antes de aplicar los umbrales SRU 2013 que evitan diagnósticos prematuros de pérdida gestacional.",
                        ),
                        "puntos": [
                            "El consenso de la Society of Radiologists in Ultrasound (SRU 2013) fijó umbrales conservadores para alcanzar especificidad prácticamente del cien por ciento en el diagnóstico de embarazo no viable: una longitud cráneo-caudal mayor o igual a 7 milímetros sin actividad cardíaca visible, o un diámetro medio del saco gestacional mayor o igual a 25 milímetros sin embrión detectable en su interior, confirman definitivamente pérdida gestacional temprana.",
                            "También constituyen criterios diagnósticos definitivos la ausencia de embrión con latido cardíaco al menos 14 días (dos semanas) después de una ecografía inicial que demostró un saco gestacional sin saco vitelino, así como la ausencia de embrión con latido al menos 11 días después de un estudio previo que documentó un saco gestacional con saco vitelino visible. Contar los días calendario con precisión resulta obligatorio.",
                            "Existen hallazgos francamente sospechosos que aumentan la probabilidad de falla pero NO permiten concluirla aún: LCC menor de 7 milímetros sin latido, diámetro medio del saco entre 16 y 24 milímetros sin embrión, ausencia de embrión siete a trece días después de saco sin vitelino (o siete a diez días tras saco con vitelino), signo del amnios vacío, saco vitelino mayor de 7 milímetros o hematoma subcoriónico extenso.",
                            "En toda paciente hemodinámicamente estable con hallazgos sospechosos pero sin cumplir criterios definitivos SRU 2013, está contraindicado indicar legrado, aspiración manual o misoprostol. La conducta correcta consiste en informar con empatía la incertidumbre, detallar signos de alarma (sangrado abundante, fiebre o dolor agudo) y repetir la ecografía transvaginal en 7 a 10 días para confirmar evolución o pérdida con absoluta seguridad diagnóstica.",
                        ],
                        "ejercicio": {
                            "pregunta": "En una paciente asintomática que hace 12 días tenía un saco gestacional con saco vitelino visible, hoy observas nuevamente solo el saco gestacional con vitelino y sin embrión. ¿Cuál es el diagnóstico y por qué?",
                            "respuesta": "Pérdida gestacional temprana definitiva según SRU 2013, pues han transcurrido más de 11 días (12 días) desde una ecografía previa que ya documentaba saco gestacional con saco vitelino sin aparición ulterior de embrión con latido cardíaco.",
                        },
                    },
                    {
                        "titulo": "Evaluación temprana de corionicidad y amnionicidad gemelar",
                        "rotulos": [
                            "Ventana ideal antes de 14 semanas",
                            "Signo lambda (dicoriónico)",
                            "Signo de la T (monocoriónico)",
                            "Gemelar monoamniótico y riesgos",
                        ],
                        "puntos": [
                            "El primer trimestre —especialmente entre las 10 y las 13+6 semanas— ofrece la oportunidad de oro para definir corionicidad y amnionicidad con una precisión superior al 95 por ciento. Determinar si ambos fetos comparten una sola placenta resulta decisivo porque el riesgo de morbimortalidad perinatal, muerte intrauterina y complicaciones vasculares es drásticamente superior en las gestaciones monocoriónicas que en las dicoriónicas.",
                            "En el embarazo dicoriónico-diamniótico cada saco posee su propio corion y placenta (fusionada o separada), generando el signo lambda o pico gemelar: una cuña triangular de tejido coriónico ecogénico que se insinúa entre las capas basales de la membrana divisoria donde se inserta en la placenta. Esta membrana suele apreciarse gruesa, típicamente mayor de 2 milímetros, y ofrece mejor pronóstico obstétrico global.",
                            "El embarazo monocoriónico-diamniótico se identifica por el signo de la T: las dos hojas amnióticas se unen perpendicularmente a la superficie placentaria sin proyección triangular de corion interpuesta, formando una membrana muy fina y delicada. Esta arquitectura implica anastomosis vasculares placentarias compartidas que obligan a vigilancia ecográfica cada dos semanas desde la semana 16 para detectar tempranamente síndrome de transfusión feto-fetal.",
                            "Cuando existe una sola placenta y no se identifica ninguna membrana divisoria tras exploración cuidadosa por vía transvaginal entre dos embriones con dos latidos distintos, se sospecha embarazo monocoriónico-monoamniótico. Esta variante infrecuente conlleva riesgo elevado de entrelazamiento agudo de cordones umbilicales, malformaciones congénitas y discordancia de crecimiento, exigiendo referencia temprana a medicina materno-fetal para seguimiento especializado.",
                        ],
                    },
                    {
                        "titulo": "Diferenciación entre cuerpo lúteo y embarazo ectópico",
                        "rotulos": [
                            "Morfología del cuerpo lúteo",
                            "Anillo tubárico y localización extraovárica",
                            "Signo de deslizamiento con la sonda",
                            "Anillo de fuego y trampa del Doppler",
                        ],
                        "puntos": [
                            "El cuerpo lúteo gravídico sostiene hormonalmente el embarazo temprano mediante progesterona y aparece como una estructura redondeada intraovárica de pared algo gruesa o crenada, con contenido variable (anecoico o con ecos internos finos en red cuando existe hemorragia fisiológica). Suele localizarse ipsilateral al anexo molesto y constituye el principal simulador de un embarazo ectópico tubárico para quien inicia el aprendizaje ecográfico.",
                            "El embarazo ectópico tubárico típico se sitúa fuera del parénquima ovárico, generalmente adyacente a él, presentándose como una masa anexial compleja o un halo ecogénico brillante conocido como signo del anillo tubárico (a veces con saco vitelino o embrión con latido extrauterino, que confirman definitivamente ectópico). Ante la ausencia de gestación intrauterina, toda masa anexial extraovárica debe considerarse ectópico hasta demostrar lo contrario.",
                            "La maniobra dinámica del signo de deslizamiento diferencia ambas entidades con gran sencillez: al presionar suavemente la sonda transvaginal o la pared abdominal anterior, el cuerpo lúteo permanece fijo dentro de la corteza ovárica y ambos se desplazan como una sola unidad. En cambio, un embarazo ectópico tubárico suele separarse y deslizarse independientemente respecto al ovario adyacente.",
                            "Un error clásico consiste en interpretar el intenso flujo periférico vascular llamado «anillo de fuego» como patognomónico de embarazo ectópico; en realidad, el cuerpo lúteo normal exhibe exactamente el mismo patrón circular de baja resistencia al Doppler color. Nunca utilices la vascularidad periférica aislada para diagnosticar ectópico: la ubicación anatómica intraovárica frente a extraovárica sigue siendo la clave determinante.",
                        ],
                        "ejercicio": {
                            "pregunta": "Con cavidad uterina vacía y prueba positiva ves un halo vascular periférico de 2.2 cm junto al ovario derecho. ¿Cómo distingues en tiempo real si es cuerpo lúteo o ectópico?",
                            "respuesta": "Identifica si reside dentro del parénquima ovárico y aplica presión suave con la sonda: el cuerpo lúteo se mueve solidario con el ovario, mientras el ectópico tubárico es extraovárico y se desliza separado.",
                        },
                    },
                    {
                        "titulo": "Embarazo de localización desconocida (PUL) y banderas de urgencia",
                        "rotulos": [
                            "Definición exacta de PUL",
                            "Seguimiento seriado con hCG beta",
                            "Evaluación de líquido libre ecogénico",
                            "Criterios de urgencia quirúrgica",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-obstetricia-preeclampsia-hellp",
                            "Vigilancia estrecha de parámetros hemodinámicos, signos de sangrado y control clínico prioritario en escenarios obstétricos de alto riesgo.",
                        ),
                        "puntos": [
                            "El embarazo de localización desconocida (PUL) no es un diagnóstico definitivo sino una clasificación temporal: corresponde a una mujer con prueba de embarazo positiva en quien la ecografía transvaginal no logra demostrar ni un embarazo intrauterino inequívoco ni un embarazo ectópico ni restos retenidos. Entre sus posibles desenlaces figuran un embarazo intrauterino muy temprano, un aborto espontáneo ya resuelto o un ectópico aún no visible.",
                            "En la paciente con PUL hemodinámicamente estable, el seguimiento se apoya en cuantificaciones seriadas de hCG beta exactamente cada 48 horas junto con vigilancia clínica cercana. Un ascenso adecuado suele superar el 35 a 53 por ciento en 48 horas (aunque algunos ectópicos simulan ascensos casi normales), una caída rápida orienta hacia pérdida espontánea y una meseta o ascenso subóptimo eleva fuertemente la sospecha de embarazo ectópico.",
                            "Durante la exploración transvaginal resulta obligatorio inspeccionar el fondo de saco de Douglas y, ante dolor importante, completar el barrido abdominal hacia el espacio hepatorrenal de Morison. Una escasa lámina anecoica puede ser fisiológica, pero el líquido moderado o abundante con ecos internos en vidrio esmerilado sugiere fuertemente hemoperitoneo secundario a rotura tubárica y obliga a correlacionar inmediatamente con signos vitales y hemoglobina.",
                            "La inestabilidad hemodinámica, la taquicardia inexplicable, la hipotensión, el síncope, el dolor pélvico agudo con irritación peritoneal o el líquido libre ecogénico en el cuadrante superior derecho contraindican el manejo expectante ambulatorio. En esos casos, la paciente requiere reanimación inmediata con hemoderivados disponibles y resolución quirúrgica urgente para controlar la hemorragia.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Criterios SRU 2013: pérdida gestacional definitiva frente a sospechosa",
                    "columnas": ["Hallazgo transvaginal", "Diagnóstico definitivo", "Sospechoso (repetir 7–10 días)"],
                    "filas": [
                        ["Embrión sin FCF", "LCC >=7 mm", "LCC <7 mm"],
                        ["Saco sin embrión", "DMS >=25 mm", "DMS 16–24 mm"],
                        ["Tiempo tras SG sin SV", ">=14 días sin embrión con FCF", "7–13 días sin embrión con FCF"],
                        ["Tiempo tras SG con SV", ">=11 días sin embrión con FCF", "7–10 días sin embrión con FCF"],
                        ["Otros signos de alerta", "No concluyentes por sí solos", "Amnios vacío, SV >7 mm, hematoma grande"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar misoprostol o aspiración uterina con LCC de 5–6 mm sin FCF o DMS de 20 mm sin embrión violando los criterios definitivos SRU 2013.",
                    "Tratar como embarazo ectópico a una paciente estable basándose únicamente en un valor aislado de hCG beta <3,510 mUI/mL sin hallazgos anexiales claros.",
                    "Omitir el registro de corionicidad (signo lambda o T) antes de las 14 semanas en gestación gemelar, perdiendo la ventana más precisa para vigilancia monocoriónica.",
                    "Confundir el anillo de fuego vascular de un cuerpo lúteo intraovárico con un embarazo ectópico tubárico o pasar por alto el signo de deslizamiento.",
                    "Mandar a domicilio con seguimiento de 48 horas a una paciente con PUL que presenta dolor peritoneal intenso, taquicardia o líquido libre ecogénico en Douglas o Morison.",
                ],
                "perlas": [
                    "El saco vitelino dentro de un saco gestacional intrauterino confirma embarazo intrauterino; un pseudosaco central en un ectópico jamás contiene vitelino.",
                    "La LCC mide en plano sagital neutro entre 7+0 y 13+6 semanas: redatar si discrepa >5 días (<=8+6 sem) o >7 días (9+0–13+6 sem), salvo en FIV.",
                    "SRU 2013 memorizable: «7–25–14–11» (LCC >=7 mm, DMS >=25 mm, >=14 d tras SG sin SV, >=11 d tras SG con SV).",
                    "Signo lambda equivale a gemelar dicoriónico; signo de la T delata placenta compartida monocoriónica con riesgo de transfusión feto-fetal.",
                    "Tanto el cuerpo lúteo como el ectópico muestran anillo de fuego; diferencia ambos viendo si la masa se mueve con el ovario o separada de él.",
                    "El líquido libre ecogénico en fondo de saco o Morison con dolor agudo sugiere hemoperitoneo y requiere evaluación quirúrgica inmediata.",
                ],
            },
            "guion": {
                "entrada": "En este segundo tema revisamos el ultrasonido del primer trimestre, la evaluación más trascendente para confirmar viabilidad, fechar con exactitud el embarazo y descartar patología potencialmente mortal como el embarazo ectópico.",
                "puentes": [
                    "Revisemos primero los hitos embriológicos transvaginales y cómo diferenciar un saco gestacional verdadero del engañoso pseudosaco.",
                    "Entremos en la técnica correcta para medir la longitud cráneo-caudal y memorizar los umbrales de redatación de ACOG CO 700.",
                    "Dominemos ahora los criterios SRU 2013 para no diagnosticar jamás de forma prematura una pérdida gestacional.",
                    "Pasemos a los embarazos gemelares: por qué el signo lambda frente al signo de la T debe documentarse antes de la semana catorce.",
                    "Aprendamos a separar con seguridad un cuerpo lúteo inocente de un embarazo ectópico usando localización y signo de deslizamiento.",
                    "Cerremos con el protocolo de embarazo de localización desconocida y las señales ecográficas que obligan a actuar como urgencia quirúrgica.",
                ],
                "cierre": "Recuerda la fórmula SRU 7–25–14–11, fecha una sola vez con una buena LCC, documenta corionicidad temprana y ante un PUL protege siempre la estabilidad hemodinámica materna.",
            },
            "tarjetas": [
                card("¿Qué estructura ecográfica confirma definitivamente un embarazo intrauterino y permite distinguirlo del pseudosaco de un ectópico?", "La presencia inequívoca de un saco vitelino o de un embrión dentro del saco gestacional excéntrico intradecidual (salvo el raro heterotópico)."),
                card("¿Qué valores de diámetro medio del saco (DMS) marcan habitualmente la aparición transvaginal del saco vitelino y del embrión con FCF?", "El saco vitelino suele verse con DMS >=8–10 mm (5–5.5 semanas) y el embrión con latido con DMS >=16–20 mm (5.5–6 semanas)."),
                card("¿Cuáles son los umbrales ACOG CO 700 para redatar un embarazo por longitud cráneo-caudal frente a una FUM segura?", "Discrepancia mayor de 5 días cuando la edad por USG es <=8+6 semanas, y mayor de 7 días entre 9+0 y 13+6 semanas."),
                card("¿Se debe redatar por LCC en primer trimestre una gestación lograda mediante fertilización in vitro con transferencia embrionaria documentada?", "No; la fecha de transferencia y la edad del embrión (día 3 o 5) son inamovibles y nunca se modifican por biometría ultrasonográfica."),
                card("¿Qué regla nemotécnica resume los cuatro criterios definitivos SRU 2013 para diagnosticar pérdida gestacional temprana?", "«7–25–14–11»: LCC >=7 mm sin FCF, DMS >=25 mm sin embrión, >=14 días tras SG sin SV, o >=11 días tras SG con SV sin embrión con FCF."),
                card("¿Qué conducta corresponde ante una paciente estable con LCC de 5 mm sin latido cardíaco o DMS de 20 mm sin embrión?", "No diagnosticar pérdida definitiva ni evacuar el útero; explicar hallazgos sospechosos, dar signos de alarma y repetir USG transvaginal en 7 a 10 días."),
                card("¿Qué signo ecográfico del primer trimestre identifica una gestación gemelar dicoriónica-diamniótica y cuál una monocoriónica-diamniótica?", "El signo lambda (cuña triangular coriónica) indica dicoriónico; el signo de la T (membrana delgada perpendicular sin tejido coriónico) indica monocoriónico."),
                card("¿Por qué el embarazo gemelar monocoriónico exige vigilancia ecográfica cada dos semanas desde la semana 16?", "Porque comparten una sola placenta con anastomosis vasculares, elevando el riesgo de síndrome de transfusión feto-fetal, restricción selectiva y muerte fetal."),
                card("¿Cuál es la diferencia dinámica clave al presionar con la sonda entre un cuerpo lúteo y un embarazo ectópico tubárico?", "El cuerpo lúteo es intraovárico y se mueve junto con el ovario; el ectópico tubárico es extraovárico y se separa al aplicar presión (signo de deslizamiento positivo)."),
                card("¿Por qué el llamado «anillo de fuego» al Doppler color no permite diagnosticar por sí solo un embarazo ectópico?", "Porque el cuerpo lúteo gravídico fisiológico presenta exactamente el mismo halo circular de flujo periférico de baja resistencia."),
                card("¿Qué define exactamente un embarazo de localización desconocida (PUL) y cuál es su seguimiento en paciente estable?", "Prueba de embarazo positiva sin evidencia transvaginal de EIU ni ectópico; requiere hCG beta seriada cada 48 horas, signos de alarma y nueva valoración."),
                card("¿Qué hallazgo ecográfico en Douglas o en el cuadrante superior derecho convierte un PUL en sospecha inmediata de ectópico roto?", "Líquido libre moderado-abundante con ecos internos (en vidrio esmerilado o coágulos) o extensión al espacio de Morison, compatibles con hemoperitoneo."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 29 años con FUM segura se calcula en 8+1 semanas. En la ecografía transvaginal mides en plano sagital neutro una LCC de 11 mm (correspondiente a 7+2 semanas, 6 días menos). Según ACOG CO 700, ¿qué haces?",
                    [
                        ("Redatar la fecha probable de parto usando la LCC porque la discrepancia es mayor de 5 días", True, "Exacto: hasta las 8+6 semanas, ACOG CO 700 establece redatar si la diferencia entre FUM y USG excede 5 días (aquí es de 6 días)."),
                        ("Conservar la FUM porque antes de las 9 semanas solo se redatan diferencias mayores de 10 días", False, "El umbral de >10 días aplica entre las 16+0 y las 21+6 semanas, no en el primer trimestre temprano."),
                        ("Esperar hasta la semana 28 para definir la fecha definitiva con longitud femoral", False, "La biometría del tercer trimestre tiene el mayor margen de error (±21 días) y no debe sustituir al primer trimestre."),
                        ("Promediar ambas fechas porque la LCC siempre subestima una semana exacta", False, "No existe indicación de promediar; se selecciona la fecha ecográfica según los umbrales ACOG."),
                    ],
                ),
                preg(
                    2,
                    "Acude una paciente estable que tuvo hace ocho días un saco gestacional con saco vitelino visible. Hoy observas el mismo saco con vitelino pero aún sin embrión detectable. ¿Cuál es la conducta correcta según SRU 2013?",
                    [
                        ("Programar aspiración manual endouterina hoy por haber pasado más de siete días", False, "Con saco vitelino previo se exigen al menos 11 días sin embrión con FCF para criterio definitivo."),
                        ("Repetición de ecografía transvaginal en 7 a 10 días porque 8 días es sospechoso pero no definitivo", True, "Correcto: el intervalo definitivo tras visualizar saco gestacional con saco vitelino es >=11 días; entre 7 y 10 días solo es sospechoso."),
                        ("Iniciar misoprostol oral en domicilio y no repetir ultrasonido", False, "Interrumpir un embarazo sin cumplir criterios SRU 2013 conlleva riesgo real de dañar una gestación viable."),
                        ("Confirmar embarazo ectópico cervical y administrar metotrexato", False, "La presencia de saco vitelino intrauterino ya confirmó embarazo intrauterino."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál de los siguientes hallazgos transvaginales cumple de manera aislada criterio definitivo SRU 2013 de pérdida gestacional temprana?",
                    [
                        ("LCC de 5.5 mm sin frecuencia cardíaca visible", False, "Requiere >=7 mm sin actividad cardíaca; 5.5 mm es hallazgo sospechoso que amerita control."),
                        ("Diámetro medio del saco de 21 mm sin embrión", False, "Requiere >=25 mm sin embrión para diagnóstico definitivo; 21 mm amerita repetir estudio."),
                        ("Diámetro medio del saco de 27 mm sin embrión visible en su interior", True, "Exacto: un DMS >=25 mm sin embrión alcanza prácticamente 100 % de especificidad para pérdida gestacional temprana."),
                        ("Saco vitelino de 7.5 mm acompañado de embrión con FCF de 135 lpm", False, "Un vitelino >7 mm es sospechoso o factor de mal pronóstico, pero la presencia de latido activo descarta muerte embrionaria actual."),
                    ],
                ),
                preg(
                    4,
                    "A las 11+5 semanas realizas ultrasonido de una gestación gemelar y ves dos fetos separados por una membrana muy delgada que se inserta perpendicularmente en una sola masa placentaria sin tejido coriónico triangular. ¿Qué clasificas?",
                    [
                        ("Embarazo dicoriónico-diamniótico con signo lambda típico", False, "El signo lambda presenta una cuña triangular ecogénica de corion entre ambas membranas."),
                        ("Embarazo monocoriónico-monoamniótico por ausencia de tabique", False, "Sí existe membrana divisoria delgada entre los dos sacos, lo que descarta gestación monoamniótica."),
                        ("Embarazo gemelar discordante con pseudosaco accesorio", False, "Dos fetos dentro de una cavidad gestacional corresponden a gestación gemelar real, no a pseudosaco."),
                        ("Embarazo monocoriónico-diamniótico con signo de la T", True, "Correcto: el signo de la T demuestra placenta compartida con dos amnios y obliga a seguimiento quincenal desde la semana 16."),
                    ],
                ),
                preg(
                    5,
                    "Durante un estudio transvaginal con cavidad uterina vacía y hCG beta de 2,100 mUI/mL, observas una estructura redonda de 2.4 cm con flujo periférico en «anillo de fuego». ¿Qué dato distingue mejor un cuerpo lúteo de un ectópico?",
                    [
                        ("Si la lesión se halla dentro del parénquima ovárico y se mueve junto con él al presionar con la sonda", True, "Exacto: la localización intraovárica y la ausencia de separación dinámica identifican al cuerpo lúteo, mientras que el ectópico es extraovárico."),
                        ("La sola presencia del anillo de fuego vascular al Doppler color", False, "Tanto el cuerpo lúteo fisiológico como el embarazo ectópico exhiben flujo periférico en anillo de fuego."),
                        ("Que la paciente refiera dolor leve del mismo lado de la lesión", False, "Un cuerpo lúteo hemorrágico o distendido provoca dolor unilateral indistinguible del ectópico no roto."),
                        ("Un valor único de hCG beta de 2,100 mUI/mL en ausencia de saco", False, "Este valor no supera el umbral conservador de precaución (3,510 mUI/mL) ni distingue masas intraováricas de tubáricas."),
                    ],
                ),
                preg(
                    6,
                    "Una paciente con amenorrea de siete semanas, útero vacío y prueba positiva presenta dolor intenso súbito, presión arterial de 88/54 mmHg, pulso de 124 lpm y líquido libre con ecos internos en fondo de saco de Douglas y Morison. ¿Qué procede?",
                    [
                        ("Solicitar hCG beta seriada cada 48 horas y alta con analgésico oral", False, "Conducta mortal ante un cuadro evidente de hemoperitoneo por embarazo ectópico roto."),
                        ("Reanimación inmediata, acceso venoso grueso, tipaje y cruce e intervención quirúrgica urgente", True, "Correcto: la inestabilidad hemodinámica más líquido libre ecogénico en Morison sugiere hemoperitoneo activo que exige control quirúrgico inmediato."),
                        ("Administrar metotrexato intramuscular en dosis única y revalorar en una semana", False, "La inestabilidad hemodinámica y el hemoperitoneo son contraindicaciones absolutas de metotrexato."),
                        ("Realizar exclusivamente tomografía computarizada contrastada antes de llamar al cirujano", False, "Demora el control quirúrgico vital en una paciente chocada con diagnóstico ecográfico suficiente."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuál error técnico invalida con mayor frecuencia la medición de la longitud cráneo-caudal (LCC) en una ecografía de 10 semanas?",
                    [
                        ("Obtener el plano sagital medio incluyendo el saco vitelino dentro de los calipers o con el feto hiperflexionado", True, "Exacto: incluir el saco vitelino sobrestima artificialmente la LCC, mientras que una flexión marcada la subestima alterando la datación."),
                        ("Usar zoom de alta definición para que el embrión ocupe 60 % de la pantalla", False, "Por el contrario, el zoom adecuado es un criterio de calidad exigido por ISUOG."),
                        ("Utilizar la vía transvaginal cuando la resolución abdominal es limitada", False, "La vía transvaginal suele ofrecer mayor precisión en gestaciones tempranas."),
                        ("Colocar calipers en posición neutra desde coronilla hasta extremo caudal", False, "Esa es precisamente la técnica correcta estandarizada."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál afirmación es verdadera respecto a la zona discriminatoria de hCG beta en una gestación deseada sin síntomas graves?",
                    [
                        ("Con 1,200 mUI/mL sin saco visible se confirma embarazo ectópico y debe administrarse metotrexato", False, "Demasiado bajo y peligroso: gestaciones intrauterinas viables, sobre todo múltiples o con útero miomatoso, aún pueden no verse."),
                        ("Basta un valor aislado superior a 1,500 mUI/mL para programar legrado diagnóstico inmediato", False, "Un solo valor en ese rango jamás justifica evacuar el útero sin certeza diagnóstica."),
                        ("Un valor único inferior a 3,510 mUI/mL no debe emplearse aisladamente para descartar viabilidad ni interrumpir un embarazo deseado", True, "Correcto: ACOG recomienda cautela hasta aproximadamente 3,510 mUI/mL combinando seguimiento seriado de hCG y ecografía antes de concluir falla."),
                        ("La hCG beta se duplica exactamente a cada 12 horas en todos los embarazos intrauterinos sanos", False, "El ascenso esperado fisiológico en gestación temprana es de al menos 35–53 % cada 48 horas, no duplicación cada 12 horas."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Embarazo temprano con LCC dudosa y anexo ecogénico",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 30 años con amenorrea incierta, escaso manchado y estabilidad hemodinámica. El ultrasonido transvaginal muestra útero vacío con línea endometrial de 10 mm, un quiste intraovárico derecho de 2 cm con anillo de fuego y escaso líquido anecoico en Douglas. ¿Cuál es tu clasificación inicial?",
                        "opciones": [
                            {"t": "Embarazo ectópico roto confirmado por el anillo de fuego ovárico", "ok": False, "ir": "n1", "fb": "El quiste es intraovárico (típico cuerpo lúteo) y la paciente está estable sin líquido ecogénico."},
                            {"t": "Embarazo de localización desconocida (PUL); tomar hCG beta basal, biometría y planear control seriado a 48 h con signos de alarma claros", "ok": True, "ir": "n2", "fb": "Decisión segura: evitas etiquetar un cuerpo lúteo normal como ectópico y garantizas vigilancia estrecha."},
                            {"t": "Embarazo intrauterino fallido que amerita legrado aspirativo hoy mismo", "ok": False, "ir": "n1", "fb": "Sin saco gestacional ni certeza anatómica jamás se indica evacuación uterina."},
                        ],
                    },
                    "n2": {
                        "texto": "Regresa a los 10 días tras ascenso adecuado de hCG beta; ahora visualizas un saco gestacional excéntrico con saco vitelino y un embrión de LCC 5.5 mm sin latido cardíaco visible. ¿Qué criterio SRU 2013 aplicas?",
                        "opciones": [
                            {"t": "Confirmar pérdida gestacional temprana definitiva y ofrecer misoprostol", "ok": False, "ir": "n2", "fb": "Error: SRU 2013 exige LCC >=7 mm sin FCF para diagnóstico definitivo; 5.5 mm es aún sospechoso."},
                            {"t": "Catalogar hallazgo sospechoso pero no diagnóstico y repetir ecografía transvaginal en 7–10 días dando signos de alarma", "ok": True, "ir": "n3", "fb": "Rigor clínico impecable: proteges una posible gestación viable temprana manteniendo acompañamiento empático."},
                            {"t": "Indicar Doppler pulsado durante cinco minutos para obligar al corazón a aparecer", "ok": False, "ir": "n2", "fb": "El Doppler prolongado no hace aparecer un latido inexistente y eleva la exposición térmica."},
                        ],
                    },
                    "n3": {
                        "texto": "En la cita de control nueve días después aparecen dos sacos amnióticos con dos fetos vivos de LCC concordante con 8+4 semanas y una fina membrana que se inserta perpendicularmente en una sola placenta sin pico triangular (signo de la T). ¿Qué impacto tiene este hallazgo?",
                        "opciones": [
                            {"t": "Gestación monocoriónica-diamniótica: fijar edad gestacional definitiva con LCC y referir para vigilancia quincenal desde la semana 16", "ok": True, "ir": "fin", "fb": "Resolución perfecta: fechas con precisión en 1T y detectas a tiempo el riesgo vascular de placenta compartida."},
                            {"t": "Gestación dicoriónica sin riesgo adicional que solo necesita control a las 36 semanas", "ok": False, "ir": "n3", "fb": "El signo de la T corresponde a monocoriónica, la de mayor riesgo de transfusión feto-fetal."},
                            {"t": "Diferir la evaluación de corionicidad hasta el tercer trimestre cuando la membrana se vea más gruesa", "ok": False, "ir": "n3", "fb": "En el tercer trimestre los signos lambda y T pierden sensibilidad; el 1T es la ventana de oro."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste el abordaje de primer trimestre: diferenciaste PUL y cuerpo lúteo, evitaste un falso diagnóstico SRU 2013 e identificaste oportunamente la corionicidad monocoriónica.",
                    },
                },
            },
            "guias": [
                {"nombre": "Doubilet PM et al. — SRU Consensus: Diagnostic Criteria for Nonviable Pregnancy Early in the First Trimester (NEJM)", "anio": 2013, "url": "https://doi.org/10.1056/NEJMra1302417"},
                {"nombre": "ACOG Committee Opinion No. 700 — Methods for Estimating the Due Date", "anio": 2017, "url": "https://www.acog.org/clinical/clinical-guidance/committee-opinion/articles/2017/05/methods-for-estimating-the-due-date"},
                {"nombre": "ISUOG Practice Guidelines — First Trimester Fetal Ultrasound Scan", "anio": 2023, "url": "https://www.isuog.org/clinical-resources/isuog-guidelines/practice-guidelines-english/first-trimester-fetal-ultrasound-scan.html"},
                {"nombre": "ACOG Practice Bulletin No. 193 — Tubal Ectopic Pregnancy", "anio": 2018, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2018/03/tubal-ectopic-pregnancy"},
                {"nombre": "ISUOG Practice Guidelines — Role of Ultrasound in Twin Pregnancy", "anio": 2023, "url": "https://www.isuog.org/clinical-resources/isuog-guidelines/practice-guidelines-english/role-of-ultrasound-in-twin-pregnancy.html"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b5-biometria-fetal-basica",
            "numero": 3,
            "anio": "R1",
            "bloque": 5,
            "titulo": "Biometría fetal básica (segundo y tercer trimestre)",
            "subtitulo": "Planos estándar ISUOG para diámetro biparietal, circunferencia cefálica, circunferencia abdominal y longitud femoral, estimación de peso fetal Hadlock, reglas de redatación en 2T/3T y crecimiento seriado con intervalo mínimo de 2 a 3 semanas",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Cuatro planos ISUOG (DBP, CC, CA, LF), colocación exacta de calipers, fórmula Hadlock IV (±10–15 %), umbrales ACOG CO 700 en 2T/3T e intervalo mínimo de 2–3 semanas para crecimiento seriado",
            "preguntaInicial": "Atiendes a una paciente de 31 años con embarazo bien datado en el primer trimestre que hoy cursa 33+2 semanas; la biometría muestra peso estimado en percentil 8 con circunferencia abdominal en percentil 4, y tu compañero propone repetir la ecografía en seis días para «ver si ya creció» y recorrer la fecha probable de parto: ¿por qué son erróneas ambas conductas y qué estándar ISUOG garantiza mediciones fiables?",
            "resumen": {
                "intro": "La biometría fetal del segundo y tercer trimestre permite seguir la trayectoria de crecimiento, calcular el peso fetal estimado y detectar desviaciones relevantes como restricción de crecimiento o macrosomía. Sin embargo, pequeños errores de plano o de colocación de calipers alteran fácilmente el percentil y disparan inducciones innecesarias. Dominar los cuatro planos clásicos recomendados por ISUOG, la fórmula de Hadlock, las reglas de redatación tardía y el intervalo mínimo entre estudios seriados constituye una competencia esencial de primer año.",
                "secciones": [
                    {
                        "titulo": "Diámetro biparietal y circunferencia cefálica en plano transtálamico",
                        "rotulos": [
                            "Referencias anatómicas del plano axial",
                            "Colocación de calipers para DBP",
                            "Medición elíptica de CC",
                            "Moldeamiento craneal e índice cefálico",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b5-svg-biometria-fetal",
                            "Lámina integradora de planos estándar ISUOG para DBP, CC, CA y LF, cálculo de peso fetal con Hadlock y reglas de redatación e intervalo seriado.",
                        ),
                        "puntos": [
                            "Tanto el diámetro biparietal (DBP) como la circunferencia cefálica (CC) se obtienen en un único plano axial transtálamico estricto. Los hitos obligatorios son: contorno craneal ovalado y simétrico, hoz cerebral o línea media ecogénica continua interrumpida anteriormente por la caja rectangular del cavum del septum pellucidum, y ambos tálamos simétricos flanqueando el centro; no deben visualizarse las órbitas ni el cerebelo en esta imagen.",
                            "Para el DBP, el haz se orienta idealmente perpendicular a la línea media cefálica (ángulo cercano a 90 grados) y la cabeza ocupa entre 50 y 75 por ciento de la pantalla. En la convención clásica empleada con la fórmula de Hadlock se coloca un caliper en el borde externo del parietal proximal (leading edge) y el otro en el borde interno del parietal distal (outer-to-inner), en el punto de anchura máxima.",
                            "La circunferencia cefálica se traza ajustando una elipse continua alrededor del borde externo completo de la calota ósea craneal (outer-to-outer), excluyendo el grosor del cuero cabelludo y el líquido amniótico. Conviene verificar que la curva abrace con simetría ambos hemisferios; cuando el cráneo se halla muy encajado en la pelvis o dolicocéfalo, el acceso oblicuo puede obligar a complementar con proyección abdominal o gentil elevación.",
                            "El índice cefálico (cociente entre DBP y diámetro occipitofrontal multiplicado por cien) suele oscilar entre 70 y 86 por ciento. Cuando la compresión pélvica, el oligohidramnios o la presentación pélvica deforman el cráneo hacia braquicefalia o dolicocefalia, el DBP se distorsiona de forma notoria; en ese escenario la CC resulta considerablemente más robusta y confiable para estimar edad y crecimiento cefálico.",
                        ],
                    },
                    {
                        "titulo": "Circunferencia abdominal: la medida más sensible del crecimiento",
                        "rotulos": [
                            "Plano transversal estrictamente circular",
                            "Vena umbilical en forma de «J»",
                            "Estómago y exclusión de riñones",
                            "Valor clínico en RCIU y macrosomía",
                        ],
                        "puntos": [
                            "La circunferencia abdominal (CA) se adquiere en un corte transversal perpendicular al eje del tronco fetal procurando una forma lo más circular posible, nunca ovalada ni comprimida por la sonda. Un error frecuente consiste en inclinar el plano de manera oblicua a lo largo del tórax o abdomen, lo cual alarga falsamente el contorno y sobrestima el peso fetal hasta en varios cientos de gramos.",
                            "La referencia vascular indispensable en el hígado es el tramo intrahepático de la vena umbilical dirigiéndose en ángulo suave con morfología en «J» o bastón hacia el seno portal izquierdo, completamente encerrado dentro del parénquima hepático. Si la vena umbilical se extiende como una línea recta larga que atraviesa desde la piel abdominal anterior hasta la columna, el corte está demasiado bajo y oblicuo, invalidando la medición.",
                            "En el mismo corte deben observarse la cámara gástrica llena de líquido en el lado izquierdo fetal y una sola costilla simétrica a cada costado (confirmando perpendicularidad). No deben incluirse los riñones fetales (indican plano muy inferior) ni las cuatro cámaras cardíacas (indican plano muy superior). La elipse se ajusta sobre la superficie externa exacta de la piel fetal sin incluir cordón libre.",
                            "Fisiopatológicamente, la CA refleja el volumen hepático y las reservas de glucógeno y tejido adiposo subcutáneo, por lo que constituye el parámetro aislado más sensible ante alteraciones nutricionales. Un aplanamiento en la curva de CA suele preceder al descenso de la cabeza en la restricción de crecimiento asimétrica, mientras que una CA desproporcionadamente mayor al percentil 90 alerta sobre macrosomía asociada a hiperinsulinismo en diabetes gestacional.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la evaluación de una paciente de 35 semanas con diabetes gestacional notas un abdomen fetal ovalado donde ves la vena umbilical saliendo recta hacia la piel anterior y se vislumbra un riñón. ¿Qué defecto técnico ocurrió y cómo impacta el peso estimado?",
                            "respuesta": "El corte quedó demasiado caudal y oblicuo; la forma alargada sobrestima falsamente la circunferencia abdominal y eleva artificialmente el peso fetal estimado en la fórmula de Hadlock. Debe reposicionarse el transductor buscando un corte circular superior con la vena umbilical en «J» y sin riñones.",
                        },
                    },
                    {
                        "titulo": "Longitud femoral y calidad técnica en huesos largos",
                        "rotulos": [
                            "Visualización completa de la diáfisis",
                            "Ángulo perpendicular al haz",
                            "Exclusión de epífisis cartilaginosas",
                            "Control de calidad de los cuatro planos",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Estandarización de la técnica de medición a pie de cama: orientación perpendicular del haz, zoom adecuado y congelación antes de colocar calipers.",
                        ),
                        "puntos": [
                            "La longitud femoral (LF) mide exclusivamente la porción osificada de la diáfisis del fémur más cercano a la sonda, mostrada como una línea brillante nítida con sombra acústica posterior limpia y ambos extremos romos bien delimitados. Se debe confirmar que toda la longitud ósea quede comprendida en un mismo plano longitudinal sin desvanecimiento angular en sus puntas ni curvatura artificial.",
                            "Para máxima exactitud física, el fémur debe orientarse en ángulo aproximado de 45 a 90 grados respecto al haz ultrasonográfico incidente, aprovechando la resolución axial y evitando la refracción extrema. Cuando la diáfisis apunta casi paralela al haz (menos de 30 grados), la pérdida de reflexión especular acorta de forma aparente el hueso y falsea la edad o el diagnóstico de fémur corto.",
                            "Los calipers se posicionan con precisión sobre los extremos calcificados de la diáfisis ósea, excluyendo el cartílago de las epífisis proximales y distales, el trocánter mayor y el llamado espolón epifisario distal que puede brillar en el tercer trimestre avanzado. Incluir por descuido esas prolongaciones añade varios milímetros erróneos y altera desproporcionadamente la estimación ponderal.",
                            "Como estándar transversal de control de calidad ISUOG en las cuatro biometrías, cada imagen congelada debe emplear zoom de lectura para ocupar al menos la mitad a tres cuartas partes de la pantalla, contar con ganancia balanceada sin sobreexposición de bordes óseos y verificar ausencia de movimiento fetal. Guardar las capturas estandarizadas permite auditoría clínica interna y comparación confiable entre operadores distintos.",
                        ],
                        "ejercicio": {
                            "pregunta": "En una exploración de 32 semanas colocas el fémur muy inclinado casi paralelo al haz y mides una LF en percentil 3, mientras DBP, CC y CA están en percentil 50. ¿Cuál es el primer paso antes de sospechar displasia esquelética o restricción?",
                            "respuesta": "Recolocar el transductor buscando un ángulo de insonación entre 45 y 90 grados y confirmar ambos extremos romos osificados con sombra posterior; si la medición se corrige a rango normal, se trataba de acortamiento técnico por ángulo paralelo. Si persiste corta, valorar otros huesos largos y anatomía detallada.",
                        },
                    },
                    {
                        "titulo": "Estimación de peso fetal con fórmulas de Hadlock y sus límites",
                        "rotulos": [
                            "Fórmula Hadlock IV y III",
                            "Margen de error inherente ±10–15 %",
                            "Factores que degradan la precisión",
                            "Uso prudente en macrosomía",
                        ],
                        "puntos": [
                            "La estimación del peso fetal (PFE) integra múltiples dimensiones biométricas mediante modelos logarítmicos validados internacionalmente; entre ellos, Hadlock IV (DBP, CC, CA y LF) y Hadlock III (CC, CA y LF) —este último especialmente útil cuando el DBP está alterado por moldeamiento craneal— representan el estándar recomendado por ISUOG y ACOG para poblaciones obstétricas diversas.",
                            "Todo residente debe comunicar con claridad que incluso en manos expertas con planos perfectos, la PFE conlleva un margen de error inherente de ±10 a ±15 por ciento respecto al peso real al nacer. Ese intervalo implica que un feto estimado en 3,800 gramos puede pesar en la realidad entre 3,230 y 4,370 gramos, por lo que una sola medición nunca predice con exactitud absoluta el desenlace mecánico del parto.",
                            "La precisión disminuye todavía más en los extremos ponderales (fetos muy prematuros menores de 1,000 gramos o macrosómicos mayores de 4,000 gramos), en presencia de obesidad materna marcada, oligohidramnios severo, presentación cefálica profundamente encajada o durante el trabajo de parto activo. Asimismo, aplicar una fórmula diseñada con una convención de DBP distinta a la utilizada introduce sesgos sistemáticos innecesarios.",
                            "De acuerdo con el boletín de macrosomía de ACOG, no debe indicarse cesárea electiva únicamente por sospecha ecográfica de feto grande salvo umbrales muy elevados: peso fetal estimado igual o mayor a 5,000 gramos en mujeres sin diabetes, o igual o mayor a 4,500 gramos en pacientes con diabetes pregestacional o gestacional. El criterio obstétrico siempre integra pelvimetría clínica, antecedentes y evolución del trabajo de parto.",
                        ],
                    },
                    {
                        "titulo": "Reglas de redatación en segundo y tercer trimestre (ACOG CO 700)",
                        "rotulos": [
                            "Inamovilidad de un 1T confiable",
                            "Umbrales ACOG en segundo trimestre",
                            "Precaución extrema en tercer trimestre",
                            "Registro único de EG asignada",
                        ],
                        "puntos": [
                            "La regla primordial de datación obstétrica establece que una vez fijada una edad gestacional confiable mediante ecografía de primer trimestre (o fecha de transferencia en fertilización in vitro), esa fecha probable de parto nunca vuelve a modificarse con biometrías del segundo ni tercer trimestre. Redatar más adelante ocultaría una restricción verdadera de crecimiento haciéndola pasar por un embarazo «más joven».",
                            "Cuando la paciente llega por primera vez al control prenatal sin ultrasonido previo ni FUM segura —o con discrepancias significativas—, ACOG CO 700 fija umbrales crecientes: entre 14+0 y 15+6 semanas se redata si difiere más de 7 días; entre 16+0 y 21+6 semanas si excede 10 días; y entre 22+0 y 27+6 semanas si la diferencia supera 14 días respecto a la fecha menstrual referida.",
                            "En el tercer trimestre (igual o mayor a 28+0 semanas) la variabilidad biológica individual se multiplica de forma notable, alcanzando márgenes de error de ±21 días. Si una paciente acude tardíamente sin ningún control previo, solo se redata cuando la discrepancia rebasa los 21 días y siempre interpretando el hallazgo con enorme cautela clínica para no pasar por alto un feto gravemente restringido ni inducir prematurez yatrógena.",
                            "En la historia clínica prenatal debe figurar claramente el término «edad gestacional asignada» junto con el método empleado para calcularla (FUM confirmada por 1T, LCC o biometría 2T). En cada visita subsecuente los centímetros de fondo uterino y las biometrías ecográficas proyectan el crecimiento sobre esa edad fija, en lugar de reportar edades cambiantes basadas en cada parámetro aislado.",
                        ],
                        "ejercicio": {
                            "pregunta": "Acude a las 19+0 semanas por FUM incierta sin ecografía previa; su biometría calcula 21+1 semanas (15 días mayor). ¿Redatas según ACOG CO 700?",
                            "respuesta": "Sí: entre 16+0 y 21+6 semanas se redata cuando la discrepancia supera 10 días. Fijas 21+1 semanas como edad gestacional asignada definitiva y no vuelves a cambiarla en controles ulteriores.",
                        },
                    },
                    {
                        "titulo": "Crecimiento seriado, percentiles e intervalo mínimo de 2 a 3 semanas",
                        "rotulos": [
                            "Por qué esperar al menos 2–3 semanas",
                            "Diferencia entre PEG y RCIU",
                            "Criterios Delphi básicos de RCF",
                            "Estática fetal y vigilancia complementaria",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-pocus-vexus-tvp",
                            "Evaluación seriada estructurada y correlación hemodinámica complementaria para distinguir hallazgos fisiológicos de compromiso real de perfusión.",
                        ),
                        "puntos": [
                            "Repetir la biometría fetal con intervalos menores de 14 días (idealmente se esperan tres semanas y nunca menos de dos semanas) invalida la interpretación de velocidad de crecimiento. Como el error aleatorio de medición (±10–15 %) supera fácilmente la ganancia ponderal biológica de una sola semana, los controles prematuros producen falsos diagnósticos de «estancamiento» o saltos ilusorios de percentil que elevan la ansiedad e intervenciones.",
                            "La interpretación en curvas poblacionales o estandarizadas exige distinguir entre feto pequeño para la edad gestacional (PEG, peso estimado o CA por debajo del percentil 10 sin datos de disfunción placentaria) y restricción del crecimiento fetal (RCF o RCIU), condición patológica donde el feto no alcanza su potencial genético por insuficiencia placentaria y afronta mayor riesgo de hipoxia, acidemia y mortalidad perinatal.",
                            "Según los criterios de consenso internacionales avalados por ISUOG, en ausencia de anomalías mayores la RCF se establece con peso estimado o circunferencia abdominal por debajo del percentil 3, o bien por debajo del percentil 10 asociado a caída superior a dos cuartiles en las curvas o alteración del Doppler feto-placentario (arterias uterinas o umbilical). Por el extremo opuesto, un peso superior al percentil 90 define feto grande para edad gestacional.",
                            "Toda biometría básica de segundo y tercer trimestre debe complementarse sistemáticamente con situación fetal (longitudinal, transversa u oblicua), presentación (cefálica o pélvica), ubicación placentaria, líquido amniótico y documentación breve de frecuencia cardíaca fetal normal (110 a 160 latidos por minuto). Esta visión integradora convierte cuatro números aislados en una evaluación prenatal completa y segura para decidir referencia oportunamente.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Estándares ISUOG de los cuatro planos biométricos básicos",
                    "columnas": ["Medida", "Plano e hitos obligatorios", "Calipers / técnica", "Error frecuente"],
                    "filas": [
                        ["DBP (BPD)", "Axial transtálamico: CSP, tálamos, sin cerebelo/órbitas", "Externo a interno (Hadlock), perpendicular", "Corte oblicuo o bajo (cerebelo)"],
                        ["CC (HC)", "Mismo plano transtálamico simétrico", "Elipse borde óseo externo", "Incluir piel o líquido amniótico"],
                        ["CA (AC)", "Transversal circular: estómago, vena en «J», 1 costilla", "Elipse en borde cutáneo externo", "Ver riñones, corazón o vena recta"],
                        ["LF (FL)", "Longitudinal completo de diáfisis más cercana", "Solo diáfisis osificada (45°–90°)", "Incluir epífisis o ángulo <30°"],
                    ],
                },
                "banderas_rojas": [
                    "Redatar un embarazo que ya contaba con ultrasonido confiable de primer trimestre al detectar un feto pequeño en el tercer trimestre, enmascarando una RCIU.",
                    "Repetir la biometría fetal antes de 14 días (intervalo mínimo 2–3 semanas) e interpretar la variación aleatoria de error como estancamiento real.",
                    "Aceptar un corte abdominal oblicuo con la vena umbilical recta o con visualización de riñones, sobrestimando falsamente el peso fetal y la macrosomía.",
                    "Indicar cesárea programada exclusivamente por PFE ecográfica de 4,000 gramos sin diabetes ni otros criterios obstétricos, ignorando el error de ±10–15 %.",
                    "Diagnosticar fémur corto sin antes asegurar que el eje diafisario estuvo entre 45 y 90 grados respecto al haz ultrasonográfico incidente.",
                ],
                "perlas": [
                    "Un solo plano transtálamico correcto sirve tanto para DBP como para CC: línea media, CSP y tálamos sin cerebelo ni órbitas.",
                    "Ante moldeamiento craneal o presentación pélvica, confía más en la CC que en el DBP o emplea Hadlock III.",
                    "La CA con vena umbilical en «J» es el parámetro individual más sensible tanto para restricción asimétrica como para macrosomía diabética.",
                    "Hadlock IV tiene error inherente de ±10–15 %; umbral de cesárea por macrosomía sospechada: >=4,500 g en diabética y >=5,000 g sin diabetes.",
                    "Regla ACOG CO 700 para redatar sin 1T: >7 d (14–15+6 sem), >10 d (16–21+6 sem), >14 d (22–27+6 sem) y >21 d (>=28 sem).",
                    "El intervalo mínimo para crecimiento seriado es de 2 a 3 semanas; menos de 14 días mide error del operador, no biología fetal.",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al tercer tema del bloque: la biometría fetal básica del segundo y tercer trimestre. Dominar los cuatro planos estándar te permitirá calcular pesos confiables, detectar restricción real y evitar errores costosos en la sala de parto.",
                "puentes": [
                    "Comencemos por la cabeza fetal: los hitos del plano transtálamico que validan al mismo tiempo el diámetro biparietal y la circunferencia cefálica.",
                    "Pasemos ahora a la circunferencia abdominal, el parámetro más sensible para detectar alteraciones metabólicas y nutricionales del feto.",
                    "Revisemos la longitud femoral y por qué el ángulo de insonación evita falsos diagnósticos de fémur corto.",
                    "Analicemos la fórmula de Hadlock, su margen de error de diez a quince por ciento y su papel real en decisiones de macrosomía.",
                    "Repasemos cuándo se permite redatar en segundo o tercer trimestre según ACOG CO 700 y cuándo queda estrictamente prohibido.",
                    "Cerremos con el crecimiento seriado: por qué esperar mínimo dos a tres semanas y cómo diferenciar un PEG de una restricción real.",
                ],
                "cierre": "Cuatro planos impecables, una sola edad gestacional asignada y paciencia de dos a tres semanas entre controles: esa disciplina protege tanto al feto restringido como al feto sano.",
            },
            "tarjetas": [
                card("¿Qué tres referencias anatómicas deben verse y cuáles dos deben excluirse en el plano axial transtálamico para DBP y CC?", "Deben verse línea media (hoz cerebral), cavum del septum pellucidum y tálamos simétricos; deben excluirse cerebelo y órbitas."),
                card("¿Por qué la circunferencia cefálica (CC) es más confiable que el DBP ante moldeamiento craneal o presentación pélvica?", "Porque el DBP se altera drásticamente en braquicefalia o dolicocefalia, mientras el perímetro elíptico externo (CC) se mantiene mucho más estable."),
                card("En la medición del DBP adaptada a la fórmula de Hadlock, ¿qué convención de calipers se utiliza clásicamente?", "De borde externo del parietal proximal a borde interno del parietal distal (outer-to-inner), en el ancho máximo perpendicular a la línea media."),
                card("¿Qué tres hallazgos anatómicos validan un corte estándar de circunferencia abdominal (CA) según ISUOG?", "Contorno circular simétrico, cámara gástrica izquierda, vena umbilical intrahepática en forma de «J» hacia el seno portal y una sola costilla lateral (sin corazón ni riñones)."),
                card("¿Cuál es el error más común al medir la CA cuando la vena umbilical aparece como línea recta desde la piel hasta la columna?", "Plano oblicuo demasiado caudal que ovala el abdomen y sobrestima artificialmente el perímetro y el peso fetal estimado."),
                card("¿Por qué la circunferencia abdominal se considera el parámetro biométrico individual más sensible para detectar RCIU y macrosomía?", "Porque refleja el tamaño hepático y los depósitos de glucógeno y tejido adiposo subcutáneo, primeros en alterarse en insuficiencia placentaria o hiperinsulinismo."),
                card("¿Qué ángulo respecto al haz y qué extremos anatómicos exige una medición correcta de la longitud femoral (LF)?", "Ángulo de 45 a 90 grados para evitar acortamiento técnico, colocando calipers solo en los extremos osificados de la diáfisis sin incluir epífisis ni trocánter mayor."),
                card("¿Qué parámetros integra la fórmula Hadlock IV y cuál es su margen de error inherente respecto al peso real al nacer?", "Integra DBP, CC, CA y LF (Hadlock III omite DBP si hay moldeamiento), con error inherente habitual de ±10 a ±15 %."),
                card("Según ACOG, ¿qué pesos fetales estimados justifican considerar cesárea electiva por macrosomía sospechada?", "Peso estimado >=5,000 gramos en gestantes sin diabetes y >=4,500 gramos en gestantes con diabetes pregestacional o gestacional."),
                card("¿Cuáles son los umbrales ACOG CO 700 para redatar en 2T y 3T cuando no existe primer trimestre confiable?", ">7 días (14+0–15+6 sem), >10 días (16+0–21+6 sem), >14 días (22+0–27+6 sem) y >21 días en >=28+0 semanas (con alta cautela)."),
                card("¿Cuál es el intervalo mínimo recomendado entre dos biometrías seriadas para evaluar crecimiento fetal real?", "Al menos 2 a 3 semanas (idealmente 3, mínimo absoluto 14 días), porque antes el error de medición (±10–15 %) supera al crecimiento biológico."),
                card("¿Qué diferencia operativa distingue a un feto PEG de una restricción de crecimiento fetal (RCF) según consenso ISUOG?", "PEG es PFE o CA <p10 sin disfunción placentaria; RCF implica PFE o CA <p3, o <p10 con Doppler patológico o caída >2 cuartiles en la curva de crecimiento."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Al revisar el archivo de biometría de una colega notas que en la imagen del diámetro biparietal se distinguen claramente ambos hemisferios cerebelosos en la fosa posterior. ¿Qué problema presenta esa captura?",
                    [
                        ("Es el plano ideal porque incluye el cerebelo para mejorar la fórmula Hadlock", False, "El plano que muestra cerebelo corresponde al corte transcerebelar, útil para anatomía de fosa posterior, no para DBP."),
                        ("El plano está rotado demasiado caudalmente hacia fosa posterior y altera la precisión del DBP y la CC", True, "Exacto: el plano transtálamico de DBP/CC exige ver CSP y tálamos excluyendo cerebelo y órbitas."),
                        ("Es correcto siempre que se utilice la elipse en el borde interno del cuero cabelludo", False, "La CC se traza en el borde óseo externo en el plano transtálamico correcto."),
                        ("Permite medir simultáneamente longitud femoral y estómago en un solo cuadro", False, "Ningún plano axial craneal evalúa tórax, abdomen ni fémur."),
                    ],
                ),
                preg(
                    2,
                    "Una gestante de 33+0 semanas previamente bien datada por LCC en la semana 10 acude por primera vez a tu turno y su biometría arroja un peso en percentil 6 con CA en percentil 4. ¿Cuál conducta es correcta respecto a su fecha y seguimiento?",
                    [
                        ("Redatar el embarazo restándole tres semanas para que el feto quede en percentil 45", False, "Redatar un embarazo ya fijado en 1T oculta una posible restricción placentaria grave y aumenta riesgo de óbito."),
                        ("Repetir otra biometría exactamente en 5 días para confirmar si ya cruzó el percentil 10", False, "En 5 días la ganancia biológica es menor al error de ±10–15 %, generando falsos resultados."),
                        ("Conservar la edad gestacional asignada en 1T, iniciar estudio de RCF (Doppler, líquido amniótico) y repetir biometría en 2–3 semanas", True, "Correcto: jamás se modifica un 1T confiable; se evalúa bienestar/Doppler y se controla crecimiento al menos cada 2–3 semanas."),
                        ("Indicar cesárea programada hoy por macrosomía asimétrica", False, "Un percentil 6 indica sospecha de restricción, exactamente lo opuesto a macrosomía."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál de los siguientes cortes ecográficos valida correctamente la medición de la circunferencia abdominal (CA)?",
                    [
                        ("Corte donde se visualizan simultáneamente los dos riñones fetales y el cordón insertándose en la piel", False, "Los riñones y la salida externa del cordón indican un plano demasiado inferior que altera el perímetro."),
                        ("Corte donde se aprecian las cuatro cámaras cardíacas con la vena cava inferior", False, "Las cuatro cámaras cardíacas ubican el plano en el tórax superior, no en el abdomen."),
                        ("Corte oblicuo ovalado con la vena umbilical recorriendo recta todo el diámetro anteroposterior", False, "La vena recta revela oblicuidad excesiva y sobrestima artificialmente la CA."),
                        ("Corte transversal circular con cámara gástrica izquierda, vena umbilical intrahepática en «J» y una sola costilla simétrica", True, "Exacto: esos hitos aseguran perpendicularidad anatómica correcta y máxima reproducibilidad de la CA."),
                    ],
                ),
                preg(
                    4,
                    "Durante la biometría de una paciente en 34 semanas con diabetes gestacional mal controlada, obtienes una PFE por Hadlock IV de 4,050 gramos. ¿Qué orientación clínica es más acertada según ACOG?",
                    [
                        ("La PFE conlleva error de ±10–15 % y en diabetes el umbral para considerar cesárea electiva por macrosomía es >=4,500 g", True, "Exacto: informar la incertidumbre real evita cesáreas innecesarias por una sola estimación cercana a 4,000 g."),
                        ("La fórmula Hadlock IV tiene error menor al 1 % y obliga a cesárea inmediata con >=3,900 g", False, "El margen de error es mucho mayor (±10–15 %), sobre todo en pesos altos."),
                        ("Debe ignorarse la CA y calcular el peso usando exclusivamente el DBP", False, "En diabetes gestacional la CA es precisamente el predictor más sensible del crecimiento fetal excesivo."),
                        ("En pacientes diabéticas solo se considera cesárea por macrosomía cuando la PFE supera los 6,000 g", False, "El umbral recomendado por ACOG en diabetes es >=4,500 g (>=5,000 g sin diabetes)."),
                    ],
                ),
                preg(
                    5,
                    "Una paciente acude sin control previo ni ecografía de primer trimestre y refiere una FUM incierta correspondiente a 20+0 semanas. La biometría de hoy estima 22+0 semanas (14 días mayor). Según ACOG CO 700, ¿qué corresponde?",
                    [
                        ("Conservar 20+0 semanas porque en 2T solo se redatan diferencias mayores de 21 días", False, "El umbral de >21 días corresponde al tercer trimestre (>=28 semanas)."),
                        ("Redatar el embarazo a 22+0 semanas porque entre 16+0 y 21+6 semanas se redatan discrepancias >10 días", True, "Correcto: 14 días supera el umbral de 10 días establecido por ACOG CO 700 para ese rango gestacional."),
                        ("Programar inducción en la semana 36 compensando ambas fechas", False, "Promediar o inducir arbitrariamente no tiene sustento obstétrico."),
                        ("Usar la LCC porque todavía mantiene exactitud de ±5 días a las 22 semanas", False, "La LCC solo es válida hasta 13+6 semanas (<=84 mm)."),
                    ],
                ),
                preg(
                    6,
                    "En una medición de longitud femoral de 36 semanas, ¿cuál de los siguientes detalles técnicos evita sobrestimar el hueso largo?",
                    [
                        ("Medir desde el trocánter mayor hasta la punta del espolón epifisario distal", False, "Incluir trocánter y epífisis cartilaginosa añade milímetros falsos y sobrestima la LF."),
                        ("Alinear el fémur completamente paralelo al haz de ultrasonido", False, "Un ángulo casi paralelo subestima la longitud real por pérdida de reflexión en los extremos."),
                        ("Colocar los calipers únicamente sobre los extremos calcificados de la diáfisis excluyendo las epífisis", True, "Exacto: ISUOG define la LF estrictamente como la longitud de la diáfisis osificada con el haz perpendicular."),
                        ("Reducir el zoom hasta que el fémur ocupe 10 % de la pantalla", False, "Un zoom mínimo dificulta ubicar con precisión los bordes óseos y amplifica el error del operador."),
                    ],
                ),
                preg(
                    7,
                    "En un feto en presentación pélvica franca con oligohidramnios leve observas un índice cefálico de 65 % (dolicocefalia). ¿Qué ajuste biométrico ofrece mayor fiabilidad?",
                    [
                        ("Confiar prioritariamente en la CC (y emplear Hadlock III) porque el DBP se encuentra distorsionado por moldeamiento", True, "Correcto: la dolicocefalia aplana el DBP pero conserva casi intacto el perímetro elíptico externo de la cabeza fetal."),
                        ("Repetir únicamente el DBP tres veces y descartar la CC y la CA", False, "Repetir un diámetro comprimido solo consolida el error sistemático."),
                        ("Duplicar el valor obtenido de DBP para compensar la compresión pélvica", False, "No existe ningún factor empírico válido para multiplicar el DBP."),
                        ("Diagnosticar automáticamente microcefalia severa y craneosinostosis", False, "Un índice cefálico bajo en pélvica suele ser moldeamiento postural benigno si la CC es normal."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál hallazgo orienta hacia restricción de crecimiento fetal (RCF) más allá de un simple feto pequeño constitucional (PEG)?",
                    [
                        ("PFE estable en percentil 14 con Doppler umbilical normal y líquido amniótico conservado", False, "Un percentil 14 estable y hemodinámica normal se encuentra dentro del rango constitucional."),
                        ("CA aislada en percentil 52 con PFE en percentil 48 y crecimiento lineal en tres semanas", False, "Hallazgos completamente normales que descartan restricción."),
                        ("Feto en percentil 9 con incremento paralelo exacto en tres semanas y Doppler normal", False, "Sugiere feto PEG constitucional, no necesariamente disfunción placentaria (aunque amerita vigilancia)."),
                        ("PFE o CA menor del percentil 3, o menor del percentil 10 con caída >2 cuartiles o Doppler patológico", True, "Correcto: esos criterios de consenso identifican compromiso placentario y mayor riesgo perinatal."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Auditoría de biometría fetal y manejo de discordancia en 32 semanas",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en consulta prenatal a una paciente de 29 años con embarazo datado por LCC en la semana 9+4. Hoy cursa 32+1 semanas. El interno te entrega un reporte con PFE en percentil 7, pero al abrir la imagen del abdomen ves un óvalo alargado, vena umbilical recta saliendo hacia la piel y un riñón derecho visible. ¿Cuál es tu primera acción?",
                        "opciones": [
                            {"t": "Hospitalizar hoy mismo para cesárea por RCIU severa sin revisar la imagen", "ok": False, "ir": "n1", "fb": "Nunca tomes decisiones obstétricas mayores sin auditar la calidad técnica del plano biométrico."},
                            {"t": "Repetir personalmente los planos estándar ISUOG (axial transtálamico, CA circular con vena en «J» y LF a 45°–90°) antes de clasificar el crecimiento", "ok": True, "ir": "n2", "fb": "Criterio clínico excelente: la mala calidad del corte invalida el percentil calculado y debes reobtener las medidas."},
                            {"t": "Recorrer la fecha probable de parto dos semanas atrás para que el percentil mejore", "ok": False, "ir": "n1", "fb": "Prohibido redatar un embarazo ya fijado con LCC confiable de primer trimestre."},
                        ],
                    },
                    "n2": {
                        "texto": "Al repetir el estudio con técnica ISUOG impecable, el fémur perpendicular es normal (percentil 40), la CC es normal (percentil 32), pero la CA real queda en percentil 4 y la PFE resulta en percentil 8, con líquido amniótico normal. ¿Qué plan de vigilancia indicas?",
                        "opciones": [
                            {"t": "Repetir una biometría dentro de cuatro días para confirmar si aumenta de peso", "ok": False, "ir": "n2", "fb": "Antes de 14 días el error de medición enmascara el crecimiento real; no sirve para evaluar tendencia."},
                            {"t": "Complementar con evaluación Doppler feto-placentaria, mantener vigilancia estrecha del bienestar fetal y repetir biometría en 2–3 semanas", "ok": True, "ir": "n3", "fb": "Manejo exacto: confirmas asimetría con CA baja, estratificas disfunción placentaria y respetas el intervalo biológico."},
                            {"t": "Dar de alta sin controles hasta el inicio espontáneo del trabajo de parto a las 41 semanas", "ok": False, "ir": "n2", "fb": "Una PFE <p10 con CA en p4 requiere estratificación y seguimiento estrecho por riesgo de RCF."},
                        ],
                    },
                    "n3": {
                        "texto": "En el control tres semanas después (35+1 semanas), la CA cayó al percentil 2 y la PFE está en percentil 3 con Doppler aún sin flujo reverso. La paciente pregunta si es seguro «cambiar su fecha de parto a 32 semanas» para esperar un mes más. ¿Cómo respondes?",
                        "opciones": [
                            {"t": "Explicar que la fecha fijada en 1T no cambia, confirmar diagnóstico de restricción de crecimiento fetal (<p3) y referir/planear vigilancia y momento de parto según Doppler y guías ACOG/ISUOG", "ok": True, "ir": "fin", "fb": "Dominaste el tema: auditaste planos, respetaste intervalos, protegiste la EG asignada e identificaste RCF real."},
                            {"t": "Aceptar recorrer la fecha porque en el tercer trimestre todas las ecografías corrigen a las del primero", "ok": False, "ir": "n3", "fb": "Concepto opuesto a la evidencia: el margen en 3T es ±21 días y ocultaría un feto gravemente restringido."},
                            {"t": "Indicar que la LF normal descarta completamente cualquier insuficiencia placentaria", "ok": False, "ir": "n3", "fb": "La restricción asimétrica preserva huesos y cabeza inicialmente mientras cae la CA por depleción hepática."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la práctica de biometría fetal básica: auditaste los planos ISUOG, aplicaste Hadlock con conciencia de error y seguiste las reglas ACOG CO 700 e intervalo mínimo de 2–3 semanas.",
                    },
                },
            },
            "guias": [
                {"nombre": "ISUOG Practice Guidelines — Ultrasound Assessment of Fetal Biometry and Growth", "anio": 2019, "url": "https://www.isuog.org/clinical-resources/isuog-guidelines/practice-guidelines-english/ultrasound-assessment-of-fetal-biometry-and-growth.html"},
                {"nombre": "ACOG Committee Opinion No. 700 — Methods for Estimating the Due Date", "anio": 2017, "url": "https://www.acog.org/clinical/clinical-guidance/committee-opinion/articles/2017/05/methods-for-estimating-the-due-date"},
                {"nombre": "ACOG Practice Bulletin No. 227 — Fetal Growth Restriction", "anio": 2021, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2021/02/fetal-growth-restriction"},
                {"nombre": "ACOG Practice Bulletin No. 216 — Macrosomia", "anio": 2020, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2020/01/macrosomia"},
                {"nombre": "Hadlock FP et al. — Estimation of Fetal Weight with the Use of Head, Body, and Femur Measurements (AJOG)", "anio": 1985, "url": "https://doi.org/10.1016/0002-9378(85)90228-X"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b5-liquido-amniotico-placenta",
            "numero": 4,
            "anio": "R1",
            "bloque": 5,
            "titulo": "Evaluación de líquido amniótico y placenta",
            "subtitulo": "Índice de líquido amniótico (ILA) frente a bolsillo vertical máximo (BVM), localización placentaria actual (previa frente a inserción baja <20 mm), signos de alarma de espectro de placenta acreta (PAS) y perfil biofísico fetal de Manning",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Medición técnica ILA y BVM con preferencia por BVM, distancia placentaria al OCI por vía transvaginal, banderas rojas de espectro acreta (PAS) y cinco componentes del perfil biofísico de Manning",
            "preguntaInicial": "Evalúas en tococirugía a una secundigesta de 34 semanas con una cesárea previa e historia de leve sangrado indoloro; la ecografía abdominal sugiere placenta anterior «baja» y un índice de líquido amniótico de 4.2 cm con bolsillo vertical máximo de 2.6 cm: ¿cómo clasificas realmente el líquido amniótico, qué vía confirma la distancia al orificio cervical interno y qué señales de alarma te obligan a descartar espectro de placenta acreta?",
            "resumen": {
                "intro": "El líquido amniótico refleja en gran medida la perfusión placentaria y la función renal fetal, mientras que la placenta determina la seguridad anatómica del parto y del riesgo hemorrágico materno. Valorar ambos componentes con rigor en segundo y tercer trimestre previene intervenciones obstétricas innecesarias por falsos diagnósticos de oligohidramnios y evita catástrofes hemorrágicas al detectar oportunamente placenta previa o espectro de placenta acreta antes del nacimiento.",
                "secciones": [
                    {
                        "titulo": "Técnica y puntos de corte: ILA frente a bolsillo vertical máximo",
                        "rotulos": [
                            "Cálculo de ILA en cuatro cuadrantes",
                            "Cálculo estricto de BVM (SDP/MVP)",
                            "Puntos de corte para oligo y polihidramnios",
                            "Uso de Doppler color ante cordón oculto",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b5-svg-liquido-placenta",
                            "Síntesis clínica de líquido amniótico (ILA vs BVM), placenta previa e inserción baja (<20 mm), signos de alarma PAS y perfil biofísico de Manning.",
                        ),
                        "puntos": [
                            "El índice de líquido amniótico (ILA) se obtiene dividiendo el útero en cuatro cuadrantes tomando la línea media materna y la cicatriz umbilical (o punto medio del útero grávido) como referencias. Con el transductor perpendicular al suelo y paralelo al plano sagital materno —sin presionar excesivamente el abdomen—, se mide verticalmente el bolsillo anecoico más profundo libre de cordón y partes fetales en cada cuadrante y se suman los cuatro valores.",
                            "El bolsillo vertical máximo (BVM), también denominado bolsillo profundo único (SDP o MVP), mide exclusivamente el único espacio líquido vertical más profundo del útero, exigiendo que tenga al menos un centímetro de anchura horizontal y esté completamente libre de extremidades y asas de cordón umbilical. Se trata de una técnica más rápida, reproducible y menos afectada por la posición cambiante del feto o las contracciones.",
                            "Los umbrales operativos estándar clasifican oligohidramnios cuando el ILA es menor de 5 centímetros o el BVM es menor de 2 centímetros. En el extremo opuesto, polihidramnios se diagnostica con ILA igual o mayor a 24 centímetros (leve 24–29.9, moderado 30–34.9 y grave >=35 cm) o BVM igual o mayor a 8 centímetros (leve 8–11.9, moderado 12–15.9 y grave >=16 cm), rangos normales entre 5–23.9 y 2–7.9 centímetros respectivamente.",
                            "Una causa clásica de sobrestimación consiste en medir bolsillos atravesados por asas de cordón umbilical poco ecogénicas que pasan inadvertidas en escala de grises. Siempre que exista duda visual o sospecha de oligohidramnios limítrofe, se recomienda activar brevemente Doppler color sobre el bolsillo candidato: si el cordón cruza el segmento vertical elegido, esa porción no puede incluirse en la medición y debe elegirse otro segmento limpio.",
                        ],
                    },
                    {
                        "titulo": "Cuándo preferir BVM sobre ILA en embarazo único y múltiple",
                        "rotulos": [
                            "Evidencia Cochrane en gestación única",
                            "Reducción de inducciones innecesarias",
                            "Obligatoriedad del BVM en gemelares",
                            "Limitaciones en polihidramnios y causas",
                        ],
                        "puntos": [
                            "Diversos ensayos aleatorizados y revisiones sistemáticas Cochrane compararon ambas técnicas en el embarazo único de término o pretérmino tardío: emplear ILA incrementa de forma significativa el diagnóstico de oligohidramnios y las inducciones de trabajo de parto o cesáreas por «alteración fetal», sin reducir la mortalidad perinatal, la admisión a cuidados intensivos neonatales ni la puntuación de Apgar baja en comparación con el BVM.",
                            "Por ese motivo, sociedades internacionales como ACOG y SMFM avalan preferir el bolsillo vertical máximo (BVM) para definir oligohidramnios, especialmente dentro del perfil biofísico fetal. Cuando una paciente exhibe ILA menor de 5 centímetros pero conserva BVM igual o mayor a 2 centímetros, suele tratarse de distribución focal benigna y no de oligohidramnios verdadero.",
                            "En gestaciones múltiples —especialmente gemelares monocoriónicas o dicoriónicas—, el ILA carece de validez individual porque no es posible asignar cuatro cuadrantes limpios a cada cavidad amniótica. En este escenario resulta obligatorio emplear exclusivamente el BVM dentro de cada saco identificando la membrana divisoria: un BVM menor o igual a 2 centímetros en el saco donante y mayor o igual a 8 centímetros en el receptor alerta sobre síndrome de transfusión feto-fetal.",
                            "Respecto al polihidramnios (BVM >=8 cm o ILA >=24 cm), su identificación obliga a descartar causas maternas y fetales según severidad: diabetes materna no controlada, anomalías gastrointestinales (atresia esofágica o duodenal), defectos neurológicos de la deglución, hidropesía fetal o infecciones congénitas, aunque la mayoría de los casos leves terminan siendo idiopáticos. En polihidramnios marcado, también aumenta el riesgo de prolapso de cordón, malpresentación y atonía uterina posparto.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 38+2 semanas con gestación única normal tiene ILA de 4.4 cm distribuidos en cuatro bolsillos pequeños pero uno de ellos mide 2.4 cm verticales por 1.8 cm horizontales sin cordón al Doppler color. ¿Cómo clasificas el líquido y qué error evitas?",
                            "respuesta": "El BVM es normal (2.4 cm >=2 cm), aunque el ILA esté limítrofe (<5 cm). Preferir el BVM evita sobrediagnosticar oligohidramnios e inducir precipitadamente el parto sin beneficio perinatal demostrado; conviene correlacionar con bienestar fetal, descartar rotura de membranas y reevaluar según protocolo clínico.",
                        },
                    },
                    {
                        "titulo": "Localización placentaria y nomenclatura actual al OCI",
                        "rotulos": [
                            "Descripciones topográficas básicas",
                            "Previa frente a inserción baja (<20 mm)",
                            "Seguridad de la vía transvaginal",
                            "Reevaluación por migración placentaria",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Evaluación sistemática abdominal y confirmación transvaginal gentil para medir con precisión la distancia entre el borde placentario y el orificio cervical interno.",
                        ),
                        "puntos": [
                            "Toda ecografía obstétrica de segundo o tercer trimestre debe describir la implantación placentaria respecto a la pared uterina (anterior, posterior, fúndica o lateral derecha/izquierda), su grosor y ecoestructura, la inserción del cordón umbilical (central, excéntrica, marginal o sospecha de velamentosa) y la relación exacta del borde placentario inferior con el orificio cervical interno (OCI) para anticipar complicaciones intraparto.",
                            "La nomenclatura contemporánea de ACOG, AIUM y SMFM eliminó los términos antiguos «previa parcial» y «marginal» para reducir confusión clínica. Actualmente solo se emplean dos categorías: placenta previa cuando el tejido placentario cubre parcial o totalmente el OCI, y placenta de inserción baja (low-lying) cuando el borde inferior se ubica a menos de 20 milímetros (2 centímetros) del OCI sin cubrirlo; mayor o igual a 20 mm se considera distancia segura.",
                            "El ultrasonido abdominal inicial frecuentemente sobrestima la proximidad placentaria por sombra de la cabeza fetal, obesidad o distensión vesical que estira el segmento inferior. La ecografía transvaginal con vejiga vacía constituye el estándar de oro diagnóstico porque delimita con exactitud el OCI y el borde placentario; además es segura incluso en sangrado leve siempre que el transductor se detenga en el fórnix vaginal sin entrar al canal cervical.",
                            "Más del noventa por ciento de las placentas de inserción baja identificadas en el tamizaje anatómico de las 18 a 22 semanas se alejan aparentemente del cérvix conforme se elonga el segmento uterino inferior (fenómeno de migración placentaria). Por ello, toda placenta previa o inserción baja detectada en segundo trimestre debe reevaluarse mediante ecografía de control aproximadamente a las 32 semanas para definir vía de parto segura.",
                        ],
                        "ejercicio": {
                            "pregunta": "En la ecografía anatómica de las 20 semanas observas un borde placentario inferior situado a 12 mm del OCI sin cubrirlo. ¿Cuál es el diagnóstico exacto según terminología actual y qué seguimiento programas?",
                            "respuesta": "Se denomina placenta de inserción baja (ya no «marginal» ni «parcial») porque dista menos de 20 mm del OCI sin cubrirlo. Debe programarse reevaluación placentaria hacia las 32 semanas (vía transvaginal si persiste duda) para confirmar si migró a >=20 mm y definir la vía de parto.",
                        },
                    },
                    {
                        "titulo": "Banderas rojas de espectro de placenta acreta (PAS)",
                        "rotulos": [
                            "Principal factor de riesgo clínico",
                            "Zona clara y lagunas en queso suizo",
                            "Adelgazamiento miometrial y serosa vesical",
                            "Referencia temprana a centro experto",
                        ],
                        "puntos": [
                            "El espectro de placenta acreta (PAS) agrupa la invasión trofoblástica anómala desde acreta (superficial al miometrio), increta (penetra miometrio) hasta percreta (atraviesa serosa o invade órganos vecinos como vejiga). Su mayor factor predictivo clínico es la combinación de placenta previa implantada sobre una cicatriz uterina previa: tras una cesárea el riesgo ronda 3 por ciento, escalando por encima de 40 por ciento después de tres cesáreas.",
                            "En escala de grises, la sospecha ultrasonográfica se apoya en dos señales clásicas: la pérdida o interrupción de la «zona clara» retroplacentaria hipoecoica (que representa la decidua basal y el plexo venoso normal) y la presencia de múltiples lagunas placentarias grandes, irregulares y con flujo turbulento en su interior, produciendo el aspecto característico de «queso suizo» que traduce erosión vascular anormal.",
                            "Otros signos mayores incluyen adelgazamiento extremo del miometrio subplacentario menor de un milímetro (o no identificable), interrupción de la línea brillante de la interfase entre la serosa uterina y la pared posterior vesical, protrusión focal placentaria hacia la luz de la vejiga y vasos en puente al Doppler color que cruzan perpendicularmente desde la placenta hacia la pared vesical posterior o el miometrio.",
                            "Reconocer cualquiera de estas banderas rojas obliga a evitar maniobras agresivas, no intentar despegamiento manual en un parto ordinario y referir precozmente a la paciente hacia un centro terciario con equipo multidisciplinario (ginecología obstétrica, cirugía ginecológica/urológica, anestesiología, banco de sangre y cuidados intensivos) para planear cesárea programada entre las 34 y 35+6 semanas con eventual histerectomía obstétrica segura.",
                        ],
                    },
                    {
                        "titulo": "Perfil biofísico fetal de Manning: los cinco componentes",
                        "rotulos": [
                            "Cuatro variables ecográficas agudas",
                            "Variable crónica de líquido amniótico",
                            "Prueba sin estrés (NST) complementaria",
                            "Duración de observación de 30 minutos",
                        ],
                        "puntos": [
                            "El perfil biofísico (PBF) descrito por Manning combina la evaluación de marcadores agudos de oxigenación del sistema nervioso central fetal con un indicador crónico de perfusión placentaria. Evalúa cinco componentes binarios que reciben 2 puntos si son normales o 0 puntos si están ausentes, sumando un máximo de 10 sobre 10. La observación ecográfica continua puede prolongarse hasta un máximo de 30 minutos antes de calificar como ausente un parámetro.",
                            "Los tres marcadores ecográficos agudos son: movimientos respiratorios fetales (al menos un episodio rítmico continuo de >=30 segundos), movimientos corporales fetales gruesos (al menos tres desplazamientos discretos de tronco o extremidades; un movimiento continuo cuenta como uno) y tono fetal (al menos un episodio de extensión activa de una extremidad o columna con retorno a flexión, o abrir y cerrar la mano). Suelen desaparecer en orden inverso a su desarrollo embriológico ante hipoxemia.",
                            "El cuarto componente ecográfico es el volumen de líquido amniótico, calificado con 2 puntos cuando existe al menos un bolsillo vertical máximo libre de cordón de >=2 centímetros (en la descripción original 2×2 cm; alineado hoy con BVM >=2 cm). A diferencia de los reflejos agudos que cambian en minutos según ciclos de sueño fetal, la caída del líquido refleja hipoperfusión renal crónica o rotura de membranas.",
                            "El quinto componente es la prueba sin estrés (NST o cardiotocografía externa basal), que otorga 2 puntos cuando es reactiva: al menos dos aceleraciones de >=15 lpm por >=15 segundos en 20 minutos (en >=32 semanas; >=10×10 entre 28–32 semanas). Cuando los cuatro parámetros ecográficos suman 8/8 con líquido normal, algunas guías permiten omitir el NST.",
                        ],
                        "ejercicio": {
                            "pregunta": "En 30 minutos ves respiración fetal de 35 s, cuatro movimientos gruesos, extensión-flexión de extremidad, BVM de 1.5 cm sin cordón y NST reactiva. ¿Qué puntaje asignas y qué implica?",
                            "respuesta": "8/10 con oligohidramnios (0 en líquido amniótico). No equivale a bienestar normal: descarta rotura de membranas y valora madurez o finalización por posible insuficiencia placentaria crónica.",
                        },
                    },
                    {
                        "titulo": "Interpretación clínica y toma de decisiones con el PBF",
                        "rotulos": [
                            "Puntaje normal 8–10/10",
                            "La excepción crítica de 8/10 sin líquido",
                            "Puntaje equívoco 6/10",
                            "Puntaje anormal <=4/10 y contexto",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-obstetricia-preeclampsia-hellp",
                            "Integración de bienestar materno-fetal (perfil biofísico, líquido amniótico e indicadores de riesgo hemorrágico) en decisiones oportunas de finalización.",
                        ),
                        "puntos": [
                            "Una puntuación de 8/10 o 10/10 con líquido amniótico normal indica muy bajo riesgo de asfixia fetal inmediata (mortalidad perinatal en la siguiente semana inferior a 1 por 1,000), permitiendo continuar vigilancia ambulatoria según la patología de base. En situaciones clínicas estables de alto riesgo suele repetirse semanalmente o dos veces por semana dependiendo de si se trata de diabetes, hipertensión o restricción.",
                            "Una trampa clínica clásica es subestimar un puntaje de 8/10 cuando los dos puntos perdidos corresponden precisamente al oligohidramnios (BVM <2 cm). Ese resultado NO se considera normal ni tranquilizador: si se descartó rotura prematura de membranas y anomalías renales, sugiere hipoperfusión placentaria crónica y exige evaluación inmediata de edad gestacional para considerar finalización o vigilancia hospitalaria intensiva.",
                            "Un puntaje de 6/10 resulta equívoco. Si existe oligohidramnios o el embarazo ya alcanzó >=37 semanas de gestación, la mayoría de las guías recomiendan proceder hacia el parto previa maduración o estabilización según contexto. Si el líquido es normal y el feto es pretérmino (<37 semanas), debe repetirse el perfil biofísico dentro de las siguientes 24 horas (descartando antes ciclos de sueño, ayuno materno o fármacos sedantes).",
                            "Un puntaje igual o menor a 4/10 constituye una alarma francamente anormal asociada a elevada probabilidad de acidemia fetal y exige acción urgente: monitorización continua, reanimación intrauterina y consideración de interrupción del embarazo si la edad gestacional garantiza viabilidad razonable. En todo momento, el residente debe correlacionar el PBF con signos maternos, malformaciones fetales y hallazgos Doppler.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Puntos de corte estándar para líquido amniótico y perfil biofísico",
                    "columnas": ["Parámetro", "Normal", "Alteración leve / equívoca", "Alteración grave / crítica"],
                    "filas": [
                        ["ILA (4 cuadrantes)", "5–23.9 cm", "Oligo <5 cm / Poli leve 24–29.9", "Poli mod 30–34.9 / grave >=35 cm"],
                        ["BVM (SDP / MVP)", "2–7.9 cm", "Oligo <2 cm / Poli leve 8–11.9", "Poli mod 12–15.9 / grave >=16 cm"],
                        ["Placenta vs OCI", ">=20 mm del OCI", "Inserción baja: <20 mm sin cubrir", "Previa: cubre el OCI"],
                        ["PBF Manning", "8–10/10 (con LA = 2 pts)", "6/10 (o 8/10 con oligohidramnios)", "<=4/10 (riesgo alto de acidemia)"],
                    ],
                },
                "banderas_rojas": [
                    "Realizar tacto vaginal digital en una paciente con sangrado de tercer trimestre antes de excluir placenta previa mediante ultrasonido.",
                    "Calificar como tranquilizador un perfil biofísico de 8/10 cuyos dos puntos perdidos corresponden a oligohidramnios (BVM <2 cm).",
                    "Incluir asas de cordón umbilical dentro de la medición del bolsillo vertical máximo simulando líquido amniótico normal en un oligohidramnios real.",
                    "Ignorar lagunas placentarias en queso suizo y pérdida de zona clara en una placenta previa sobre cicatriz de cesárea previa (riesgo de PAS).",
                    "Usar ILA en lugar de BVM individual por saco en gestaciones gemelares, imposibilitando detectar síndrome de transfusión feto-fetal.",
                ],
                "perlas": [
                    "Oligohidramnios: ILA <5 cm o BVM <2 cm. Polihidramnios: ILA >=24 cm o BVM >=8 cm.",
                    "Prefiere BVM sobre ILA en embarazo único para evitar inducciones innecesarias; en gemelos el BVM por saco es obligatorio.",
                    "Ya no se usa «previa parcial» ni «marginal»: solo placenta previa (cubre OCI) e inserción baja (<20 mm sin cubrir).",
                    "La vía transvaginal con vejiga vacía es el estándar seguro para confirmar la distancia exacta al OCI incluso con sangrado leve.",
                    "Placenta previa + cesáreas previas + lagunas «queso suizo» + pérdida de zona clara = sospecha alta de espectro de placenta acreta.",
                    "En Manning (30 min máx), el 8/10 sin líquido NO es normal y <=4/10 exige valoración urgente de finalización.",
                ],
            },
            "guion": {
                "entrada": "En el cuarto tema evaluamos líquido amniótico, placenta y bienestar agudo fetal con el perfil biofísico de Manning. Son mediciones cotidianas que guían decisiones de inducción, vía de parto y prevención de hemorragia obstétrica mayor.",
                "puentes": [
                    "Revisemos cómo medir correctamente el índice de líquido amniótico y el bolsillo vertical máximo evitando incluir el cordón umbilical.",
                    "Comparemos la evidencia detrás de preferir el bolsillo vertical máximo en gestación única y su obligatoriedad en embarazos gemelares.",
                    "Actualicemos ahora la nomenclatura placentaria: previa frente a inserción baja menor de veinte milímetros y seguridad de la vía transvaginal.",
                    "Detengámonos en las banderas rojas del espectro de placenta acreta en pacientes con cesárea previa e implantación baja anterior.",
                    "Recorramos uno a uno los cinco componentes del perfil biofísico de Manning y la diferencia entre marcadores agudos y crónicos.",
                    "Cerremos interpretando cada puntaje, recordando por qué un ocho de diez con oligohidramnios exige alerta inmediata.",
                ],
                "cierre": "Mide el líquido sin cordón, nombra correctamente la placenta respecto al OCI, detecta el espectro acreta antes de entrar a quirófano y nunca subestimes un oligohidramnios en el perfil biofísico.",
            },
            "tarjetas": [
                card("¿Cuáles son los puntos de corte estándar de oligohidramnios y polihidramnios para ILA y para BVM (SDP)?", "Oligohidramnios: ILA <5 cm o BVM <2 cm. Polihidramnios: ILA >=24 cm o BVM >=8 cm (normal: ILA 5–23.9 cm, BVM 2–7.9 cm)."),
                card("¿Qué requisito horizontal mínimo exige la medición válida del bolsillo vertical máximo (BVM)?", "Una anchura horizontal mínima de al menos 1 centímetro, libre de extremidades y asas de cordón umbilical."),
                card("¿Por qué las revisiones Cochrane y ACOG/SMFM prefieren el BVM sobre el ILA en gestación única para definir oligohidramnios?", "Porque el ILA sobrediagnostica oligohidramnios y eleva inducciones y cesáreas sin mejorar la mortalidad perinatal ni el ingreso a terapia neonatal."),
                card("¿Qué método de evaluación de líquido amniótico es obligatorio en embarazos gemelares y qué par define sospecha de transfusión feto-fetal?", "El BVM individual dentro de cada saco (no existe ILA validado por feto); BVM <=2 cm en el donante y >=8 cm en el receptor alertan STFF."),
                card("¿Cómo clasifica la nomenclatura actual (ACOG/AIUM) a una placenta cuyo borde inferior está a <20 mm del OCI sin cubrirlo?", "Placenta de inserción baja (low-lying). Solo se llama placenta previa cuando el tejido placentario cubre el OCI; «parcial» y «marginal» están en desuso."),
                card("¿Es segura la ecografía transvaginal para confirmar placenta previa en tercer trimestre y qué precaución anatómica exige?", "Sí, es el estándar de oro con vejiga vacía incluso ante sangrado leve, deteniendo suavemente la sonda en el fórnix vaginal sin entrar al canal cervical."),
                card("¿En qué semana suele reevaluarse una placenta de inserción baja detectada en la ecografía anatómica de las 20 semanas?", "Hacia las 32 semanas de gestación, ya que más del 90 % migra cefálicamente conforme crece el segmento uterino inferior."),
                card("¿Cuáles son los cuatro signos ecográficos clásicos de alerta para espectro de placenta acreta (PAS)?", "Pérdida de la zona clara retroplacentaria, lagunas placentarias irregulares en «queso suizo» con flujo turbulento, miometrio <1 mm y vasos en puente hacia vejiga."),
                card("¿Qué riesgo aproximado de espectro de placenta acreta existe en una placenta previa con una cesárea previa frente a tres cesáreas previas?", "Aproximadamente 3 % tras una cesárea previa, ascendiendo por encima de 40 % después de tres cesáreas previas."),
                card("¿Cuáles son los cinco componentes del perfil biofísico de Manning y cuánto vale cada uno?", "Respiración fetal (>=30 s), movimientos gruesos (>=3), tono (extensión-flexión), BVM >=2 cm y NST reactiva; 2 puntos cada uno (máximo 10/10 en 30 min)."),
                card("¿Por qué un perfil biofísico de 8/10 con pérdida de los 2 puntos en líquido amniótico NO se considera normal?", "Porque el oligohidramnios (BVM <2 cm) refleja hipoperfusión placentaria crónica (o rotura de membranas) y amerita evaluación obstétrica para posible finalización."),
                card("¿Qué conducta general corresponde ante un perfil biofísico de 6/10 con líquido amniótico normal frente a uno <=4/10?", "Con 6/10 y LA normal en <37 sem se repite en 24 h (si >=37 sem o LA anormal, considerar parto). Con <=4/10 es anormal crítico y requiere valoración urgente de finalización."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una gestante de 39+0 semanas en embarazo único acude a control sin pérdida de líquido referida. Obtienes un ILA de 4.6 cm y un BVM de 2.3 cm × 1.5 cm sin asas de cordón al Doppler color. ¿Qué conclusión es correcta?",
                    [
                        ("Oligohidramnios grave confirmado por ILA que obliga a cesárea inmediata", False, "El BVM es normal y ni siquiera existe indicación automática de cesárea por un ILA limítrofe."),
                        ("El BVM de 2.3 cm es normal y resulta preferible al ILA para evitar sobrediagnóstico e inducciones innecesarias", True, "Exacto: ACOG/SMFM y Cochrane respaldan el BVM para reducir falsos positivos de oligohidramnios sin aumentar eventos adversos."),
                        ("Polihidramnios leve porque el bolsillo mide más de 2 cm", False, "Polihidramnios se define con BVM >=8 cm o ILA >=24 cm."),
                        ("Debe promediarse ILA y BVM sumando ambos valores antes de interpretar", False, "Jamás se suman o promedian ambos métodos."),
                    ],
                ),
                preg(
                    2,
                    "¿En cuál de los siguientes escenarios clínicos está estrictamente contraindicado utilizar el índice de líquido amniótico (ILA) de cuatro cuadrantes como evaluación válida?",
                    [
                        ("Embarazo único de 32 semanas con sospecha de diabetes gestacional", False, "Aunque se prefiera BVM, en embarazo único el ILA sí es técnicamente aplicable."),
                        ("Embarazo único en presentación pélvica de 36 semanas", False, "La presentación pélvica no impide dividir el abdomen en cuatro cuadrantes."),
                        ("Gestación gemelar diamniótica donde debe medirse cada cavidad amniótica por separado", True, "Correcto: en embarazos múltiples el BVM individual por saco es obligatorio; el ILA no distingue ambos sacos."),
                        ("Paciente primigesta con antecedente de cesárea corporal previa", False, "La cicatriz uterina no altera la técnica matemática del ILA."),
                    ],
                ),
                preg(
                    3,
                    "Una paciente de 32 semanas con dos cesáreas previas presenta escaso sangrado rojo brillante indoloro. La ecografía abdominal no visualiza con claridad el borde inferior de una placenta anterior. ¿Cuál es el siguiente paso más seguro?",
                    [
                        ("Realizar tacto vaginal bimanual cuidadoso para palpar si hay placenta o dilatación", False, "El tacto vaginal antes de descartar placenta previa puede desencadenar una hemorragia materna fulminante."),
                        ("Efectuar ecografía transvaginal gentil con vejiga vacía (sin entrar al canal) para medir distancia al OCI y buscar signos de PAS", True, "Correcto: la vía transvaginal es el estándar seguro y preciso para definir previa/inserción baja y descartar invasión placentaria."),
                        ("Enviar a casa sin más estudios hasta que cumpla 38 semanas", False, "Con dos cesáreas previas y sangrado anteparto debe establecerse localización placentaria y descartar PAS de inmediato."),
                        ("Administrar oxitocina en infusión de prueba para ver si cede el sangrado", False, "Contraindicado y peligroso ante sospecha de placenta previa y doble cicatriz uterina."),
                    ],
                ),
                preg(
                    4,
                    "En un control de 32 semanas observas una placenta anterior que cubre el OCI en una paciente con tres cesáreas previas, acompañada de pérdida de la zona clara retroplacentaria, lagunas irregulares en «queso suizo» y vasos en puente hacia la vejiga. ¿Qué sospechas?",
                    [
                        ("Placenta normal con calcificaciones benignas de madurez grado III", False, "Las lagunas con flujo turbulento y vasos en puente hacia vejiga nunca son calcificaciones fisiológicas."),
                        ("Desprendimiento prematuro de placenta normoinserta leve sin riesgo quirúrgico", False, "La placenta es previa (no normoinserta) y el patrón ecográfico es clásico de invasión placentaria."),
                        ("Vasa previa aislada por inserción velamentosa posterior", False, "La vasa previa implica vasos fetales sobre el OCI, no invasión del miometrio anterior ni lagunas intraplacentarias."),
                        ("Alta probabilidad de espectro de placenta acreta (PAS) con referencia urgente a centro multidisciplinario", True, "Correcto: previa + tres cesáreas previas (>40 % de riesgo) más signos clásicos obligan a planear cesárea programada especializada entre 34 y 35+6 semanas."),
                    ],
                ),
                preg(
                    5,
                    "Durante un perfil biofísico de Manning de 30 minutos a las 35 semanas observas: 1 episodio de respiración de 40 segundos, 4 movimientos gruesos, 1 extensión con retorno a flexión, BVM de 1.4 cm sin cordón y NST reactiva. ¿Cuál es el puntaje y su interpretación?",
                    [
                        ("8/10 con oligohidramnios: hallazgo anormal que NO equivale a bienestar garantizado y amerita valoración inmediata de LA y parto", True, "Exacto: pierde 2 puntos en líquido amniótico; aunque sume 8/10, el oligohidramnios obliga a descartar rotura o insuficiencia placentaria crónica."),
                        ("8/10 completamente normal: repetir hasta dentro de dos semanas sin estudios adicionales", False, "Ignora la excepción crítica de oligohidramnios en el puntaje 8/10."),
                        ("10/10 normal porque la NST reactiva corrige automáticamente el líquido amniótico", False, "Ningún componente compensa la ausencia de líquido amniótico normal."),
                        ("4/10 crítico por no haber observado dos episodios respiratorios", False, "Un solo episodio continuo de >=30 segundos ya otorga los 2 puntos de respiración fetal."),
                    ],
                ),
                preg(
                    6,
                    "Según la nomenclatura actual de ACOG y AIUM, ¿qué término describe una placenta cuyo borde inferior se sitúa a 15 mm del orificio cervical interno sin cubrirlo?",
                    [
                        ("Placenta previa marginal", False, "El término «marginal» fue abandonado por la nomenclatura moderna para evitar confusión operativa."),
                        ("Placenta de inserción baja (low-lying)", True, "Correcto: todo borde ubicado a <20 mm del OCI sin cubrirlo se reporta como placenta de inserción baja."),
                        ("Placenta previa parcial", False, "También quedó en desuso; si cubre el OCI se llama simplemente placenta previa."),
                        ("Implantación placentaria normal alta (>20 mm)", False, "Solo >=20 mm del OCI se considera distancia libre de riesgo de inserción baja."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuál es el mínimo de movimientos corporales fetales discretos y la duración mínima del episodio respiratorio necesarios para otorgar 2 puntos cada uno en el perfil biofísico de Manning?",
                    [
                        ("Al menos 1 movimiento corporal en 30 minutos y 5 segundos de respiración", False, "Subestima ambos criterios estándar de Manning."),
                        ("Al menos 10 movimientos corporales y 2 minutos continuos de respiración", False, "Sobrestima ambos umbrales y generaría falsos positivos masivos."),
                        ("Al menos 3 movimientos discretos y >=1 episodio respiratorio rítmico continuo de >=30 segundos", True, "Exacto: son los umbrales clásicos validados en el perfil biofísico de Manning durante hasta 30 minutos de observación."),
                        ("Al menos 5 episodios respiratorios de 10 segundos y 1 movimiento de mano", False, "Abrir y cerrar la mano evalúa tono fetal, mientras que respiración exige >=30 segundos continuos."),
                    ],
                ),
                preg(
                    8,
                    "Al medir el bolsillo vertical máximo (BVM) en una paciente de 36 semanas, ves un espacio de 3.2 cm pero al encender brevemente Doppler color notas dos asas gruesas de cordón umbilical cruzando la mitad de la columna medida. ¿Qué debes hacer?",
                    [
                        ("Aceptar el valor de 3.2 cm porque el Doppler color solo sirve para placenta", False, "Incluir cordón umbilical falsea al alza el volumen real y puede ocultar un oligohidramnios peligroso."),
                        ("Medir únicamente por encima de la cabeza materna para evitar el útero", False, "La medición debe realizarse dentro de la cavidad amniótica uterina."),
                        ("Multiplicar el valor obtenido por 0.8 como corrección empírica", False, "No existe factor matemático válido para corregir bolsillos ocupados por cordón."),
                        ("Exigir una nueva medición vertical en un segmento completamente libre de cordón y extremidades (con >=1 cm de anchura)", True, "Correcto: el BVM requiere espacio líquido puro sin cordón ni partes fetales para representar con exactitud el volumen amniótico."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Placenta anterior baja, cesárea previa y líquido limítrofe en 33 semanas",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes a una paciente de 33+4 semanas con antecedente de dos cesáreas previas y un reporte externo que dice «placenta previa marginal y oligohidramnios por ILA de 4.6 cm». Está estable y sin sangrado activo. ¿Cuál es tu primer paso diagnóstico seguro?",
                        "opciones": [
                            {"t": "Programar cesárea mañana por «previa marginal» sin reevaluar ni usar transvaginal", "ok": False, "ir": "n1", "fb": "No debes operar ni planear recursos sin confirmar relación exacta al OCI ni descartar espectro acreta en dos cesáreas previas."},
                            {"t": "Hacer tacto vaginal para sentir si el borde llega al cuello y repetir solo ILA abdominal", "ok": False, "ir": "n1", "fb": "Prohibido el tacto vaginal ante sospecha de placenta previa; además conviene medir BVM y confirmar por transvaginal."},
                            {"t": "Realizar ecografía transvaginal gentil (sin entrar al canal) para medir distancia real al OCI, descartar PAS y medir BVM con Doppler color", "ok": True, "ir": "n2", "fb": "Conducta ejemplar: actualizas la nomenclatura, buscas banderas rojas de acreta y confirmas el volumen real de líquido."},
                        ],
                    },
                    "n2": {
                        "texto": "La vía transvaginal demuestra borde placentario a 0 mm cubriendo parcialmente el OCI (placenta previa), múltiples lagunas irregulares con aspecto de «queso suizo», pérdida de zona clara retroplacentaria y vasos en puente hacia la pared vesical posterior. El BVM libre de cordón es 2.8 cm. ¿Cómo integras los hallazgos?",
                        "opciones": [
                            {"t": "Oligohidramnios grave confirmado con placenta normal sin riesgo hemorrágico", "ok": False, "ir": "n2", "fb": "El BVM es normal (2.8 cm) y existen signos clásicos de alto riesgo para espectro de placenta acreta."},
                            {"t": "Placenta previa con alta sospecha de espectro de placenta acreta (PAS) y líquido amniótico normal por BVM; referir a equipo multidisciplinario", "ok": True, "ir": "n3", "fb": "Integración diagnóstica exacta: evitas una cirugía improvisada sin banco de sangre ni equipo experto."},
                            {"t": "Intentar prueba de trabajo de parto porque no hay sangrado activo y el BVM es normal", "ok": False, "ir": "n2", "fb": "La placenta previa contraindica absolutamente el parto vaginal y el PAS exige preparación quirúrgica mayor."},
                        ],
                    },
                    "n3": {
                        "texto": "Antes del traslado decides documentar bienestar fetal mediante perfil biofísico de Manning en 30 minutos: respiración 35 s, 4 movimientos gruesos, extensión-flexión presentes, BVM 2.8 cm y NST reactiva. ¿Cuál es el puntaje y qué plan entregas en el resumen de referencia?",
                        "opciones": [
                            {"t": "PBF 10/10 normal; documentar alerta de PAS sobre placenta previa con dos cesáreas previas para planear cesárea multidisciplinaria a las 34–35+6 semanas", "ok": True, "ir": "fin", "fb": "Cierre magistral: descartas hipoxia aguda actual y garantizas un nacimiento planificado con máxima seguridad materna y neonatal."},
                            {"t": "PBF 6/10 equívoco que exige cesárea nocturna de emergencia inmediata sin reserva de sangre", "ok": False, "ir": "n3", "fb": "Todos los componentes cumplieron criterio (10/10); operar sin preparación ante PAS dispara la mortalidad materna."},
                            {"t": "Omitir la sospecha de PAS en la nota para no alarmar al hospital receptor", "ok": False, "ir": "n3", "fb": "Comunicar con claridad el riesgo de PAS salva vidas al preparar quirófano, sangre y equipo urológico/ginecológico."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Dominaste la evaluación de líquido amniótico y placenta: aplicaste BVM sobre ILA, nomenclatura moderna del OCI, signos de alarma de espectro acreta y perfil biofísico de Manning.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Committee Opinion No. 828 — Indications for Outpatient Antenatal Fetal Surveillance", "anio": 2021, "url": "https://www.acog.org/clinical/clinical-guidance/committee-opinion/articles/2021/06/indications-for-outpatient-antenatal-fetal-surveillance"},
                {"nombre": "ACOG Practice Bulletin No. 229 — Antepartum Fetal Surveillance", "anio": 2021, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2021/06/antepartum-fetal-surveillance"},
                {"nombre": "ACOG/SMFM Obstetric Care Consensus No. 7 — Placenta Accreta Spectrum", "anio": 2018, "url": "https://www.acog.org/clinical/clinical-guidance/obstetric-care-consensus/articles/2018/12/placenta-accreta-spectrum"},
                {"nombre": "SMFM Publications — Consult Series on Polyhydramnios and Placenta Previa / PAS", "anio": 2024, "url": "https://www.smfm.org/publications"},
                {"nombre": "Nabhan AF, Abdelmoula YA — Amniotic Fluid Index versus Single Deepest Vertical Pocket (Cochrane)", "anio": 2008, "url": "https://doi.org/10.1002/14651858.CD006593.pub2"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b5-usg-ginecologico-basico",
            "numero": 5,
            "anio": "R1",
            "bloque": 5,
            "titulo": "Ultrasonido ginecológico básico",
            "subtitulo": "Medición uterina y posición (flexión y versión), grosor endometrial cíclico frente a umbral posmenopáusico <=4 mm (ACOG CO 734), mapeo básico de miomas FIGO 0–8, quistes ováricos simples frente a complejos (O-RADS) y líquido libre en fondo de saco de Douglas",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Tres diámetros uterinos y ejes flexión/versión, doble capa endometrial pre y posmenopáusica (<=4 mm), clasificación FIGO 0–8 de miomas, principios O-RADS para quistes simples vs complejos y líquido en Douglas",
            "preguntaInicial": "Acude una mujer de 59 años con sangrado posmenopáusico escaso de una semana de evolución; el ultrasonido transvaginal muestra útero en retroflexión con un mioma intramural posterior de 3 cm y doble capa endometrial de 6.5 mm en plano sagital medio, además de un quiste ovárico izquierdo simple de 2.4 cm: ¿qué hallazgo exige biopsia endometrial inmediata, cómo clasificas el mioma según FIGO y qué seguimiento corresponde al quiste ovárico?",
            "resumen": {
                "intro": "El ultrasonido ginecológico básico, idealmente realizado por vía transvaginal con vejiga vacía, constituye la extensión natural de la exploración pélvica bimanual. Permite cuantificar con objetividad el tamaño uterino, descartar patología endometrial en el sangrado uterino anormal, mapear la ubicación anatómica de los miomas según FIGO, diferenciar lesiones ováricas benignas de complejas sospechosas mediante principios O-RADS e interpretar el significado clínico del líquido libre en el fondo de saco de Douglas.",
                "secciones": [
                    {
                        "titulo": "Medición uterina estandarizada, flexión, versión y miometrio",
                        "rotulos": [
                            "Tres diámetros ortogonales",
                            "Concepto de flexión frente a versión",
                            "Dimensiones según etapa reproductiva",
                            "Ecoestructura miometrial y cérvix",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b5-svg-usg-ginecologico",
                            "Guía visual de ultrasonido ginecológico: dimensiones uterinas, grosor endometrial pre y posmenopáusico, miomas FIGO 0–8, O-RADS básico y Douglas.",
                        ),
                        "puntos": [
                            "La evaluación uterina transvaginal mide tres diámetros ortogonales: en el plano sagital medio verdadero se registran longitud (del fondo al orificio cervical externo, o corporal hasta el interno especificando convención) y diámetro anteroposterior perpendicular máximo; al rotar 90 grados en axial se mide el diámetro transversal.",
                            "La posición uterina distingue dos ángulos: la versión relaciona el eje cervical con la vagina (anteversión o retroversión), y la flexión relaciona cuerpo y cuello uterino (anteflexión o retroflexión). Una retroflexión aguda puede alejar el fondo y simular engrosamiento endometrial oblicuo.",
                            "Las dimensiones normales cambian según etapa hormonal y paridad: una nulípara en edad reproductiva mide cerca de 7–8 × 3–4 × 4–5 centímetros, aumentando levemente tras partos. En la posmenopausia el útero involuciona a unos 4–6 centímetros de longitud.",
                            "El miometrio sano es fino, homogéneo y simétrico. Evaluarlo detecta adenomiosis (asimetría parietal, sombra en «persiana veneciana», estriaciones ecogénicas o quistes miometriales) y quistes de Naboth cervicales, retenciones mucosas anecoicas completamente benignas.",
                        ],
                    },
                    {
                        "titulo": "Grosor endometrial cíclico frente a umbral posmenopáusico",
                        "rotulos": [
                            "Técnica de doble capa sagital media",
                            "Cambios cíclicos en premenopausia",
                            "Umbral <=4 mm en sangrado posmenopáusico",
                            "Excepciones y posmenopáusica asintomática",
                        ],
                        "puntos": [
                            "El grosor endometrial se mide estrictamente en el plano sagital medio verdadero en el punto de mayor espesor del cuerpo uterino, trazando los calipers de interfase basal a basal perpendicularmente al eje central (doble capa endometrial). Si existe líquido intracavitario, deben medirse ambas capas por separado y sumar sus espesores, excluyendo siempre la lámina líquida del cálculo para no sobrestimar patología.",
                            "En mujeres premenopáusicas, la interpretación depende obligatoriamente del día del ciclo menstrual: durante o recién terminada la menstruación luce fino y lineal (1 a 4 milímetros); en la fase proliferativa y periovulatoria adopta una imagen característica trilaminar (4 a 8 milímetros, alcanzando ocasionalmente 10 a 12); y en la fase secretora se torna uniformemente hiperecogénico (7 a 16 milímetros). Nunca se aplica el corte fijo de 4 mm en edad reproductiva.",
                            "En pacientes posmenopáusicas CON sangrado uterino anormal, la Opinión de Comité 734 del ACOG establece que un endometrio fino, homogéneo y completamente visible igual o menor a 4 milímetros ofrece un valor predictivo negativo superior al 99 por ciento para cáncer de endometrio, permitiendo habitualmente evitar biopsia inicial salvo persistencia del sangrado. Por encima de 4 milímetros se indica evaluación histológica (biopsia endometrial o histeroscopía según hallazgo focal).",
                            "Incluso si el grosor aparente parece <=4 milímetros, la biopsia o histeroscopía continúa indicada cuando el endometrio se visualiza de forma incompleta (por miomas o retroflexión), presenta heterogeneidad marcada, contorno focal sospechoso o el sangrado posmenopáusico persiste o recurre. En cambio, en posmenopáusicas totalmente asintomáticas no se recomienda tamizaje poblacional ni biopsia automática por un grosor aislado de 5 a 8 mm sin factores de riesgo adicionales o sospecha focal (>11 mm en algoritmos individuales).",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 62 años con sangrado posmenopáusico tiene un endometrio medido de 3.2 mm en total pero el tercio fúndico no logra visualizarse bien por dos miomas anteriores con sombra acústica. ¿Puedes descartar cáncer endometrial únicamente con esa medición?",
                            "respuesta": "No. Según ACOG CO 734, el umbral <=4 mm solo ofrece VPN >99 % cuando toda la doble capa endometrial es homogénea y completamente visualizable. Ante evaluación incompleta o no concluyente en sangrado posmenopáusico debe realizarse biopsia endometrial o histeroscopía.",
                        },
                    },
                    {
                        "titulo": "Mapeo básico de miomas según clasificación FIGO (0–8)",
                        "rotulos": [
                            "Miomas submucosos FIGO 0, 1 y 2",
                            "Intramurales FIGO 3 y 4",
                            "Subserosos FIGO 5, 6, 7 y otros (8)",
                            "Diferencial: pólipo y adenomiosis",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Exploración sistemática por planos sagital y axial para ubicar la relación anatómica de cada lesión miometrial con el endometrio y la serosa.",
                        ),
                        "puntos": [
                            "Los leiomiomas uterinos se visualizan típicamente como nódulos sólidos redondeados, bien delimitados, frecuentemente hipoecoicos o heterogéneos con sombra acústica interna o periférica y vascularidad en corona al Doppler color. El mapeo FIGO los clasifica por su relación con la cavidad y la serosa: submucosos tipo 0 (pediculado totalmente intracavitario), tipo 1 (menos del 50 por ciento intramural) y tipo 2 (50 por ciento o más intramural); estos son los que más provocan sangrado abundante.",
                            "La categoría intermedia comprende los miomas tipo 3 (100 por ciento intramurales pero en contacto directo con la basal endometrial) y los tipo 4 (completamente intramurales sin deformar endometrio ni serosa). Documentar con exactitud si un nódulo alcanza el endometrio orienta directamente la vía terapéutica: los submucosos pequeños suelen abordarse por resección histeroscópica, mientras los intramurales puros requieren consideración individualizada según fertilidad y síntomas.",
                            "Los miomas subserosos abarcan el tipo 5 (subseroso con >=50 por ciento intramural), el tipo 6 (menos de 50 por ciento intramural) y el tipo 7 (pediculado subseroso unido por tallo fino, que puede simular un tumor anexial sólido si no se identifica el pedículo vascular hacia el útero). El tipo 8 incluye localizaciones no miometriales corporales como cervicales, del ligamento ancho o parasitarios. Los miomas transmurales híbridos se denotan con guion (por ejemplo, FIGO 2–5).",
                            "En cada mioma conviene reportar localización anatómica, tipo FIGO, tres diámetros ortogonales y distancia al endometrio o serosa. El diagnóstico diferencial básico exige distinguir el mioma submucoso del pólipo endometrial —generalmente hiperecogénico, focal, deformable y nutrido por un único vaso pedicular al Doppler color— y de la adenomiosis focal, que presenta bordes mal definidos, asimetría parietal y ausencia de seudocápsula clásica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una ecografía transvaginal por menorragia observas un mioma de 2.5 cm que protruye hacia la cavidad endometrial ocupando alrededor de 65 % del espesor miometrial en la pared anterior sin llegar a la serosa. ¿Qué clasificación FIGO recibe y qué implicación práctica tiene?",
                            "respuesta": "Se clasifica como mioma submucoso FIGO tipo 2 (>=50 % intramural). Por deformar la cavidad suele explicar el sangrado abundante y su porcentaje intramural advierte mayor complejidad quirúrgica histeroscópica (eventual necesidad de planeación cuidadosa o dos tiempos).",
                        },
                    },
                    {
                        "titulo": "Ovarios normales y quistes simples frente a complejos (O-RADS)",
                        "rotulos": [
                            "Ovario normal y folículos fisiológicos",
                            "Quiste simple benigno (O-RADS 2)",
                            "Señales de lesión compleja (O-RADS 3–5)",
                            "Quiste hemorrágico y endometrioma",
                        ],
                        "puntos": [
                            "En edad reproductiva el ovario sano suele medir alrededor de 2 a 4 centímetros de longitud (volumen habitual aproximado 5 a 10 centímetros cúbicos) y contiene múltiples folículos antrales anecoicos periféricos menores de tres centímetros. En la posmenopausia el ovario se atrofia, pierde folículos y resulta normal que ocasionalmente no se visualice por interposición intestinal; en cambio, una masa palpable o crecimiento asimétrico requiere siempre atención cuidadosa.",
                            "Bajo los principios del sistema O-RADS ecográfico del ACR, el quiste simple unilocular —totalmente anecoico, de pared lisa y fina, sin tabiques ni proyecciones sólidas y con reforzamiento acústico posterior— se clasifica como O-RADS 2 (riesgo de malignidad menor al 1 por ciento). En premenopáusicas, <=3 cm es fisiológico sin seguimiento, >3 a 5 cm tampoco suele requerirlo y >5 a <10 cm amerita control ecográfico; en posmenopáusicas, los simples <=3 cm se consideran casi siempre benignos y >3 a <10 cm exigen vigilancia periódica (al menos anual) o valoración ginecológica.",
                            "Las características de complejidad que elevan el riesgo hacia categorías O-RADS 3, 4 o 5 incluyen multilocularidad, tabiques gruesos (>=3 milímetros) o irregulares, proyecciones papilares hacia la luz, componente sólido verdadero con vascularidad interna moderada o intensa al Doppler color (puntaje de color 3–4), paredes irregulares, diámetro >=10 centímetros o ascitis asociada. Estos hallazgos ameritan caracterización especializada, marcadores tumorales según edad, resonancia magnética o referencia a ginecología oncológica.",
                            "Entre los benignos con ecos internos que el residente debe reconocer destacan el quiste hemorrágico —aspecto clásico en «telaraña» o encaje reticular con bordes retraídos de coágulo y ausencia absoluta de flujo Doppler interno, que suele resolverse en seis a doce semanas— y el endometrioma típico, que exhibe ecos difusos homogéneos de bajo nivel en «vidrio esmerilado» persistentes en controles sucesivos.",
                        ],
                    },
                    {
                        "titulo": "Líquido libre en fondo de saco de Douglas: fisiológico frente a patológico",
                        "rotulos": [
                            "Cantidad fisiológica anecoica",
                            "Criterios de líquido patológico",
                            "Causas agudas y ginecológicas",
                            "Exploración dirigida por dolor",
                        ],
                        "puntos": [
                            "El fondo de saco rectouterino de Douglas constituye la zona declive natural de la pelvis femenina y debe inspeccionarse en toda ecografía transvaginal en plano sagital. Una escasa lámina o pequeño triángulo de líquido completamente anecoico detrás del cérvix es un hallazgo normal frecuente en mujeres en edad reproductiva, especialmente en la fase periovulatoria o lútea temprana debido a la rotura folicular fisiológica.",
                            "Por el contrario, el líquido libre se considera patológico cuando es moderado o abundante (rebasa ampliamente el contorno posterior uterino rodeando el fondo o extendiéndose hacia los flancos y el espacio hepatorrenal de Morison), cuando contiene ecos internos difusos, septos o imágenes sólidas sugestivas de coágulos, o cuando se acompaña de engrosamiento e implantes peritoneales sugestivos de carcinomatosis.",
                            "El contexto clínico orienta el origen del líquido complejo: en edad fértil con prueba de embarazo positiva sugiere hemoperitoneo por embarazo ectópico roto; con prueba negativa apunta a rotura de quiste ovárico hemorrágico o cuerpo lúteo hemorrágico; ante fiebre, leucocitosis y dolor bilateral sugiere pus pélvico en enfermedad pélvica inflamatoria o absceso tubo-ovárico; y en posmenopáusicas con masa anexial compleja sugiere ascitis maligna.",
                            "Al explorar el fondo de saco y los anexos conviene integrar exploración física dinámica: la sensibilidad focal aguda al presionar suavemente con la sonda apoya sospechar torsión ovárica, embarazo ectópico o infección pélvica frente a hallazgos incidentales indolentes.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 24 años con atraso menstrual, dolor súbito y líquido libre moderado con ecos en «vidrio esmerilado» en Douglas extendiéndose a Morison. ¿Qué sospechas primero?",
                            "respuesta": "Hemoperitoneo agudo, encabezado por embarazo ectópico roto hasta demostrar lo contrario. Solicita prueba de embarazo inmediata, vigila signos vitales y activa reanimación y valoración quirúrgica urgente.",
                        },
                    },
                    {
                        "titulo": "Integración diagnóstica y redacción estructurada del reporte ginecológico",
                        "rotulos": [
                            "Correlación clínica indispensable",
                            "Componentes mínimos del reporte",
                            "Cuándo escalar a estudios avanzados",
                            "Seguimiento y comunicación al paciente",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-diagnostico",
                            "Razonamiento diagnóstico estructurado que une motivo de consulta, edad hormonal, hallazgos ecográficos y umbral de referencia especializada.",
                        ),
                        "puntos": [
                            "Ninguna imagen ginecológica debe interpretarse de manera aislada sin conocer cuatro datos clínicos esenciales: edad, estatus hormonal (premenopáusica frente a posmenopáusica o terapia hormonal), fecha de última menstruación y resultado de prueba de embarazo en toda mujer en edad fértil. Un endometrio de 11 milímetros representa fisiología secretora normal en el día 22 del ciclo, pero constituye una bandera roja obligatoria en una paciente de 61 años con sangrado.",
                            "Un reporte básico completo y reproducible especifica vía empleada (abdominal o transvaginal), condiciones vesicales, posición y tres diámetros uterinos, ecoestructura miometrial con mapeo FIGO y medidas de miomas, grosor endometrial en doble capa con aspecto morfológico (homogéneo, trilaminar o heterogéneo), descripción de ambos ovarios (dimensiones, quistes y criterios simples frente a complejos) y presencia, cantidad y ecogenicidad de líquido libre en Douglas.",
                            "Ciertas situaciones requieren escalar más allá del ultrasonido básico: sospecha de pólipo endometrial o malformación mülleriana (histerosonografía con infusión salina o reconstrucción 3D), masas anexiales indeterminadas O-RADS 3–4 (resonancia magnética contrastada o valoración experta), endometrio posmenopáusico engrosado o no concluyente (biopsia o histeroscopía) y sospecha de torsión ovárica, que es diagnóstico clínico-quirúrgico aunque exista flujo venoso o arterial parcial.",
                            "Finalmente, la comunicación clara evita sobrediagnóstico y angustia innecesaria. Explicar con lenguaje sencillo que los quistes simples pequeños y los quistes de Naboth son hallazgos benignos frecuentes, mientras que se aclaran los pasos precisos y tiempos de control para lesiones O-RADS mayores o sangrado posmenopáusico, asegura apego terapéutico y detección temprana de patología ginecológica relevante.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Referencias rápidas del ultrasonido ginecológico básico",
                    "columnas": ["Estructura", "Hallazgo normal / benigno", "Criterio de vigilancia / biopsia / referencia"],
                    "filas": [
                        ["Endometrio premenopáusica", "1–4 mm (menstrual), 4–8 (prolif.), 7–16 (secretor)", "Según ciclo y síntomas; no usar corte fijo de 4 mm"],
                        ["Endometrio posmenopáusica + SUA", "<=4 mm, homogéneo y completo (VPN >99 %)", ">4 mm, heterogéneo o incompleto -> biopsia"],
                        ["Miomas (FIGO 0–8)", "0–2 submucoso; 3–4 intramural; 5–7 subseroso", "Tipo 0–2 causa mayor sangrado; 8 = otros"],
                        ["Quiste ovárico simple (O-RADS 2)", "Anecoico, pared lisa, sin sólido ni papilas", "Premenop. <=3 cm normal; >5 cm control; complejo -> ref."],
                        ["Líquido libre en Douglas", "Escasa lámina anecoica (en edad fértil)", "Moderado/ecogénico o en Morison -> urgencia/estudio"],
                    ],
                },
                "banderas_rojas": [
                    "Aplicar el umbral endometrial de <=4 mm a una mujer premenopáusica o considerar tranquilo un endometrio <=4 mm no visualizado por completo en sangrado posmenopáusico.",
                    "Catalogar como benigno un quiste ovárico con proyecciones papilares o componente sólido vascularizado al Doppler sin referirlo a valoración especializada.",
                    "Descartar torsión ovárica únicamente porque se detecta flujo Doppler arterial intraovárico parcial ante dolor pélvico agudo con náusea y masa anexial.",
                    "Etiquetar un quiste simple fisiológico de 2.5 cm en edad reproductiva como «tumor ovárico» generando cirugías o estrés innecesarios.",
                    "Interpretar líquido libre abundante con ecos internos en fondo de saco o Morison como simple líquido ovulatorio sin descartar embarazo ectópico o hemoperitoneo.",
                ],
                "perlas": [
                    "Mide el endometrio en doble capa sagital media de basal a basal, restando siempre el líquido intracavitario si existe.",
                    "Posmenopáusica CON sangrado y endometrio <=4 mm homogéneo y completo = VPN >99 %; >4 mm o mal visto = biopsia obligatoria.",
                    "Versión es el ángulo cérvix-vagina; flexión es el ángulo cuerpo-cérvix. Una retroflexión marcada puede simular engrosamiento endometrial.",
                    "FIGO 0–2 son submucosos (más sangrado); 3 contacta endometrio; 4 intramural puro; 5–7 subserosos; 8 cervical/ligamento ancho.",
                    "En O-RADS, el quiste simple anecoico de pared lisa es benigno (<1 %); los tabiques gruesos >=3 mm, papilas o sólido vascular elevan riesgo.",
                    "El quiste hemorrágico típico muestra patrón en «telaraña» sin flujo interno y el endometrioma luce homogéneo en «vidrio esmerilado».",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque cinco con el ultrasonido ginecológico básico, una herramienta diaria en consulta y urgencias. Repasaremos medición uterina, grosor endometrial, mapeo FIGO de miomas, quistes simples frente a complejos y lectura del fondo de saco de Douglas.",
                "puentes": [
                    "Empecemos midiendo el útero en tres planos ortogonales y aclarando de una vez la diferencia entre flexión y versión.",
                    "Ahora revisemos el grosor endometrial: por qué en premenopausia manda el ciclo y en sangrado posmenopáusico rige el corte de cuatro milímetros.",
                    "Pasemos al lenguaje universal de los miomas: la clasificación FIGO de cero a ocho y su diferencia con pólipo y adenomiosis.",
                    "Analicemos los ovarios bajo los principios O-RADS para separar un quiste simple benigno de lesiones complejas que requieren referencia.",
                    "Revisemos el fondo de saco de Douglas y cuándo una escasa lámina fisiológica se transforma en bandera roja de hemoperitoneo o infección.",
                    "Cerremos integrando los cuatro datos clínicos indispensables y los elementos mínimos de un reporte ginecológico impecable.",
                ],
                "cierre": "Un buen ultrasonido ginecológico siempre cruza edad, ciclo y prueba de embarazo con técnica exacta: mide doble capa limpia, mapea miomas con FIGO y diferencia lo fisiológico de las verdaderas alarmas.",
            },
            "tarjetas": [
                card("¿Qué diferencia anatómica existe entre la versión uterina y la flexión uterina en el reporte ecográfico?", "La versión es el ángulo entre el cérvix y la vagina (ante/retroversión); la flexión es el ángulo entre el cuerpo uterino y el cérvix (ante/retroflexión)."),
                card("¿Cómo debe medirse el grosor endometrial cuando existe una delgada capa de líquido dentro de la cavidad uterina?", "Se mide el espesor de cada capa endometrial por separado en plano sagital medio y se suman ambas, excluyendo siempre el líquido intracavitario."),
                card("En una mujer posmenopáusica CON sangrado uterino anormal, ¿qué valor predictivo negativo ofrece un endometrio <=4 mm homogéneo y completo (ACOG CO 734)?", "Valor predictivo negativo superior al 99 % para cáncer de endometrio; si supera 4 mm, es heterogéneo o se visualiza de forma incompleta, se requiere biopsia."),
                card("¿Por qué no debe aplicarse el punto de corte fijo de 4 mm al evaluar el endometrio de una mujer premenopáusica?", "Porque varía normalmente según la fase del ciclo: 1–4 mm menstrual, 4–8 mm proliferativo (aspecto trilaminar) y 7–16 mm secretor ecogénico."),
                card("En la clasificación FIGO de miomas, ¿qué distinguen los tipos 0, 1 y 2 entre sí?", "Son todos submucosos: tipo 0 es pediculado totalmente intracavitario, tipo 1 tiene <50 % de componente intramural y tipo 2 tiene >=50 % intramural."),
                card("¿Qué ubicaciones corresponden a los miomas FIGO tipo 3, 4, 7 y 8?", "Tipo 3: 100 % intramural en contacto con endometrio; tipo 4: intramural puro; tipo 7: subseroso pediculado; tipo 8: otros (cervical, ligamento ancho, parasitario)."),
                card("¿Qué característica Doppler y morfológica distingue típicamente a un pólipo endometrial de un mioma submucoso?", "El pólipo es focal, habitualmente hiperecogénico e intracavitario con un único vaso nutricio pedicular al Doppler color, mientras el mioma muestra sombra y corona vascular periférica."),
                card("Según principios O-RADS USG, ¿qué rasgos definen un quiste ovárico simple (O-RADS 2) y cuál es su riesgo aproximado de malignidad?", "Unilocular, completamente anecoico, pared lisa y fina, sin tabiques ni componente sólido/papilas y con reforzamiento posterior; riesgo <1 %."),
                card("¿Qué hallazgo ecográfico es típico de un quiste hemorrágico frente a un endometrioma ovárico?", "El quiste hemorrágico exhibe patrón reticular en «telaraña» o encaje sin flujo Doppler interno y suele remitir; el endometrioma muestra ecos homogéneos en «vidrio esmerilado» persistentes."),
                card("¿Qué cuatro signos anexiales elevan una lesión ovárica a categorías complejas sospechosas (O-RADS 3–5)?", "Tabiques gruesos (>=3 mm) o irregulares, proyecciones papilares, componente sólido vascularizado (color score 3–4) y presencia de ascitis o diámetro >=10 cm."),
                card("¿Cuándo el líquido libre en fondo de saco de Douglas pasa de ser fisiológico a sospechoso de patología aguda?", "Cuando es moderado-abundante, se extiende al espacio de Morison o presenta ecos internos/coágulos (sangre en ectópico/quiste roto, pus en EPI o ascitis maligna)."),
                card("¿Por qué un flujo arterial Doppler presente dentro del ovario no descarta por sí solo una torsión ovárica?", "Porque el ovario posee doble irrigación (ovárica y uterina) y la torsión suele obstruir primero el retorno venoso o ser intermitente; el diagnóstico sigue siendo clínico-quirúrgico."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 59 años con sangrado posmenopáusico acude a consulta. La ecografía transvaginal en plano sagital medio muestra doble capa endometrial homogénea de 6.5 mm. ¿Qué conducta corresponde según ACOG CO 734?",
                    [
                        ("Realizar evaluación histológica mediante biopsia endometrial (o histeroscopía si sospecha focal) porque supera el umbral de 4 mm", True, "Exacto: en sangrado posmenopáusico un grosor >4 mm exige descartar hiperplasia o cáncer endometrial con tejido."),
                        ("Tranquilizar y dar alta porque hasta 12 mm es normal después de la menopausia", False, "Un grosor de 12 mm puede corresponder a fase secretora premenopáusica, nunca a un hallazgo seguro en sangrado posmenopáusico."),
                        ("Repetir ultrasonido en un año únicamente si aumenta el volumen del sangrado", False, "Retrasa el diagnóstico oportuno de neoplasia endometrial."),
                        ("Indicar estrógenos orales para adelgazar la línea endometrial", False, "Los estrógenos sin oposición estimulan el endometrio e incrementan el riesgo de hiperplasia y carcinoma."),
                    ],
                ),
                preg(
                    2,
                    "Durante el estudio transvaginal de una paciente de 27 años en el día 21 de su ciclo regular con prueba de embarazo negativa observas un endometrio hiperecogénico homogéneo de 11 mm. ¿Cómo lo interpretas?",
                    [
                        ("Engrosamiento patológico posmenopáusico que obliga a biopsia de urgencia", False, "No es posmenopáusica ni se usa el corte de 4 mm en fase secretora reproductiva."),
                        ("Hallazgo fisiológico esperado de fase secretora media que no requiere intervención en ausencia de síntomas", True, "Correcto: en fase secretora el endometrio normal suele medir entre 7 y 16 mm con ecogenicidad homogénea."),
                        ("Confirmación inequívoca de embarazo intrauterino de cuatro semanas", False, "La prueba de embarazo es negativa; la reacción decidual secretora se parece pero no equivale a gestación."),
                        ("Saco vitelino degenerado dentro de un pseudosaco", False, "Sin prueba positiva ni saco gestacional anecoico no existe sospecha de pseudosaco."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál clasificación FIGO corresponde a un mioma que se encuentra completamente rodeado de miometrio sin tocar el endometrio ni deformar la serosa uterina?",
                    [
                        ("FIGO tipo 0", False, "Tipo 0 es un mioma submucoso pediculado totalmente intracavitario."),
                        ("FIGO tipo 2", False, "Tipo 2 es submucoso con >=50 % de componente intramural que deforma la cavidad."),
                        ("FIGO tipo 4", True, "Exacto: el tipo 4 es el leiomioma estrictamente intramural sin contacto endometrial ni proyección subserosa."),
                        ("FIGO tipo 7", False, "Tipo 7 corresponde al mioma subseroso pediculado externo."),
                    ],
                ),
                preg(
                    4,
                    "Una paciente de 31 años asintomática acude a revisión rutinaria y observas un quiste ovárico izquierdo de 2.6 cm, unilocular, totalmente anecoico, de pared lisa y fina con reforzamiento acústico posterior. ¿Qué conducta corresponde?",
                    [
                        ("Programar laparoscopía quirúrgica urgente por neoplasia anexial sospechosa", False, "Sobretratamiento grave ante una estructura folicular fisiológica completamente benigna."),
                        ("Solicitar inmediatamente resonancia magnética contrastada y biopsia guiada", False, "Innecesario en un quiste simple <3 cm en edad reproductiva; las biopsias anexiales además no son de rutina."),
                        ("Iniciar quimioterapia empírica antes de repetir ultrasonido", False, "Conducta totalmente errónea e injustificada ante un hallazgo normal."),
                        ("Considerarlo quiste simple fisiológico normal (O-RADS 2, <3 cm) sin necesidad de seguimiento ni cirugía", True, "Correcto: en edad reproductiva los quistes simples <=3 cm corresponden a folículos fisiológicos y no requieren seguimiento."),
                    ],
                ),
                preg(
                    5,
                    "¿Cuál de las siguientes lesiones anexiales en una mujer de 64 años obliga a referencia prioritaria a ginecología/ginecología oncológica por alta sospecha de malignidad?",
                    [
                        ("Quiste multilocular de 8 cm con tabiques de 4 mm, proyecciones papilares sólidas vascularizadas y líquido ascítico en Douglas", True, "Exacto: reúne múltiples criterios de alto riesgo O-RADS (multilocular, tabique grueso, sólido vascularizado y ascitis)."),
                        ("Quiste unilocular anecoico de 1.8 cm con pared lisa y sin flujo interno", False, "Hallazgo simple benigno de muy bajo riesgo en posmenopausia (O-RADS 2)."),
                        ("Quiste de Naboth cervical anecoico de 8 mm descubierto incidentalmente", False, "Retención mucosa cervical benigna sin relación con cáncer ovárico."),
                        ("Pequeño vaso pélvico tortuoso con flujo típico en el ligamento ancho", False, "No representa masa anexial compleja maligna."),
                    ],
                ),
                preg(
                    6,
                    "En una mujer de 33 años con dismenorrea progresiva observas en tres ecografías consecutivas una lesión ovárica de 4 cm rellena de ecos finos homogéneos de bajo nivel con aspecto de «vidrio esmerilado» y sin vascularidad interna. ¿Qué sospecha principal orienta?",
                    [
                        ("Quiste simple folicular ovulatorio que desaparecerá en 48 horas", False, "Los folículos simples son anecoicos, no presentan vidrio esmerilado persistente."),
                        ("Endometrioma ovárico típico", True, "Correcto: la ecogenicidad homogénea en vidrio esmerilado persistente en controles consecutivos es el patrón clásico del endometrioma."),
                        ("Pólipo endometrial migrado fuera de la trompa", False, "Los pólipos son lesiones focales intracavitarias uterinas."),
                        ("Mioma subseroso calcificado pediculado", False, "Los miomas calcificados generan sombra acústica densa, no ecos homogéneos finos."),
                    ],
                ),
                preg(
                    7,
                    "Durante una ecografía transvaginal ginecológica, observas líquido intracavitario endometrial de 3 mm; la capa anterior mide 2 mm y la capa posterior mide 1.8 mm en una mujer de 60 años con sangrado. ¿Cuál es el grosor endometrial real?",
                    [
                        ("6.8 mm sumando el líquido central", False, "Incluir el líquido intracavitario sobreestima falsamente el espesor endometrial."),
                        ("1.8 mm contando solo la pared más delgada", False, "El grosor estándar corresponde a la suma de las dos capas (anterior más posterior)."),
                        ("3.8 mm (2.0 + 1.8 mm), excluyendo el líquido intracavitario", True, "Exacto: en presencia de líquido intracavitario se miden ambas capas basales por separado y se suman sin incluir el líquido."),
                        ("3.0 mm considerando únicamente el volumen de líquido central", False, "El líquido libre o serómetra no equivale al espesor del tejido endometrial."),
                    ],
                ),
                preg(
                    8,
                    "Una mujer de 25 años consulta por dolor pélvico agudo derecho y náusea. En la ecografía ves un ovario aumentado de volumen con un quiste de 5 cm; el Doppler color aún detecta algo de flujo arterial periférico. ¿Cuál es el error más peligroso?",
                    [
                        ("Considerar que la torsión ovárica sigue siendo posible y solicitar valoración ginecológica urgente", False, "Esa es precisamente la conducta prudente porque el flujo parcial no excluye torsión."),
                        ("Documentar la presencia de líquido libre y la sensibilidad focal a la presión con la sonda", False, "Ambos datos enriquecen el diagnóstico clínico."),
                        ("Indagar la fecha de última menstruación y verificar prueba de embarazo", False, "Obligatorio en toda mujer en edad fértil con dolor pélvico agudo."),
                        ("Descartar completamente torsión ovárica únicamente por haber flujo Doppler arterial presente y enviarla a casa", True, "Correcto: por doble irrigación ovárica/uterina y torsión venosa o intermitente, hasta 40–60 % de torsiones conservan algún flujo Doppler."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Sangrado posmenopáusico, mioma y quiste anexial incidental",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 59 años con sangrado vaginal posmenopáusico de siete días. La ecografía transvaginal revela útero en retroflexión, un mioma intramural posterior de 3 cm sin tocar el endometrio y doble capa endometrial homogénea de 6.5 mm en plano sagital medio. ¿Cuál es el diagnóstico prioritario y la clasificación del mioma?",
                        "opciones": [
                            {"t": "Sangrado atribuible exclusivamente al mioma FIGO 0 sin necesidad de estudiar el endometrio", "ok": False, "ir": "n1", "fb": "El mioma no toca el endometrio (no es tipo 0) y todo sangrado posmenopáusico con GE >4 mm exige estudio histológico."},
                            {"t": "Endometrio >4 mm en sangrado posmenopáusico (requiere biopsia endometrial obligatoria) y mioma intramural puro FIGO tipo 4", "ok": True, "ir": "n2", "fb": "Razonamiento impecable: priorizas descartar cáncer endometrial y clasificas exactamente el mioma."},
                            {"t": "Hallazgo normal por tratarse de una mujer con antecedente de partos previos", "ok": False, "ir": "n1", "fb": "La paridad no modifica el umbral de 4 mm en sangrado posmenopáusico."},
                        ],
                    },
                    "n2": {
                        "texto": "Al inspeccionar el anexo izquierdo encuentras un quiste de 2.4 cm unilocular, anecoico, de pared lisa y fina con reforzamiento acústico posterior, sin tabiques ni porciones sólidas. El ovario derecho es atrófico normal. ¿Qué categoría y seguimiento corresponden al quiste?",
                        "opciones": [
                            {"t": "Quiste simple benigno O-RADS 2; bajo riesgo (<1 %), no indica cirugía urgente y puede vigilarse de manera conservadora según contexto", "ok": True, "ir": "n3", "fb": "Excelente criterio: evitas cirugías anexiales innecesarias mientras resuelves la prioridad real del endometrio."},
                            {"t": "Sospecha de carcinoma ovárico avanzado que exige ooforectomía bilateral esta misma semana", "ok": False, "ir": "n2", "fb": "Un quiste simple unilocular de 2.4 cm carece por completo de rasgos complejos de malignidad."},
                            {"t": "Quiste hemorrágico roto porque muestra reforzamiento acústico posterior", "ok": False, "ir": "n2", "fb": "El reforzamiento posterior confirma contenido líquido simple benigno, no sangre ni rotura."},
                        ],
                    },
                    "n3": {
                        "texto": "Finalmente evalúas el fondo de saco de Douglas y observas ausencia de líquido libre anormal. ¿Cuál es la nota de síntesis correcta para guiar el manejo de esta paciente?",
                        "opciones": [
                            {"t": "Dar de alta sin controles indicando estrógenos locales por un año", "ok": False, "ir": "n3", "fb": "Nunca se inicia terapia hormonal sin descartar primero patología endometrial ante sangrado posmenopáusico."},
                            {"t": "Indicar laparoscopía diagnóstica únicamente para confirmar que el Douglas está vacío", "ok": False, "ir": "n3", "fb": "Procedimiento invasivo totalmente injustificado sin líquido ni signos agudos."},
                            {"t": "Programar biopsia endometrial prioritaria por GE 6.5 mm en sangrado posmenopáusico, registrar mioma FIGO 4 y quiste simple O-RADS 2 conservador", "ok": True, "ir": "fin", "fb": "Dominaste el tema: priorizaste la bandera roja endometrial, mapeaste correctamente el mioma e interpretaste O-RADS con sensatez."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la práctica de ultrasonido ginecológico básico: ejes uterinos, umbral posmenopáusico <=4 mm (ACOG CO 734), mapeo FIGO 0–8, quistes O-RADS y valoración del fondo de saco de Douglas.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Committee Opinion No. 734 — Transvaginal Ultrasonography in Postmenopausal Bleeding", "anio": 2018, "url": "https://www.acog.org/clinical/clinical-guidance/committee-opinion/articles/2018/05/the-role-of-transvaginal-ultrasonography-in-evaluating-the-endometrium-of-women-with-postmenopausal-bleeding"},
                {"nombre": "ACR O-RADS Ultrasound Risk Stratification and Management System", "anio": 2022, "url": "https://www.acr.org/Clinical-Resources/Reporting-and-Data-Systems/O-Rads"},
                {"nombre": "ACOG Practice Bulletin No. 174 — Evaluation and Management of Adnexal Masses", "anio": 2016, "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2016/11/evaluation-and-management-of-adnexal-masses"},
                {"nombre": "FIGO — Staging and Classifications (PALM-COEIN Leiomyoma Subclassification)", "anio": 2022, "url": "https://www.figo.org/resources/figo-staging-and-classifications"},
                {"nombre": "ISUOG Clinical Resources — Gynecologic Ultrasound Consensus Guidelines", "anio": 2024, "url": "https://www.isuog.org/clinical-resources/isuog-guidelines.html"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_gyo_block(5, build_lessons(), anio="R1")
