# -*- coding: utf-8 -*-
"""Unidad 3 (R2) de Cirugía General para Resident Study v0.7."""

UNIT_INFO = {
    "id": "u3",
    "titulo": "Coloproctología, vía biliar compleja y urgencias abdominales graves",
    "anios": "R2",
}

TOPICS = [
  {
    "esquema": 1,
    "slug": "diverticulitis-aguda-complicada",
    "titulo": "Diverticulitis aguda no complicada y complicada",
    "anio": "R2",
    "minutos": 25,
    "estado": "borrador",
    "aprobado": None,
    "guias": [
      {"nombre": "WSES Guidelines for the Management of Acute Left-Sided Colonic Diverticulitis", "anio": 2020},
      {"nombre": "ASCRS Clinical Practice Guidelines for the Treatment of Left-Sided Colonic Diverticulitis", "anio": 2020}
    ],
    "resumen": {
      "intro": "La enfermedad diverticular del colon izquierdo es una causa frecuente de abdomen agudo en adultos. El abordaje moderno abandona los antibióticos rutinarios en cuadros leves inmunocompetentes y estratifica por tomografía computada contrastada (clasificación de Hinchey modificada) para definir manejo ambulatorio, drenaje percutáneo o cirugía de urgencia.",
      "secciones": [
        {
          "titulo": "Diagnóstico por imagen y clasificación de Hinchey modificada",
          "puntos": [
            "La tomografía computada de abdomen y pelvis con contraste IV es el estándar de oro diagnóstico (sensibilidad y especificidad > 95 %): confirma engrosamiento mural > 4 mm, estriación de grasa pericólica, abscesos o neumoperitoneo.",
            "Hinchey Ia: flemón pericólico sin absceso; Hinchey Ib: absceso pericólico <= 4 cm (o mesocólico); Hinchey II: absceso pélvico, intraabdominal distante o retroperitoneal (> 4 cm); Hinchey III: peritonitis purulenta generalizada; Hinchey IV: peritonitis fecaloidea.",
            "Evitar colonoscopia durante el episodio agudo por riesgo de perforación; diferirla 6 a 8 semanas después de la resolución para descartar neoplasia oculta en cuadros complicados o primer episodio según riesgo."
          ]
        },
        {
          "titulo": "Conducta en diverticulitis no complicada y abscesos (Hinchey I–II)",
          "puntos": [
            "En diverticulitis aguda NO complicada (Hinchey Ia) en pacientes inmunocompetentes, sin sepsis ni comorbilidad grave, las guías WSES/ASCRS 2020 permiten manejo conservador SIN antibióticos (observación, hidratación, analgesia y dieta líquida), reservando antibióticos para signos sistémicos, embarazo, inmunosupresión o deterioro.",
            "Absceso < 3–4 cm (Hinchey Ib pequeño): suele responder a antibióticos intravenosos de amplio espectro (cobertura gramnegativos y anaerobios, p. ej. ceftriaxona + metronidazol o piperacilina-tazobactam según sensibilidad local; ajuste renal POR PRECISAR).",
            "Absceso >= 4 cm (Hinchey II o Ib grande): requiere antibiótico IV MÁS drenaje percutáneo guiado por tomografía o ultrasonido, evitando en lo posible la cirugía de urgencia en etapa aguda."
          ]
        },
        {
          "titulo": "Peritonitis generalizada (Hinchey III y IV): cirugía de urgencia",
          "puntos": [
            "La presencia de peritonitis difusa, aire libre extraluminal abundante o choque séptico obliga a exploración quirúrgica de urgencia previa reanimación y antibioticoterapia temprana.",
            "Hinchey IV (peritonitis fecal) o paciente inestable con múltiples comorbilidades / choque séptico: procedimiento de Hartmann (sigmoidectomía + colostomía terminal y cierre del muñón rectal).",
            "Hinchey III (peritonitis purulenta) en paciente hemodinámicamente estable, sin inestabilidad vasopresora ni inmunosupresión grave: la resección con anastomosis primaria e ileostomía de protección es segura y ofrece mayor tasa de reconstrucción futura frente a Hartmann (WSES 2020 / LADIES)."
          ]
        }
      ],
      "tabla_rapida": {
        "titulo": "Manejo según etapa de Hinchey modificada (WSES / ASCRS 2020)",
        "columnas": ["Etapa Hinchey", "Hallazgo en TC / quirófano", "Tratamiento estándar"],
        "filas": [
          ["Ia", "Flemón pericólico sin absceso", "Inmunocompetente estable: analgésicos y dieta (antibiótico selectivo)"],
          ["Ib / II", "Absceso pericólico o pélvico", "< 4 cm: antibióticos IV; >= 4 cm: antibióticos IV + drenaje percutáneo"],
          ["III / IV", "Peritonitis purulenta (III) o fecal (IV)", "Resección de sigmoides urgente: anastomosis + ileostomía (estable) o Hartmann (inestable / fecal)"]
        ]
      },
      "perlas": [
        "En la fosa ilíaca izquierda de un adulto mayor con leucocitosis y fiebre, la ausencia de colonoscopia aguda es clave para no convertir un flemón en perforación libre.",
        "La presencia de pequeñas burbujas pericólicas aisladas en ausencia de líquido libre difuso o peritonitis puede tratarse de forma no operatoria vigilada en paciente estable.",
        "En Hinchey III con estabilidad hemodinámica, la resección y anastomosis primaria con estoma derivativo evita una colostomía permanente en muchos pacientes."
      ],
      "banderas_rojas": [
        "Resistencia muscular involuntaria difusa, rebote generalizado o choque séptico (sospecha de Hinchey III–IV).",
        "Paciente inmunosuprimido o en tratamiento con esteroides crónicos: puede perforar con escasa fiebre o leucocitosis.",
        "Falta de mejoría a las 48–72 horas de drenaje percutáneo y antibióticos: valorar drenaje residual o resección."
      ]
    },
    "novedades": [
      {"anio": 2020, "texto": "Las guías WSES y ASCRS 2020 consolidaron la omisión de antibióticos en diverticulitis no complicada leve en inmunocompetentes y favorecieron anastomosis primaria + ileostomía derivativa sobre Hartmann en Hinchey III seleccionados."}
    ],
    "enlaces_assist": [
      {"etiqueta": "Abrir Cx Assist", "href": "../cx/"}
    ],
    "tarjetas": [
      {"id": "t1", "f": "Estudio diagnóstico de elección ante sospecha de diverticulitis aguda", "r": "Tomografía computada de abdomen y pelvis con contraste intravenoso."},
      {"id": "t2", "f": "¿Cuándo está contraindicada la colonoscopia en enfermedad diverticular?", "r": "Durante el cuadro agudo (riesgo de perforación por insuflación); diferir 6–8 semanas después de la resolución."},
      {"id": "t3", "f": "Conducta en diverticulitis no complicada (Hinchey Ia) en adulto inmunocompetente sin sepsis", "r": "Analgesia, hidratación y observación sin necesidad rutinaria de antibióticos (WSES/ASCRS 2020)."},
      {"id": "t4", "f": "Tamaño de absceso diverticular que suele requerir drenaje percutáneo guiado además de antibiótico", "r": ">= 4 cm (Hinchey Ib grande o Hinchey II)."},
      {"id": "t5", "f": "Definición de Hinchey III vs Hinchey IV", "r": "Hinchey III: peritonitis purulenta generalizada; Hinchey IV: peritonitis fecaloidea (comunicación franca con luz colónica)."},
      {"id": "t6", "f": "Cirugía indicada en Hinchey IV o choque séptico con requerimientos altos de vasopresor", "r": "Procedimiento de Hartmann (sigmoidectomía sin anastomosis + colostomía terminal)."},
      {"id": "t7", "f": "Alternativa segura a Hartmann en Hinchey III estable", "r": "Sigmoidectomía con anastomosis primaria e ileostomía de protección en asa."},
      {"id": "t8", "f": "Segmento colónico afectado en > 90 % de casos en población occidental", "r": "Colon sigmoides (mayor presión intraluminal según ley de Laplace)."},
      {"id": "t9", "f": "Indicación de colonoscopia tras un primer cuadro de diverticulitis complicada", "r": "Descartar adenocarcinoma colorrectal enmascarado tras 6–8 semanas de enfriamiento del proceso."},
      {"id": "t10", "f": "Microorganismos clave a cubrir cuando se requieren antibióticos en diverticulitis", "r": "Bacilos gramnegativos entéricos (E. coli) y anaerobios (Bacteroides fragilis)."},
      {"id": "t11", "f": "¿Por qué los inmunosuprimidos requieren antibiótico temprano y umbral quirúrgico más bajo?", "r": "Su respuesta inflamatoria atenuada oculta signos peritoneales iniciales y progresan más rápido a perforación."},
      {"id": "t12", "f": "Principal complicación tardía fistulosa de diverticulitis recurrente en hombres", "r": "Fístula colovesical (neumaturia, fecaluria e infecciones urinarias polimicrobianas recurrentes)."}
    ],
    "preguntas": [
      {
        "id": "p1",
        "caso": "Mujer de 52 años previamente sana llega con dolor en fosa ilíaca izquierda de 24 horas, T 37.5 °C, signos vitales normales, tolerando vía oral y TC que muestra diverticulitis sigmoidea sin absceso ni aire libre (Hinchey Ia).",
        "pregunta": "¿Cuál es el manejo respaldado por WSES/ASCRS 2020?",
        "opciones": [
          {"t": "Manejo sintomático ambulatorio con paracetamol, hidratación y datos de alarma sin antibióticos obligatorios.", "ok": True, "e": "Correcto: en inmunocompetentes estables con Hinchey Ia la omisión de antibióticos no incrementa complicaciones."},
          {"t": "Laparotomía exploradora y procedimiento de Hartmann de inmediato.", "ok": False, "e": "Sobretratamiento innecesario con altísima morbilidad."},
          {"t": "Colonoscopia diagnóstica en urgencias esa misma tarde.", "ok": False, "e": "Está contraindicada en fase aguda por riesgo de perforación."},
          {"t": "Piperacilina-tazobactam IV por 14 días en hospitalización.", "ok": False, "e": "No está indicada en cuadro leve sin respuesta inflamatoria sistémica."}
        ]
      },
      {
        "id": "p2",
        "caso": "Varón de 66 años tiene dolor intenso en hemiabdomen inferior y fiebre de 38.8 °C. La TC muestra un absceso pélvico bien delimitado de 5.5 cm por diverticulitis (Hinchey II), sin aire libre ni líquido difuso.",
        "pregunta": "¿Cuál es la intervención inicial preferida?",
        "opciones": [
          {"t": "Antibióticos IV dirigidos a gramnegativos/anaerobios + drenaje percutáneo guiado por tomografía o ultrasonido.", "ok": True, "e": "Correcto: los abscesos >= 4 cm requieren drenaje percutáneo más antibióticos para controlar el foco sin cirugía urgente de alto riesgo."},
          {"t": "Observación domiciliaria solo con analgésicos.", "ok": False, "e": "Un absceso de 5.5 cm sin drenar progresará a sepsis o ruptura."},
          {"t": "Drenaje mediante colonoscopia urgente.", "ok": False, "e": "Riesgo severo de perforación."},
          {"t": "Sigmoidectomía de urgencia como primera maniobra antes de intentar drenaje percutáneo.", "ok": False, "e": "El drenaje percutáneo permite enfriar el cuadro y optar luego por cirugía electiva en 1 tiempo si procede."}
        ]
      },
      {
        "id": "p3",
        "caso": "Hombre de 72 años en terapia intensiva ingresa con abdomen en madera, neumoperitoneo masivo y choque séptico con norepinefrina en dosis crecientes. En laparotomía se encuentra peritonitis fecal por sigmoides perforado (Hinchey IV).",
        "pregunta": "¿Qué procedimiento quirúrgico ofrece mayor seguridad inmediata?",
        "opciones": [
          {"t": "Resección sigmoidea y anastomosis primaria sin protección.", "ok": False, "e": "Riesgo altísimo de dehiscencia anastomótica en choque y contaminación fecal."},
          {"t": "Procedimiento de Hartmann (resección del segmento perforado, cierre rectal y colostomía terminal) más lavado.", "ok": True, "e": "Correcto: ante peritonitis fecal y choque con vasopresores, Hartmann es la técnica de control más segura."},
          {"t": "Lavado peritoneal laparoscópico aislado sin resecar el segmento.", "ok": False, "e": "Contraindicado en Hinchey IV (perforación fecal abierta)."},
          {"t": "Cierre primario con sutura simple sobre el colon perforado sin colostomía.", "ok": False, "e": "Tiene altísima tasa de falla y fístula."}
        ]
      },
      {
        "id": "p4",
        "caso": "Mujer de 58 años inmunocompetente y estable (sin choque ni comorbilidades graves) presenta abdomen agudo con aire libre y en la exploración se encuentra peritonitis purulenta (Hinchey III) sin heces libres.",
        "pregunta": "¿Qué opción alternativa al Hartmann respaldan las guías actuales (WSES 2020)?",
        "opciones": [
          {"t": "Resección sigmoidea con anastomosis primaria más ileostomía derivativa en asa.", "ok": True, "e": "Correcto: en pacientes estables Hinchey III logra mortalidad comparable y mucho menor proporción de estomas definitivos."},
          {"t": "Solo antibióticos orales tras cerrar la piel.", "ok": False, "e": "La peritonitis purulenta requiere control quirúrgico del foco."},
          {"t": "Colectomía total profiláctica sin indicación oncológica.", "ok": False, "e": "Desproporcionado en diverticulitis sigmoidea."},
          {"t": "Colocación de prótesis endoscópica autoexpandible.", "ok": False, "e": "Contraindicada en perforación."}
        ]
      },
      {
        "id": "p5",
        "caso": "Un hombre de 64 años se recupera completamente de un episodio de absceso diverticular drenado percutáneamente hace 2 semanas y no tiene colonoscopias previas.",
        "pregunta": "¿Cuándo y por qué debe programarse colonoscopia?",
        "opciones": [
          {"t": "A las 6–8 semanas de la resolución clínica, para descartar carcinoma colorrectal que simule diverticulitis.", "ok": True, "e": "Correcto: hasta un 8–10 % de episodios complicados esconden una neoplasia subyacente."},
          {"t": "Nunca; el diagnóstico por TC descarta al 100 % el cáncer de colon.", "ok": False, "e": "El edema inflamatorio en TC puede ser indistinguible de un tumor sigmoideo."},
          {"t": "Al tercer día del drenaje percutáneo.", "ok": False, "e": "El tejido aún está friable y en alto riesgo de perforación."},
          {"t": "Solo si presenta hematoquezia dentro de 5 años.", "ok": False, "e": "Debe investigarse pronto tras resolución del proceso agudo."}
        ]
      },
      {
        "id": "p6",
        "caso": "Paciente de 68 años con trasplante renal bajo prednisona y tacrolimus presenta dolor sordo en cuadrante inferior izquierdo desde hace 48 horas, T 37.3 °C y leucocitos normales.",
        "pregunta": "¿Qué cambia en la toma de decisiones respecto a un paciente sano?",
        "opciones": [
          {"t": "Se maneja igual sin antibióticos ni imagen por estar afebril.", "ok": False, "e": "La inmunosupresión oculta signos inflamatorios de perforación."},
          {"t": "Solicitar TC temprana e iniciar antibióticos IV ante sospecha, manteniendo alta vigilancia quirúrgica.", "ok": True, "e": "Correcto: los inmunosuprimidos tienen alto riesgo de evolución fulminante silente."},
          {"t": "Indicar enema baritado en urgencias.", "ok": False, "e": "El bario extravasado en colon perforado provoca peritonitis química grave."},
          {"t": "Suspender tacrolimus sin valoración de nefrología y dar de alta.", "ok": False, "e": "Riesgo de rechazo agudo y sepsis."}
        ]
      },
      {
        "id": "p7",
        "caso": "Varón de 70 años que tuvo 3 cuadros previos de diverticulitis acude refiriendo burbujas de aire al orinar (neumaturia) y ardor miccional con urocultivos mixtos recurrentes.",
        "pregunta": "¿Cuál es el diagnóstico más probable y su confirmación?",
        "opciones": [
          {"t": "Fístula colovesical secundaria a diverticulitis; evaluar con TC con contraste oral/rectal (o prueba de carbón/semillas de amapola) y cistoscopia.", "ok": True, "e": "Correcto: la neumaturia y fecaluria son casi patognomónicas de fístula enterovesical/colovesical."},
          {"t": "Litiasis renal bilateral no complicada.", "ok": False, "e": "No produce neumaturia ni infección por flora anaerobia intestinal."},
          {"t": "Prostatitis bacteriana crónica aislada.", "ok": False, "e": "No explica paso de gas fecal hacia la vejiga."},
          {"t": "Cistitis enfisematosa sin relación con colon.", "ok": False, "e": "Aunque produce gas en pared vesical, el antecedente de diverticulitis y fecaluria apuntan a fístula colovesical."}
        ]
      },
      {
        "id": "p8",
        "caso": "¿Qué esquema antibiótico cubre empíricamente flora colónica en diverticulitis moderada a grave hospitalizada?",
        "pregunta": "Seleccione la opción correcta:",
        "opciones": [
          {"t": "Ceftriaxona + metronidazol (o piperacilina-tazobactam en formas graves).", "ok": True, "e": "Correcto: brinda cobertura activa contra enterobacterias gramnegativas y Bacteroides fragilis."},
          {"t": "Vancomicina en monoterapia.", "ok": False, "e": "Carece de actividad contra bacilos gramnegativos."},
          {"t": "Clindamicina sola.", "ok": False, "e": "No cubre gramnegativos entéricos."},
          {"t": "Fluconazol + aciclovir.", "ok": False, "e": "Antimicótico y antiviral sin acción contra bacterias colónicas."}
        ]
      }
    ],
    "caso": {
      "titulo": "Diverticulitis sigmoidea con absceso en adulto en guardia",
      "inicio": "n1",
      "nodos": {
        "n1": {
          "texto": "Hombre de 63 años ingresa con dolor intenso en fosa ilíaca izquierda de 72 horas, T 38.7 °C, FC 108 lpm, PA 122/76 mmHg y leucocitos 16,800/µL. Dolor localizado con masa palpable sensible en cuadrante inferior izquierdo, sin abdomen en madera generalizado.",
          "opciones": [
            {"t": "Mantener en ayuno, hidratación IV, analgésicos, solicitar TC de abdomen y pelvis con contraste IV e iniciar antibióticos IV para cobertura colónica si se confirma cuadro complicado o sepsis.", "ir": "n2", "ok": True, "fb": "Correcto: la TC contrastada estratifica con precisión entre flemón, absceso drenable o perforación."},
            {"t": "Realizar colonoscopia de urgencia esa noche para buscar divertículos sangrantes.", "ir": "e1", "ok": False, "error_critico": True, "fb": "Error crítico: la colonoscopia en inflamación transmural aguda puede perforar el sigmoides."}
          ]
        },
        "e1": {
          "texto": "Al programar endoscopia, el residente superior advierte la contraindicación y suspende la colonoscopia antes de sedar al paciente; persisten fiebre de 38.9 °C y dolor localizado.",
          "opciones": [
            {"t": "Corregir de inmediato: solicitar TC contrastada de abdomen y pelvis y asegurar antibióticos IV con cobertura gramnegativos + anaerobios.", "ir": "n2", "ok": False, "fb": "Retomar el algoritmo con tomografía evita la perforación iatrogénica, sin sumar acierto inicial."},
            {"t": "Dar un enema evacuante de fosfatos para limpiar el colon.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "La presión retrógrada del enema puede romper el foco diverticular."}
          ]
        },
        "n2": {
          "texto": "La TC demuestra diverticulitis del sigmoides asociada a una colección bien encapsulada de 5.2 cm en pelvis (Hinchey II), sin neumoperitoneo difuso ni líquido libre peritoneal.",
          "opciones": [
            {"t": "Continuar antibióticos IV y solicitar drenaje percutáneo de la colección guiado por TC o ultrasonido.", "ir": "n3", "ok": True, "fb": "Correcto: absceso >= 4 cm se controla mejor con drenaje percutáneo + antibióticos, evitando resección urgente."},
            {"t": "Llevar directo a laparotomía de urgencia para colostomía de Hartmann sin intentar drenaje radiológico.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "En absceso accesible sin peritonitis difusa, el drenaje percutáneo reduce marcadamente complicaciones y estomas."}
          ]
        },
        "n3": {
          "texto": "Se coloca catéter percutáneo obteniendo 60 mL de material purulento. A las 72 horas remite la fiebre, tolera dieta blanda y disminuye la leucocitosis; se retira drenaje al reducirse el gasto. No tiene colonoscopia previa.",
          "opciones": [
            {"t": "Completar ciclo antimicrobiano y programar colonoscopia de control en 6–8 semanas para descartar neoplasia oculta, discutiendo cirugía electiva posterior según evolución.", "ir": "fin_ok", "ok": True, "fb": "Correcto: cierra el seguimiento diagnóstico seguro y planifica conducta definitiva."},
            {"t": "Realizar colonoscopia antes del alta el día 4 de hospitalización.", "ir": "fin_mal", "ok": False, "fb": "El colon sigue inflamado y friable."}
          ]
        },
        "fin_ok": {"texto": "Resolución completa sin necesidad de estoma de urgencia. Enseñanza: estratificar con TC (Hinchey), drenar percutáneamente abscesos >= 4 cm, reservar cirugía de urgencia para Hinchey III/IV o fracaso y diferir la colonoscopia 6–8 semanas.", "fin": True},
        "fin_mal": {"texto": "Perforación libre con peritonitis fecal o estoma prevenible. Enseñanza: nunca realizar endoscopia o enemas en cuadro agudo ni operar de urgencia abscesos drenables sin peritonitis generalizada.", "fin": True}
      }
    }
  },
  {
    "esquema": 1,
    "slug": "colangitis-aguda-coledocolitiasis",
    "titulo": "Colangitis aguda y coledocolitiasis",
    "anio": "R2",
    "minutos": 25,
    "estado": "borrador",
    "aprobado": None,
    "guias": [
      {"nombre": "Tokyo Guidelines 2018 (TG18): Diagnostic Criteria and Severity Grading of Acute Cholangitis", "anio": 2018},
      {"nombre": "ASGE Guideline on the Role of Endoscopy in the Evaluation and Management of Choledocholithiasis", "anio": 2019}
    ],
    "resumen": {
      "intro": "La colangitis aguda ocurre cuando coexiste obstrucción biliar (habitualmente coledocolitiasis) e infección ascendente de la bilis, generando paso bacteriano directo hacia la circulación sistémica. Las guías de Tokio 2018 permiten diagnosticar temprano aun sin la clásica pentada de Reynolds y fijar la urgencia de la descompresión por CPRE.",
      "secciones": [
        {
          "titulo": "Diagnóstico y gravedad (Guías de Tokio 2018 - TG18)",
          "puntos": [
            "Criterios diagnósticos TG18: A) Inflamación sistémica (fiebre/escalofríos o leucocitos < 4 o > 10 ×10^3/µL o PCR elevada); B) Colestasis (ictericia/bilirrubina total >= 2 mg/dL o elevación de FA, GGT, AST, ALT > 1.5 veces el límite superior); C) Imagen (dilatación biliar o etiología obstructiva como lito o estenosis). Sospecha = A + (B o C); Definitivo = A + B + C.",
            "Gravedad TG18: Grado III (grave) = al menos 1 disfunción orgánica (choque/vasopresores, alteración neurológica, PaO2/FiO2 < 300, creatinina > 2.0 mg/dL, INR > 1.5 o plaquetas < 100,000); Grado II (moderada) = >= 2 de: leucocitos > 12 o < 4, fiebre >= 39 °C, edad >= 75, bilirrubina >= 5 mg/dL o hipoalbuminemia; Grado I (leve) = sin criterios de II ni III.",
            "Recordar que la triada de Charcot (fiebre, dolor en CSD, ictericia) tiene alta especificidad pero sensibilidad moderada-baja (~20–50 %), y la pentada de Reynolds (triada + hipotensión + confusión) indica retraso tardío en Grado III."
          ]
        },
        {
          "titulo": "Estratificación de coledocolitiasis (ASGE 2019)",
          "puntos": [
            "Riesgo alto (> 50 % probabilidad; ir directo a CPRE preoperatoria): presencia de colangitis aguda, cálculo visualizado en colédoco por ultrasonido/imagen, O bilirrubina total > 4 mg/dL MÁS colédoco dilatado en ultrasonido (> 6 mm en vesícula in situ).",
            "Riesgo intermedio: pruebas hepáticas anormales, edad > 55 años o colédoco dilatado sin cálculo visible; solicitar colangiorresonancia (CPRM) o ultrasonido endoscópico (USE) antes de CPRE para evitar riesgos innecesarios.",
            "Tras resolver la colangitis y limpiar la vía biliar, realizar colecistectomía en la misma hospitalización (o temprana) en pacientes con colelitiasis para evitar recurrencia."
          ]
        },
        {
          "titulo": "Antibióticos y momento del drenaje biliar (CPRE)",
          "puntos": [
            "Reanimación con líquidos IV, hemocultivos y antibiótico empírico activo contra bacilos gramnegativos entéricos y anaerobios según gravedad TG18 (p. ej. ceftriaxona + metronidazol en leve/moderada comunitaria; piperacilina-tazobactam o meropenem en grave/nosocomial; ajuste renal POR PRECISAR).",
            "Grado III (grave): drenaje biliar URGENTE (en las primeras 12–24 horas mediante CPRE con esfinterotomía o prótesis plástica sin forzar canulación prolongada). Si falla o no es posible, drenaje percutáneo transhepático (CPTH).",
            "Grado II (moderada): drenaje biliar TEMPRANO ( idealmente en las primeras 24–48 horas). Grado I (leve): iniciar soporte y antibióticos; si no responde en 24 h realizar drenaje."
          ]
        }
      ],
      "tabla_rapida": {
        "titulo": "Gravedad en Colangitis Aguda (Tokio 2018) y tiempo de drenaje biliar",
        "columnas": ["Grado TG18", "Definición operativa", "Ventana de drenaje biliar (CPRE)"],
        "filas": [
          ["Grado I (Leve)", "Sin disfunción orgánica ni factores de riesgo grado II", "Antibióticos; CPRE si falta respuesta o hay obstrucción persistente"],
          ["Grado II (Moderada)", ">= 2: GB >12 o <4, T >=39 °C, edad >=75, BT >=5 mg/dL, hipoalbuminemia", "Drenaje temprano (primeras 24–48 horas)"],
          ["Grado III (Grave)", ">= 1 disfunción orgánica (choque, confusión, Cr >2, INR >1.5, plaquetas <100k)", "Drenaje urgente inmediato (idealmente <= 12–24 horas tras estabilizar)"]
        ]
      },
      "perlas": [
        "No esperes la pentada de Reynolds para diagnosticar colangitis: un adulto con fiebre, elevación de fosfatasa alcalina y colédoco de 9 mm ya cumple criterios definitivos TG18.",
        "En un paciente en choque séptico biliar (Grado III), una prótesis biliar rápida durante la CPRE sin esfinterotomía extensa o extracción difícil salva la vida y minimiza sangrado.",
        "Las bilirrubinas aisladas de 2.2 mg/dL sin dilatación ni lito en ultrasonido son riesgo intermedio (no alto): usa CPRM o USE antes de arriesgar pancreatitis pos-CPRE."
      ],
      "banderas_rojas": [
        "Hipotensión, trombocitopenia (< 100,000), coagulopatía (INR > 1.5) o confusión: colangitis Grado III con alta mortalidad sin drenaje urgente.",
        "Falta de defervescencia a pesar de antibióticos en primeras 24 h: obstrucción biliar completa que exige drenaje mecánico inmediato.",
        "Dolor abdominal severo e hipotensión pos-CPRE: descartar pancreatitis aguda pos-CPRE o perforación retroperitoneal."
      ]
    },
    "novedades": [
      {"anio": 2019, "texto": "Las guías ASGE 2019 precisaron que los criterios de alto riesgo para CPRE directa son: colangitis, cálculo en colédoco en ultrasonido o bilirrubina > 4 mg/dL combinada con colédoco dilatado."}
    ],
    "enlaces_assist": [
      {"etiqueta": "Abrir Cx Assist", "href": "../cx/"}
    ],
    "tarjetas": [
      {"id": "t1", "f": "Tres pilares de los criterios diagnósticos de Tokio 2018 (TG18) para colangitis aguda", "r": "A) Inflamación sistémica (fiebre/leucos/PCR) + B) Colestasis (BT >= 2 o FA/transaminasas > 1.5×) + C) Imagen (dilatación o etiología obstructiva)."},
      {"id": "t2", "f": "Componentes de la triada de Charcot vs pentada de Reynolds", "r": "Charcot: fiebre + dolor en cuadrante superior derecho + ictericia. Reynolds: agrega hipotensión y alteración del estado mental."},
      {"id": "t3", "f": "Criterios de disfunción orgánica que clasifican a colangitis Grado III (TG18)", "r": "Choque (vasopresores), alteración neurológica, PaO2/FiO2 < 300, creatinina > 2.0 mg/dL, INR > 1.5 o plaquetas < 100,000/µL."},
      {"id": "t4", "f": "Tres criterios ASGE 2019 de riesgo alto para ir directo a CPRE", "r": "1) Colangitis aguda; 2) Cálculo en colédoco visualizado en imagen; 3) Bilirrubina total > 4 mg/dL + colédoco dilatado en USG."},
      {"id": "t5", "f": "¿Qué estudio se solicita en riesgo intermedio de coledocolitiasis antes de CPRE?", "r": "Colangiorresonancia magnética (CPRM) o ultrasonido endoscópico (USE), evitando CPRE diagnóstica."},
      {"id": "t6", "f": "Momento recomendado del drenaje biliar en colangitis Grado II vs Grado III", "r": "Grado III: urgente (<= 12–24 h tras estabilizar); Grado II: temprano (<= 24–48 h)."},
      {"id": "t7", "f": "Alternativa cuando la CPRE falla o es anatómicamente imposible en colangitis grave", "r": "Drenaje biliar percutáneo transhepático (CPTH) guiado por imagen (o drenaje guiado por USE)."},
      {"id": "t8", "f": "En presencia de coagulopatía grave (INR > 1.5) durante CPRE urgente por colangitis III, ¿qué se prefiere?", "r": "Colocar prótesis plástica para drenaje inmediato evitando esfinterotomía en esa sesión por alto riesgo hemorrágico."},
      {"id": "t9", "f": "¿Qué indica la ausencia de mejoría clínica pese a ceftriaxona + metronidazol tras 24 horas?", "r": "Obstrucción biliar no descomprimida: sin drenaje físico de la vía biliar, ningún antibiótico penetra bien la bilis estancada."},
      {"id": "t10", "f": "Diámetro normal habitual del colédoco por ultrasonido sin colecistectomía previa", "r": "<= 6 mm (en colecistectomizados o ancianos puede medir ligeramente más)."},
      {"id": "t11", "f": "Duración habitual del esquema antibiótico tras un drenaje biliar exitoso sin bacteriemia persistente", "r": "4 a 7 días (TG18), ajustado a cultivos biliares o hemocultivos."},
      {"id": "t12", "f": "¿Qué se debe planear después de resolver la colangitis litiásica si persiste la vesícula?", "r": "Colecistectomía laparoscópica antes del alta o temprana para prevenir nuevos episodios biliares."}
    ],
    "preguntas": [
      {
        "id": "p1",
        "caso": "Mujer de 76 años ingresa con T 39.1 °C, escalofríos, dolor en hipocondrio derecho, PA 78/46 mmHg pese a 1.5 L de solución, confusión, BT 6.2 mg/dL, creatinina 2.4 mg/dL y colédoco de 12 mm con lito distal en ultrasonido.",
        "pregunta": "¿Cuál es su clasificación TG18 y conducta prioritaria?",
        "opciones": [
          {"t": "Colangitis Grado I; esperar 72 h con antibiótico antes de evaluar drenaje.", "ok": False, "e": "Tiene disfunción renal, hipotensión y neurodeterioro."},
          {"t": "Colangitis Grado III (grave); reanimación con norepinefrina, antibióticos IV amplios (p. ej. piperacilina-tazobactam o meropenem) y drenaje biliar urgente por CPRE (<= 12–24 h).", "ok": True, "e": "Correcto: el choque séptico biliar exige descompresión mecánica urgente de la vía biliar."},
          {"t": "Colecistectomía abierta inmediata sin drenar el colédoco.", "ok": False, "e": "No resuelve la obstrucción del colédoco y tiene altísima mortalidad en choque."},
          {"t": "Colangiorresonancia programada para la siguiente semana.", "ok": False, "e": "Ya cumple criterios altos y tiene colangitis grave."}
        ]
      },
      {
        "id": "p2",
        "caso": "Varón de 48 años con cólico biliar reciente sin fiebre ni leucocitosis presenta bilirrubina total de 2.3 mg/dL, fosfatasa alcalina 210 U/L y colédoco de 7 mm en USG sin visualizar cálculos.",
        "pregunta": "¿Cuál es el paso diagnóstico según guías ASGE 2019?",
        "opciones": [
          {"t": "CPRE directa el mismo día.", "ok": False, "e": "Es riesgo intermedio (BT < 4 y sin lito visible); CPRE directa conlleva riesgo innecesario de pancreatitis."},
          {"t": "Colangiorresonancia (CPRM) o ultrasonido endoscópico (USE) antes de decidir CPRE.", "ok": True, "e": "Correcto: confirma coledocolitiasis de forma segura en probabilidad intermedia."},
          {"t": "Colecistectomía urgente + biopsia hepática.", "ok": False, "e": "Debe evaluarse la vía biliar antes o durante el acto quirúrgico."},
          {"t": "Iniciar rifaximina oral.", "ok": False, "e": "No tiene indicación en coledocolitiasis."}
        ]
      },
      {
        "id": "p3",
        "caso": "Durante una CPRE urgente en paciente con colangitis Grado III, plaquetas de 62,000/µL e INR de 1.9, se logra canular el colédoco y sale pus espeso.",
        "pregunta": "¿Cuál es la técnica endoscópica más segura en ese momento?",
        "opciones": [
          {"t": "Realizar esfinterotomía amplia inmediata y barrido agresivo con canastilla.", "ok": False, "e": "La esfinterotomía en coagulopatía grave tiene altísimo riesgo de hemorragia digestiva masiva."},
          {"t": "Colocar una prótesis biliar plástica temporal para drenar el pus y diferir la extracción definitiva del lito hasta estabilizar.", "ok": True, "e": "Correcto: prioriza descompresión rápida con mínimo trauma y riesgo hemorrágico."},
          {"t": "Retirar el endoscopio sin drenar hasta corregir plaquetas 3 días.", "ok": False, "e": "Dejar la vía biliar obstruida mantiene el choque séptico."},
          {"t": "Aplicar alcohol absoluto dentro del colédoco.", "ok": False, "e": "Contraindicado."}
        ]
      },
      {
        "id": "p4",
        "caso": "Un residente piensa descartar colangitis aguda porque el paciente solo tiene fiebre (38.8 °C) e ictericia leve (BT 2.8 mg/dL), sin dolor abdominal marcado ni hipotensión.",
        "pregunta": "¿Qué señalan las Guías de Tokio 2018 (TG18)?",
        "opciones": [
          {"t": "Que la triada de Charcot tiene sensibilidad baja y se diagnostica colangitis sin necesitar los tres signos si hay inflamación, colestasis e imagen obstructiva.", "ok": True, "e": "Correcto: los criterios TG18 evitan pasar por alto colangitis oligosintomáticas."},
          {"t": "Que sin pentada de Reynolds no se justifica iniciar antibióticos.", "ok": False, "e": "Esperar a Reynolds implica dejar que el paciente entre en choque y fallo multiorgánico."},
          {"t": "Que la colangitis no eleva la fosfatasa alcalina.", "ok": False, "e": "La colestasis eleva FA, GGT y bilirrubina directa."},
          {"t": "Que el ultrasonido siempre visualiza el cálculo del colédoco distal en el 100 % de casos.", "ok": False, "e": "El gas duodenal oculta frecuentemente el colédoco distal en USG (~50 % sensibilidad para lito)."}
        ]
      },
      {
        "id": "p5",
        "caso": "Paciente con colangitis aguda Grado II en quien fracasan dos intentos de canulación por anatomía alterada tras bypass gástrico en Y de Roux.",
        "pregunta": "¿Cuál es la alternativa indicada de descompresión urgente?",
        "opciones": [
          {"t": "Drenaje biliar percutáneo transhepático (CPTH) guiado por ultrasonido/fluoroscopia.", "ok": True, "e": "Correcto: descomprime de forma efectiva cuando la vía endoscópica estándar es inaccesible."},
          {"t": "Continuar antibióticos 14 días sin descomprimir la vía biliar.", "ok": False, "e": "La infección biliar obstruida fracasa sin drenaje."},
          {"t": "Colocar sonda nasogástrica a succión.", "ok": False, "e": "No drena el árbol biliar intrahepático."},
          {"t": "Administrar dosis altas de ácido ursodesoxicólico.", "ok": False, "e": "No sirve en obstrucción aguda ni colangitis."}
        ]
      },
      {
        "id": "p6",
        "caso": "Patógeno gramnegativo más frecuentemente aislado en hemocultivos y bilis de colangitis aguda comunitaria.",
        "pregunta": "Seleccione la respuesta correcta:",
        "opciones": [
          {"t": "Escherichia coli (seguido por Klebsiella y Enterococcus).", "ok": True, "e": "Correcto: las enterobacterias entéricas lideran la bacteriología biliar."},
          {"t": "Streptococcus pyogenes.", "ok": False, "e": "No es flora biliar habitual."},
          {"t": "Clostridium difficile.", "ok": False, "e": "Causa colitis asociada a antibióticos, no colangitis ascendente."},
          {"t": "Haemophilus influenzae.", "ok": False, "e": "Patógeno respiratorio."}
        ]
      },
      {
        "id": "p7",
        "caso": "Hombre de 56 años ingresado por colangitis litiásica Grado I resuelta tras CPRE exitosa con extracción completa del lito; vesícula biliar aún in situ con múltiples litos.",
        "pregunta": "¿Cuál es la recomendación para prevenir recurrencia?",
        "opciones": [
          {"t": "Colecistectomía laparoscópica temprana (idealmente antes del egreso si no hay contraindicación).", "ok": True, "e": "Correcto: reduce significativamente reingresos por nueva coledocolitiasis o colangitis."},
          {"t": "Omitir cirugía si ya se limpió el colédoco por CPRE.", "ok": False, "e": "La vesícula litiásica sigue expulsando cálculos al colédoco."},
          {"t": "Repetir CPRE cada 3 meses de forma preventiva.", "ok": False, "e": "Sin indicación."},
          {"t": "Dieta sin grasas de por vida como único manejo.", "ok": False, "e": "No elimina el riesgo de migración litiásica."}
        ]
      },
      {
        "id": "p8",
        "caso": "¿Cuál de estos hallazgos corresponde a colangitis Grado II (moderada) sin fallo orgánico todavía según TG18?",
        "pregunta": "Seleccione la combinación correcta:",
        "opciones": [
          {"t": "Edad >= 75 años y bilirrubina total >= 5.0 mg/dL (con signos vitales estables y creatinina normal).", "ok": True, "e": "Correcto: cumple >= 2 criterios de Grado II sin disfunción orgánica de Grado III."},
          {"t": "Creatinina 2.6 mg/dL en un paciente de 40 años.", "ok": False, "e": "Creatinina > 2.0 mg/dL define disfunción orgánica (Grado III)."},
          {"t": "Plaquetas 80,000/µL.", "ok": False, "e": "Plaquetas < 100,000/µL corresponden a Grado III."},
          {"t": "INR 1.8 en paciente sin anticoagulantes.", "ok": False, "e": "INR > 1.5 es criterio de Grado III."}
        ]
      }
    ],
    "caso": {
      "titulo": "Colangitis grave (TG18 Grado III) en urgencias",
      "inicio": "n1",
      "nodos": {
        "n1": {
          "texto": "Varón de 74 años consulta por dolor en hipocondrio derecho, escalofríos e ictericia de 18 horas. Llega con PA 84/50 mmHg, FC 124 lpm, T 39.2 °C, somnoliento. Bilirrubina total 5.8 mg/dL, creatinina 2.3 mg/dL, leucocitos 19,500/µL. Ultrasonido de urgencia muestra colédoco de 11 mm con vesícula litiásica.",
          "opciones": [
            {"t": "Iniciar hidratación IV, norepinefrina si no remonta PA, hemocultivos, antibiótico IV de amplio espectro (p. ej. piperacilina-tazobactam o meropenem ajustado) y activar endoscopia para CPRE urgente (Grado III).", "ir": "n2", "ok": True, "fb": "Correcto: cumple diagnóstico definitivo TG18 y gravedad Grado III por choque, disfunción renal y alteración mental."},
            {"t": "Administrar analgésico antiespasmódico, pedir CPRM electiva en 3 días y esperar a ver si baja la fiebre con hidratación.", "ir": "e1", "ok": False, "error_critico": True, "fb": "Error crítico: la demora en colangitis Grado III con choque séptico tiene altísima mortalidad."}
          ]
        },
        "e1": {
          "texto": "A las 4 horas el lactato sube a 4.6 mmol/L y disminuye la diuresis a 10 mL/h pese a líquidos.",
          "opciones": [
            {"t": "Corregir de inmediato: iniciar norepinefrina IV, antibiótico IV amplio tras hemocultivos y coordinar CPRE de emergencia (o drenaje percutáneo si no hay disponibilidad inmediata).", "ir": "n2", "ok": False, "fb": "Rescata al paciente antes del paro séptico, aunque no cuenta como acierto por el retraso inicial."},
            {"t": "Indicar furosemida 60 mg IV para forzar diuresis antes de llamar a cirugía/endoscopia.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "Agrava el choque distributivo-hipovolémico y mantiene la sepsis sin control de foco."}
          ]
        },
        "n2": {
          "texto": "Durante la CPRE urgente sale bilis purulenta del colédoco. El paciente tiene plaquetas de 88,000/µL e INR 1.6 por sepsis.",
          "opciones": [
            {"t": "Colocar prótesis plástica biliar para drenaje rápido y seguro, tomando muestra biliar para cultivo y dejando extracción litiásica definitiva para cuando ceda la sepsis y coagulopatía.", "ir": "n3", "ok": True, "fb": "Correcto: descomprime de inmediato con mínimo riesgo de hemorragia digestiva."},
            {"t": "Hacer esfinterotomía amplia sin corregir coagulopatía y explorar 45 min pese a inestabilidad.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "Prolonga inestabilidad bajo sedación y causa sangrado postsfinterotomía severo."}
          ]
        },
        "n3": {
          "texto": "Al día 3 el paciente está afebril, sin vasopresores, con bilirrubina descendiendo y creatinina 1.1 mg/dL. Hemocultivo positivo a E. coli sensible.",
          "opciones": [
            {"t": "Completar antibióticos dirigidos 4–7 días y programar CPRE de retiro de lito + colecistectomía laparoscópica antes del alta o en forma temprana.", "ir": "fin_ok", "ok": True, "fb": "Correcto: resuelve definitivamente el reservorio vesicular para evitar recaída."},
            {"t": "Dar de alta sin retirar nunca el cálculo vesicular ni la prótesis temporal.", "ir": "fin_mal", "ok": False, "fb": "La prótesis se ocluye en semanas/meses generando colangitis recurrente."}
          ]
        },
        "fin_ok": {"texto": "Egreso exitoso tras manejo integral de colangitis Grado III. Enseñanza: diagnóstico temprano por TG18, drenaje biliar urgente sin procedimientos prolongados cuando hay coagulopatía y tratamiento definitivo de vesícula y colédoco.", "fin": True},
        "fin_mal": {"texto": "Choque séptico refractario o hemorragia biliar grave. Enseñanza: ante disfunción orgánica, antibiótico + drenaje biliar oportuno son innegociables.", "fin": True}
      }
    }
  },
  {
    "esquema": 1,
    "slug": "isquemia-mesenterica-aguda",
    "titulo": "Isquemia mesentérica aguda",
    "anio": "R2",
    "minutos": 20,
    "estado": "borrador",
    "aprobado": None,
    "guias": [
      {"nombre": "WSES Guidelines: Acute Mesenteric Ischemia (Update)", "anio": 2022},
      {"nombre": "ESVS Clinical Practice Guidelines on Management of the Diseases of Mesenteric Arteries and Veins", "anio": 2017}
    ],
    "resumen": {
      "intro": "La isquemia mesentérica aguda es una emergencia vascular abdominal con mortalidad superior al 50 % cuando el diagnóstico se retrasa hasta la necrosis transmural. La clave clínica es reconocer el dolor abdominal desproporcionado respecto a una exploración física inicialmente blanda y solicitar angiotomografía trifásica urgente sin perder tiempo.",
      "secciones": [
        {
          "titulo": "Etiologías y cuadro clínico temprano",
          "puntos": [
            "Cuatro mecanismos principales: 1) Embolia arterial de mesentérica superior (~40–50 %, típica en fibrilación auricular o trombo mural cardiaco, inicio súbito); 2) Trombosis arterial aguda sobre placa aterosclerótica (~25 %, antecedente de angina intestinal/baja de peso); 3) Isquemia no oclusiva NOMI (~20 %, choque cardiogénico, vasopresores, diálisis); 4) Trombosis venosa mesentérica (~10 %, trombofilias o sepsis intraabdominal, curso subagudo).",
            "Signo cardinal temprano: dolor abdominal intenso e incontrolable con analgesia habitual que contrasta con un abdomen blando y sin irritación peritoneal en las primeras horas («dolor desproporcionado al examen físico»).",
            "La elevación de lactato sérico, leucocitosis extrema y acidosis metabólica suelen ser hallazgos TARDÍOS que reflejan hipoperfusión avanzada o infarto intestinal establecido."
          ]
        },
        {
          "titulo": "Estudio diagnóstico de elección (Angiotomografía)",
          "puntos": [
            "La angiotomografía abdominal (TC con fase arterial Y venosa portal) es el examen de elección con sensibilidad > 93–95 %. NO solicitar fase oral con bario/contraste positivo porque oscurece la pared intestinal y el árbol vascular.",
            "Hallazgos tardíos de necrosis intestinal en TC: neumatosis intestinal, gas venoso portal, adelgazamiento o ausencia de realce mural, ascitis y aire libre.",
            "En isquemia mesentérica sospechada, no retrasar la angiotomografía por una elevación discreta de creatinina: salvar el intestino supera el riesgo nefropático."
          ]
        },
        {
          "titulo": "Principios terapéuticos: reanimación, revascularización y resección",
          "puntos": [
            "Soporte inmediato: cristaloides balanceados, sonda nasogástrica de descompresión, antibióticos IV de amplio espectro contra translocación entérica (gramnegativos + anaerobios) y anticoagulación terapéutica con heparina no fraccionada IV salvo sangrado.",
            "Sin peritonitis franca en TC: valorar abordaje endovascular híbrido temprano (aspiración tromboembólica, trombólisis dirigida o angioplastia/stent en origen de AMS) con vigilancia abdominal estricta.",
            "Con signos peritoneales, neumoperitoneo o necrosis en TC: laparotomía exploradora inmediata para revascularizar PRIMERO (embolectomía de AMS o puente) y resecar los segmentos francamente necróticos, considerando abdomen abierto con segunda mirada («second look») a las 24–48 horas para preservar el máximo intestino viable."
          ]
        }
      ],
      "tabla_rapida": {
        "titulo": "Diferenciación y conducta en las formas de Isquemia Mesentérica Aguda",
        "columnas": ["Tipo", "Contexto típico", "Prioridad terapéutica"],
        "filas": [
          ["Embolia AMS", "Fibrilación auricular, dolor súbito brutal", "Anticoagulación (HNF) + embolectomía / aspiración endovascular + resección si necrosis"],
          ["Trombosis arterial", "Aterosclerosis, angina abdominal previa", "Revascularización retrógrada/stent en origen AMS + evaluar viabilidad"],
          ["NOMI / Venosa", "Choque, vasopresores (NOMI); trombofilia (venosa)", "NOMI: corregir gasto, suspender vasoconstrictores; Venosa: HNF plena y resección solo si infarto"]
        ]
      },
      "perlas": [
        "Si un paciente con fibrilación auricular sin anticoagulación refiere dolor abdominal agonizante pero tiene abdomen blando sin rebote, piensa en embolia mesentérica antes de asumir gastroenteritis.",
        "Un lactato sérico normal en la primera hora NO descarta isquemia mesentérica aguda porque el hígado depura inicialmente el lactato portal.",
        "En laparotomía por isquemia mesentérica, primero restaura el flujo sanguíneo y después decide qué intestino está muerto: segmentos azulados a veces recuperan perfusión tras embolectomía."
      ],
      "banderas_rojas": [
        "Dolor abdominal severo con fibrilación auricular o antecedente embólico + abdomen inicialmente inocente.",
        "Aparición de neumatosis intestinal o gas en vena porta en tomografía: infarto transmural avanzado.",
        "Empeoramiento rápido hacia acidosis metabólica, hiperkalemia y choque séptico por necrosis intestinal."
      ]
    },
    "novedades": [
      {"anio": 2022, "texto": "La actualización WSES 2022 enfatizó los quirófanos híbridos y técnicas endovasculares en trombosis/embolia sin peritonitis establecida, además de la laparotomía de control de daños con second-look."}
    ],
    "enlaces_assist": [
      {"etiqueta": "Abrir Cx Assist", "href": "../cx/"}
    ],
    "tarjetas": [
      {"id": "t1", "f": "Característica clínica cardinal temprana de isquemia mesentérica aguda", "r": "Dolor abdominal intenso y desproporcionado frente a una exploración física abdominal inicialmente blanda y sin peritonitis."},
      {"id": "t2", "f": "Estudio diagnóstico de primera línea y cómo debe pedirse", "r": "Angiotomografía abdominal multifásica (arterial y venosa) SIN contraste oral positivo."},
      {"id": "t3", "f": "Arteria involucrada con mayor frecuencia en embolia mesentérica aguda", "r": "Arteria mesentérica superior (nace en ángulo oblicuo de la aorta, alojando émbolos unos centímetros distal al origen)."},
      {"id": "t4", "f": "¿Por qué un lactato sérico normal no descarta isquemia mesentérica temprana?", "r": "En etapas iniciales el hígado depura el lactato proveniente de la vena porta antes de elevarse en sangre periférica."},
      {"id": "t5", "f": "Signos tardíos de necrosis intestinal en tomografía", "r": "Neumatosis intestinal, gas en vena porta hepática y ausencia de realce de la pared intestinal."},
      {"id": "t6", "f": "Anticoagulante inmediato de elección si no hay hemorragia digestiva activa", "r": "Heparina no fraccionada intravenosa por titulación rápida y reversibilidad antes o durante cirugía."},
      {"id": "t7", "f": "Manejo fundamental de la isquemia mesentérica no oclusiva (NOMI)", "r": "Restaurar volemia y gasto cardíaco, retirar vasoconstrictores esplácnicos (como digoxina o altas dosis de alfa-agonistas) y vasodilatación selectiva si aplica."},
      {"id": "t8", "f": "Tratamiento de primera línea de la trombosis venosa mesentérica sin signos de peritonitis", "r": "Anticoagulación sistémica inmediata con HNF IV (evita resección en la mayoría de casos si se actúa a tiempo)."},
      {"id": "t9", "f": "Regla quirúrgica intraoperatoria en isquemia arterial aguda cuando el intestino luce dudoso", "r": "Revascularizar primero, resecar solo necrosis franca y programar laparotomía de segunda mirada (second-look) en 24–48 horas."},
      {"id": "t10", "f": "Dato histórico que orienta a trombosis mesentérica aguda sobre placa aterosclerótica", "r": "Angina intestinal previa (dolor posprandial recurrente a los 15–30 min, temor a comer y pérdida de peso marcada)."},
      {"id": "t11", "f": "Justificación de antibióticos IV tempranos en isquemia mesentérica aunque no haya perforación aún", "r": "La isquemia mucosa rompe la barrera epitelial y permite translocación bacteriana masiva hacia la circulación."},
      {"id": "t12", "f": "Complicación metabólica fatal de resección intestinal muy extensa", "r": "Síndrome de intestino corto con desnutrición crónica y dependencia de nutrición parenteral."}
    ],
    "preguntas": [
      {
        "id": "p1",
        "caso": "Varón de 75 años con fibrilación auricular crónica que suspendió anticoagulación llega con dolor periumbilical súbito y agonizante de 2 horas. Abdomen blando, sin rebote ni resistencia muscular, RHA disminuidos y lactato 1.8 mmol/L.",
        "pregunta": "¿Cuál es la conducta inmediata correcta?",
        "opciones": [
          {"t": "Descartar isquemia mesentérica porque el abdomen está blando y el lactato es normal.", "ok": False, "e": "Tanto el lactato normal como el abdomen blando sin rebote son típicos de la fase temprana rescatable."},
          {"t": "Solicitar angiotomografía abdominal urgente (fase arterial y venosa, sin contraste oral) mientras se hidrata y se valora anticoagulación IV.", "ok": True, "e": "Correcto: el dolor desproporcionado en FA obliga a descartar embolia de AMS de inmediato."},
          {"t": "Administrar morfina IV, dar butilhioscina y reevaluar en 6 horas.", "ok": False, "e": "Enmascara la progresión hacia infarto transmural irreversible."},
          {"t": "Solicitar tomografía simple con contraste oral de bario.", "ok": False, "e": "Sin fase IV arterial no se ven trombos vasculares y el contraste oral dificulta valorar realce mucoso."}
        ]
      },
      {
        "id": "p2",
        "caso": "En una angiotomografía abdominal solicitada por dolor agudo y acidosis se observan asas delgadas con gas lineal dentro de su pared y burbujas de aire ramificadas en la periferia hepática.",
        "pregunta": "¿Qué indican estos hallazgos y qué conducta exigen?",
        "opciones": [
          {"t": "Neumatosis intestinal y gas venoso portal (necrosis transmural); laparotomía exploradora urgente para control de daño y resección.", "ok": True, "e": "Correcto: son signos avanzados de infarto intestinal que requieren intervención quirúrgica inmediata."},
          {"t": "Íleo paralítico benigno por hipokalemia; manejo médico con sonda.", "ok": False, "e": "El gas portal y neumatosis en este contexto señalan infarto grave."},
          {"t": "Aerobilia fisiológica tras CPRE previa.", "ok": False, "e": "La aerobilia se ubica central en el hígado, mientras que el gas portal llega a la periferia subcapsular."},
          {"t": "Trombosis venosa leve para alta ambulatoria.", "ok": False, "e": "Mortalidad casi del 100 % sin cirugía cuando hay necrosis."}
        ]
      },
      {
        "id": "p3",
        "caso": "Durante una laparotomía por embolia de la arteria mesentérica superior se observa necrosis negra del yeyuno medio (40 cm) y 150 cm de íleon violáceo de viabilidad dudosa sin pulso distal en la raíz.",
        "pregunta": "¿Qué secuencia quirúrgica preserva la mayor longitud intestinal posible?",
        "opciones": [
          {"t": "Resecar desde el inicio los 190 cm completos en un solo tiempo.", "ok": False, "e": "Aumenta riesgo de síndrome de intestino corto si el segmento dudoso era recuperable."},
          {"t": "Realizar embolectomía de la AMS para restablecer perfusión, resecar el yeyuno francamente necrótico y dejar abdomen cerrado temporalmente para reevaluación (second-look) en 24–48 h.", "ok": True, "e": "Correcto: la reperfusión y segunda mirada salvan tramos isquémicos limítrofes."},
          {"t": "Cerrar la pared sin hacer embolectomía ni resección.", "ok": False, "e": "Dejar necrosis causa choque séptico fatal."},
          {"t": "Realizar anastomosis yeyunoileal definitiva inmediata en un abdomen isquémico sin segunda revisión.", "ok": False, "e": "Alto riesgo de dehiscencia en tejido limítrofe antes de estabilizar."}
        ]
      },
      {
        "id": "p4",
        "caso": "Mujer de 38 años con antecedente de trombosis venosa profunda previa ingresa con dolor abdominal progresivo de 5 días; la angiotomografía muestra trombo oclusivo en vena mesentérica superior, engrosamiento edematoso de pared sin neumatosis ni líquido libre y abdomen sin peritonitis.",
        "pregunta": "¿Cuál es la terapia primaria de elección?",
        "opciones": [
          {"t": "Anticoagulación inmediata con heparina no fraccionada IV, reposo intestinal, líquidos y vigilancia abdominal estrecha.", "ok": True, "e": "Correcto: en trombosis venosa mesentérica sin peritonitis ni necrosis, la anticoagulación resuelve la mayoría sin cirugía."},
          {"t": "Laparotomía exploradora inmediata para trombectomía venosa abierta.", "ok": False, "e": "La trombosis venosa extensa rara vez se beneficia de trombectomía abierta y responde bien a anticoagulación si no hay infarto."},
          {"t": "Antiagregación únicamente con aspirina 100 mg.", "ok": False, "e": "Insuficiente ante trombosis venosa portal/mesentérica."},
          {"t": "Fibrinólisis sistémica sin descartar úlceras.", "ok": False, "e": "Alto riesgo hemorrágico no indicado de primera línea."}
        ]
      },
      {
        "id": "p5",
        "caso": "Hombre de 70 años posoperado de cirugía cardíaca, en choque cardiogénico con dosis altas de norepinefrina y digoxina, desarrolla distensión y dolor abdominal; la angio-TC muestra vasos mesentéricos permeables pero filiformes por vasoespasmo difuso sin trombos.",
        "pregunta": "¿Qué entidad presenta y cómo se trata?",
        "opciones": [
          {"t": "Isquemia mesentérica no oclusiva (NOMI); optimizar gasto cardíaco y perfusión, corregir volumen y reducir vasoconstrictores.", "ok": True, "e": "Correcto: el vasoespasmo esplácnico severo requiere mejorar flujo sistémico y evitar agentes vasoconstrictores innecesarios."},
          {"t": "Embolia aguda; embolectomía abierta de tronco celíaco.", "ok": False, "e": "Los vasos están permeables sin oclusión embólica."},
          {"t": "Vólvulo sigmoideo.", "ok": False, "e": "Diagnóstico mecánico no visto en TC."},
          {"t": "Agregar epinefrina en dosis altas como manejo inicial.", "ok": False, "e": "Incrementa aún más la vasoconstricción mesentérica."}
        ]
      },
      {
        "id": "p6",
        "caso": "Por anatomía arterial, ¿por qué las embolias de origen cardíaco suelen alojarse unos 3 a 8 cm distal al origen de la AMS (conservando el yeyuno más proximal)?",
        "pregunta": "Seleccione la explicación anatómica correcta:",
        "opciones": [
          {"t": "Por el ángulo agudo de nacimiento desde la aorta y el calibre mayor de la AMS respecto a otras ramas, encajándose distal a la arteria cólica media o primeras ramas yeyunales.", "ok": True, "e": "Correcto: respeta las primeras asas yeyunales a diferencia de la trombosis ostial que isquemia desde el ángulo de Treitz hasta el colon transverso."},
          {"t": "Porque el tronco celíaco tiene válvula muscular.", "ok": False, "e": "No existe tal válvula."},
          {"t": "Porque las placas ateroscleróticas siempre se limitan al íleon terminal.", "ok": False, "e": "La trombosis ocurre en el ostium, no en el íleon terminal."},
          {"t": "Por compresión de la vena renal izquierda.", "ok": False, "e": "Es el síndrome del cascanueces, no de embolia."}
        ]
      },
      {
        "id": "p7",
        "caso": "¿Qué antecedente crónico distingue frecuentemente una trombosis arterial mesentérica de una embolia aguda?",
        "pregunta": "Seleccione la respuesta correcta:",
        "opciones": [
          {"t": "Dolor abdominal posprandial crónico de meses («angina intestinal»), temor a comer y pérdida de peso.", "ok": True, "e": "Correcto: refleja isquemia mesentérica crónica previa que se trombosa agudamente sobre una placa ostial."},
          {"t": "Antecedente de fibrilación auricular paroxística.", "ok": False, "e": "Orienta principalmente a embolia arterial."},
          {"t": "Uso crónico de estatinas sin enfermedad vascular.", "ok": False, "e": "No es un síntoma discriminante."},
          {"t": "Hematoquecia indolora única.", "ok": False, "e": "Sugiere divertículo o angiodisplasia."}
        ]
      },
      {
        "id": "p8",
        "caso": "En un paciente con sospecha alta de isquemia mesentérica sin datos de peritonitis y creatinina sérica de 1.7 mg/dL en urgencias.",
        "pregunta": "¿Debe omitirse el contraste IV en la tomografía?",
        "opciones": [
          {"t": "No; la falta de diagnóstico temprano en isquemia mesentérica conlleva mortalidad extrema, por lo que está justificada la angiotomografía IV hidratando al paciente.", "ok": True, "e": "Correcto: sin contraste arterial la sensibilidad diagnóstica cae dramáticamente."},
          {"t": "Sí, pedir únicamente ultrasonido renal.", "ok": False, "e": "Desperdicia tiempo crítico."},
          {"t": "Sí, esperar a que la creatinina normalice tras 48 h de hidratación.", "ok": False, "e": "En 48 horas el intestino estará completamente necrosado."},
          {"t": "Realizar arteriografía visceral sin contraste.", "ok": False, "e": "Sin contraste intravascular no es posible identificar trombos u oclusiones arteriales."}
        ]
      }
    ],
    "caso": {
      "titulo": "Dolor abdominal desproporcionado en adulto con fibrilación auricular",
      "inicio": "n1",
      "nodos": {
        "n1": {
          "texto": "Mujer de 73 años con fibrilación auricular (suspendió anticoagulante por procedimiento dental hace 6 días) llega a urgencias con dolor abdominal súbito 10/10 hace 3 horas. PA 112/70 mmHg, FC 114 lpm irregular, abdomen notablemente blando a la palpación, sin resistencia muscular ni rebote; lactato 1.9 mmol/L y radiografía simple sin aire libre.",
          "opciones": [
            {"t": "Sospechar embolia mesentérica aguda por dolor desproporcionado, canalizar, hidratar, iniciar heparina no fraccionada IV (descartado sangrado) y solicitar angiotomografía abdominal urgente (arterial y venosa, sin contraste oral).", "ir": "n2", "ok": True, "fb": "Correcto: la disociación clínico-exploratoria más FA obliga a descartar oclusión vascular aguda de inmediato."},
            {"t": "Diagnosticar colitis aguda por lactato normal, dar metamizol IV y pasar a observación 8 horas para ver si aparecen signos peritoneales.", "ir": "e1", "ok": False, "error_critico": True, "fb": "Error crítico: esperar a tener irritación peritoneal y lactato alto equivale a esperar la necrosis intestinal."}
          ]
        },
        "e1": {
          "texto": "Cuatro horas más tarde la paciente desarrolla taquicardia a 132 lpm, PA 94/58 mmHg, lactato 4.8 mmol/L y distensión progresiva.",
          "opciones": [
            {"t": "Corregir de inmediato: reanimar con cristaloides, solicitar angiotomografía multifásica urgente e iniciar antibióticos amplios más HNF IV.", "ir": "n2", "ok": False, "fb": "Retoma el estudio definitivo, aunque la tardanza incrementa el riesgo de segmento necrótico."},
            {"t": "Dar otro bolo analgésico opioide para controlar el dolor sin realizar angiotomografía.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "Evoluciona hacia peritonitis difusa y choque séptico irreversible."}
          ]
        },
        "n2": {
          "texto": "La angiotomografía confirma defecto de llenado embólico en el tercio medio de la arteria mesentérica superior, con hipoperfusión de asas yeyunoileales, aún sin neumatosis ni aire libre. En quirófano se observa 1 metro de intestino cianótico pero sin perforación franca.",
          "opciones": [
            {"t": "Realizar embolectomía de la AMS con catéter de Fogarty para restaurar flujo antes de decidir resecciones, valorar recuperación de coloración/pulso y planear segunda revisión (second-look) si persisten dudas.", "ir": "n3", "ok": True, "fb": "Correcto: la revascularización prioritaria rescata intestino isquémico aún viable."},
            {"t": "Resecar 3 metros completos de intestino inmediatamente antes de intentar permeabilizar la arteria.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "Condiciona síndrome de intestino corto devastador cuando el segmento podía recuperarse."}
          ]
        },
        "n3": {
          "texto": "Tras la embolectomía reaparecen pulsos en arcadas mesentéricas y mejora casi todo el asa excepto 25 cm no viables que se resecan en bloque; el intestino remanente conserva > 2 metros de longitud.",
          "opciones": [
            {"t": "Mantener anticoagulación sistémica continua tras recuperación quirúrgica e investigar fuente embolígena cardiaca en cardiología.", "ir": "fin_ok", "ok": True, "fb": "Correcto: previene nuevos eventos embólicos sistémicos o mesentéricos."},
            {"t": "Suspender definitivamente toda anticoagulación al egreso.", "ir": "fin_mal", "ok": False, "fb": "Altísima probabilidad de nueva embolia arterial fatal."}
          ]
        },
        "fin_ok": {"texto": "Rescate intestinal exitoso conservando suficiencia digestiva. Enseñanza: sospechar isquemia mesentérica ante dolor desproporcionado en fibrilación auricular, pedir angiotomografía IV urgente sin esperar lactato alto y revascularizar antes de resecar.", "fin": True},
        "fin_mal": {"texto": "Infarto intestinal masivo o síndrome de intestino corto grave. Enseñanza: el reloj vascular corre desde la primera hora en dolor abdominal sin signos peritoneales.", "fin": True}
      }
    }
  },
  {
    "esquema": 1,
    "slug": "ulcera-peptica-perforada-peritonitis",
    "titulo": "Úlcera péptica perforada y peritonitis secundaria",
    "anio": "R2",
    "minutos": 20,
    "estado": "borrador",
    "aprobado": None,
    "guias": [
      {"nombre": "WSES Guidelines for Perforated and Bleeding Peptic Ulcer", "anio": 2020},
      {"nombre": "Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and Septic Shock", "anio": 2021}
    ],
    "resumen": {
      "intro": "La perforación de úlcera péptica genera peritonitis química inmediata que evoluciona en horas hacia peritonitis bacteriana secundaria y choque séptico. Su diagnóstico clásico integra dolor epigástrico súbito en puñalada, abdomen en madera y neumoperitoneo, y exige reanimación, supresión ácida, antibióticos tempranos y cierre quirúrgico oportuno.",
      "secciones": [
        {
          "titulo": "Presentación clínica e imagen (neumoperitoneo)",
          "puntos": [
            "Factores de riesgo principales: uso crónico o reciente de AINEs/esteroides, infección por Helicobacter pylori, tabaquismo, alcoholismo y estrés fisiológico en UCI.",
            "Inicio súbito y cronometrable de dolor epigástrico intenso que irradia a hombros (irritación frénica) o desciende por la corredera parietocólica derecha hacia fosa ilíaca derecha (simulando apendicitis: signo de Valentino).",
            "La radiografía de tórax en bipedestación muestra neumoperitoneo subdiafragmático en ~70–80 % de los casos; ante duda clínica con radiografía normal, la tomografía computada abdominal tiene sensibilidad cercana al 98 %."
          ]
        },
        {
          "titulo": "Estabilización preoperatoria y antibióticos",
          "puntos": [
            "Reanimación inmediata con cristaloides, corrección de electrolitos, descompresión gástrica con sonda nasogástrica y analgesia IV una vez tomada la decisión clínica.",
            "Inhibidor de bomba de protones IV (omeprazol o pantoprazol 80 mg IV en bolo seguido de 40 mg IV c/12 h o infusión según protocolo) y antibióticos IV de amplio espectro contra flora aerobia/anaerobia (p. ej. ceftriaxona + metronidazol o piperacilina-tazobactam; antifúngico selectivo en choque séptico o nosocomial/perforación > 24 h según WSES 2020).",
            "La puntuación de Boey (choque al ingreso, comorbilidad ASA III–IV y perforación > 24 horas) predice mortalidad postoperatoria."
          ]
        },
        {
          "titulo": "Manejo quirúrgico: cierre simple vs resección y erradicación",
          "puntos": [
            "La reparación mediante sutura simple más parche de epiplón vascularizado (parche de Graham / Cellan-Jones), por laparoscopia en pacientes estables o abierta en choque, es el estándar para > 90 % de perforaciones duodenales o gástricas benignas pequeñas (< 2 cm).",
            "Toda úlcera GÁSTRICA perforada debe biopsiarse en los bordes (o resecarse si sospecha malignidad/gran tamaño) para descartar cáncer gástrico antes de colocar el parche.",
            "En el seguimiento, es indispensable erradicar Helicobacter pylori (si positivo) y suspender AINEs para evitar reperforación; solo rara vez se realiza cirugía reductora de ácido definitiva en urgencias por disponibilidad médica eficaz de IBP."
          ]
        }
      ],
      "tabla_rapida": {
        "titulo": "Puntaje de Boey (factores pronósticos en úlcera perforada) y conducta",
        "columnas": ["Factor de riesgo (1 pt c/u)", "Interpretación", "Implicación quirúrgica"],
        "filas": [
          ["0 puntos (ninguno)", "Mortalidad baja (~1–5 %)", "Candidato ideal a cierre laparoscópico + parche de epiplón"],
          ["1–2 puntos (choque, ASA alto o > 24 h)", "Mortalidad intermedia (~10–40 %)", "Reanimación rápida + antibiótico/antifúngico selectivo + cierre seguro"],
          ["3 puntos (los 3 presentes)", "Mortalidad muy elevada (> 50 %)", "Control de sepsis prioritario, cirugía abierta rápida y manejo en UCI"]
        ]
      },
      "perlas": [
        "Siempre toma biopsia de los bordes en una úlcera GÁSTRICA perforada (no en las duodenales benignas típicas) porque hasta 10–15 % ocultan adenocarcinoma.",
        "La ausencia de neumoperitoneo en la radiografía simple ocurre en 20–30 % de perforaciones contenidas: si la clínica sugiere perforación, pide TC.",
        "En perforación duodenal con irritación química inicial, el líquido baja por la corredera derecha simulando apendicitis aguda («síndrome de Valentino»)."
      ],
      "banderas_rojas": [
        "Retraso > 24 horas desde el inicio del dolor hasta la cirugía (eleva exponencialmente el puntaje de Boey y la mortalidad).",
        "Úlcera gástrica gigante (> 2–3 cm) o bordes indurados sin biopsia ni sospecha oncológica.",
        "Fuga persistente de líquido bilioso/gástrico por drenajes posoperatorios con sepsis."
      ]
    },
    "novedades": [
      {"anio": 2020, "texto": "Las guías WSES 2020 refuerzan el cierre laparoscópico con parche de epiplón en perforaciones < 2 cm en pacientes estables y añaden recomendación selectiva de antifúngico (equinocandina o fluconazol según choque) cuando hay perforación prolongada o inmunosupresión."}
    ],
    "enlaces_assist": [
      {"etiqueta": "Abrir Cx Assist", "href": "../cx/"}
    ],
    "tarjetas": [
      {"id": "t1", "f": "Triada pronóstica de Boey en úlcera péptica perforada", "r": "1) Choque preoperatorio (PAS < 90–100 mmHg), 2) Enfermedad médica severa asociada y 3) Perforación con > 24 horas de evolución."},
      {"id": "t2", "f": "Técnica quirúrgica estándar para perforación duodenal pequeña (< 2 cm)", "r": "Rafia primaria y parche de epiplón pediculado (Cellan-Jones / Graham) más lavado peritoneal exhaustivo."},
      {"id": "t3", "f": "Requisito diagnóstico obligatorio en quirófano ante una úlcera GÁSTRICA perforada", "r": "Tomar biopsias de los bordes ulcerosos (o resección en cuña) para descartar carcinoma gástrico subyacente."},
      {"id": "t4", "f": "Sensibilidad aproximada de la radiografía de tórax de pie para detectar neumoperitoneo", "r": "70 a 80 % (cuando es negativa y hay sospecha alta, la TC abdominal alcanza ~98 %)."},
      {"id": "t5", "f": "¿Qué es el parche de Graham clásico vs Cellan-Jones?", "r": "Graham sutura epiplón libre/pediculado sobre una perforación sin necesariamente cerrar el defecto con tensión; Cellan-Jones pasa suturas cerrando el borde y fija epiplón encima."},
      {"id": "t6", "f": "Causas farmacológicas principales de úlcera perforada en el adulto", "r": "Antiinflamatorios no esteroideos (AINEs como ketorolaco, diclofenaco, ibuprofeno) y corticoesteroides sistémicos."},
      {"id": "t7", "f": "¿En qué caso podría considerarse manejo conservador no operatorio (Taylor) muy seleccionado?", "r": "Solo excepcionalmente en perforación sellada demostrada por estudio hidrosoluble sin extravasación, paciente estable sin peritonitis difusa (< 70 años) y vigilancia extrema; la cirugía sigue siendo el estándar."},
      {"id": "t8", "f": "Justificación de indicar antifúngico empírico en perforación de > 24 h con choque séptico", "r": "Candida spp. coloniza frecuentemente el tracto digestivo alto y su infección peritoneal aumenta mortalidad en pacientes críticos."},
      {"id": "t9", "f": "Signo de Valentino en exploración física", "r": "Dolor intenso en fosa ilíaca derecha secundario a descenso de líquido gástrico o duodenal perforado por la corredera parietocólica derecha."},
      {"id": "t10", "f": "Cuidado obligatorio tras egreso de úlcera duodenal perforada reparada con parche", "r": "Prueba y erradicación de Helicobacter pylori, IBP por 4–8 semanas y suspensión estricta de AINEs y tabaco."},
      {"id": "t11", "f": "Indicación de gastroscopia de control a las 6–8 semanas", "r": "Obligatoria en úlceras GÁSTRICAS perforadas para confirmar cicatrización y excluir neoplasia."},
      {"id": "t12", "f": "Proyección alternativa para detectar aire libre si el paciente no puede ponerse de pie", "r": "Radiografía abdominal en decúbito lateral izquierdo con rayo horizontal (aire entre borde hepático y pared lateral)."}
    ],
    "preguntas": [
      {
        "id": "p1",
        "caso": "Varón de 46 años consumidor crónico de ketorolaco por lumbalgia presenta dolor epigástrico súbito a las 14:00 horas que lo obliga a doblarse; llega a urgencias a las 16:00 con abdomen en madera y aire subdiafragmático bilateral en placa de tórax.",
        "pregunta": "¿Cuál es la conducta quirúrgica indicada tras estabilización rápida?",
        "opciones": [
          {"t": "Cierre primario con parche de epiplón (laparoscópico o abierto) más lavado peritoneal, SNG, IBP y antibióticos.", "ok": True, "e": "Correcto: paciente estable temprano (Boey 0) con perforación aguda clásica se beneficia ampliamente de reparación con parche de epiplón."},
          {"t": "Gastrectomía subtotal en Y de Roux de rutina sin intentar cierre simple.", "ok": False, "e": "Solo se justifica ante úlcera gigante o sospecha neoplásica irreconstructible."},
          {"t": "Observación por 48 horas con sonda nasogástrica y antibióticos antes de decidir cirugía.", "ok": False, "e": "El retraso > 24 h dispara el riesgo de sepsis y mortalidad."},
          {"t": "Endoscopia urgente para inyectar adrenalina y colocar clips térmicos.", "ok": False, "e": "La insuflación endoscópica empeora el neumoperitoneo a tensión."}
        ]
      },
      {
        "id": "p2",
        "caso": "Durante la laparoscopia por abdomen agudo perforado se identifica una perforación de 1.2 cm en la curvatura menor del antro GÁSTRICO (no duodenal).",
        "pregunta": "¿Qué paso transoperatorio nunca debe omitirse antes de sellar el defecto?",
        "opciones": [
          {"t": "Tomar biopsias múltiples de los bordes de la úlcera gástrica para descartar carcinoma.", "ok": True, "e": "Correcto: hasta 10–15 % de las úlceras gástricas perforadas son neoplásicas."},
          {"t": "Aplicar vagotomía troncular y piloroplastia automática en todos los casos.", "ok": False, "e": "En la era de IBP y erradicación de H. pylori ya no se hace de rutina en urgencias."},
          {"t": "Colocar malla de polipropileno sobre la pared gástrica.", "ok": False, "e": "Prohibido en campo contaminado y sobre víscera hueca."},
          {"t": "Dejar la sonda de Foley directamente dentro del orificio ulceroso como único método en un paciente estable.", "ok": False, "e": "La sonda en T/duodenostomía controlada se reserva para defectos duodenales gigantes irreconstructibles."}
        ]
      },
      {
        "id": "p3",
        "caso": "Mujer de 71 años ingresa con peritonitis difusa de 36 horas de evolución tras dolor epigástrico intenso, PA 80/48 mmHg y antecedente de EPOC avanzado.",
        "pregunta": "¿Cuál es su puntaje de Boey y su implicación?",
        "opciones": [
          {"t": "Boey 3 (choque + comorbilidad + > 24 h); riesgo de mortalidad muy alto que exige reanimación intensiva, antibióticos/antifúngico selectivo y cirugía rápida.", "ok": True, "e": "Correcto: suma los 3 factores de mal pronóstico."},
          {"t": "Boey 1; evolución excelente sin necesidad de terapia intensiva.", "ok": False, "e": "Presenta los tres criterios."},
          {"t": "Boey 0; puede egresarse en 24 horas.", "ok": False, "e": "Inconsistente con choque y evolución prolongada."},
          {"t": "El puntaje de Boey solo mide hemorragia digestiva alta (no perforación).", "ok": False, "e": "Para hemorragia es Blatchford/Rockall; Boey es específico de úlcera perforada."}
        ]
      },
      {
        "id": "p4",
        "caso": "Paciente en silla de ruedas que no logra mantenerse erguido acude con dolor epigástrico súbito y rigidez abdominal; no hay acceso inmediato a tomógrafo en ese turno nocturno.",
        "pregunta": "¿Qué radiografía simple sustituye eficazmente a la placa de tórax en bipedestación para buscar aire libre?",
        "opciones": [
          {"t": "Radiografía de abdomen en decúbito lateral izquierdo con rayo horizontal (buscando aire entre el hígado y pared abdominal).", "ok": True, "e": "Correcto: permite que el gas ascienda sobre la cúpula lateral del hígado sin confundirse con cámara gástrica."},
          {"t": "Radiografía en decúbito lateral derecho.", "ok": False, "e": "El aire sube hacia el estómago y bazo, confundiéndose fácilmente con aire intraluminal."},
          {"t": "Radiografía AP en decúbito supino únicamente.", "ok": False, "e": "Su sensibilidad para cantidades pequeñas de neumoperitoneo es baja."},
          {"t": "Serie esofagogastroduodenal con sulfato de bario.", "ok": False, "e": "El bario libre en peritoneo causa peritonitis química devastadora."}
        ]
      },
      {
        "id": "p5",
        "caso": "¿En qué contexto de úlcera péptica perforada las guías WSES 2020 consideran agregar un antifúngico empírico (equinocandina o fluconazol según estabilidad)?",
        "pregunta": "Seleccione la opción correcta:",
        "opciones": [
          {"t": "Paciente crítico en choque séptico, perforación prolongada (> 24 h) o inmunocompromiso donde la peritonitis por Candida agrava la mortalidad.", "ok": True, "e": "Correcto: no es necesario en el joven sano operado a las 3 horas, pero sí en casos prolongados o graves."},
          {"t": "En todos los pacientes aunque sea cirugía temprana de 2 horas.", "ok": False, "e": "No está recomendado de forma universal en bajo riesgo."},
          {"t": "Exclusivamente cuando el hemocultivo crece E. coli.", "ok": False, "e": "E. coli es bacteria, no hongo."},
          {"t": "Solo en niños menores de 5 años.", "ok": False, "e": "Aplica en adultos graves/inmunocomprometidos."}
        ]
      },
      {
        "id": "p6",
        "caso": "Joven de 27 años operado exitosamente de úlcera duodenal perforada por parche de Graham, quien niega ingesta de AINEs.",
        "pregunta": "¿Cuál es la medida clave antes o después del egreso para prevenir una nueva perforación?",
        "opciones": [
          {"t": "Confirmar presencia y dar esquema de erradicación completo de Helicobacter pylori junto con prueba de curación.", "ok": True, "e": "Correcto: H. pylori explica la mayoría de úlceras duodenales sin exposición a AINEs."},
          {"t": "Indicar paracetamol + ketorolaco por 30 días.", "ok": False, "e": "Los AINEs precipitan recurrencia o hemorragia."},
          {"t": "Suspender IBP en el día 2 posoperatorio para siempre.", "ok": False, "e": "Debe recibir IBP 4–8 semanas para cicatrización mucosa."},
          {"t": "Colocar sonda nasogástrica permanente por 3 meses.", "ok": False, "e": "No tiene justificación."}
        ]
      },
      {
        "id": "p7",
        "caso": "Paciente acude con dolor agudo que comenzó en epigastrio y migró a fosa ilíaca derecha (con defensa en CID), simulando apendicitis.",
        "pregunta": "¿Cómo suele diferenciar la anamnesis temprana una úlcera duodenal perforada frente a una apendicitis clásica?",
        "opciones": [
          {"t": "Inicio brusco y exacto («como puñalada») seguido rápidamente de irritación peritoneal severa por el ácido derramado por la corredera derecha.", "ok": True, "e": "Correcto: la apendicitis suele progresar gradualmente en 12–24 h con anorexia previa."},
          {"t": "La apendicitis siempre causa neumoperitoneo masivo subdiafragmático.", "ok": False, "e": "La apendicitis perforada rara vez (< 2–5 %) produce aire libre franco en placa de tórax."},
          {"t": "La úlcera perforada cursa sin dolor epigástrico.", "ok": False, "e": "Suele iniciar intensamente en epigastrio."},
          {"t": "En úlcera perforada la amilasa siempre es 10 veces mayor.", "ok": False, "e": "Puede elevarse levemente (< 3×), no es exclusivo ni diagnóstico."}
        ]
      },
      {
        "id": "p8",
        "caso": "¿Qué contraindicación obliga a descartar contraste baritado cuando se evalúa fuga del tracto digestivo alto en sospecha de perforación?",
        "pregunta": "Seleccione la respuesta correcta:",
        "opciones": [
          {"t": "El bario extravasado a cavidad peritoneal provoca peritonitis granulomatosa grave; si se usa estudio contrastado oral debe ser hidrosoluble.", "ok": True, "e": "Correcto: el medio hidrosoluble se reabsorbe y no daña el peritoneo si fuga."},
          {"t": "El bario no es radiopaco.", "ok": False, "e": "Sí es muy radiopaco."},
          {"t": "El bario causa parálisis inmediata del nervio frénico.", "ok": False, "e": "No es su mecanismo de daño."},
          {"t": "El bario cuesta más que el contraste intravenoso.", "ok": False, "e": "No es la razón clínica."}
        ]
      }
    ],
    "caso": {
      "titulo": "Abdomen en madera de inicio súbito",
      "inicio": "n1",
      "nodos": {
        "n1": {
          "texto": "Hombre de 54 años con antecedente de gonalgia tratado con diclofenaco e ibuprofeno diarios las últimas 3 semanas llega a urgencias por dolor epigástrico en puñalada iniciado hace 5 horas, ahora generalizado. PA 102/64 mmHg, FC 112 lpm, T 37.9 °C, abdomen rígido («en madera») con ausencia de ruidos peristálticos. La radiografía de tórax muestra clara media luna de aire bajo el hemidiafragma derecho.",
          "opciones": [
            {"t": "Ayuno, sonda nasogástrica, hidratación IV isotónica, omeprazol IV, ceftriaxona + metronidazol IV (ajustados si disfunción renal) y pasar a quirófano de urgencia para cierre quirúrgico.", "ir": "n2", "ok": True, "fb": "Correcto: diagnóstico confirmado (Boey 0–1 temprano) con reanimación, supresión ácida, antibióticos y control quirúrgico sin demora."},
            {"t": "Administrar contraste oral baritado para confirmar por fluoroscopia antes de llamar al cirujano.", "ir": "e1", "ok": False, "error_critico": True, "fb": "Error crítico: con neumoperitoneo franco en placa y abdomen en madera, dar bario causa peritonitis química grave y retrasa cirugía."}
          ]
        },
        "e1": {
          "texto": "Antes de administrar el bario, el equipo nota el neumoperitoneo y suspende el trago; sin embargo pasaron 2 horas y el paciente desarrolla taquicardia de 128 lpm e hipotensión de 88/54 mmHg.",
          "opciones": [
            {"t": "Corregir de inmediato: pasar líquidos IV, SNG, IBP IV, antibióticos amplios y subir de inmediato a quirófano sin más estudios de imagen.", "ir": "n2", "ok": False, "fb": "Lleva finalmente a cirugía, aunque la demora generó mayor respuesta inflamatoria."},
            {"t": "Dar trago de contraste baritado de todos modos para saber si es gástrica o duodenal.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "Provoca peritonitis química severa sobre la bacteriana."}
          ]
        },
        "n2": {
          "texto": "En la laparoscopia exploradora se aspira abundante líquido bilioso turbio y se identifica una perforación de 8 mm en la pared anterior del antro GÁSTRICO con bordes edematosos.",
          "opciones": [
            {"t": "Tomar biopsias de los bordes de la úlcera gástrica, realizar rafia primaria más parche pediculado de epiplón (Cellan-Jones / Graham) y lavar abundantemente la cavidad peritoneal.", "ir": "n3", "ok": True, "fb": "Correcto: nunca olvidar biopsia en úlcera gástrica antes de sellar con epiplón."},
            {"t": "Cerrar rápidamente sin biopsias ni lavado porque ya hay epiplón encima.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "Puede dejar sin diagnóstico un cáncer gástrico perforado o abscesos residuales por lavado insuficiente."}
          ]
        },
        "n3": {
          "texto": "La biopsia reporta úlcera benigna con H. pylori positivo. Al día 5 posoperatorio tolera líquidos sin fiebre ni fugas.",
          "opciones": [
            {"t": "Egresar con inhibidor de bomba de protones, esquema de erradicación de Helicobacter pylori, suspensión definitiva de AINEs y endoscopia de control a las 6–8 semanas.", "ir": "fin_ok", "ok": True, "fb": "Correcto: completa el tratamiento etiológico y vigila cicatrización gástrica."},
            {"t": "Reanudar ibuprofeno oral para controlar dolor de la herida quirúrgica.", "ir": "fin_mal", "ok": False, "fb": "Alto riesgo de sangrado o reperforación temprana."}
          ]
        },
        "fin_ok": {"texto": "Recuperación completa sin fístula ni secuelas infecciosas. Enseñanza: ante abdomen en madera y neumoperitoneo actuar temprano con SNG, IBP, antibióticos, cierre con parche de epiplón, biopsia si es gástrica y erradicación de H. pylori.", "fin": True},
        "fin_mal": {"texto": "Peritonitis química o séptica grave o neoplasia no diagnosticada. Enseñanza: nunca usar bario ante sospecha de perforación ni omitir biopsias en úlcera gástrica.", "fin": True}
      }
    }
  }
]
