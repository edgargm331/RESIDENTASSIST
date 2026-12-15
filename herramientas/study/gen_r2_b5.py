"""Generador de TyO R2 Bloque 5: Infecciones Osteoarticulares Complejas y Complicaciones de Fracturas.
Produce apps/study/galeria/tyo-r2-b5.json, 6 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en tyo.json (>=1,850 palabras/tema en un solo paso).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from r2_helpers import card, fig_png, fig_svg, preg, save_r2_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "r2-comp-cierny-mader",
        "Osteomielitis crónica: clasificación de Cierny-Mader y 5 pilares",
        "Estadio anatómico (I-IV) x Huésped fisiológico (A, Bs, Bl, C) · Desbridamiento radical",
        [
            ("Estadios I y II", "I: Medular (hematógena/clavo) · II: Superficial (cortical expuesta)", "Estadio I se trata con fresado intramedular + lavado + clavo/perlas con antibiótico. Estadio II requiere decorticación superficial y cobertura sana de partes blandas."),
            ("Estadios III y IV", "III: Localizada (estable tras resecar) · IV: Difusa (inestable/segmentaria)", "Estadio III permite saucerización sin perder estabilidad. Estadio IV exige resección segmentaria + estabilización (fijador externo o clavo recubierto) + reconstrucción (Masquelet o transporte óseo)."),
            ("Huésped (A, B, C)", "A: Normal · Bs: Sistémico · Bl: Local · C: Cirugía peor que la enfermedad", "Optimizar siempre Bs (diabetes, tabaco, desnutrición, inmunosupresión) y Bl (isquemia vascular, linfedema, cicatriz) ANTES de operar; en huésped C dar manejo supresivo o amputación."),
            ("5 Pilares Quirúrgicos", "Desbridamiento ('signo del pimentón') · 5 cultivos · Espacio muerto · Estabilidad · Cobertura", "Muestras profundas óseas tras >=2 semanas sin antibiótico si estable (nunca hisopo superficial). Biopsiar siempre fístulas crónicas >10-20 años para descartar úlcera de Marjolin."),
        ],
        nota="El antibiótico solo NUNCA cura un secuestro óseo avascular: la base de la curación es el desbridamiento oncológico.",
    )
    write_clinical_svg(
        "r2-comp-fri-algoritmo",
        "Infección Relacionada a Fractura (FRI): criterios AO/EBJIS y DAIR",
        "Criterios confirmatorios vs sugestivos · Maduración del biofilm · Retención vs retiro del implante",
        [
            ("Confirmatorios (1 basta)", "Fístula/dehiscencia a hueso-implante · Pus · >=2 cultivos iguales · >=5 PMN/campo", "Un solo criterio confirmatorio establece el diagnóstico definitivo de FRI. Los criterios sugestivos (eritema, PCR/VSG alta, aflojamiento, 1 cultivo) obligan a investigar en quirófano."),
            ("Biología del Biofilm", "Adhesión inicial -> Maduración del glucocálix (2-3 semanas) -> Resistencia x1000", "Antes de 3 semanas el biofilm es inmaduro y vulnerable a desbridamiento + rifampicina (en estafilococos). En infecciones tardías (>10 semanas) el biofilm maduro impide curar sin retirar el metal."),
            ("DAIR (Retener Implante)", "Implante estable + partes blandas sanas + germen sensible + fractura en consolidación", "Desbridamiento exhaustivo, lavado, 5 muestras profundas, retención del implante estable y antibiótico dirigido (rifampicina SIEMPRE combinada y solo con herida seca) hasta lograr consolidación."),
            ("Retiro / 2 Tiempos", "Implante flojo, biofilm crónico, mala cobertura o germen difícil de tratar", "Retirar todo implante, desbridar, fijar externamente o con clavo recubierto con antibiótico, rellenar defecto con cemento (Masquelet) y reconstruir en segundo tiempo tras erradicar infección."),
        ],
        nota="Nunca inicies rifampicina en monoterapia ni con herida drenando: genera resistencia rápida en días.",
    )
    write_clinical_svg(
        "r2-comp-pseudoartrosis",
        "Pseudoartrosis: clasificación de Weber-Cech y Concepto del Diamante",
        "Biología frente a estabilidad mecánica · Descarte obligado de pseudoartrosis séptica",
        [
            ("Hipertrófica ('Pata de Elefante')", "Biología VIVA + INESTABILIDAD mecánica excesiva", "Callo abundante que no logra puentear por micromovimiento excesivo. Tratamiento: ESTABILIDAD rígida (re-enclavado fresado mayor diámetro o placa de compresión). NO necesita injerto óseo."),
            ("Oligotrófica", "Biología conservada + falta de contacto o distracción entre fragmentos", "Escaso callo con extremos viables pero separados o mal reducidos. Tratamiento: corregir reducción, lograr contacto/compresión estable y considerar injerto local."),
            ("Atrófica ('Punta de Lápiz')", "Extremos avasculares/biología MUERTA + osteopenia", "Requiere doble acción: ESTÍMULO BIOLÓGICO (decorticación, autoinjerto de cresta ilíaca o RIA, técnica de Masquelet) MÁS estabilidad mecánica rígida."),
            ("Concepto del Diamante", "Células osteogénicas + Matriz osteoconductora + Factores osteoinductores + Estabilidad (+ Vascularidad)", "Antes de tratar cualquier pseudoartrosis atrófica o inesperada, descarta SIEMPRE pseudoartrosis SÉPTICA oculta (PCR, VSG y 5 cultivos profundos intraoperatorios)."),
        ],
        nota="Hipertrófica = falta mecánica (fijar sin injerto). Atrófica = falta biología + mecánica (injerto + fijación rígida).",
    )
    write_clinical_svg(
        "r2-comp-cora-discrepancia",
        "Consolidación viciosa (Paley/CORA) y discrepancia de longitud (LLD)",
        "Análisis del eje mecánico · Regla del CORA · Escalera terapéutica <2 cm / 2-5 cm / >5 cm",
        [
            ("Principios de Paley", "Eje mecánico (MAD ~8 mm medial) · mLDFA 87° · mMPTA 87° · CORA", "El CORA es la intersección del eje proximal y distal. Una osteotomía centrada EN el CORA corrige angulación pura sin traslación; si se hace LEJOS del CORA requiere traslación compensatoria."),
            ("Corrección Aguda vs Gradual", "Cuña abierta/cerrada vs fijador circular hexápodo (distracción osteogénica)", "Deformidades leves-moderadas en un plano: osteotomía aguda + placa/clavo. Deformidades severas (>20-30°), multiplanares, con acortamiento o riesgo neurovascular (peroneo): corrección gradual."),
            ("Escalera de LLD", "<2 cm: plantilla/observar · 2-5 cm: epifisiodesis · >5 cm: alargamiento óseo", "En niños en crecimiento (2-5 cm proyectados): epifisiodesis contralateral. En >5 cm proyectados (o adultos sintomáticos >2-3 cm): alargamiento con clavo magnético (PRECICE) o fijador externo."),
            ("Ley de Ilizarov", "Corticotomía de baja energía · Latencia 5-7 d · Distracción 1 mm/día (4 x 0.25 mm)", "El periodo de consolidación dura aprox. el doble de la fase de distracción (índice ~30-45 días/cm). Vigilar contractura articular, subluxación y neuropraxia durante el alargamiento."),
        ],
        nota="La medición clínica más funcional de la discrepancia de longitud se hace colocando bloques bajo el pie corto hasta nivelar crestas.",
    )
    write_clinical_svg(
        "r2-comp-sdrc-oh",
        "SDRC (Criterios de Budapest) y Osificación Heterotópica (Brooker)",
        "Prevención con vitamina C · Manejo multidisciplinario sin cirugía · Profilaxis de OH",
        [
            ("SDRC I vs II", "Tipo I (90% sin lesión nerviosa mayor) · Tipo II (causalgia con lesión nerviosa)", "Clásico tras fractura de radio distal o yeso apretado. Dolor desproporcionado + alodinia, cambios vasomotores (calor/frío), sudomotores (edema) y tróficos (piel brillante, osteopenia de Sudeck)."),
            ("Criterios de Budapest", ">=1 síntoma en 3/4 categorías + >=1 signo en 2/4 categorías sin otra causa", "Prevención: vitamina C 500-1000 mg/día x 50 días tras radio distal y evitar yesos apretados. Manejo: fisioterapia suave/terapia en espejo, gabapentinoides, esteroide corto y EVITAR cirugía en brote activo."),
            ("Osificación Heterotópica", "Hueso lamelar maduro en tejidos blandos (Brooker I-IV en cadera; Hastings en codo)", "Alto riesgo: trauma craneoencefálico/medular, quemaduras, fracturas acetabulares (Kocher-Langenbeck), luxofracturas de codo y amputaciones por explosión."),
            ("Profilaxis y Resección OH", "Indometacina 75 mg/día x 3-6 sem O radioterapia dosis única 700-800 cGy (<72 h)", "Precaución: indometacina aumenta riesgo de pseudoartrosis en huesos largos. Resecar OH solo cuando madura (4-6 m en codo traumático; 6-12 m en neurogénica) + profilaxis postop para evitar recidiva."),
        ],
        nota="Operar un miembro en fase aguda inflamatoria de SDRC dispara el dolor y destruye la función.",
    )
    write_clinical_svg(
        "r2-comp-masquelet",
        "Reconstrucción de defectos óseos segmentarios: Masquelet vs Transporte",
        "Técnica de membrana inducida en dos tiempos · Transporte óseo de Ilizarov",
        [
            ("Tiempo 1 (Masquelet)", "Desbridamiento radical + fijación estable + espaciador de cemento PMMA con antibiótico", "El cemento ocupa exactamente el defecto óseo (solapando ligeramente los extremos corticales) y estimula durante 6-8 semanas la formación de una pseudosinovial vascularizada rica en VEGF y BMP-2."),
            ("Tiempo 2 (6-8 semanas)", "Incisión longitudinal cuidadosa de la membrana + retiro del cemento + injerto autólogo", "Se rellena la cavidad con autoinjerto esponjoso (cresta ilíaca o RIA de fémur, hasta 30% sustituto óseo), se cierra herméticamente la membrana inducida y se asegura fijación definitiva."),
            ("Transporte Óseo", "Corticotomía metafisaria + traslado de segmento óseo a 1 mm/día hasta 'docking site'", "Ideal en defectos masivos de tibia (>5-8 cm) con compromiso cutáneo o infección crónica previa; suele requerir autoinjerto en el sitio de atraque ('docking site') para consolidar."),
            ("Peroné Vascularizado", "Colgajo libre microquirúrgico de peroné para defectos >6-10 cm", "Aporta hueso vivo cortical inmediato ideal en defectos masivos de miembro superior (antebrazo/húmero) o tras resecciones tumorales/infecciosas extensas con mala vascularidad local."),
        ],
        nota="Tanto en Masquelet como en transporte óseo, la erradicación previa de la infección es condición innegociable.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Osteomielitis crónica y clasificación de Cierny-Mader
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-comp-osteomielitis-cierny",
            "titulo": "Osteomielitis crónica y clasificación de Cierny-Mader",
            "anio": "R2",
            "bloque": 5,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Cierny-Mader, desbridamiento oncológico y manejo del espacio muerto",
            "minutos": 18,
            "preguntaInicial": "Un paciente diabético fumador llega con una fístula tibial que drena desde hace 18 años tras una fractura expuesta, con secuestro óseo en la TC: ¿por qué los antibióticos solos jamás lo curarán y qué lesión maligna debes descartar obligatoriamente?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "intro": "La osteomielitis crónica es una de las batallas más exigentes de la ortopedia reconstructiva: combina hueso muerto avascular (secuestro) recubierto de biopelícula bacteriana, déficit de partes blandas y un huésped frecuentemente comprometido. Dominar la clasificación de Cierny-Mader y los cinco pilares quirúrgicos convierte una infección 'incurable' en un proceso tratable con lógica casi oncológica.",
                "secciones": [
                    {
                        "titulo": "Fisiopatología de la osteomielitis crónica: secuestro, involucro, cloaca y úlcera de Marjolin",
                        "rotulos": [
                            "Definición anatomopatológica: hueso necrótico avascular y biopelícula",
                            "Secuestro, involucro, cloaca y absceso subagudo de Brodie",
                            "Úlcera de Marjolin: carcinoma epidermoide en fístulas crónicas",
                        ],
                        "puntos": [
                            "A diferencia de la osteomielitis hematógena aguda infantil (que a menudo se cura solo con antibiótico IV precoz antes de necrosar el hueso), la osteomielitis crónica se define por la presencia de HUESO NECRÓTICO AVASCULAR colonizado por bacterias organizadas en biopelícula (biofilm) —principalmente Staphylococcus aureus (incluido SARM), bacilos gramnegativos y flora polimicrobiana en infecciones postraumáticas—. Debido a que el hueso muerto carece de circulación sanguínea y la biopelícula confiere resistencia fenotípica hasta mil veces mayor frente a los antimicrobianos, los antibióticos por sí solos jamás penetran ni erradican la infección.",
                            "La anatomía patológica genera cuatro hallazgos radiográficos y quirúrgicos clásicos: el SECUESTRO (fragmento de hueso cortical necrótico desvascularizado que aparece hiperdenso y separado del hueso vivo por un halo radiolúcido), el INVOLUCRO (manguito reactivo de hueso nuevo formado por el periostio vivo alrededor del hueso infectado), la CLOACA (orificio cortical a través del cual el pus escapa desde la médula hacia un trayecto fistuloso cutáneo) y el absceso de Brodie (osteomielitis subaguda/crónica focal localizada típicamente en la metáfisis tibial como una cavidad lítica bien delimitada con borde esclerótico que imita un osteoma osteoide o tumor).",
                            "En toda fístula osteomielítica que ha drenado durante más de diez a veinte años, inspecciona y BIOPSIA sistemáticamente los bordes del trayecto fistuloso al desbridar: entre el 0.5% y 2% de las osteomielitis crónicas de larga evolución sufren degeneración maligna hacia carcinoma epidermoide agresivo (úlcera de Marjolin), manifestado por aumento súbito del drenaje fétido, sangrado fácil, masa exofítica o destrucción ósea rápida, cuyo tratamiento cambia drásticamente hacia resección oncológica amplia o amputación.",
                        ],
                        "figura": fig_png("infec-nb3-osteomielitis", "Arquitectura patológica de la osteomielitis crónica: secuestro avascular, involucro perióstico y trayecto fistuloso."),
                    },
                    {
                        "titulo": "Clasificación de Cierny-Mader: anatomía de la lesión por fisiología del huésped",
                        "rotulos": [
                            "Los cuatro estadios anatómicos (I Medular, II Superficial, III Localizada, IV Difusa)",
                            "Categorización fisiológica del huésped (A, Bs, Bl, Bsl y C)",
                            "Impacto directo de Cierny-Mader en la decisión entre reconstrucción y supresión",
                        ],
                        "puntos": [
                            "La clasificación de Cierny-Mader es el estándar mundial porque combina DOS variables inseparables: la extensión anatómica de la infección ósea (estadios I a IV) y la capacidad biológica de defensa y cicatrización del paciente (clases A, B y C). Los cuatro estadios anatómicos dictan la táctica mecánica: Estadio I (Medular: infección confinada al canal endóstico, clásica tras clavo intramedular o hematógena; el hueso conserva estabilidad completa); Estadio II (Superficial: necrosis limitada a la cortical externa expuesta por defecto de partes blandas); Estadio III (Localizada: secuestro bien delimitado cortical y medular que puede resecarse completamente mediante saucerización SIN comprometer la estabilidad estructural del hueso); y Estadio IV (Difusa: infección circunferencial de todo el espesor óseo o pseudoartrosis infectada que resulta mecánicamente INESTABLE antes o después del desbridamiento y requiere fijación más reconstrucción segmentaria).",
                            "El estado fisiológico del huésped se clasifica en: Huésped A (paciente sano con respuesta inmune y vascularidad locales normales); Huésped B (paciente comprometido por factores sistémicos —Bs: diabetes mal controlada, desnutrición con albúmina <3.5 g/dL, tabaquismo activo, insuficiencia renal/hepática, inmunosupresión—, factores locales —Bl: insuficiencia arterial, linfedema crónico, fibrosis por radioterapia o cicatrices extensas—, o ambos —Bsl—); y Huésped C (paciente tan gravemente deteriorado que la morbilidad de una cirugía curativa radical supera el daño de la propia infección).",
                            "El principio maestro de Cierny-Mader es optimizar agresivamente al huésped B ANTES de entrar al quirófano (suspender tabaco al menos 4–6 semanas, llevar HbA1c <7.5–8%, corregir anemia/albúmina y revascularizar isquemia periférica con cirugía vascular) para convertirlo en un candidato más seguro, y aceptar con juicio clínico maduro que en un huésped C la mejor opción puede ser manejo antibiótico supresivo paliativo o una amputación funcional temprana.",
                        ],
                        "figura": fig_svg("r2-comp-cierny-mader", "Matriz de Cierny-Mader (estadios I–IV y huéspedes A–C) junto con los cinco pilares quirúrgicos de erradicación."),
                    },
                    {
                        "titulo": "Diagnóstico por imagen, toma correcta de cultivos y ventana sin antibióticos",
                        "rotulos": [
                            "Valor complementario de radiografía, RM (edema/absceso) y TC (secuestro)",
                            "Regla de las 5 muestras profundas y prohibición de hisopos superficiales",
                            "Cuándo suspender antibióticos 2 semanas antes de biopsiar",
                        ],
                        "puntos": [
                            "La planificación preoperatoria combina tres modalidades de imagen con fortalezas distintas: las radiografías simples muestran osteólisis, esclerosis, involucro y estabilidad de implantes previos; la tomografía computarizada (TC) es el mejor estudio para delimitar con nitidez quirúrgica los secuestros corticales, las cloacas y el grado de integridad estructural; y la resonancia magnética (RM con contraste) tiene la mayor sensibilidad (>90%) para mapear la extensión intramedular real de la infección y los abscesos de partes blandas (aunque tiende a sobreestimar ligeramente por edema reactivo). En pacientes con material metálico extenso donde la RM sufre artefacto, el PET-TC con 18F-FDG o gammagrafía con leucocitos marcados ofrecen altísima precisión.",
                            "Una regla microbiológica inviolable para todo R2: NUNCA bases un esquema antibiótico de seis semanas en un hisopo superficial tomado de la boca de una fístula cutánea, porque su concordancia con el patógeno óseo profundo es inferior al 30% (aisla contaminantes cutáneos y pierde anaerobios o gramnegativos profundos). En quirófano, antes de administrar la profilaxis (o tras suspender antibióticos empíricos al menos 14 días si el paciente está estable sin sepsis sistémica), toma un mínimo de CINCO muestras separadas de tejido profundo y hueso interfacial utilizando instrumentos estériles distintos para cada muestra, enviándolas a cultivo aerobio, anaerobio (prolongado 14 días para gérmenes lentos como Cutibacterium) e histopatología.",
                            "Solo cuando el paciente presenta sepsis sistémica, celulitis rápida o inestabilidad hemodinámica se inician antibióticos IV empíricos de inmediato tras hemocultivos sin esperar la ventana de dos semanas.",
                        ],
                        "figura": fig_svg("r2-comp-cierny-mader", "Protocolo de muestreo profundo y planificación quirúrgica por estadio anatómico en osteomielitis crónica."),
                        "ejercicio": {
                            "pregunta": "En la consulta externa, un paciente estable sin fiebre con osteomielitis crónica tibial estadio III te trae un cultivo tomado con hisopo del orificio de su fístula que reporta Staphylococcus epidermidis y Corynebacterium. ¿Inicias vancomicina IV 6 semanas con ese resultado?",
                            "respuesta": "NO: los hisopos superficiales de fístulas reflejan colonización cutánea y no el patógeno óseo profundo. Debes suspender antibióticos >=2 semanas y obtener 5 muestras óseas/profundas separadas en quirófano durante el desbridamiento.",
                        },
                    },
                    {
                        "titulo": "Los cinco pilares del tratamiento quirúrgico: desbridamiento oncológico y espacio muerto",
                        "rotulos": [
                            "Desbridamiento radical hasta hueso sangrante ('signo del pimentón')",
                            "Manejo del espacio muerto: perlas PMMA, sulfato cálcico y cemento local",
                            "Antibióticos termoestables compatibles con cemento acrílico",
                        ],
                        "puntos": [
                            "El éxito en osteomielitis crónica descansa sobre cinco pilares ejecutados en orden estricto: 1) desbridamiento radical con mentalidad oncológica, 2) muestreo microbiológico profundo adecuado, 3) obliteración del espacio muerto, 4) estabilidad mecánica absoluta y 5) cobertura vascularizada de partes blandas (más antibiótico dirigido). Durante el desbridamiento se reseca TODO tejido fibroso avascular, trayectos fistulosos, material extraño y hueso necrótico hasta alcanzar hueso cortical y esponjoso uniformemente viable con sangrado puntiforme capilar conocido como el 'signo del pimentón' ('paprika sign', evaluado soltando el torniquete si se utilizó).",
                            "En el estadio I (medular) el fresado intramedular progresivo con irrigación-aspiración (sistema RIA, Reamer-Irrigator-Aspirator) limpia todo el canal endóstico reduciendo la presión intramedular y la necrosis térmica, seguido de inserción de una varilla o clavo recubierto de cemento con antibiótico. En los estadios III y IV, el hueco vacío resultante del desbridamiento (espacio muerto) se llenará de hematoma inerte y se reinfectará rápidamente si no se oblitera: para ello se utilizan espaciadores o perlas de polimetilmetacrilato (PMMA) cargadas con antibiótico (no biodegradables, liberan concentraciones locales 100 veces superiores a la CMI sistémica sin toxicidad renal mayor y se retiran a las 4–8 semanas) o gránulos biodegradables de sulfato cálcico (que se reabsorben sin requerir segunda cirugía, aunque vigila el drenaje seroso estéril transitorio).",
                            "Recuerda qué antibióticos pueden mezclarse con PMMA sin inactivarse por la reacción exotérmica de polimerización: deben ser en polvo, hidrosolubles y TERMOESTABLES —los clásicos son vancomicina (2–4 g por cada bolsa de 40 g de cemento), tobramicina (2.4–3.6 g) y gentamicina (evitando rifampicina porque inhibe la polimerización del cemento dejándolo blando y pastoso)—.",
                        ],
                        "figura": fig_png("asepsia-nb3-campo-esteril", "Rigor de desbridamiento radical, cambio de instrumental limpio y obliteración del espacio muerto en cirugía de infección ósea."),
                    },
                    {
                        "titulo": "Reconstrucción de defectos óseos segmentarios: Masquelet, transporte óseo y peroné libre",
                        "rotulos": [
                            "Técnica de membrana inducida de Masquelet en dos tiempos",
                            "Transporte óseo por distracción osteogénica (Ilizarov / hexápodo)",
                            "Injerto de peroné vascularizado y cobertura ortoplástica con colgajos",
                        ],
                        "puntos": [
                            "Cuando el desbridamiento de una osteomielitis estadio IV deja un defecto óseo segmentario (frecuentemente de 3 a 15 cm en tibia o fémur), dispones de tres grandes técnicas reconstructivas modernas. La técnica de Masquelet (membrana inducida) es sumamente versátil y reproducible: en el primer tiempo, tras el desbridamiento radical y estabilización (fijador externo o clavo/placa), se coloca un cilindro de cemento PMMA con antibiótico rellenando exactamente el defecto y abrazando ligeramente los extremos óseos; durante 6 a 8 semanas el organismo encapsula el cemento con una pseudosinovial gruesa hipervascularizada rica en factores de crecimiento (VEGF, TGF-beta, BMP-2). En el segundo tiempo (una vez normalizados PCR/VSG y heridas sanas) se incide longitudinalmente la membrana sin destruirla, se extrae el cemento, se rellena todo el cilindro con autoinjerto esponjoso abundante (obtenido por RIA del fémur o cresta ilíaca, combinable hasta 30% con sustituto óseo), se sutura la membrana y se logra fijación definitiva.",
                            "El transporte óseo mediante fijación externa circular (Ilizarov o hexápodo) o clavo de transporte interno realiza una corticotomía metafisaria lejos del foco infectado y traslada un segmento sano a razón de 1 mm/día hasta cruzar el defecto y tocar el extremo opuesto ('docking site', donde habitualmente se añade autoinjerto local para asegurar unión). Es ideal en defectos tibiales masivos con mala piel donde se desea corregir simultáneamente discrepancia de longitud y deformidad angular.",
                            "Por último, el colgajo libre microquirúrgico de peroné vascularizado aporta hueso cortical vivo inmediato (excelente en defectos >6–10 cm de miembro superior o lechos irradiados). Sea cual sea la técnica ósea, NINGUNA reconstrucción sobrevive sin cobertura vascularizada sana: el trabajo ortoplástico conjunto (colgajo rotacional de gastrocnemio para tercio proximal de tibia, sóleo para tercio medio y colgajo libre anterolateral de muslo o dorsal ancho para tercio distal/tobillo) aporta oxígeno, macrófagos y antibióticos directamente al lecho óseo.",
                        ],
                        "figura": fig_svg("r2-comp-masquelet", "Estrategias reconstructivas de defectos segmentarios tras osteomielitis estadio IV: Masquelet, transporte óseo y peroné vascularizado."),
                    },
                    {
                        "titulo": "Terapia antimicrobiana moderna: estudio OVIVA y duración del tratamiento",
                        "rotulos": [
                            "Duración clásica de 4 a 6 semanas tras desbridamiento radical",
                            "Impacto del ensayo clínico OVIVA (cambio temprano a antibiótico oral de alta biodisponibilidad)",
                            "Seguimiento clínico, PCR seriada y cuándo elegir amputación funcional",
                        ],
                        "puntos": [
                            "Una vez obtenido el antibiograma definitivo de las cinco muestras profundas, el tratamiento antibiótico dirigido se coordina con infectología durante cuatro a seis semanas (el tiempo requerido para la revascularización del hueso desbridado). Históricamente se imponían seis semanas completas de antibióticos intravenosos por catéter PICC con alta tasa de trombosis, infecciones de catéter y costos elevados.",
                            "El histórico ensayo clínico aleatorizado OVIVA (publicado en NEJM en 2019 con más de mil pacientes con infecciones óseas y articulares) cambió el paradigma mundial al demostrar que, tras un desbridamiento quirúrgico adecuado y los primeros 7 días de antibiótico IV, el cambio temprano a antibióticos ORALES de excelente biodisponibilidad y penetración ósea (como fluoroquinolonas, linezolid, clindamicina, trimetoprim-sulfametoxazol, doxiciclina y rifampicina combinada según susceptibilidad) es NO INFERIOR a seis semanas intravenosas, con menos complicaciones de catéter y menor estancia hospitalaria.",
                            "Recuerda finalmente que el salvamento de la extremidad a toda costa no siempre es victoria: en pacientes huésped C, con pérdida neurovascular plantar completa, defectos masivos irreconstructibles tras múltiples fracasos o incapacidad de tolerar 12–18 meses de reconstrucción, una amputación transtibial bien ejecutada y protetizada puede devolver al paciente a una vida activa e indolora mucho más rápido que años de cirugías fallidas.",
                        ],
                        "figura": fig_png("bioetica-nb3-piramide-mbe", "Medicina basada en evidencia aplicada a infección ósea crónica: ensayo OVIVA y toma de decisiones compartida en salvamento frente a amputación."),
                    },
                    {
                        "titulo": "Checklist de quirófano del R2 en cirugía de osteomielitis crónica",
                        "rotulos": [
                            "Preparación preoperatoria: mapeo TC/RM, optimización huésped B e infectología",
                            "Reglas de oro intraoperatorias: azul de metileno, instrumentos limpios y paprika sign",
                            "Vigilancia postoperatoria de recaídas y adherencia",
                        ],
                        "puntos": [
                            "Antes de entrar a sala por osteomielitis crónica confirma cuatro pasos: 1) ventana libre de antibióticos de >=2 semanas si el paciente está estable; 2) optimización nutricional/glucémica y cese de tabaco; 3) reserva de cemento PMMA, antibióticos en polvo termoestables (vancomicina + tobramicina/gentamicina) y fijador externo/RIA; y 4) coordinación previa con cirugía plástica si el defecto cutáneo impedirá cierre sin tensión.",
                            "En quirófano, inyectar suavemente azul de metileno en el trayecto fistuloso ayuda a resecar todo el epitelio del seno sin dejar bolsas ocultas; toma tus cinco cultivos profundos antes de abrir el antibiótico IV; reseca hasta obtener sangrado cortical homogéneo ('signo del pimentón'); y cambia guantes, batas, campos e instrumental ('setup limpio') antes de colocar cualquier implante definitivo o injerto óseo.",
                            "Da seguimiento mínimo de dos años con PCR/VSG periódicas y radiografías de consolidación, recordando al paciente que la osteomielitis crónica habla de 'remisión' más que de 'curación absoluta', por lo que mantener su diabetes controlada y no fumar protege permanentemente la reconstrucción.",
                        ],
                        "figura": fig_png("asepsia-nb3-vestido-quirurgico", "Cambio estéril de campo, guantes e instrumental tras la fase séptica de desbridamiento."),
                    },
                ],
                "guias": [
                    {"nombre": "Cierny G, Mader JT, Penninck JJ — A Clinical Staging System for Adult Osteomyelitis (CORR)", "anio": 2003, "url": "https://pubmed.ncbi.nlm.nih.gov/12966271/"},
                    {"nombre": "Li HK et al. — Oral versus Intravenous Antibiotics for Bone and Joint Infection (OVIVA Trial, NEJM)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/30699315/"},
                    {"nombre": "PMC — Masquelet Induced Membrane Technique for Segmental Bone Defects", "anio": 2020, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7285595/"},
                ],
            },
            "tarjetas": [
                card(1, "¿Qué son el secuestro, el involucro y la cloaca en la osteomielitis crónica?", "Secuestro: hueso cortical muerto avascular; Involucro: hueso nuevo perióstico reactivo alrededor; Cloaca: orificio cortical por donde drena el pus hacia la fístula."),
                card(2, "¿Qué es la úlcera de Marjolin y qué gesto quirúrgico obliga a descartarla en osteomielitis crónica?", "Degeneración maligna a carcinoma epidermoide (0.5–2%) en trayectos fistulosos crónicos >10–20 años; obliga a biopsiar siempre los bordes de la fístula."),
                card(3, "¿Cuáles son los cuatro estadios anatómicos de Cierny-Mader?", "I: Medular, II: Superficial, III: Localizada (estable tras resección) y IV: Difusa (inestable antes o después del desbridamiento)."),
                card(4, "¿Qué significan los tipos de huésped A, Bs, Bl y C en Cierny-Mader?", "A: sano; Bs: compromiso sistémico (DM, tabaco, desnutrición); Bl: compromiso local (isquemia, linfedema, cicatriz); C: tratamiento curativo peor que la enfermedad."),
                card(5, "¿Por qué están contraindicados los hisopos superficiales de fístula para dirigir antibióticos en osteomielitis crónica?", "Tienen <30% de concordancia con el germen óseo profundo; se requieren >=5 muestras óseas/profundas tomadas con instrumentos separados tras >=2 semanas sin antibiótico si estable."),
                card(6, "¿Qué es el 'signo del pimentón' ('paprika sign') durante el desbridamiento de osteomielitis?", "Sangrado puntiforme capilar uniforme del hueso cortical y esponjoso (sin torniquete) que marca el límite de hueso viable al concluir el desbridamiento."),
                card(7, "¿Qué antibióticos son termoestables y aptos para mezclar con cemento PMMA, y cuál debe evitarse en cemento?", "Aptos: vancomicina, tobramicina y gentamicina en polvo. Evitar rifampicina en cemento porque impide su polimerización dejándolo blando."),
                card(8, "¿En qué consisten los dos tiempos de la técnica de membrana inducida de Masquelet?", "Tiempo 1: desbridamiento + estabilización + espaciador PMMA con antibiótico (6–8 semanas creando pseudosinovial rica en VEGF/BMP-2). Tiempo 2: abrir membrana, retirar cemento y rellenar con autoinjerto esponjoso."),
                card(9, "¿Qué demostró el ensayo clínico aleatorizado OVIVA (NEJM 2019) en infecciones óseas y articulares?", "Que el cambio temprano (~7 días) a antibióticos ORALES de alta biodisponibilidad tras desbridamiento adecuado es NO inferior a 6 semanas de terapia IV, con menos complicaciones de catéter."),
                card(10, "¿Qué es un absceso de Brodie?", "Una osteomielitis subaguda/crónica focal localizada típicamente en la metáfisis tibial, con cavidad lítica rodeada de esclerosis reactiva que puede imitar tumores óseos."),
                card(11, "¿Qué colgajos musculares clásicos cubren respectivamente el tercio proximal, medio y distal de la tibia?", "Tercio proximal: gastrocnemio; tercio medio: sóleo; tercio distal/tobillo: colgajo libre microquirúrgico (ALT, gracilis o dorsal ancho)."),
                card(12, "¿Cuáles son los cinco pilares del manejo quirúrgico exitoso en osteomielitis crónica?", "1) Desbridamiento radical viable, 2) 5 cultivos profundos, 3) obliteración del espacio muerto, 4) estabilidad mecánica y 5) cobertura vascularizada (+ antibiótico dirigido)."),
            ],
            "preguntas": [
                preg(1, "Un paciente de 54 años acude con osteomielitis crónica de tibia de 22 años de evolución tras fractura abierta. En los últimos 4 meses la fístula se ensanchó, presenta una masa ulcerada friable con sangrado fácil y olor fétido intenso. ¿Qué complicación debes descartar prioritariamente mediante biopsia?", [
                    ("Úlcera de Marjolin (carcinoma epidermoide secundario a inflamación crónica).", True, "Correcto: toda fístula osteomielítica de larga data con cambios morfológicos, sangrado o crecimiento rápido exige biopsia de bordes para descartar carcinoma epidermoide."),
                    ("Absceso agudo de Brodie.", False, "El absceso de Brodie es intraóseo metafisario subagudo sin masa exofítica cutánea."),
                    ("Osificación heterotópica Brooker IV.", False, "No produce masas cutáneas ulceradas friables."),
                    ("Síndrome de dolor regional complejo tipo I.", False, "No se presenta con masa exofítica sangrante en fístula crónica."),
                ]),
                preg(2, "Un varón de 42 años diabético mal controlado (HbA1c 10.2%) y fumador de 1 cajetilla diaria presenta una pseudoartrosis infectada de diáfisis tibial con necrosis circunferencial de 4 cm e inestabilidad mecánica. Según Cierny-Mader, ¿cómo se clasifica?", [
                    ("Estadio IV Bs (infección difusa inestable en huésped con compromiso sistémico).", True, "Correcto: afectación circunferencial inestable es Estadio IV y DM descontrolada + tabaquismo son factores sistémicos (Bs)."),
                    ("Estadio I A.", False, "Estadio I es puramente medular estable y A es un huésped completamente sano."),
                    ("Estadio II Bl.", False, "Estadio II es cortical superficial y Bl indica solo compromiso local."),
                    ("Estadio III A.", False, "Estadio III conserva estabilidad ósea tras resecar la lesión."),
                ]),
                preg(3, "Un paciente estable y afebril con osteomielitis crónica tibial estadio III será operado la próxima semana para desbridamiento. ¿Cuál es la estrategia óptima para identificar el patógeno causal?", [
                    ("Mantenerlo sin antibióticos al menos 2 semanas antes de la cirugía y tomar >=5 muestras separadas de hueso/tejido profundo en quirófano con instrumentos estériles distintos.", True, "Correcto: maximiza el rendimiento diagnóstico real y evita la contaminación engañosa de los hisopos superficiales."),
                    ("Tomar un hisopo superficial del orificio de la fístula en urgencias e iniciar antibiótico IV hoy.", False, "Los hisopos superficiales tienen <30% de concordancia con el hueso profundo."),
                    ("Iniciar vancomicina y meropenem 10 días antes de la cirugía para que los cultivos intraoperatorios salgan limpios.", False, "Los antibióticos preoperatorios en pacientes estables negativizan cultivos profundos dificultando la terapia dirigida."),
                    ("Basar el tratamiento exclusivamente en la tinción de Gram de la secreción cutánea.", False, "Insuficiente y con altísima tasa de error."),
                ]),
                preg(4, "Tras el desbridamiento oncológico de una osteomielitis tibial estadio IV queda un defecto segmentario completo de 7 cm. Decides aplicar la técnica de Masquelet. ¿Cuál es la secuencia exacta correcta?", [
                    ("Tiempo 1: estabilización + espaciador de cemento PMMA con antibiótico por 6–8 semanas; Tiempo 2: incidir la membrana inducida, retirar cemento, rellenar con autoinjerto esponjoso abundante y cerrar la membrana.", True, "Correcto: la pseudosinovial formada alrededor del PMMA en 6–8 semanas protege al injerto de la reabsorción y aporta factores osteoinductores."),
                    ("Tiempo 1: colocar autoinjerto esponjoso directamente sobre el hueso infectado el primer día; Tiempo 2: poner cemento a los 2 meses.", False, "Injerto libre sobre hueso séptico se necrosa y reinfecta; la secuencia está invertida."),
                    ("Mezclar rifampicina en polvo dentro del cemento PMMA para que endurezca más rápido.", False, "La rifampicina inhibe la polimerización del cemento acrílico dejándolo blando."),
                    ("Resecar y desechar completamente la membrana fibrosa antes de colocar el injerto en el segundo tiempo.", False, "La membrana inducida ES el motor biológico del procedimiento y debe preservarse y cerrarse."),
                ]),
                preg(5, "Al preparar un espaciador de cemento PMMA con antibiótico para obliterar el espacio muerto en quirófano, ¿qué combinación de antibióticos en polvo es termoestable y estándar contra SARM y bacilos gramnegativos?", [
                    ("Vancomicina + tobramicina (o gentamicina).", True, "Correcto: ambos son termoestables, hidrosolubles, se liberan eficazmente del PMMA y cubren grampositivos (incluido SARM) y gramnegativos."),
                    ("Rifampicina + metronidazol líquido.", False, "La rifampicina impide polimerizar el PMMA y los antibióticos líquidos debilitan drásticamente la resistencia mecánica del cemento."),
                    ("Penicilina G sódica líquida exclusivamente.", False, "Inestable al calor y espectro insuficiente para flora hospitalaria/SARM."),
                    ("Ningún antibiótico porque el cemento estéril ya mata bacterias.", False, "El PMMA sin antibiótico actúa como cuerpo extraño colonizable por biofilm."),
                ]),
                preg(6, "¿Cuál fue la conclusión principal del ensayo clínico aleatorizado OVIVA (NEJM 2019) aplicable al tratamiento médico de infecciones osteoarticulares complejas?", [
                    ("Tras un desbridamiento quirúrgico adecuado y ~7 días de terapia IV inicial, el cambio temprano a antibióticos orales de alta biodisponibilidad es no inferior a 6 semanas de terapia IV.", True, "Correcto: OVIVA demostró igual tasa de éxito al año con menos complicaciones asociadas a catéteres venosos centrales."),
                    ("Los antibióticos orales por sí solos curan la osteomielitis crónica sin necesidad de cirugía.", False, "OVIVA evaluó la vía de administración DESPUÉS del manejo quirúrgico adecuado, nunca sustituyendo el desbridamiento."),
                    ("Todas las infecciones óseas requieren 6 meses de antibiótico intravenoso obligatorio.", False, "Falso; demostró exactamente lo contrario."),
                    ("Los antibióticos locales en cemento sustituyen completamente a los sistémicos.", False, "Son coadyuvantes al desbridamiento y la terapia sistémica dirigida."),
                ]),
                preg(7, "Un paciente de 36 años con osteomielitis crónica estadio IV en el tercio DISTAL de la tibia presenta, tras el desbridamiento, un defecto cutáneo de 8 × 6 cm con hueso expuesto. ¿Qué cobertura de partes blandas es la más indicada en esa localización anatómica?", [
                    ("Colgajo libre microquirúrgico (como anterolateral de muslo, gracilis o dorsal ancho) realizado junto con cirugía plástica.", True, "Correcto: en el tercio distal de la tibia los músculos locales (gastrocnemio y sóleo) ya son tendinosos y no alcanzan; el colgajo libre aporta cobertura vascularizada definitiva."),
                    ("Injerto cutáneo de espesor parcial directo sobre el hueso cortical expuesto sin periostio.", False, "Un injerto libre de piel NO prende sobre hueso cortical denudado sin periostio."),
                    ("Colgajo rotacional de gastrocnemio medial.", False, "El gastrocnemio alcanza solo el tercio proximal de la tibia y rodilla."),
                    ("Dejar cerrar por segunda intención durante 12 meses.", False, "El hueso expuesto se deseca, necrosa y reinfecta de inmediato."),
                ]),
                preg(8, "Durante el desbridamiento óseo de una osteomielitis estadio III, ¿qué hallazgo intraoperatorio indica al cirujano que alcanzó el margen óseo viable?", [
                    ("Sangrado capilar puntiforme homogéneo de la cortical y esponjosa al soltar el torniquete ('signo del pimentón' o paprika sign).", True, "Correcto: el hueso vivo sangra puntualmente tras la decorticación, a diferencia del hueso necrótico blanco-amarillento y seco."),
                    ("Coloración blanco marfil completamente seca sin sangrado.", False, "Eso caracteriza exactamente al hueso necrótico avascular (secuestro) que debe seguir resecándose."),
                    ("Desaparición total de la cortical posterior.", False, "En estadio III se preserva la estabilidad estructural sin resecar tejido sano innecesario."),
                    ("Ausencia de olor al irrigar con agua oxigenada.", False, "No es un criterio anatómico de viabilidad ósea."),
                ]),
            ],
            "caso": {
                "titulo": "Osteomielitis crónica tibial estadio IV con defecto segmentario de 6 cm",
                "intro": "Un varón de 40 años, fumador y con fractura expuesta de tibia derecha operada hace 14 meses, consulta por una fístula activa en la cara anteromedial de la pierna media y movilidad anormal indolora en el foco.",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "La radiografía y TC confirman pseudoartrosis infectada con un secuestro cortical de 5 cm y aflojamiento de la placa tibial (Cierny-Mader IV Bs). El paciente está afebril y estable. ¿Qué dos medidas preoperatorias son prioritarias antes de entrar a sala?",
                        "opciones": [
                            {"t": "Cese obligatorio de tabaquismo + optimización nutricional/metabólica y mantenerlo libre de antibióticos >=2 semanas para obtener 5 cultivos profundos confiables en quirófano.", "ok": True, "next": "n2", "fb": "Exacto: optimizar al huésped Bs y suspender antibióticos empíricos previos en un paciente estable eleva radicalmente la tasa de éxito microbiológico y curativo."},
                            {"t": "Tomar un hisopo de la fístula y dar amoxicilina oral 4 semanas esperando que pegue la tibia.", "ok": False, "next": "n1", "fb": "Ningún antibiótico oral curará un secuestro con placa floja ni consolidará una pseudoartrosis séptica."},
                            {"t": "Colocar directamente un injerto de cresta ilíaca sobre la placa infectada sin retirarla.", "ok": False, "next": "n1", "fb": "Poner injerto vivo sobre biofilm y hueso muerto garantiza su necrosis e infección total."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "En quirófano retiras la placa floja, tomas 5 muestras óseas profundas separadas y resecas todo el hueso necrótico hasta ver 'signo del pimentón' homogéneo, quedando un defecto segmentario de 6 cm y piel que cierra con colgajo de sóleo. ¿Cómo completas el Tiempo 1 de Masquelet?",
                        "opciones": [
                            {"t": "Estabilizar con fijador externo (o clavo recubierto), rellenar exactamente el defecto de 6 cm con un espaciador de cemento PMMA cargado con vancomicina + tobramicina y asegurar cobertura vascularizada.", "ok": True, "next": "n3", "fb": "Correcto: el cemento con antibiótico termoestable oblitera el espacio muerto, libera altas dosis locales e induce la membrana biológica durante 6–8 semanas."},
                            {"t": "Dejar el defecto de 6 cm vacío y cerrar solo la piel encima.", "ok": False, "next": "n2", "fb": "Un espacio muerto vacío de 6 cm se llena de hematoma infectado y colapsa la longitud tibial."},
                            {"t": "Rellenar el defecto con cemento mezclado con rifampicina.", "ok": False, "next": "n2", "fb": "La rifampicina impide la polimerización del PMMA."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "Los cultivos crecen Staphylococcus aureus meticilino-sensible (SAMS); tras 7 días IV cambia a terapia oral dirigida (estudio OVIVA) completando 6 semanas con PCR/VSG normales y colgajo sano. A las 8 semanas regresas al Tiempo 2 de Masquelet. ¿Qué haces exactamente?",
                        "opciones": [
                            {"t": "Abrir longitudinalmente la membrana inducida preservándola intacta, extraer el cemento con cuidado, rellenar el cilindro con autoinjerto esponjoso abundante (RIA/cresta ilíaca), cerrar la membrana y dar fijación definitiva estable.", "ok": True, "next": "fin", "fb": "Excelente: respetar y cerrar la membrana vascularizada rica en VEGF/BMP-2 alrededor del autoinjerto logra altas tasas de consolidación incluso en defectos de 6 cm."},
                            {"t": "Resecar y tirar a patología toda la membrana fibrosa porque parece tejido cicatricial inútil.", "ok": False, "next": "n3", "fb": "Destruir la membrana inducida arruina por completo el principio biológico de Masquelet."},
                            {"t": "Dejar el cemento PMMA definitivamente para siempre y autorizar deporte.", "ok": False, "next": "n3", "fb": "Un espaciador de cemento en la diáfisis tibial no es una reconstrucción definitiva para un adulto de 40 años."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: aplicaste Cierny-Mader, optimizaste al huésped, obtuviste cultivos profundos fiables, ejecutaste los dos tiempos de Masquelet y empleaste terapia antimicrobiana moderna basada en OVIVA.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "Entramos al bloque cinco de R2: infecciones complejas y complicaciones de fracturas, el territorio donde el traumatólogo demuestra verdadero criterio reconstructivo. Empezamos por osteomielitis crónica y la clasificación de Cierny-Mader, aprendiendo por qué hay que operar estas infecciones con mentalidad oncológica.",
                "puentes": [
                    "Comencemos por la anatomía patológica —secuestro, involucro, cloaca— y la alerta obligada de úlcera de Marjolin en fístulas viejas.",
                    "Revisemos la matriz de Cierny-Mader combinando estadios anatómicos del uno al cuatro con la fisiología del huésped.",
                    "Pasemos al diagnóstico por imagen y a la regla sagrada de las cinco muestras profundas prohibiendo hisopos superficiales.",
                    "Entremos a quirófano con los cinco pilares: signo del pimentón, obliteración del espacio muerto y antibióticos termoestables en PMMA.",
                    "Veamos cómo reconstruir grandes defectos segmentarios con Masquelet en dos tiempos, transporte óseo y colgajos ortoplásticos.",
                    "Actualicemos el manejo médico con el ensayo clínico OVIVA y el cambio temprano a antibiótico oral de alta biodisponibilidad.",
                    "Cerremos con tu checklist quirúrgico de cambio de campo limpio y seguimiento a largo plazo.",
                ],
                "cierre": "Excelente inicio de bloque. Nunca olvides: los antibióticos no curan un secuestro avascular, optimiza al huésped B antes de operar, biopsia fístulas antiguas y respeta la membrana inducida de Masquelet. En la siguiente clase abordaremos la infección relacionada a fractura (FRI) y el protocolo DAIR.",
            },
        },

        # =====================================================================
        # TEMA 2: Infección relacionada a fractura (FRI)
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-comp-fri",
            "titulo": "Infección relacionada a fractura (FRI)",
            "anio": "R2",
            "bloque": 5,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Criterios AO/EBJIS de FRI, biopelícula y algoritmo DAIR vs retiro",
            "minutos": 18,
            "preguntaInicial": "Un paciente operado hace 16 días con placa bloqueada en meseta tibial desarrolla drenaje purulento por la herida, pero la osteosíntesis sigue completamente estable en la radiografía: ¿debes retirar la placa hoy mismo o puedes retenerla mediante protocolo DAIR?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "intro": "Durante décadas, cada hospital definía de manera distinta una 'infección post-osteosíntesis' dificultando la toma de decisiones y la investigación. El consenso internacional AO/EBJIS estableció el término Infección Relacionada a Fractura (FRI) con criterios confirmatorios y sugestivos precisos, diferenciando claramente esta entidad de la infección periprotésica porque en trauma el objetivo último es consolidar la fractura.",
                "secciones": [
                    {
                        "titulo": "Definición y criterios diagnósticos de consenso AO/EBJIS para FRI",
                        "rotulos": [
                            "Los cuatro criterios CONFIRMATORIOS de FRI (basta uno para diagnóstico definitivo)",
                            "Los criterios SUGESTIVOS y el papel limitado de la PCR/VSG aisladas",
                            "Diferencia biológica y estratégica entre FRI e infección periprotésica (PJI)",
                        ],
                        "puntos": [
                            "El consenso internacional AO Foundation / EBJIS / OTA (Metsemakers y cols., actualizado en 2020) dividió los hallazgos clínicos, microbiológicos e histológicos en dos niveles de certeza. Existen cuatro CRITERIOS CONFIRMATORIOS —la presencia de uno solo establece definitivamente el diagnóstico de FRI—: 1) fístula, trayecto sinusal o dehiscencia de herida en comunicación directa con el hueso o el implante; 2) drenaje purulento por la herida o presencia de pus en quirófano; 3) aislamiento de patógenos fenotípicamente indistinguibles en al menos DOS muestras separadas de tejido profundo o implante (incluyendo sonicación); y 4) presencia de microorganismos en histopatología con tinciones especiales o >=5 neutrófilos polimorfonucleares (PMN) por campo de alto poder en infecciones crónicas.",
                            "Los CRITERIOS SUGESTIVOS NO confirman la infección por sí solos, pero exigen investigación activa (y en su caso exploración quirúrgica con muestreo): signos clínicos inflamatorios (eritema, calor, aumento de volumen o dolor progresivo nuevo), drenaje seroso persistente más allá de cinco a siete días, elevación sostenida o segundo pico de PCR, VSG o leucocitos (recordando que en los primeros días postfractura la PCR sube fisiológicamente y baja alrededor del día 7–10), signos radiográficos de aflojamiento del implante, osteólisis o falta de progresión de la consolidación, y aislamiento de un patógeno en UNA sola muestra profunda.",
                            "Una diferencia conceptual gigantesca respecto a las prótesis articulares (PJI) es que en una FRI el implante es TEMPORAL: una vez que la fractura consolida sólidamente, el metal puede retirarse para erradicar cualquier residuo de biopelícula. Por ello, en una FRI temprana con osteosíntesis estable, retener el implante mientras la fractura pega es con frecuencia una estrategia ganadora, mientras que en una PJI crónica la prótesis no puede retirarse sin reconstrucción protésica compleja.",
                        ],
                        "figura": fig_svg("r2-comp-fri-algoritmo", "Criterios diagnósticos AO/EBJIS de FRI, maduración del biofilm y decisión entre DAIR y retiro del implante."),
                    },
                    {
                        "titulo": "Biología del biofilm y clasificación temporal clásica (temprana, diferida, tardía)",
                        "rotulos": [
                            "Etapas de formación de la biopelícula sobre metal (titanio y acero)",
                            "Ventana temprana (<2–3 sem), diferida (3–10 sem) y tardía (>10 sem)",
                            "Microbiología habitual y patógenos 'difíciles de tratar' (DTT)",
                        ],
                        "puntos": [
                            "El enemigo microscópico de toda osteosíntesis es la biopelícula (biofilm): bacterias planctónicas libres se adhieren en horas a la superficie inerte de placas, tornillos o clavos (formando una capa de proteínas huésped), proliferan en microcolonias y secretan en dos a tres semanas una matriz extracelular protectora de polisacáridos (glucocálix). Dentro del biofilm maduro las bacterias reducen su tasa metabólica a estado estacionario ('células persistentes'), volviéndose hasta 1,000 veces más resistentes a los antibióticos beta-lactámicos y casi invisibles a los neutrófilos.",
                            "Aunque hoy el tiempo desde la cirugía no se toma como una barrera rígida absoluta, sigue siendo un indicador práctico de la madurez del biofilm: en infecciones TEMPRANAS (<2–3 semanas) el biofilm es inmaduro y la fractura apenas inicia la fase inflamatoria, permitiendo tasas de curación del 80–90% reteniendo el implante (DAIR); en infecciones DIFERIDAS (3–10 semanas) el biofilm madura progresivamente y la tasa de curación con DAIR cae hacia 60–70% dependiendo del huésped y germen; y en infecciones TARDÍAS (>10 semanas) el biofilm está consolidado y suele coexistir pseudoartrosis séptica u osteólisis, por lo que casi siempre exige retiro o recambio del implante.",
                            "Staphylococcus aureus y estafilococos coagulasa negativos (S. epidermidis) representan más del 60% de las FRI, seguidos de bacilos gramnegativos (Enterobacterales, Pseudomonas) e infecciones polimicrobianas (frecuentes en fracturas abiertas). Identifica pronto a los patógenos 'difíciles de tratar' (DTT: estafilococos resistentes a rifampicina, gramnegativos resistentes a fluoroquinolonas, enterococos y hongos), porque con ellos el protocolo DAIR tiene alta tasa de fracaso y suele ser preferible retirar el implante.",
                        ],
                        "figura": fig_png("bases-nb3-biomateriales", "Interacción entre superficie metálica de implantes ortopédicos y colonización bacteriana formadora de biopelícula."),
                    },
                    {
                        "titulo": "Protocolo DAIR (desbridamiento, antibióticos y retención del implante): cuándo SÍ y cuándo NO",
                        "rotulos": [
                            "Los cinco requisitos indispensables para indicar DAIR con alta probabilidad de éxito",
                            "Ejecución quirúrgica meticulosa del DAIR en quirófano",
                            "Cuándo abandonar DAIR y pasar directamente a retiro o recambio del implante",
                        ],
                        "puntos": [
                            "La retención del implante (DAIR: Debridement, Antibiotics and Implant Retention) es una herramienta fantástica en FRI temprana o diferida temprana SOLO si se cumplen simultáneamente cinco requisitos estrictos: 1) la osteosíntesis es mecánicamente ESTABLE y la reducción es aceptable (la inestabilidad perpetúa la infección impidiendo la revascularización y la consolidación); 2) la fractura tiene potencial real de consolidar con ese constructo; 3) las partes blandas permiten un cierre sin tensión o una cobertura con colgajo viable; 4) es posible realizar un desbridamiento quirúrgico completo del foco (si hay un clavo intramedular con infección pan-diafisaria es casi imposible limpiar el interior del canal sin retirar el clavo); y 5) el patógeno es susceptible a antimicrobianos activos contra biopelícula (rifampicina o fluoroquinolonas).",
                            "En quirófano, un DAIR bien hecho NO es un 'lavadito superficial': se reabre completamente la herida, se toman 5 muestras profundas separadas antes de iniciar antibióticos (si el paciente no está séptico), se resecan todos los bordes cutáneos necróticos, el hematoma infectado y cualquier esquirla ósea desvitalizada, se verifica el torque de cada tornillo sustituyendo tornillos flojos, se realiza lavado abundante a baja presión con solución salina (3–9 litros, evitando lavado pulsátil a alta presión que empuja bacterias a la médula), se puede añadir antibiótico local biodegradable (sulfato cálcico) y se cierra sin tensión sobre tejido sano.",
                            "Si al abrir encuentras la placa o el clavo FLOJOS, hueso necrótico extenso, una reducción fallida o un patógeno difícil de tratar (o si fracasa un primer intento bien ejecutado de DAIR), abandona de inmediato la retención y realiza retiro completo del implante con recambio en uno o dos tiempos.",
                        ],
                        "figura": fig_svg("r2-comp-fri-algoritmo", "Checklist de cinco requisitos para retener el implante mediante DAIR frente a las indicaciones de retiro inmediato."),
                        "ejercicio": {
                            "pregunta": "Un paciente de 35 años operado hace 18 días de fractura diafisaria de fémur con clavo intramedular fresado presenta pus franco saliendo por las heridas proximales y distales. ¿Es un buen candidato para DAIR manteniendo el mismo clavo dentro del canal?",
                            "respuesta": "Generalmente NO: en un clavo intramedular no puedes desbridar la interfaz hueso-metal a lo largo del canal medular. La conducta ideal suele ser retirar el clavo, fresar y lavar el canal (RIA), y colocar un clavo recubierto de cemento con antibiótico o fijador externo según estabilidad.",
                        },
                    },
                    {
                        "titulo": "Recambio de implantes, clavos recubiertos de cemento y reconstrucción en dos tiempos",
                        "rotulos": [
                            "Clavo intramedular recubierto de cemento con antibiótico (técnica del tubo de tórax)",
                            "Recambio en un tiempo frente a dos tiempos con fijador externo o Masquelet",
                            "Papel del cierre asistido por vacío (terapia VAC/NPWT): aliado temporal, nunca sustituto de colgajo",
                        ],
                        "puntos": [
                            "En infecciones relacionadas con clavos intramedulares de fémur o tibia, la solución estrella del R2/R3 es el recambio por un CLAVO RECUBIERTO DE CEMENTO CON ANTIBIÓTICO: tras retirar el clavo infectado, fresar 1–2 mm adicionales y lavar profusamente el canal medular, se fabrica en mesa auxiliar un clavo metálico delgado (o guía roscada/clavo de menor diámetro) revestido de PMMA con vancomicina y tobramicina moldeado dentro de un tubo de tórax estéril lubricado con aceite mineral. Este constructo brinda simultáneamente estabilidad axial del hueso y elución masiva local de antibiótico a lo largo de toda la diáfisis.",
                            "El recambio en UN tiempo (retiro del implante, desbridamiento radical, cambio completo de campo e instrumental limpio e implantación inmediata de nueva osteosíntesis) puede considerarse en pacientes huésped A con partes blandas sanas y germen conocido de baja virulencia. En cambio, ante purulencia franca, defectos cutáneos, gérmenes multirresistentes (SARM, Pseudomonas) o defectos óseos segmentarios, el enfoque en DOS TIEMPOS (retiro + fijación externa temporal o espaciador de Masquelet + cobertura plástica -> antibióticos -> reconstrucción definitiva limpia) ofrece tasas de erradicación superiores al 85–90%.",
                            "Sobre la terapia de presión negativa (VAC/NPWT): recuerda que es un puente temporal útil por pocos días (máximo 5–7 días) entre desbridamientos en heridas abiertas, pero JAMÁS sustituye a una cobertura definitiva con colgajo sobre hueso o implantes expuestos; prolongar el VAC semanas sobre hueso/placas favorece colonización por bacilos gramnegativos (Pseudomonas) y necrosis cortical.",
                        ],
                        "figura": fig_png("proc-nb3-fijador-tibia", "Estabilización temporal segura con fijación externa fuera de la zona séptica en el primer tiempo de una FRI grave."),
                    },
                    {
                        "titulo": "Terapia antibiótica específica contra biofilm: reglas inviolables de rifampicina y quinolonas",
                        "rotulos": [
                            "Por qué la rifampicina es clave en FRI estafilocócica con implante retenido",
                            "Las tres reglas de seguridad de la rifampicina (combinada, herida seca, interacciones)",
                            "Duración: 12 semanas si retienes el implante frente a 6 semanas si lo retiras",
                        ],
                        "puntos": [
                            "Si decides retener un implante mediante DAIR, la erradicación de los estafilococos en fase estacionaria dentro de la biopelícula depende en gran medida de añadir RIFAMPICINA (en estafilococos sensibles) o de usar una FLUOROQUINOLONA (como ciprofloxacino o levofloxacino en bacilos gramnegativos sensibles), ya que son los únicos antimicrobianos con actividad bactericida demostrada dentro del biofilm maduro sobre metal.",
                            "Sin embargo, usar mal la rifampicina es peor que no usarla. Respeta sus tres reglas de oro: primera, JAMÁS se administra en monoterapia (las mutaciones cromosómicas de resistencia surgen en menos de 48 horas); siempre va combinada con un compañero activo de alta penetración ósea (como levofloxacino, cotrimoxazol, doxiciclina o vancomicina/daptomicina); segunda, NUNCA se inicia mientras la herida siga abierta, drenando o con drenajes/VAC colocados (la alta carga bacteriana en una herida abierta selecciona mutantes resistentes antes de cerrar); se inicia SOLO una vez desbridada y seca la herida tras los primeros días de terapia IV; y tercera, revisa siempre sus potentes interacciones farmacológicas como inductor del CYP450 (reduce niveles de anticoagulantes orales, anticonvulsivos y esteroides) y vigila transaminasas hepáticas.",
                            "Respecto a la duración total del tratamiento antimicrobiano en FRI según consenso EBJIS: cuando el implante se RETIENE (DAIR) se recomienda un ciclo de 12 SEMANAS (o hasta confirmar consolidación ósea sólida, con cambio oral temprano guiado por OVIVA); cuando todo el implante metálico se RETIRA por completo (sin hardware remanente), 6 SEMANAS de antibiótico dirigido son suficientes.",
                        ],
                        "figura": fig_svg("r2-comp-fri-algoritmo", "Reglas de uso de rifampicina y duración diferencial de antibióticos (12 semanas con implante vs 6 semanas sin implante)."),
                    },
                    {
                        "titulo": "Prevención de FRI en fracturas abiertas y cerradas: evidencia de alto impacto",
                        "rotulos": [
                            "Profilaxis antibiótica oportuna (<1 h en abiertas; <60 min preincisión en cerradas)",
                            "Preparación cutánea (clorhexidina-alcohol), normotermia y vancomicina tópica (VANCO trial)",
                            "Respeto absoluto de partes blandas y control de factores modificables",
                        ],
                        "puntos": [
                            "La mejor FRI es la que jamás ocurre. En fracturas cerradas electivas, una dosis única de cefazolina IV (2 g; 3 g si >120 kg) administrada dentro de los 30–60 minutos previos a la incisión (y redosificada cada 4 horas o ante sangrado >1.5 L) es la medida preventiva más coste-efectiva; prolongar antibióticos profilácticos más de 24 horas en cirugías limpias NO reduce infecciones y sí eleva la infección por Clostridioides difficile y resistencias.",
                            "En fracturas abiertas, el factor individual más determinante es administrar el antibiótico IV en MENOS DE UNA HORA desde el ingreso (cefalosporina de primera generación para Gustilo I–II; añadir cobertura gramnegativa o piperacilina-tazobactam/ceftriaxona según protocolo para Gustilo III) y lograr cobertura definitiva de partes blandas dentro de los primeros 5 a 7 días. Además, el gran ensayo clínico aleatorizado VANCO (JAMA Surgery 2021, en fracturas de alta energía de meseta y pilón tibial) demostró que aplicar 1,000 mg de polvo tópico de VANCOMICINA directamente en la herida quirúrgica antes del cierre redujo significativamente las infecciones profundas por microorganismos grampositivos (especialmente S. aureus), sin incrementar las infecciones por gramnegativos ni la toxicidad renal.",
                            "Complementa siempre con preparación cutánea con clorhexidina alcohólica, mantenimiento estricto de normotermia intraoperatoria (>36 °C), control glucémico (<180 mg/dL), manipulación atraumática sin despegar colgajos cutáneos y retiro temprano de drenajes.",
                        ],
                        "figura": fig_png("asepsia-nb3-vestido-quirurgico", "Medidas basadas en evidencia para prevención de FRI: profilaxis oportuna, antisepsia alcohólica y manejo atraumático de tejidos."),
                    },
                    {
                        "titulo": "Vigilancia postoperatoria temprana y manejo de la herida que drena",
                        "rotulos": [
                            "Regla de los 5 a 7 días en una herida quirúrgica con drenaje persistente",
                            "Prohibición de 'antibióticos empíricos orales a ciegas' en consulta externa",
                            "Trabajo en equipo con infectología y cirugía plástica (unidad ortoplástica)",
                        ],
                        "puntos": [
                            "Todo residente de segundo año se enfrentará al clásico paciente que regresa al séptimo o décimo día postoperatorio con un borde de herida enrojecido y salida persistente de líquido serohemático o turbio sobre una placa de tobillo o meseta tibial. El error más devastador —y desgraciadamente común— es 'darle cefalexina o clindamicina oral en consulta y citarlo en dos semanas a ver si seca': eso enmascara el cuadro, permite que el biofilm madure sobre la placa, negativiza futuros cultivos y transforma una infección curable con DAIR temprano en una osteomielitis crónica devastadora.",
                            "La regla profesional correcta es clara: cualquier herida sobre osteosíntesis que continúa drenando más allá de 5 a 7 días postoperatorios o muestra dehiscencia sobre el implante es una indicación de REEXPLORACIÓN QUIRÚRGICA TEMPRANA en quirófano (toma de 5 cultivos profundos, desbridamiento formal, lavado, verificación de estabilidad y cierre sano o cobertura plástica).",
                            "Involucrar tempranamente a un equipo multidisciplinario (traumatólogo, infectólogo y cirujano plástico) ha demostrado reducir drásticamente las tasas de reintervención, amputación y costos hospitalarios en FRI compleja.",
                        ],
                        "figura": fig_png("proc-nb3-suturas-donati", "Evaluación temprana de bordes de herida y manejo sin tensión como barrera principal contra la infección profunda."),
                    },
                ],
                "guias": [
                    {"nombre": "Metsemakers WJ et al. — Fracture-Related Infection: Consensus Definition & Diagnostic Criteria (Injury / JBJS)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/31845617/"},
                    {"nombre": "METRC / O'Toole RV et al. — Effect of Intrawound Vancomycin Powder in Operatively Treated High-Risk Tibia Fractures (VANCO RCT, JAMA Surgery)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/33760010/"},
                    {"nombre": "PMC — Antimicrobial Therapy and Biofilm Principles in Fracture-Related Infection (EBJIS Consensus)", "anio": 2020, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7195050/"},
                ],
            },
            "tarjetas": [
                card(1, "¿Cuáles son los cuatro criterios CONFIRMATORIOS de Infección Relacionada a Fractura (FRI) según el consenso AO/EBJIS?", "1) Fístula/dehiscencia comunicada a hueso o implante; 2) pus/drenaje purulento; 3) >=2 muestras profundas separadas con el mismo patógeno; 4) gérmenes o >=5 PMN/campo en histopatología."),
                card(2, "¿Cuántos criterios confirmatorios bastan para establecer el diagnóstico definitivo de FRI?", "Uno solo. Los criterios sugestivos (eritema, PCR elevada, aflojamiento, 1 solo cultivo positivo) obligan a investigar en quirófano."),
                card(3, "¿Por qué el pronóstico de retener el implante (DAIR) cambia drásticamente respecto a una infección periprotésica?", "Porque en FRI el implante es temporal: solo necesita estabilizar el hueso hasta lograr consolidación, tras lo cual puede retirarse para erradicar cualquier biofilm residual."),
                card(4, "¿En cuánto tiempo madura el biofilm bacteriano sobre un implante ortopédico y qué efecto produce?", "En 2 a 3 semanas forma un glucocálix protector con bacterias en fase estacionaria hasta 1,000 veces más resistentes a antibióticos convencionales."),
                card(5, "¿Cuáles son los cinco requisitos para indicar un protocolo DAIR (retención del implante) en una FRI?", "1) Fijación estable y reducción aceptable; 2) potencial real de consolidación; 3) partes blandas cerrables/cubribles; 4) foco accesible para desbridamiento; 5) germen sensible a terapia antibiofilm."),
                card(6, "¿Por qué las infecciones asociadas a clavos intramedulares suelen manejarse con recambio por clavo recubierto de cemento en lugar de DAIR?", "Porque no se puede desbridar el interior del canal medular con el clavo puesto; retirar, fresar-lavar (RIA) y poner clavo recubierto de PMMA con antibiótico erradica y estabiliza."),
                card(7, "¿Qué dos antibióticos poseen actividad bactericida real contra biopelícula madura sobre metal?", "Rifampicina (para estafilococos sensibles) y fluoroquinolonas (para bacilos gramnegativos sensibles)."),
                card(8, "¿Cuáles son las tres reglas inviolables para prescribir rifampicina en FRI?", "1) Nunca en monoterapia; 2) nunca iniciar mientras la herida esté abierta, drenando o con VAC (esperar herida seca); 3) revisar interacciones CYP450 y función hepática."),
                card(9, "¿Cuánto dura la terapia antibiótica en FRI si se RETIENE el implante (DAIR) frente a si se RETIRA por completo?", "12 semanas cuando se retiene el implante (o hasta consolidar); 6 semanas cuando se retira todo el material metálico."),
                card(10, "¿Qué demostró el ensayo clínico aleatorizado VANCO (JAMA Surgery 2021) en meseta y pilón tibial?", "Aplicar 1 g de vancomicina tópica en polvo dentro de la herida antes del cierre redujo significativamente las infecciones profundas por grampositivos sin toxicidad renal ni aumento de gramnegativos."),
                card(11, "¿Cuál es el mayor error ante una herida sobre placa que continúa drenando a los 8 días postoperatorios?", "Prescribir antibióticos orales empíricos 'a ciegas' en consulta externa en lugar de realizar desbridamiento temprano en quirófano con 5 cultivos profundos."),
                card(12, "¿Qué son los patógenos 'difíciles de tratar' (DTT) en FRI y cómo afectan la decisión quirúrgica?", "Estafilococos resistentes a rifampicina, gramnegativos resistentes a fluoroquinolonas, enterococos y hongos; su presencia contraindica habitualmente el DAIR y favorece retirar el implante."),
            ],
            "preguntas": [
                preg(1, "Un paciente operado hace 3 semanas de fractura de tobillo acude a consulta con dehiscencia de 1.5 cm en la herida lateral dejando visible directamente la placa peronea, aunque todavía no hay fiebre ni pus abundante. Según el consenso AO/EBJIS, ¿cómo se clasifica este hallazgo?", [
                    ("Criterio CONFIRMATORIO definitivo de Infección Relacionada a Fractura (FRI).", True, "Correcto: una dehiscencia o fístula que comunica directamente con el hueso o implante es uno de los 4 criterios confirmatorios de FRI."),
                    ("Criterio meramente sugestivo que se trata con curaciones secas en casa.", False, "Una placa expuesta al exterior ya está contaminada con biofilm y es criterio confirmatorio de FRI."),
                    ("Hallazgo normal de cicatrización tardía.", False, "Jamás es normal la exposición directa de un implante."),
                    ("Reacción alérgica benigna al titanio.", False, "Siempre debe manejarse como FRI confirmada."),
                ]),
                preg(2, "Un varón de 45 años operado hace 14 días de fractura de meseta tibial Schatzker II con placa lateral presenta drenaje purulento por la herida. En la radiografía la reducción articular es anatómica y la placa está completamente firme. El cirujano decide entrar a quirófano hoy. ¿Cuál es el manejo quirúrgico óptimo?", [
                    ("Protocolo DAIR completo: abrir herida, 5 cultivos profundos, desbridamiento radical, lavado abundante a baja presión, verificar estabilidad de tornillos, retener la placa y cerrar sobre tejido sano.", True, "Correcto: infección temprana (<3 semanas), fijación estable, reducción anatómica y foco accesible son la indicación ideal de DAIR."),
                    ("Retirar la placa y dejar la meseta tibial desplazarse sin ninguna fijación.", False, "Perder la estabilidad en una fractura articular aguda empeora tanto la infección como el pronóstico articular."),
                    ("Dar ciprofloxacino oral 7 días en consulta externa sin pasar a quirófano.", False, "Drenaje purulento exige desbridamiento quirúrgico urgente."),
                    ("Iniciar rifampicina oral en monoterapia hoy mismo con la herida abierta.", False, "Viola dos reglas cardinales: jamás rifampicina sola ni con la herida drenando."),
                ]),
                preg(3, "En el paciente anterior sometido a DAIR exitoso, los 5 cultivos profundos aislan Staphylococcus aureus meticilino-sensible (SAMS) sensible a rifampicina. ¿Cuándo debes añadir rifampicina al esquema combinado y cuánto tiempo total durará el antibiótico?", [
                    ("Iniciar rifampicina combinada con otro antibiótico activo SOLO cuando la herida quirúrgica esté completamente seca y cerrada, completando 12 semanas totales (al haber implante retenido).", True, "Correcto: herida seca + terapia combinada evita resistencia rápida y 12 semanas es la duración estándar con implante retenido."),
                    ("Iniciar rifampicina sola desde el primer día antes de entrar a quirófano durante 2 semanas.", False, "Genera resistencia en 48 horas y duración insuficiente."),
                    ("No usar rifampicina nunca en infecciones con implante porque no penetra el biofilm.", False, "Al contrario, es el fármaco clave contra biopelícula estafilocócica."),
                    ("Dar antibiótico solo durante 5 días tras el lavado.", False, "Con implante metálico retenido 5 días garantizan recaída precoz."),
                ]),
                preg(4, "Un paciente operado hace 5 meses de fractura de radio distal con placa volar acude con fístula palmar y la radiografía muestra aflojamiento de tres tornillos y falta de consolidación (pseudoartrosis). ¿Cuál es la conducta quirúrgica correcta?", [
                    ("Retiro completo de la placa floja, desbridamiento radical con 5 cultivos profundos, estabilización temporal (fijador externo o espaciador) y reconstrucción en un segundo tiempo tras erradicar la infección.", True, "Correcto: infección tardía (>10 sem) con implante flojo y biofilm maduro contraindica absolutamente el DAIR."),
                    ("Protocolo DAIR conservando la placa floja durante 12 semanas más.", False, "Un implante flojo jamás erradica una infección ni consolida una fractura."),
                    ("Colocar un yeso encima de la fístula y dar dicloxacilina oral.", False, "Abandona el control de foco y conduce a destrucción articular."),
                    ("Aplicar terapia VAC directamente sobre la placa floja durante 8 semanas.", False, "Prolongar VAC sobre hardware flojo perpetúa la sepsis y selecciona Pseudomonas."),
                ]),
                preg(5, "¿Cuál de los siguientes hallazgos en el análisis microbiológico e histológico de una pseudoartrosis sospechosa de infección cumple un criterio CONFIRMATORIO de FRI?", [
                    ("Aislamiento de Staphylococcus epidermidis fenotípicamente idéntico en 3 de 5 muestras profundas separadas.", True, "Correcto: >=2 muestras profundas separadas con el mismo patógeno confirman FRI incluso en organismos de baja virulencia como S. epidermidis."),
                    ("Crecimiento de Cutibacterium acnes en 1 sola de 5 muestras sin otros signos.", False, "Un solo cultivo positivo es únicamente criterio sugestivo (posible contaminante)."),
                    ("Proteína C reactiva (PCR) de 18 mg/L aislada sin pus ni cultivos positivos.", False, "Los marcadores séricos elevados son sugestivos pero nunca confirmatorios por sí solos."),
                    ("Cultivo positivo tomado con hisopo superficial sobre la piel íntegra.", False, "Los hisopos superficiales no tienen validez diagnóstica en FRI."),
                ]),
                preg(6, "Un paciente operado hace 6 semanas de fractura de tibia con clavo intramedular desarrolla absceso en el sitio de entrada y pus a lo largo del foco diafisario. ¿Cuál es la técnica reconstructiva más eficaz para erradicar la infección manteniendo alineación tibial?", [
                    ("Retirar el clavo infectado, fresar y lavar todo el canal (RIA), tomar 5 cultivos y colocar un clavo intramedular recubierto de cemento PMMA con vancomicina y tobramicina.", True, "Correcto: limpia mecánicamente el canal endóstico y suministra altas concentraciones locales de antibiótico manteniendo estabilidad."),
                    ("Lavar solo la incisión de la rodilla dejando el clavo intramedular sin tocarlo.", False, "El biofilm recubre toda la longitud intramedular del clavo y recaerá invariablemente."),
                    ("Dar vancomicina IV 6 semanas sin operar.", False, "No erradica un absceso con hardware infectado."),
                    ("Amputación transfemoral inmediata de primera intención.", False, "Injustificada en un paciente reconstruible."),
                ]),
                preg(7, "Según el ensayo clínico aleatorizado VANCO (JAMA Surgery 2021) en fracturas de alta energía de meseta y pilón tibial, ¿qué medida intraoperatoria demostró reducir significativamente las infecciones profundas por grampositivos?", [
                    ("Aplicación tópica de 1,000 mg de vancomicina en polvo directamente en la herida quirúrgica antes del cierre.", True, "Correcto: redujo de manera estadísticamente significativa la FRI por grampositivos sin aumentar infecciones por gramnegativos ni toxicidad renal."),
                    ("Prolongar cefazolina IV durante 14 días tras el cierre de una fractura cerrada.", False, "Prolongar profilaxis >24 h no reduce infecciones y eleva resistencias y C. difficile."),
                    ("Lavar la herida con alcohol puro antes de suturar.", False, "Lesiona tejido viable y favorece necrosis cutánea."),
                    ("Dejar la herida abierta sin suturar durante 3 semanas de rutina.", False, "Aumenta la contaminación nosocomial."),
                ]),
                preg(8, "Un paciente con FRI tras placa de húmero desarrolla infección por un bacilo gramnegativo sensible a ciprofloxacino tras retirar completamente la placa y colocar un fijador externo temporal. ¿Qué duración antibiótica sistémica es estándar cuando NO queda material metálico retenido?", [
                    ("6 semanas de terapia dirigida (con cambio temprano a vía oral según OVIVA).", True, "Correcto: sin implante metálico retenido, 6 semanas de antibiótico dirigido son suficientes; las 12 semanas se reservan para casos con implante retenido (DAIR)."),
                    ("3 días únicamente.", False, "Insuficiente para hueso infectado."),
                    ("12 meses continuos de por vida.", False, "Innecesario cuando todo el hardware infectado fue retirado y el hueso desbridado."),
                    ("No requiere antibióticos sistémicos si se retiró la placa.", False, "El hueso residual requiere 6 semanas para erradicar la invasión microscópica."),
                ]),
            ],
            "caso": {
                "titulo": "Herida que drena a los 11 días de una osteosíntesis de pilón tibial",
                "intro": "Un hombre de 38 años, previamente sano, fue operado hace 11 días con una placa anterolateral bloqueada por fractura cerrada de pilón tibial. Acude a revisión porque desde hace 3 días la herida quirúrgica presenta eritema creciente y salida continua de líquido turbio purulento.",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "La radiografía muestra reducción anatómica y placa completamente estable sin aflojamiento. El paciente está afebril. ¿Cuál es tu conducta hoy?",
                        "opciones": [
                            {"t": "Diagnosticar FRI temprana confirmada (drenaje purulento), NO dar antibióticos orales empíricos en consulta y pasarlo a quirófano hoy mismo para protocolo DAIR con toma de 5 cultivos profundos.", "ok": True, "next": "n2", "fb": "Exacto: actuar en la ventana de <2–3 semanas (biofilm inmaduro) con placa estable ofrece la mayor probabilidad de salvar el implante y consolidar la fractura."},
                            {"t": "Recetar clindamicina oral 10 días y revisarlo en dos semanas para ver si seca sola.", "ok": False, "next": "n1", "fb": "Error fatal: deja madurar el biofilm, arruina los cultivos y convierte una FRI temprana curable en osteomielitis crónica."},
                            {"t": "Retirar de inmediato la placa hoy mismo aunque esté firme y la fractura esté recién operada de 11 días.", "ok": False, "next": "n1", "fb": "En una FRI de 11 días con fijación estable y reducción anatómica, retirar la placa hace colapsar el pilón tibial innecesariamente antes de intentar DAIR."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "En quirófano realizas un desbridamiento meticuloso, tomas 5 muestras profundas separadas con instrumentos limpios, verificas que todos los tornillos están firmes, lavas abundantemente a baja presión y cierras sin tensión sobre tejido viable. Inicias antibiótico IV empírico tras tomar las muestras. Tres días después, 4 de 5 muestras crecen S. aureus meticilino-sensible (SAMS) sensible a rifampicina y la herida está completamente seca. ¿Qué esquema defines con infectología?",
                        "opciones": [
                            {"t": "Esquema dirigido anti-SAMS combinado con RIFAMPICINA (ahora que la herida está seca), con transición temprana a vía oral de alta biodisponibilidad (OVIVA) completando 12 semanas totales por haber implante retenido.", "ok": True, "next": "n3", "fb": "Correcto: rifampicina combinada tras secar la herida ataca el biofilm sobre la placa y las 12 semanas protegen el hueso durante la consolidación."},
                            {"t": "Suspender antibióticos IV y dar rifampicina sola en monoterapia 4 semanas.", "ok": False, "next": "n2", "fb": "La monoterapia con rifampicina induce resistencia bacteriana en menos de 48 horas."},
                            {"t": "Dar solo 7 días de cefazolina y suspender todo antibiótico.", "ok": False, "next": "n2", "fb": "Con implante metálico retenido, 7 días garantizan recidiva precoz de la FRI."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "A los 5 meses la fractura del pilón consolidó sólidamente con herida impecable y PCR normal. ¿Qué opción puedes plantear si reapareciera inflamación tardía una vez consolidado el hueso?",
                        "opciones": [
                            {"t": "Como el hueso ya está consolidado, el retiro electivo definitivo de la placa elimina cualquier posible reservorio residual de biopelícula.", "ok": True, "next": "fin", "fb": "Excelente: esa es la gran ventaja estratégica de la FRI frente a una prótesis articular."},
                            {"t": "Mantener antibióticos supresivos diarios de por vida sin retirar jamás la placa.", "ok": False, "next": "n3", "fb": "Una vez lograda la consolidación ósea, retirar el implante resuelve definitivamente el problema si hubiese recidiva."},
                            {"t": "Realizar artrodesis de tobillo inmediata aunque no haya artrosis ni dolor.", "ok": False, "next": "n3", "fb": "Totalmente injustificado con un pilón anatómico consolidado."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: aplicaste criterios AO/EBJIS, evitaste el error de los antibióticos empíricos en consulta, ejecutaste un DAIR oportuno y prescribiste rifampicina combinada con herida seca por 12 semanas.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "Hablemos ahora de una situación que te va a quitar el sueño más de una vez en la residencia: un paciente recién operado cuya herida quirúrgica empieza a drenar. Hoy vamos a dominar el consenso internacional AO y EBJIS sobre Infección Relacionada a Fractura, cuándo salvar la osteosíntesis con DAIR y cuándo retirar el implante sin dudar.",
                "puentes": [
                    "Empecemos definiendo los cuatro criterios confirmatorios de FRI y por qué su estrategia difiere tanto de una prótesis infectada.",
                    "Entendamos cómo madura el biofilm en dos a tres semanas y qué patógenos difíciles de tratar nos obligan a cambiar el plan.",
                    "Pasemos al protocolo DAIR: los cinco requisitos exactos para retener una placa con éxito y cuándo abandonarlo de inmediato.",
                    "Veamos el manejo de clavos intramedulares infectados con el clavo recubierto de cemento y el papel limitado del sistema VAC.",
                    "Revisemos las reglas inviolables de la rifampicina contra el biofilm y la diferencia entre doce y seis semanas de antibiótico.",
                    "Repasemos la prevención basada en evidencia, incluyendo la profilaxis oportuna y el ensayo aleatorizado VANCO de vancomicina tópica.",
                    "Cerremos con la regla de oro frente a una herida que drena después del quinto día: nunca antibióticos a ciegas en consulta.",
                ],
                "cierre": "Excelente manejo de FRI. Recuerda las tres reglas salvavidas: una herida que drena sobre metal se explora en quirófano, jamás se da rifampicina sola ni con herida abierta, y un implante flojo siempre se retira. En la siguiente clase entraremos a retardo de consolidación y pseudoartrosis.",
            },
        },

        # =====================================================================
        # TEMA 3: Retardo de consolidación y pseudoartrosis
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-comp-pseudoartrosis",
            "titulo": "Retardo de consolidación y pseudoartrosis",
            "anio": "R2",
            "bloque": 5,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Weber-Cech (hipertrófica vs atrófica) y Concepto del Diamante",
            "minutos": 18,
            "preguntaInicial": "Un paciente de 32 años lleva 10 meses con una fractura diafisaria de tibia enclavada que presenta enorme callo en 'pata de elefante' pero una línea negra persistente sin puenteo: ¿necesita injerto óseo de cresta ilíaca o solo mayor estabilidad mecánica?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "intro": "Cuando una fractura deja de avanzar hacia la consolidación, el error más frecuente es 'poner injerto óseo a todo el mundo' o 'cambiar el clavo sin preguntarse por qué falló'. Resolver con maestría una pseudoartrosis exige diagnosticar qué falló exactamente —la mecánica, la biología o una infección oculta— aplicando la clasificación de Weber-Çech y el Concepto del Diamante de Giannoudis.",
                "secciones": [
                    {
                        "titulo": "Definiciones clínicas, factores de riesgo y descarte obligado de infección oculta",
                        "rotulos": [
                            "Retardo de consolidación frente a pseudoartrosis (criterio temporal y biológico)",
                            "Factores sistémicos y locales modificables (tabaco, AINEs, vitamina D, endocrino)",
                            "Regla número uno del R2: toda pseudoartrosis es SÉPTICA hasta demostrar lo contrario",
                        ],
                        "puntos": [
                            "El retardo de consolidación ocurre cuando una fractura tarda más de lo esperado para su hueso y patrón (habitualmente entre 3 y 6 meses), pero todavía muestra actividad biológica progresiva y potencial de unir sin cirugía mayor. La pseudoartrosis ('nonunion') se define clásicamente según la FDA como la ausencia de consolidación al cabo de 9 meses desde la fractura SIN progresión radiográfica en 3 meses consecutivos; sin embargo, en la práctica clínica moderna no esperamos pasivamente nueve meses si existe fractura del implante, brecha amplia, necrosis manifiesta o estancamiento claro a los 5–6 meses que ya demuestra que la fractura no consolidará sin intervención.",
                            "Antes de diseñar la cirugía investiga siempre los factores biológicos del huésped (hasta el 80% de las pseudoartrosis 'inexplicables' tienen al menos una alteración endocrina o metabólica detectable según estudios clásicos de Brinker): solicita perfil completo que incluya 25-OH vitamina D (deficiencia presente en >60% de los casos), calcio, PTH, TSH, HbA1c, albúmina/prealbúmina y testosterona en varones con hipogonadismo. Además, el TABAQUISMO es el factor modificable individual más destructivo (vasoconstricción por nicotina e hipoxia tisular que duplica o triplica el riesgo de pseudoartrosis) y debes suspenderlo estrictamente; evita también cursos prolongados de AINEs no selectivos y corticoides.",
                            "La regla de oro en toda pseudoartrosis —especialmente en fracturas abiertas previas, atróficas o tras cirugías previas— es asumir que existe una PSEUDOARTROSIS SÉPTICA OCULTA hasta descartarla: solicita PCR, VSG y biometría hemática preoperatorias (sabiendo que en gérmenes de baja virulencia como S. epidermidis o C. acnes pueden ser normales hasta en el 30%) y toma SIEMPRE 5 muestras profundas de tejido/canal en quirófano para cultivo prolongado de 14 días e histopatología.",
                        ],
                        "figura": fig_svg("r2-comp-pseudoartrosis", "Clasificación biológica de Weber-Cech y los cinco elementos del Concepto del Diamante."),
                    },
                    {
                        "titulo": "Clasificación de Weber-Çech: hipertrófica, oligotrófica, atrófica y sinovial",
                        "rotulos": [
                            "Pseudoartrosis hipertrófica ('pata de elefante' / 'casco de caballo'): biología viva, mecánica rota",
                            "Pseudoartrosis oligotrófica: biología presente, fallo de contacto o distracción",
                            "Pseudoartrosis atrófica ('punta de lápiz') y pseudoartrosis sinovial verdadera",
                        ],
                        "puntos": [
                            "La clasificación radiográfica y biológica de Weber y Çech es el mapa decisivo que dicta tu cirugía en dos segundos. Las pseudoartrosis VIABLES (hipervasculares) incluyen la HIPERTRÓFICA en 'pata de elefante' (callo abundante exuberante en ambos extremos con línea radiolúcida central) y en 'casco de caballo' (callo moderado): aquí la biología está rebosante de vida y vascularidad, pero el foco NO une por EXCESO DE MOVIMIENTO (inestabilidad mecánica por clavo delgado, placa corta o peroné intacto impidiendo compresión). Su tratamiento es puramente MECÁNICO —proporcionar estabilidad rígida y compresión (ejemplo: re-enclavado fresado de mayor diámetro o placa de compresión)—; abrir el foco y poner injerto óseo de cresta ilíaca es completamente INNECESARIO.",
                            "La pseudoartrosis OLIGOTRÓFICA también es biológicamente viable, pero muestra escaso callo porque los fragmentos quedaron separados (distracción por clavo/placa), con desplazamiento severo o interposición de partes blandas sin contacto cortical; requiere reducir y comprimir los extremos logrando estabilidad rígida (a veces con decorticación local).",
                            "En el polo opuesto están las pseudoartrosis AVASCULARES o ATRÓFICAS (extremos óseos osteopénicos, redondeados o afilados en 'punta de lápiz' sin ningún intento de callo, frecuentemente tras despegamiento perióstico agresivo, trauma de alta energía o pérdida ósea): aquí falló la biología. Ninguna placa sola bastará: requieren DOBLE INTERVENCIÓN —estímulo biológico vigoroso (resección del tejido fibroso interpuesto, apertura de los canales medulares sellados con broca, decorticación en pétalos de Judet y aporte de autoinjerto osteogénico) MÁS fijación mecánica absolutamente estable—. Finalmente, la pseudoartrosis sinovial verdadera forma una falsa cápsula articular llena de líquido sinovial que debe resecarse completamente antes de fijar.",
                        ],
                        "figura": fig_png("bases-nb3-consolidacion", "Balance entre estabilidad mecánica (strain interfragmentario) y respuesta biológica vascular en el foco de fractura."),
                        "ejercicio": {
                            "pregunta": "Un varón de 29 años tiene una fractura diafisaria de fémur enclavada hace 11 meses con un clavo delgado de 9 mm. La TC muestra abundante callo en 'pata de elefante' sin puente cortical continuo y PCR/VSG normales. ¿Cuál es el tratamiento quirúrgico de elección?",
                            "respuesta": "Recambio de clavo intramedular ('exchange nailing') con fresado progresivo del canal (al menos 2 mm más grueso, p. ej. 11–12 mm) y bloqueo estático firme; es una pseudoartrosis hipertrófica que solo necesita mayor estabilidad mecánica, sin abrir el foco ni tomar injerto de cresta ilíaca.",
                        },
                    },
                    {
                        "titulo": "El Concepto del Diamante de Giannoudis y opciones de injertos/biológicos",
                        "rotulos": [
                            "Cuatro pilares del Diamante + vascularidad local del lecho",
                            "Autoinjerto de cresta ilíaca frente a sistema RIA (Reamer-Irrigator-Aspirator)",
                            "Aloinjertos, matriz ósea desmineralizada (DBM) y BMP-2 recombinante",
                        ],
                        "puntos": [
                            "Peter Giannoudis sintetizó la biología de la reconstrucción ósea en el famoso 'Concepto del Diamante' (ampliado después a un pentágono): para que una pseudoartrosis atrófica consolide deben confluir simultáneamente 1) células osteogénicas (células madre mesenquimales y osteoblastos), 2) matriz osteoconductora (andamio tridimensional poroso), 3) factores de crecimiento osteoinductores (BMPs, PDGF, VEGF), 4) entorno mecánico estable (strain <2% o controlado) y 5) un lecho vascularizado sano y libre de infección.",
                            "El único material que reúne de manera natural las tres propiedades biológicas (osteogénico + osteoconductor + osteoinductor) es el AUTOINJERTO ÓSEO ESPONJOSO. Sus dos fuentes principales son la cresta ilíaca anterior/posterior (el clásico patrón de oro, limitado en volumen y con 10–20% de dolor residual en la zona donadora) y el aspirado intramedular femoral mediante el sistema RIA (Reamer-Irrigator-Aspirator), que cosecha de 40 a 80 mL de médula esponjosa hipercelular y rica en factores de crecimiento con menor dolor en zona donadora, vigilando cuidadosamente el sangrado intraoperatorio y no adelgazar en exceso la cortical femoral (riesgo de fractura iatrogénica del fémur donador).",
                            "Conoce bien las propiedades de los sustitutos: el aloinjerto esponjoso (banco de hueso) es únicamente osteoconductor (carece de células vivas y tiene mínima osteoinducción); la matriz ósea desmineralizada (DBM) aporta osteoconducción y ligera osteoinducción variable según lote; los cerámicos (fosfato tricálcico/hidroxiapatita) son solo osteoconductores; y la proteína morfogenética ósea recombinante humana (rhBMP-2) es un potente osteoinductor aprobado para fracturas abiertas de tibia y pseudoartrosis refractarias (teniendo presentes su alto costo y riesgo de edema/osificación heterotópica).",
                        ],
                        "figura": fig_svg("r2-comp-pseudoartrosis", "Integración de células, matriz, factores inductores, estabilidad mecánica y vascularidad en el Concepto del Diamante."),
                    },
                    {
                        "titulo": "Técnicas quirúrgicas específicas según el hueso y el tipo de pseudoartrosis",
                        "rotulos": [
                            "Recambio de clavo fresado ('exchange nailing') frente a placa de aumento",
                            "Placa de compresión dinámica (DCP/LCP), decorticación de Judet y dinamización",
                            "Osteotomía del peroné y pseudoartrosis de húmero, escafoides y cuello femoral",
                        ],
                        "puntos": [
                            "En pseudoartrosis hipertróficas diafisarias de fémur y tibia ya enclavadas, el recambio de clavo fresado ('exchange nailing', aumentando al menos 2 mm el diámetro del clavo tras fresar el canal) ofrece tasas de consolidación del 85–95% al aportar simultáneamente mucha mayor rigidez torsional y 'autoinjerto interno' proveniente del fresado. Sin embargo, si el foco está en la metáfisis ancha (zona no ístmica donde el clavo baila como un 'badajo de campana') o existe defecto cortical >30%, el recambio de clavo suele fallar: en esos casos la técnica superior es la PLACA DE AUMENTO (augmentative plating) dejando el clavo in situ y añadiendo una placa lateral compresiva que anula la inestabilidad rotacional (más injerto si es atrófica).",
                            "La simple 'dinamización' de un clavo (retirar los tornillos de bloqueo estáticos para que la carga comprima el foco) solo funciona en retardos tempranos (3–5 meses) con fractura transversa axialmente estable y contacto cortical pleno; en fracturas oblicuas o conminutas la dinamización fracasa y solo acorta o rota el hueso. En la tibia con peroné intacto que actúa como puntal lateral manteniendo abierta la brecha tibial ('fenómeno de distracción peronea'), una osteotomía oblicua de 1–2 cm del peroné medio permite que la tibia se comprima y consolide.",
                            "Recuerda tres localizaciones clásicas de examen y quirófano: en la diáfisis humeral, el estándar de oro en pseudoartrosis es la placa de compresión ancha de 4.5 mm (con al menos 8 corticales por lado) + autoinjerto (superando ampliamente al clavo); en el cuello femoral de adultos jóvenes (<60 años) con pseudoartrosis por trazo vertical de Pauwels III, una osteotomía valguizante intertrocantérica de Pauwels convierte las fuerzas de cizallamiento en compresión axial logrando consolidación en >85%; y en el escafoides con polo proximal avascular, el injerto óseo vascularizado (como Zaidemberg 1,2-ICSRA o cóndilo femoral medial) rescata la vascularidad.",
                        ],
                        "figura": fig_png("inf-nb3-femur-fuerzas", "Principios mecánicos de compresión axial, re-enclavado fresado y placa de aumento anti-rotatoria."),
                    },
                    {
                        "titulo": "Estimuladores biofísicos y cuándo evitar terapias sin sustento sólido",
                        "rotulos": [
                            "Ultrasonido pulsado de baja intensidad (LIPUS) y campos electromagnéticos (PEMF)",
                            "Evidencia del ensayo TRUST sobre LIPUS en fracturas tibiales",
                            "Por qué ningún estimulador sustituye una mecánica defectuosa o cura infección",
                        ],
                        "puntos": [
                            "Los pacientes frecuentemente preguntan por estimuladores externos de crecimiento óseo (ultrasonido pulsado de baja intensidad —LIPUS— o campos electromagnéticos pulsados —PEMF—) para 'evitar pasar de nuevo a quirófano'. Su fundamento teórico es la mecanotransducción celular y el estímulo piezoeléctrico sobre osteoblastos en retardos estables con brecha menor de 5 mm y alineación perfecta.",
                            "Sin embargo, la evidencia clínica de alta calidad exige cautela crítica: el gran ensayo aleatorizado doble ciego TRUST (BMJ 2016, más de 500 fracturas tibiales enclavadas) demostró que LIPUS NO aceleró la consolidación ni mejoró la recuperación funcional frente a placebo. Por ello, los estimuladores biofísicos tienen un papel muy limitado (eventualmente adyuvante en pacientes inoperables con retardo estable sin brecha) y JAMÁS deben retrasar la cirugía en una pseudoartrosis inestable, con brecha amplia, sinovial o infectada.",
                            "La combinación ganadora basada en evidencia sigue siendo la misma: descartar infección, corregir vitamina D/tabaco/endocrinopatías, proveer estabilidad mecánica impecable y añadir autoinjerto cuando falle la biología.",
                        ],
                        "figura": fig_png("bases-nb3-carga-implantes", "Control de la rigidez del constructo y del entorno mecánico como requisito primario de la consolidación."),
                    },
                    {
                        "titulo": "Pseudoartrosis infectada: secuencia diagnóstica y estrategia de rescate",
                        "rotulos": [
                            "Diferencia entre pseudoartrosis séptica con implante estable vs inestable",
                            "Abordaje en dos tiempos frente a compresión-distracción en un tiempo",
                            "Criterios de consolidación definitiva en TC (puenteo de 3 de 4 corticales)",
                        ],
                        "puntos": [
                            "Cuando el estudio preoperatorio o los cultivos intraoperatorios confirman una pseudoartrosis infectada, la erradicación de la infección adquiere prioridad absoluta antes de pensar en injertos masivos (un injerto esponjoso libre dentro de un foco purulento se convierte en secuestro). Si la infección es activa con aflojamiento del implante o necrosis ósea, aplica el enfoque clásico en dos tiempos: primero retiro del hardware, desbridamiento radical hasta paprika sign, 5 muestras profundas, estabilización temporal (fijador externo o clavo recubierto de cemento con antibiótico) y espaciador de Masquelet + antibióticos dirigidos; segundo tiempo de reconstrucción biológica limpia a las 6–8 semanas.",
                            "En casos muy seleccionados de pseudoartrosis infectada tibial sin pérdida masiva, algunos centros expertos realizan resección del foco séptico con acortamiento agudo compresivo del defecto (2–3 cm) mediante fijador circular y alargamiento simultáneo en una corticotomía metafisaria sana distante ('acortamiento-alargamiento' de Ilizarov).",
                            "Para confirmar objetivamente que una pseudoartrosis tratada consolidó de forma definitiva (especialmente antes de retirar un fijador o liberar deporte de impacto), la radiografía simple puede engañar por superposición del implante o injerto: la tomografía computarizada (TC) en cortes coronales y sagitales demostrando puenteo trabecular continuo en al menos TRES de las cuatro corticales (o >25–50% del área transversal sin lucidez peritornillo) es el estándar objetivo más fiable.",
                        ],
                        "figura": fig_svg("r2-comp-masquelet", "Secuencia reconstructiva en dos tiempos para pseudoartrosis séptica y defectos óseos atróficos."),
                    },
                    {
                        "titulo": "Algoritmo práctico del R2 ante una fractura que no consolida",
                        "rotulos": [
                            "Los cuatro pasos ordenados de consulta externa ante falta de consolidación",
                            "Errores quirúrgicos que perpetúan la pseudoartrosis",
                            "Comunicación clara y expectativas de recuperación",
                        ],
                        "puntos": [
                            "Ante cualquier paciente con fractura sin consolidar a los 5–9 meses ejecuta siempre estos cuatro pasos ordenados: 1) descarta infección (clínica + PCR/VSG/BH + plan de 5 cultivos profundos); 2) corrige biología sistémica (suspende tabaco, normaliza vitamina D/Ca/PTH/TSH/HbA1c); 3) solicita TC para clasificar objetivamente en hipertrófica, oligotrófica o atrófica y medir brecha/alineación; y 4) diseña tu cirugía atacando la causa exacta (estabilidad pura en hipertrófica; biología + estabilidad rígida en atrófica).",
                            "Evita cuatro trampas clásicas: operar una pseudoartrosis atrófica con solo un clavo más grueso sin abrir ni injertar; hacer recambio de clavo en una zona metafisaria ancha donde hacía falta placa de aumento; olvidar liberar un peroné intacto que mantiene abierta la tibia; y poner injerto sin haber tomado 5 cultivos profundos.",
                            "Explica desde el inicio al paciente que el cese absoluto del tabaco y el cumplimiento del protocolo de carga progresiva son tan determinantes como la habilidad del cirujano.",
                        ],
                        "figura": fig_png("bases-nb3-remodelacion", "Vigilancia tomográfica de puentes corticales continuos hasta la remodelación definitiva tras cirugía de pseudoartrosis."),
                    },
                ],
                "guias": [
                    {"nombre": "Giannoudis PV et al. — Fracture Healing: The Diamond Concept (Injury)", "anio": 2007, "url": "https://pubmed.ncbi.nlm.nih.gov/17825835/"},
                    {"nombre": "Brinker MR et al. — Metabolic and Endocrine Abnormalities in Patients With Nonunions (JBJS)", "anio": 2007, "url": "https://pubmed.ncbi.nlm.nih.gov/17473131/"},
                    {"nombre": "Busse JW et al. — Re-evaluation of Low Intensity Pulsed Ultrasound in Treatment of Tibial Fractures (TRUST Trial, BMJ)", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/27797787/"},
                ],
            },
            "tarjetas": [
                card(1, "¿Cuál es la definición clásica de la FDA de pseudoartrosis frente a retardo de consolidación?", "Retardo: >3–6 meses con progreso lento aún activo. Pseudoartrosis (FDA): >=9 meses sin consolidación y sin progreso radiográfico en 3 meses consecutivos."),
                card(2, "¿Cuál es la primera causa que DEBE descartarse antes de operar cualquier pseudoartrosis atrófica o inesperada?", "Pseudoartrosis séptica oculta (PCR, VSG, BH preoperatorios + 5 cultivos profundos intraoperatorios incubados hasta 14 días)."),
                card(3, "¿Qué anomalía metabólica se encuentra en >60% de los pacientes con pseudoartrosis 'inexplicables' según Brinker?", "Deficiencia de vitamina D (25-OH vitamina D), seguida de alteraciones tiroideas, paratiroideas y descontrol glucémico; además del tabaquismo."),
                card(4, "¿Qué falla en una pseudoartrosis HIPERTRÓFICA ('pata de elefante') de Weber-Cech y cuál es su tratamiento?", "La biología está viva pero falta ESTABILIDAD mecánica; requiere fijación más rígida/compresión (p. ej. recambio de clavo fresado o placa compresiva) SIN necesidad de injerto óseo."),
                card(5, "¿Qué falla en una pseudoartrosis ATRÓFICA ('punta de lápiz') y qué doble intervención exige?", "Fallan la biología (extremos avasculares) y la mecánica; exige estímulo biológico (decorticación + autoinjerto/RIA/Masquelet) MÁS estabilidad mecánica rígida."),
                card(6, "¿Cuáles son los elementos del Concepto del Diamante de Giannoudis?", "Células osteogénicas, matriz osteoconductora, factores osteoinductores, estabilidad mecánica y vascularidad del lecho."),
                card(7, "¿Qué ventajas y precauciones tiene el sistema RIA (Reamer-Irrigator-Aspirator) para cosechar autoinjerto?", "Obtiene gran volumen (40–80 mL) de autoinjerto muy celular con menos dolor que la cresta ilíaca; vigilar sangrado y no adelgazar la cortical femoral (riesgo de fractura iatrogénica)."),
                card(8, "¿Cuándo es superior la placa de aumento ('augmentative plating') al recambio de clavo fresado?", "En pseudoartrosis metafisarias (zonas no ístmicas donde el clavo no controla la rotación) o con defectos corticales extensos."),
                card(9, "¿Qué es el 'fenómeno de distracción peronea' en pseudoartrosis tibial y cómo se resuelve?", "Un peroné intacto o consolidado que impide la compresión axial de la tibia; se resuelve con osteotomía oblicua de 1–2 cm del peroné medio."),
                card(10, "¿Cuál es la cirugía reconstructiva de elección en una pseudoartrosis de cuello femoral Pauwels III en un adulto joven (<55–60 años)?", "Osteotomía intertrocantérica valguizante de Pauwels, que convierte las fuerzas de cizallamiento en compresión axial logrando consolidación >85%."),
                card(11, "¿Qué demostró el ensayo aleatorizado TRUST (BMJ 2016) sobre el ultrasonido pulsado (LIPUS) en tibia?", "Que LIPUS no aceleró la consolidación ni mejoró los desenlaces funcionales frente a placebo en fracturas tibiales enclavadas."),
                card(12, "¿Qué criterio en TC confirma objetivamente la consolidación definitiva tras cirugía de pseudoartrosis?", "Puenteo trabecular continuo en al menos 3 de las 4 corticales evaluadas en reconstrucciones coronales y sagitales."),
            ],
            "preguntas": [
                preg(1, "Un hombre de 34 años operado hace 10 meses con clavo intramedular delgado por fractura diafisaria transversa de tibia presenta dolor mecánico al cargar y una radiografía con abundante callo exuberante en 'pata de elefante' pero una línea radiolúcida central sin puenteo (PCR/VSG normales). ¿Cuál es el tratamiento quirúrgico más adecuado?", [
                    ("Recambio de clavo intramedular con fresado progresivo colocando un clavo >=2 mm más grueso y bloqueo estable (sin necesidad de abrir el foco ni tomar injerto de cresta ilíaca).", True, "Correcto: es una pseudoartrosis hipertrófica con biología excelente que únicamente requiere mayor estabilidad mecánica."),
                    ("Resecar el callo en pata de elefante y colocar un espaciador de cemento PMMA.", False, "El callo hipertrófico es tejido biológicamente vivo valioso; jamás se reseca en ausencia de infección."),
                    ("Dejar el mismo clavo delgado e inyectar únicamente plasma rico en plaquetas.", False, "No corrige la inestabilidad mecánica causante del fallo."),
                    ("Colocar un yeso largo sin operar durante 6 meses más.", False, "A los 10 meses con clavo inestable requiere estabilización definitiva."),
                ]),
                preg(2, "Una mujer de 52 años fumadora presenta a los 11 meses una fractura diafisaria de húmero sin consolidar: en la radiografía los extremos óseos lucen afilados en 'punta de lápiz', osteopénicos y sin ningún callo, con la placa original rota. ¿Cuál es la estrategia correcta?", [
                    ("Cese de tabaco, perfil metabólico (vitamina D/TSH/Ca), descartar infección con 5 cultivos profundos, resecar tejido fibroso, abrir canales medulares, aportar autoinjerto esponjoso y fijar rígidamente con placa de compresión de 4.5 mm.", True, "Correcto: una pseudoartrosis atrófica exige abordar la biología (autoinjerto + decorticación + huésped), descartar sepsis y dar compresión mecánica rígida."),
                    ("Colocar un clavo intramedular no fresado sin abrir el foco ni injertar.", False, "Una pseudoartrosis atrófica avascular no consolidará sin aporte biológico ni apertura de canales."),
                    ("Prescribir ultrasonido pulsado (LIPUS) y ortesis Sarmiento.", False, "Inútil ante placa rota y extremos atróficos."),
                    ("Amputación por encima del codo.", False, "Completamente injustificada en una pseudoartrosis humeral reconstruible."),
                ]),
                preg(3, "Un paciente de 39 años con fractura de fémur distal metafisario tratada con clavo retrógrado desarrolla una pseudoartrosis oligotrófica a los 10 meses; en la fluoroscopia el clavo 'baila' en la metáfisis ancha permitiendo micromovimiento rotacional. ¿Qué técnica quirúrgica ofrece la mayor tasa de consolidación?", [
                    ("Placa de aumento ('augmentative plating') lateral con compresión dejando el clavo intramedular in situ, más autoinjerto si existe brecha.", True, "Correcto: en zonas metafisarias anchas no ístmicas, el recambio de clavo sigue bailando; la placa de aumento neutraliza la rotación de inmediato."),
                    ("Dinamización del clavo retirando todos los tornillos distales.", False, "Aumentaría todavía más la inestabilidad rotacional."),
                    ("Recambio por un clavo exactamente del mismo diámetro.", False, "No resuelve la holgura en la metáfisis ancha."),
                    ("Observación 12 meses más sin intervención.", False, "Una pseudoartrosis metafisaria inestable no consolidará sola."),
                ]),
                preg(4, "Un varón de 38 años sufre pseudoartrosis aséptica del cuello femoral 8 meses después de fijación con tornillos canulados de una fractura vertical Pauwels tipo III, sin necrosis avascular en la RM. ¿Cuál es el procedimiento de preservación articular de elección?", [
                    ("Osteotomía intertrocantérica valguizante de Pauwels fijada con placa angulada o DHS.", True, "Correcto: horizontaliza el plano de fractura convirtiendo el cizallamiento en compresión axial con >85% de consolidación y preservación de la cabeza propia."),
                    ("Prótesis total de cadera primaria de inmediato en un varón de 38 años con cabeza viable.", False, "En jóvenes con cabeza femoral viable sin artrosis, la osteotomía valguizante preserva la cadera nativa."),
                    ("Retirar los tornillos y dejar en reposo en cama 3 meses.", False, "Empeoraría el varo y colapso."),
                    ("Artrodesis de cadera.", False, "Innecesariamente incapacitante cuando existe osteotomía reconstructiva exitosa."),
                ]),
                preg(5, "¿Qué estudio de laboratorio metabólico-endocrino tiene la MAYOR prevalencia de anormalidad en pacientes con pseudoartrosis inexplicables según la serie clásica de Brinker?", [
                    ("Deficiencia de 25-OH vitamina D.", True, "Correcto: presente en más del 60% de los pacientes con pseudoartrosis evaluados metabólicamente."),
                    ("Elevación de ácido úrico sérico.", False, "No es un determinante clásico de pseudoartrosis."),
                    ("Hiperbilirrubinemia aislada.", False, "No es el trastorno predominante."),
                    ("Hiponatremia leve.", False, "No causa pseudoartrosis ósea."),
                ]),
                preg(6, "Al comparar sustitutos óseos según el Concepto del Diamante, ¿cuál de los siguientes materiales posee simultáneamente propiedades osteogénicas, osteoconductoras y osteoinductoras?", [
                    ("Autoinjerto óseo esponjoso fresco (cresta ilíaca o aspirado intramedular RIA).", True, "Correcto: solo el autoinjerto fresco aporta células vivas (osteogénesis), matriz trabecular (osteoconducción) y factores de crecimiento (osteoinducción)."),
                    ("Aloinjerto esponjoso liofilizado de banco de hueso.", False, "Es esencialmente osteoconductor (sin células vivas)."),
                    ("Cerámica pura de fosfato tricálcico.", False, "Es exclusivamente osteoconductora."),
                    ("Cemento acrílico de polimetilmetacrilato (PMMA).", False, "Es un polímero inerte sin ninguna de las tres propiedades biológicas."),
                ]),
                preg(7, "Un paciente operado de fractura de tibia con placa tiene consolidación completa del peroné a los 5 meses, pero la tibia mantiene una brecha de 3 mm sin progresión (retardo de consolidación en varo leve). ¿Qué procedimiento sencillo elimina el efecto de puntal lateral que impide la compresión axial tibial?", [
                    ("Osteotomía oblicua de 1 a 2 cm de la diáfisis media del peroné.", True, "Correcto: libera la distracción ejercida por el peroné intacto permitiendo la compresión axial de la tibia."),
                    ("Colocar una segunda placa rígida en el peroné.", False, "Empeoraría aún más el efecto puntal."),
                    ("Resección completa de la cabeza del peroné.", False, "Lesiona el ligamento colateral lateral y pone en riesgo el nervio peroneo común."),
                    ("Artrodesis tibioastragalina.", False, "Totalmente irrelevante para una diáfisis tibial."),
                ]),
                preg(8, "En una pseudoartrosis diafisaria que fue tratada con autoinjerto y placa compresiva, ¿qué estudio ofrece el criterio más objetivo para confirmar consolidación definitiva antes de autorizar carga irrestricta o deporte?", [
                    ("Tomografía computarizada (TC) en reconstrucciones coronales y sagitales demostrando puenteo trabecular continuo en >=3 de 4 corticales.", True, "Correcto: la TC supera la superposición de implantes e injertos y cuantifica con precisión el puenteo cortical real."),
                    ("Ecografía simple de partes blandas.", False, "El ultrasonido no atraviesa la cortical ósea para valorar puenteo trabecular interno."),
                    ("Radiografía simple oblicua única sin lateral.", False, "Frecuentemente sobreestima o subestima la consolidación por superposición."),
                    ("Gammagrafía ósea exclusivamente.", False, "La captación persiste elevada meses después aunque ya exista unión o incluso en pseudoartrosis hipertrófica."),
                ]),
            ],
            "caso": {
                "titulo": "Pseudoartrosis atrófica de tibia distal 10 meses después de fractura abierta",
                "intro": "Un paciente de 44 años fumador sufrió hace 10 meses una fractura abierta Gustilo II de tercio distal de tibia tratada con clavo intramedular. Hoy refiere dolor persistente al apoyar; sus heridas están cerradas sin fístula ni eritema.",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "La radiografía y TC muestran extremos tibiales afilados sin callo (pseudoartrosis atrófica) y rotura de uno de los tornillos de bloqueo distales. ¿Cuál es el estudio preoperatorio indispensable antes de planificar la cirugía reconstructiva?",
                        "opciones": [
                            {"t": "Descartar infección oculta (PCR, VSG, BH + plan de 5 cultivos profundos en quirófano), pedir perfil metabólico (25-OH vitamina D, TSH, Ca, PTH, HbA1c, albúmina) y exigir suspensión absoluta del tabaco.", "ok": True, "next": "n2", "fb": "Exacto: en una fractura abierta previa que evoluciona a pseudoartrosis atrófica, el riesgo de infección indolente oculta supera el 20–30% y el tabaco/vitamina D bloquean la consolidación."},
                            {"t": "Llevarlo directo a quirófano mañana sin laboratorios y solo dinamizar el clavo quitando los tornillos distales.", "ok": False, "next": "n1", "fb": "Dinamizar una pseudoartrosis atrófica distal con tornillo roto fracasa casi siempre y omite descartar sepsis oculta."},
                            {"t": "Indicar ultrasonido pulsado LIPUS por 6 meses.", "ok": False, "next": "n1", "fb": "LIPUS no repara una falla mecánica con tornillo roto ni una pseudoartrosis atrófica."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "La PCR y VSG resultan normales y la vitamina D está en 11 ng/mL (inicias reposición y el paciente suspende el tabaco). Entras a quirófano, tomas 5 muestras profundas (tinción de Gram y congelación <5 PMN/campo sin datos de infección) y retiras el clavo roto. ¿Qué estrategia reconstructiva aplicas para esta pseudoartrosis atrófica metafisaria distal?",
                        "opciones": [
                            {"t": "Resecar tejido fibroso, abrir ambos canales medulares, realizar decorticación biológica, aportar autoinjerto esponjoso abundante (RIA o cresta ilíaca) y dar fijación mecánica rígida compresiva (placa bloqueada anatómica o doble columna/clavo + placa).", "ok": True, "next": "n3", "fb": "Correcto: combinas estímulo biológico completo (Concepto del Diamante) con estabilidad mecánica rígida adaptada a la metáfisis distal."},
                            {"t": "Colocar solo un clavo nuevo del mismo tamaño sin abrir el foco ni colocar injerto.", "ok": False, "next": "n2", "fb": "Sin estímulo biológico ni control rotacional metafisario, una pseudoartrosis atrófica distal volverá a fallar."},
                            {"t": "Dejar la tibia en yeso sin implantes por 4 meses.", "ok": False, "next": "n2", "fb": "Totalmente inestable y condenado al fracaso."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "A los 5 días, los cultivos prolongados reportan crecimiento de Staphylococcus epidermidis en 3 de las 5 muestras profundas tomadas durante la cirugía (pseudoartrosis séptica indolente desenmascarada). Tu fijación nueva está completamente estable y la herida impecable. ¿Qué haces?",
                        "opciones": [
                            {"t": "Coordinar con infectología terapia antimicrobiana dirigida contra S. epidermidis incluyendo rifampicina combinada (por haber hardware nuevo estable y herida seca) durante 12 semanas mientras vigilas estrechamente la consolidación.", "ok": True, "next": "fin", "fb": "Excelente: precisamente por eso tomamos siempre 5 cultivos profundos en pseudoartrosis aparentemente asépticas; tratar precozmente un patógeno de baja virulencia con fijación estable logra altas tasas de curación y consolidación."},
                            {"t": "Ignorar los 3 cultivos positivos porque la herida se ve bonita por fuera.", "ok": False, "next": "n3", "fb": "Tres de cinco muestras profundas con el mismo germen es criterio confirmatorio de FRI; ignorarlo causará fracaso tardío."},
                            {"t": "Retirar inmediatamente toda la placa y el autoinjerto hoy mismo al día 5 sin dar oportunidad a antibióticos dirigidos.", "ok": False, "next": "n3", "fb": "Con desbridamiento ya hecho, fijación estable, germen de baja virulencia sensible y herida cerrada, la terapia antibiofilm dirigida es el estándar."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: aplicaste el protocolo metabólico y microbiológico completo, combinaste biología y mecánica rígida en una pseudoartrosis atrófica y rescataste una infección indolente desenmascarada por tus 5 cultivos profundos.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "Hablemos de uno de los diagnósticos que más satisfacciones da resolver bien en ortopedia: el retardo de consolidación y la pseudoartrosis. Hoy vas a dominar la regla de oro de Weber y Cech —saber en dos segundos si a una fractura le falta mecánica o le falta biología—, el Concepto del Diamante y por qué siempre debes buscar infección oculta.",
                "puentes": [
                    "Empecemos por las definiciones clínicas, los factores modificables como vitamina D y tabaco, y la regla de oro contra la infección oculta.",
                    "Entremos a Weber y Cech: la enorme diferencia de manejo entre una pata de elefante hipertrófica y una punta de lápiz atrófica.",
                    "Revisemos el Concepto del Diamante de Giannoudis y cómo elegir entre cresta ilíaca, RIA, aloinjerto y BMP-2.",
                    "Pasemos a las técnicas quirúrgicas por hueso: recambio de clavo, placa de aumento, osteotomía del peroné y Pauwels en cuello femoral.",
                    "Analicemos objetivamente la evidencia de estimuladores externos como LIPUS tras el ensayo clínico TRUST.",
                    "Veamos el manejo de la pseudoartrosis infectada y cómo confirmar la curación definitiva con tomografía de cuatro corticales.",
                    "Cerremos con el algoritmo en cuatro pasos para no equivocarte nunca ante una fractura que dejó de avanzar.",
                ],
                "cierre": "Excelente dominio de pseudoartrosis. Llévate esta fórmula grabada: hipertrófica pide estabilidad sin injerto; atrófica pide biología más estabilidad rígida; y toda pseudoartrosis exige 5 cultivos profundos y perfil de vitamina D. En la siguiente clase estudiaremos consolidación viciosa y discrepancia de longitud.",
            },
        },

        # =====================================================================
        # TEMA 4: Consolidación viciosa y discrepancia de longitud
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-comp-viciosa-discrepancia",
            "titulo": "Consolidación viciosa y discrepancia de longitud",
            "anio": "R2",
            "bloque": 5,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Principios de Paley (CORA), osteotomías y escalera de discrepancia",
            "minutos": 18,
            "preguntaInicial": "Al planificar una osteotomía correctora de tibia para una consolidación viciosa en varo de 18°, ¿qué ocurre con el eje mecánico si realizas el corte óseo 5 centímetros LEJOS del CORA sin añadir traslación compensatoria?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "intro": "Una fractura que consolidó en mala posición (consolidación viciosa o malunion) altera los vectores de carga de las articulaciones vecinas acelerando la artrosis y provocando cojera o pérdida funcional. Dominar los principios geométricos de Dror Paley (eje mecánico y CORA), la selección de osteotomías y la escalera de manejo de la discrepancia de longitud (LLD) te da el lenguaje universal de la reconstrucción de extremidades.",
                "secciones": [
                    {
                        "titulo": "Principios geométricos de Paley: eje mecánico, ángulos articulares y CORA",
                        "rotulos": [
                            "Telemetría en carga y desviación del eje mecánico (MAD)",
                            "Ángulos de orientación articular estándar (mLDFA, mMPTA, LDTA, PPTA)",
                            "Definición de CORA y las tres reglas de las osteotomías de Paley",
                        ],
                        "puntos": [
                            "El análisis moderno de cualquier deformidad coronal o sagital del miembro inferior comienza con una telemetría panorámica en bipedestación con ambas rótulas mirando estrictamente hacia adelante (corrigiendo discrepancia con bloques bajo el pie corto para nivelar la pelvis). El eje mecánico global se traza desde el centro de la cabeza femoral hasta el centro del plafón tibial del tobillo: normalmente pasa ligeramente medial al centro de la rodilla (Desviación del Eje Mecánico o MAD de 8 ± 7 mm medial). Si la línea pasa muy hacia medial existe sobrecarga en VARO del compartimento medial; si pasa hacia lateral existe sobrecarga en VALGO del compartimento lateral.",
                            "Para saber con exactitud qué hueso alberga la deformidad, aplica el test de malorientación midiendo los ángulos articulares mecánicos respecto al eje mecánico de cada segmento: en el plano coronal el mLDFA (ángulo femoral distal lateral mecánico) mide 87° (85–90°), el mMPTA (ángulo tibial proximal medial mecánico) mide 87° (85–90°) y el mLDTA (ángulo tibial distal lateral) mide 89° (86–92°); en el plano sagital el PDFA (femoral distal posterior) mide ~83° y el PPTA (pendiente tibial proximal posterior) mide ~81°. El punto exacto donde se intersectan el eje proximal y el eje distal del hueso deformado se llama CORA (Centro de Rotación de la Angulación).",
                            "Graba las dos reglas de oro de las osteotomías de Paley: Primera regla —si realizas la osteotomía exactamente EN el nivel del CORA y colocas la bisagra en su borde, una corrección angular pura alinea automáticamente ambos ejes sin necesidad de trasladar el hueso—. Segunda regla —si por razones anatómicas (mala piel, placa previa o articulación muy cercana) debes hacer la osteotomía LEJOS del CORA, la corrección angular pura dejará una deformidad secundaria en bayoneta ('traslación') que desalinea el eje mecánico, por lo que es OBLIGATORIO combinar angulación más TRASLACIÓN compensatoria en el sitio de la osteotomía—.",
                        ],
                        "figura": fig_svg("r2-comp-cora-discrepancia", "Principios de Paley (MAD, mLDFA, mMPTA, CORA) y escalera terapéutica de discrepancia de longitud."),
                    },
                    {
                        "titulo": "Consolidación viciosa: umbrales clínicos por hueso y tipos de osteotomías",
                        "rotulos": [
                            "Tolerancias clínicas en fémur, tibia, radio distal y antebrazo",
                            "Osteotomía en cuña de apertura frente a cuña de cierre y en domo",
                            "Malrotación oculta: detección por TC rotacional y corrección",
                        ],
                        "puntos": [
                            "No toda consolidación viciosa radiográfica se opera: la decisión depende de los síntomas, la demanda funcional y el riesgo real de artrosis secundaria. En miembro inferior suelen considerarse quirúrgicamente sintomáticas o de riesgo artrósico las deformidades coronales mayores de 5–10° (especialmente varo tibial o valgo femoral con MAD fuera de los compartimentos centrales), angulaciones sagitales >10–15°, malrotación >10–15° (peor tolerada la rotación interna) o acortamiento >2 cm. En miembro superior, la consolidación viciosa de radio distal con pérdida de inclinación palmar (>15–20° dorsal) o acortamiento radial (>3–5 mm) causa impactación cubitocarpiana y pérdida de pronosupinación; en diáfisis de antebrazo la pérdida del arco radial >10° bloquea directamente la supinación.",
                            "Al elegir la geometría de la osteotomía compara tres opciones: la osteotomía en CUÑA DE APERTURA (ej. tibial proximal medial para varo) evita resecar hueso, aporta 5–10 mm de longitud y no requiere osteotomía del peroné, pero crea una brecha que tarda más en consolidar (requiere placa bloqueada rígida +/- injerto si >10–12 mm) y aumenta ligeramente la pendiente tibial posterior si no se cuida el plano sagital; la osteotomía en CUÑA DE CIERRE (ej. lateral tibial) logra contacto óseo inmediato con rápida consolidación pero acorta ligeramente la extremidad y requiere osteotomía peronea o liberación tibioperonea; y la osteotomía en DOMO o semicircular permite gran corrección sin perder ni ganar longitud.",
                            "Recuerda finalmente que la malrotación diafisaria (por ejemplo, tras enclavado cerrado de fémur o tibia) es invisible en radiografías simples: si el paciente camina con el pie muy hacia adentro o hacia afuera tras consolidar un fémur o tibia, solicita una TC rotacional comparativa bilateral (cuello femoral vs cóndilos femorales; meseta tibial vs eje bimaleolar) para cuantificar los grados exactos a desrotar.",
                        ],
                        "figura": fig_png("inf-nb3-tibia-clavo", "Alineación tridimensional de la tibia y corrección de ejes coronales, sagitales y rotacionales."),
                        "ejercicio": {
                            "pregunta": "Durante la corrección aguda en quirófano de una consolidación viciosa severa en VALGO de rodilla de 25° mediante osteotomía varizante distal femoral o proximal tibial, ¿qué estructura neurológica corre mayor riesgo al estirar súbitamente el lado lateral?",
                            "respuesta": "El nervio peroneo común (al rodear el cuello del peroné); ante correcciones grandes de valgo (especialmente con alargamiento o >15–20°) se prefiere corrección gradual con fijador circular o descompresión profiláctica del nervio peroneo.",
                        },
                    },
                    {
                        "titulo": "Evaluación clínica y radiográfica de la discrepancia de longitud de miembros inferiores (LLD)",
                        "rotulos": [
                            "Discrepancia verdadera frente a aparente (oblicuidad pélvica / contractura)",
                            "Test de los bloques en bipedestación: el método clínico más preciso",
                            "Predicción de discrepancia final en niños: método del multiplicador de Paley",
                        ],
                        "puntos": [
                            "Al evaluar a un paciente que refiere 'una pierna más corta', distingue primero la discrepancia VERDADERA (diferencia real de longitud ósea medida desde la espina ilíaca anterosuperior —EIAS— hasta el maléolo medial) de la discrepancia APARENTE (medida desde el ombligo hasta el maléolo medial, producida por oblicuidad pélvica, escoliosis o contractura fija en aducción/abducción de cadera con huesos de igual longitud). Las causas más frecuentes de LLD verdadera en R2 son consolidación viciosa con acortamiento postraumático, arresto fisario postraumático o postinfeccioso, sobrecrecimiento postfractura femoral, hemimelias congénitas y hemihipertrofia.",
                            "En el consultorio, el método clínico más reproducible y funcional NO es la cinta métrica (sujeta a error por tejido adiposo), sino el TEST DE LOS BLOQUES EN BIPEDESTACIÓN: con el paciente de pie, rodillas completamente extendidas y ambos pies planos, colocas progresivamente tablas calibradas de 0.5 cm bajo el pie corto hasta nivelar exactamente ambas crestas ilíacas y espinas ilíacas posterosuperiores mientras el paciente siente confort equilibrado. Para la medición definitiva previa a cirugía se utiliza telemetría panorámica en carga con regla calibrada o sistema radiográfico biplanar de baja radiación EOS.",
                            "En niños con fisis abiertas es indispensable predecir cuál será la discrepancia al alcanzar la MADUREZ ESQUELÉTICA (y no solo cuánto mide hoy), porque la diferencia crece proporcionalmente cada año si una fisis está dañada. Además de las tablas clásicas de Green-Anderson y el gráfico de línea recta de Moseley, el método más rápido en consulta es el Multiplicador de Paley (multiplica la discrepancia actual por un factor tabulado según sexo y edad cronológica/ósea) y la regla aritmética simple de Menelaus (el fémur distal crece ~9 mm/año y la tibia proximal ~6 mm/año hasta los 14 años en niñas y 16 años en niños).",
                        ],
                        "figura": fig_svg("r2-comp-cora-discrepancia", "Evaluación funcional de LLD y predicción de crecimiento remanente para elegir epifisiodesis frente a alargamiento."),
                    },
                    {
                        "titulo": "Escalera terapéutica de la discrepancia de longitud (<2 cm, 2–5 cm y >5 cm)",
                        "rotulos": [
                            "Menor de 2 cm: observación o plantilla/alza de calzado",
                            "De 2 a 5 cm en niños en crecimiento: epifisiodesis contralateral oportuna",
                            "Mayor de 5 cm (o adultos sintomáticos >2–3 cm): alargamiento óseo por distracción",
                        ],
                        "puntos": [
                            "La toma de decisiones en discrepancia de longitud sigue una escalera clara basada en la discrepancia FINAL proyectada en la madurez esquelética (o actual en adultos). Para discrepancias menores de 2.0 cm, el cuerpo compensa habitualmente sin alteración significativa de la marcha ni dolor lumbar: se indica observación o una plantilla interna discreta (hasta 1–1.5 cm dentro del zapato; más de 1.5 cm requiere alza externa en la suela) solo si el paciente percibe molestia.",
                            "Para discrepancias proyectadas entre 2.0 y 5.0 cm en un niño con crecimiento remanente adecuado (y talla adulta esperada aceptable), el tratamiento más seguro, económico y de mínima morbilidad es la EPIFISIODESIS CONTRALATERAL (detener temporalmente con placas en 8 o permanentemente con técnica percutánea de brocado/curetaje de la fisis distal del fémur y/o proximal de la tibia de la pierna LARGA en el momento exacto calculado para que la pierna corta la alcance al finalizar el crecimiento). En adultos con discrepancia de 2 a 4 cm en el fémur, un acortamiento agudo del fémur largo (con clavo intramedular) es una alternativa ocasional si el paciente no desea un alargamiento prolongado (máximo ~4–5 cm en fémur y ~2–3 cm en tibia por debilidad del cuádriceps).",
                            "Para discrepancias proyectadas MAYORES de 5.0 cm (o en adultos con >2.5–3 cm que desean ganar estatura o corregir deformidad asociada), el tratamiento reconstructivo de elección es el ALARGAMIENTO ÓSEO mediante distracción osteogénica (en casos congénitos extremos >15–20 cm con pie no funcional puede valorarse la adaptación protésica temprana o reconstrucción escalonada en dos etapas durante la infancia).",
                        ],
                        "figura": fig_svg("r2-comp-cora-discrepancia", "Umbrales prácticos de manejo de discrepancia de longitud según la magnitud proyectada a la madurez."),
                    },
                    {
                        "titulo": "Distracción osteogénica: principios de Ilizarov, fijadores hexápodos y clavos magnéticos",
                        "rotulos": [
                            "Los cuatro pasos biológicos de Ilizarov (corticotomía, latencia, distracción y consolidación)",
                            "Fijadores externos circulares hexápodos frente a clavos intramedulares magnéticos (PRECICE)",
                            "Complicaciones mayores durante el alargamiento y cómo prevenirlas",
                        ],
                        "puntos": [
                            "Gavriil Ilizarov descubrió la ley de 'tensión-estrés': la tracción gradual y rítmica sobre hueso vivo estimula neogénesis ósea intramembranosa y adaptación simultánea de músculos, vasos y nervios. Su protocolo consta de cuatro fases rigurosas: 1) corticotomía metafisaria de baja energía (múltiples perforaciones con broca fría completadas con osteótomo fino preservando el periostio y la circulación medular, nunca sierra oscilante que quema el hueso); 2) fase de LATENCIA de 5 a 7 días (permite organizar el hematoma y neovascularización inicial); 3) fase de DISTRACCIÓN a razón de 1.0 mm al día fraccionado en cuatro incrementos de 0.25 mm cada 6 horas (más rápido genera quistes/fallo de regenerado; más lento provoca consolidación prematura); y 4) fase de CONSOLIDACIÓN, que dura aproximadamente el DOBLE del tiempo de distracción hasta que el regenerado mineraliza sólidamente en 3 de 4 corticales.",
                            "Hoy contamos con dos plataformas tecnológicas complementarias: los fijadores externos circulares hexápodos asistidos por computadora (como Taylor Spatial Frame, insuperables para corregir simultáneamente deformidades multiplanares complejas en 6 ejes + alargamiento en tibia o niños con fisis abiertas) y los CLAVOS INTRAMEDULARES MOTORIZADOS MAGNÉTICOS (como PRECICE, activados desde el exterior con un controlador magnético indoloro sobre la piel), que eliminan las infecciones de pines, cicatrices y rigidez muscular externa, convirtiéndose en el estándar de oro para alargamientos femorales y tibiales puros en adolescentes maduros y adultos.",
                            "Durante todo alargamiento vigila activamente cinco complicaciones críticas: infección del trayecto de los pines (fijadores externos), contractura articular progresiva (equino de tobillo al alargar tibia; flexo de rodilla o subluxación de cadera/rodilla al alargar fémur —exige fisioterapia diaria intensa y férulas nocturnas; si aparece subluxación articular se detiene de inmediato el alargamiento—), neuropraxia por tracción (nervio peroneo), consolidación prematura y regenerado pobre (que requiere disminuir el ritmo a 0.5 mm/día o técnica de 'acordeón').",
                        ],
                        "figura": fig_png("proc-nb3-fijador-tibia", "Estabilidad circular y cuidado meticuloso de trayectos de pines y movilidad articular durante la distracción osteogénica."),
                    },
                    {
                        "titulo": "Consolidación viciosa de radio distal y miembro superior: impacto funcional",
                        "rotulos": [
                            "Consolidación viciosa dorsal de radio distal: osteotomía correctora con placa volar",
                            "Síndrome de impactación cubitocarpiana y articulación radiocubital distal (ARCD)",
                            "Osteotomía correctora de cúbito varo o antebrazo guiada por planificación 3D",
                        ],
                        "puntos": [
                            "En el miembro superior las consolidaciones viciosas afectan menos la carga axial pero comprometen severamente la precisión y rotación. La consolidación viciosa más frecuente es la del radio distal con inclinación dorsal >15–20°, pérdida de inclinación radial y varianza cubital positiva (>3–4 mm): el paciente consulta por dolor en el borde cubital de la muñeca (síndrome de impactación cubitocarpiana), prominencia de la cabeza cubital, pérdida de pronosupinación y debilidad de prensión.",
                            "El tratamiento definitivo en pacientes activos sin artrosis radiocarpiana avanzada es la osteotomía correctora en cuña de apertura dorsal o volar del radio distal fijada con placa bloqueada volar (colocando primero los tornillos distales paralelos a la inclinación articular deseada para usar la propia placa como guía angular automática que reduce la diáfisis a su inclinación palmar normal de 10–12°), acompañada de injerto óseo solo si el defecto cortical dorsal supera 10 mm o hueso osteoporótico.",
                            "En consolidaciones viciosas complejas de antebrazo (ambos huesos) que bloquean la pronosupinación, la planificación virtual 3D con guías de corte personalizadas impresas en 3D ha revolucionado la precisión de las osteotomías biplanares y desrotadoras, devolviendo arcos funcionales de rotación que antes eran casi imposibles a ojo.",
                        ],
                        "figura": fig_png("sup-nb3-radio-distal", "Restauración de la inclinación palmar, altura radial y congruencia radiocubital distal en consolidaciones viciosas de muñeca."),
                        "ejercicio": {
                            "pregunta": "Un adulto de 34 años con fractura de radio distal tratada con yeso hace 8 meses consulta por dolor en el lado cubital de la muñeca y pérdida de supinación. La Rx muestra 25° de inclinación dorsal y +5 mm de varianza cubital positiva sin artrosis. ¿Cuál es la cirugía más anatómica?",
                            "respuesta": "Osteotomía correctora de apertura del radio distal fijada con placa bloqueada volar restaurando la inclinación palmar (~11°), la altura radial y la congruencia de la articulación radiocubital distal.",
                        },
                    },
                    {
                        "titulo": "Checklist preoperatorio del R2 en corrección de deformidades",
                        "rotulos": [
                            "Documentación obligatoria antes de cualquier osteotomía electiva",
                            "Reglas de seguridad neurovascular y síndrome compartimental post-osteotomía",
                            "Planificación de rehabilitación para conservar rango articular",
                        ],
                        "puntos": [
                            "Antes de ejecutar cualquier osteotomía correctora electiva asegúrate de tener completos cinco elementos: telemetría panorámica en bipedestación con rótulas al frente (más proyección lateral larga); TC rotacional si existe duda clínica de malrotación; dibujo preoperatorio exacto del CORA, nivel de corte, ángulo de corrección y traslación si procede; evaluación de la integridad cutánea y pulsos distales; y consentimiento realista explicando plazos de consolidación (3–4 meses en osteotomía aguda; 6–12 meses en alargamiento).",
                            "En quirófano, controla el eje mecánico final con el cable del electrocauterio desde el centro de la cabeza femoral al centro del tobillo; protege siempre el nervio peroneo en correcciones de valgo y vigila estrictamente los compartimentos de la pierna en las primeras 24–48 horas post-osteotomía tibial.",
                            "Recuerda que un hueso perfectamente derecho con una rodilla o tobillo rígidos es un mal resultado funcional: la fisioterapia precoz supervisada para conservar extensión completa de rodilla y dorsiflexión del tobillo es parte inseparable del éxito quirúrgico.",
                        ],
                        "figura": fig_png("inf-nb3-femur-fuerzas", "Verificación del eje mecánico final y preservación de la función articular en cirugía reconstructiva de extremidades."),
                    },
                ],
                "guias": [
                    {"nombre": "Paley D — Principles of Deformity Correction (Springer Reference / PubMed Review)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/31157731/"},
                    {"nombre": "PMC — Limb Length Discrepancy: Evaluation, Prediction, and Management", "anio": 2021, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC8229743/"},
                    {"nombre": "PubMed — Magnetic Intramedullary Lengthening Nails (PRECICE): Systematic Review of Outcomes", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32049679/"},
                ],
            },
            "tarjetas": [
                card(1, "¿Cuáles son los valores normales de MAD, mLDFA y mMPTA en una telemetría en carga?", "MAD: ~8 mm medial al centro de la rodilla; mLDFA: 87° (85–90°); mMPTA: 87° (85–90°)."),
                card(2, "¿Qué es el CORA según Dror Paley y qué ocurre si realizas la osteotomía LEJOS del CORA sin traslación?", "CORA = Centro de Rotación de la Angulación (intersección de ejes proximal y distal). Operar lejos del CORA sin añadir traslación compensatoria crea una deformidad secundaria en bayoneta que desalinea el eje mecánico."),
                card(3, "¿Cuál es la diferencia entre discrepancia de longitud VERDADERA y APARENTE?", "Verdadera: diferencia real ósea (EIAS a maléolo medial). Aparente: diferencia funcional (ombligo a maléolo medial) causada por oblicuidad pélvica, escoliosis o contractura de cadera."),
                card(4, "¿Cuál es el método clínico más preciso en consultorio para cuantificar una discrepancia de longitud?", "El test de los bloques en bipedestación (colocando tablas calibradas bajo el pie corto hasta nivelar crestas ilíacas con rodillas extendidas)."),
                card(5, "Resume la escalera terapéutica de discrepancia de longitud proyectada a la madurez (<2 cm, 2–5 cm, >5 cm).", "<2 cm: observar o alza/plantilla; 2–5 cm en niño en crecimiento: epifisiodesis contralateral; >5 cm (o adultos sintomáticos >2.5–3 cm): alargamiento óseo por distracción."),
                card(6, "¿Cuánto crecen por año el fémur distal y la tibia proximal según la regla de Menelaus?", "Fémur distal ~9 mm/año (70%) y tibia proximal ~6 mm/año (55–60%), hasta los 14 años en niñas y 16 años en niños."),
                card(7, "¿Cuáles son las cuatro fases biológicas de la distracción osteogénica de Ilizarov y el ritmo estándar?", "1) Corticotomía de baja energía, 2) Latencia (5–7 días), 3) Distracción a 1 mm/día (4 × 0.25 mm cada 6 h), 4) Consolidación (~doble del tiempo de distracción)."),
                card(8, "¿Por qué se evita la sierra oscilante al hacer una corticotomía de alargamiento?", "Porque el calor de la sierra produce necrosis térmica del borde óseo y daña la circulación endóstica/perióstica provocando un regenerado pobre."),
                card(9, "¿Qué ventaja principal tienen los clavos intramedulares magnéticos (PRECICE) sobre los fijadores externos?", "Eliminan infecciones de pines, dolor por transfixión muscular y cicatrices cutáneas, mejorando confort y movilidad articular en alargamientos puros de adolescentes/adultos."),
                card(10, "¿Qué nervio corre mayor riesgo al corregir agudamente una deformidad severa en VALGO de rodilla?", "El nervio peroneo común (al rodear el cuello del peroné); en valgos severos conviene corrección gradual o descompresión peronea profiláctica."),
                card(11, "¿Qué estudio diagnostica y cuantifica exactamente una malrotación diafisaria de fémur o tibia?", "La tomografía computarizada (TC) rotacional comparativa bilateral (cuello vs cóndilos femorales; meseta tibial vs eje bimaleolar)."),
                card(12, "¿Qué síntoma y qué cirugía definen la consolidación viciosa dorsal clásica del radio distal?", "Dolor cubital por síndrome de impactación cubitocarpiana y pérdida de pronosupinación; se trata con osteotomía correctora fijada con placa bloqueada volar."),
            ],
            "preguntas": [
                preg(1, "Al planificar una osteotomía correctora de tibia para un varo diafisario de 15°, decides hacer el corte óseo 6 cm proximal al CORA por una cicatriz cutánea adherida en el foco. Para lograr un eje mecánico normal al final de la cirugía, ¿qué debes realizar en el sitio de la osteotomía?", [
                    ("Combinar la corrección angular de 15° con una TRASLACIÓN compensatoria del fragmento distal (regla 2 de Paley).", True, "Correcto: toda osteotomía realizada lejos del CORA requiere traslación compensatoria para evitar una deformidad en bayoneta que mantenga el MAD alterado."),
                    ("Realizar únicamente corrección angular pura sin traslación.", False, "Dejaría el eje mecánico desplazado medial o lateralmente."),
                    ("Acortar la tibia 4 cm adicionales.", False, "Generaría una discrepancia de longitud innecesaria."),
                    ("Fijar sin corregir el ángulo y poner una plantilla.", False, "No resuelve el varo mecánico."),
                ]),
                preg(2, "Un niño de 11 años sufrió un arresto fisario postraumático del fémur distal derecho. Mediante el multiplicador de Paley proyectas una discrepancia final al terminar el crecimiento de 3.4 cm, con una talla adulta predicha de 1.76 m y sin deformidad angular. ¿Cuál es el tratamiento de menor morbilidad y mejor perfil riesgo-beneficio?", [
                    ("Epifisiodesis contralateral oportuna del fémur distal izquierdo sano.", True, "Correcto: para discrepancias proyectadas entre 2 y 5 cm en un niño con crecimiento remanente y buena talla predicha, la epifisiodesis contralateral es el estándar de oro."),
                    ("Alargamiento inmediato con fijador circular de 8 cm.", False, "Sobretratamiento innecesario con mucha mayor morbilidad para 3.4 cm."),
                    ("Observación sin intervención hasta que llegue a los 18 años y luego amputación.", False, "Totalmente absurdo e injustificado."),
                    ("Alza externa de 3.5 cm permanente desde ahora sin valorar cirugía.", False, "Un alza de 3.5 cm es incómoda e inestable en un niño candidato ideal a una epifisiodesis ambulatoria sencilla."),
                ]),
                preg(3, "Un adulto de 24 años presenta una discrepancia de longitud verdadera de 6.5 cm en el fémur derecho (secuela de fractura conminuta) sin deformidad angular compleja ni infección. ¿Cuál es el método moderno con mayor confort y menor tasa de infecciones de partes blandas para alargar ese fémur?", [
                    ("Corticotomía femoral y alargamiento gradual con clavo intramedular motorizado magnético (como PRECICE).", True, "Correcto: en alargamientos femorales puros de >5 cm en adultos maduros, el clavo magnético evita pines transcutáneos, infecciones de trayecto y rigidez del cuádriceps."),
                    ("Acortamiento agudo de 6.5 cm del fémur sano contralateral.", False, "Acortar más de 4–5 cm el fémur produce debilidad permanente del cuádriceps y pérdida estética excesiva de estatura."),
                    ("Alza interna de 6.5 cm dentro de un tenis comercial.", False, "Físicamente imposible dentro del calzado y biomecánicamente pésimo."),
                    ("Epifisiodesis del fémur sano a los 24 años.", False, "A los 24 años las fisis están completamente cerradas."),
                ]),
                preg(4, "Durante un alargamiento tibial de 5 cm con fijador externo circular, ¿cuál es el ritmo biológico estándar de distracción según Ilizarov tras los 5–7 días de latencia?", [
                    ("1.0 mm por día fraccionado en cuatro incrementos de 0.25 mm cada 6 horas.", True, "Correcto: la distracción fraccionada de 1 mm/día optimiza la osificación intramembranosa del regenerado y la adaptación neurovascular."),
                    ("5.0 mm de golpe una vez por semana.", False, "Rompe el regenerado vascular provocando quistes, dolor intenso y lesión nerviosa."),
                    ("0.1 mm por día durante 2 años.", False, "Un ritmo excesivamente lento provoca consolidación prematura bloqueando el alargamiento."),
                    ("Alargamiento agudo intraoperatorio de 5 cm el primer día.", False, "Destruye vasos, nervios y piel provocando isquemia y parálisis."),
                ]),
                preg(5, "A las 4 semanas de un alargamiento femoral de 6 cm, notas que el paciente perdió progresivamente la extensión de rodilla (flexo de 25°) y en la radiografía lateral la tibia comienza a subluxarse hacia posterior respecto al fémur. ¿Cuál es la acción inmediata?", [
                    ("Detener de inmediato el alargamiento (y si hace falta revertir unos milímetros), intensificar fisioterapia y ferulización en extensión, y solo reanudar tras restaurar congruencia articular.", True, "Correcto: la subluxación articular durante un alargamiento es una urgencia biomecánica; continuar distrayendo provoca luxación irreversible y daño cartilaginoso."),
                    ("Aumentar la distracción a 2 mm/día para terminar más rápido.", False, "Aceleraría la luxación completa de la rodilla."),
                    ("Ignorar la subluxación porque se corrige sola al quitar el fijador.", False, "Una subluxación no tratada evoluciona a luxación fija y artrosis catastrófica."),
                    ("Suspender toda fisioterapia para que no duela.", False, "La falta de estiramiento agrava la contractura de isquiotibiales y la subluxación."),
                ]),
                preg(6, "En la telemetría de un paciente de 42 años con dolor medial de rodilla tras consolidación viciosa tibial, el eje mecánico pasa 35 mm medial al centro de la rodilla, el mLDFA mide 87° y el mMPTA mide 75°. ¿Dónde reside la deformidad y qué tipo de desviación es?", [
                    ("Deformidad en VARO localizada en la TIBIA proximal (mMPTA disminuido de 87° a 75°, con fémur normal).", True, "Correcto: mLDFA 87° confirma fémur normal, mientras mMPTA <85° localiza exactamente el varo en la tibia proximal."),
                    ("Deformidad en valgo del fémur distal.", False, "El fémur es normal (87°) y el eje desplazado medialmente indica varo."),
                    ("Deformidad en varo del fémur proximal.", False, "El mLDFA normal descarta desviación femoral distal."),
                    ("Alineación completamente normal.", False, "35 mm de MAD medial y mMPTA de 75° representan un varo severo con sobrecarga medial."),
                ]),
                preg(7, "Un paciente consolidó una fractura diafisaria de fémur tras enclavado cerrado, pero al caminar su pie derecho apunta 30 grados hacia adentro chocando con el izquierdo, aunque las radiografías AP y lateral lucen completamente rectas. ¿Qué estudio confirma y mide exactamente la deformidad?", [
                    ("Tomografía computarizada (TC) rotacional bilateral comparando la versión del cuello femoral respecto al eje bicondíleo posterior.", True, "Correcto: la malrotación femoral es invisible en Rx simples y se cuantifica exactamente mediante TC rotacional comparativa."),
                    ("Radiografía panorámica AP en carga exclusivamente.", False, "No mide torsión axial en el plano transverso."),
                    ("Gammagrafía ósea de cuerpo entero.", False, "No evalúa geometría rotacional."),
                    ("Electromiografía del nervio ciático.", False, "El problema es torsión ósea mecánica, no neuropatía."),
                ]),
                preg(8, "Comparando una osteotomía tibial proximal medial en cuña de apertura frente a una lateral en cuña de cierre para corregir un genu varo, ¿qué característica técnica distingue a la cuña de apertura medial?", [
                    ("Evita la osteotomía del peroné, preserva stock óseo y aporta ligero alargamiento, aunque requiere placa bloqueada estable y cuidado para no incrementar la pendiente tibial posterior.", True, "Correcto: es la técnica preferida actualmente cuando no se desea acortar ni tocar el peroné/nervio peroneo."),
                    ("Acorta la pierna 2 cm y obliga a resecar la cabeza del peroné.", False, "Al contrario, alarga ligeramente y respeta el peroné."),
                    ("No requiere ninguna fijación interna porque cierra sola.", False, "Al abrir una cuña sin contacto cortical medial exige placa bloqueada rígida."),
                    ("Está contraindicada en deformidades de tibia proximal.", False, "Es precisamente una de las osteotomías más utilizadas en tibia proximal."),
                ]),
            ],
            "caso": {
                "titulo": "Consolidación viciosa tibial en varo y acortamiento tras fractura diafisaria",
                "intro": "Un hombre de 32 años acude 14 meses después de una fractura cerrada de tibia izquierda manejada con yeso en otra institución. Refiere dolor progresivo en la cara interna de la rodilla y sensación de cojera.",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "En el test de los bloques necesitas 1.5 cm bajo el pie izquierdo para nivelar las crestas ilíacas. ¿Qué estudio radiográfico solicitas para planificar exactamente la corrección?",
                        "opciones": [
                            {"t": "Telemetría panorámica de miembros inferiores en bipedestación con rótulas estrictamente al frente (más proyección lateral larga y TC rotacional si sospechas torsión), midiendo MAD, mLDFA, mMPTA y CORA.", "ok": True, "next": "n2", "fb": "Exacto: el análisis sistemático de Paley en carga define con precisión el nivel, magnitud y plano de la deformidad."},
                            {"t": "Solo una radiografía localizada de la rodilla izquierda en decúbito supino.", "ok": False, "next": "n1", "fb": "Una placa corta en decúbito oculta el eje mecánico global y no permite ubicar el CORA."},
                            {"t": "Resonancia magnética exclusiva sin radiografías de ejes.", "ok": False, "next": "n1", "fb": "La RM no mide ángulos mecánicos en carga."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "La telemetría muestra consolidación sólida con un CORA en el tercio proximal-medio de la tibia (14° de varo puro, sin malrotación en clínica, mLDFA normal 87°, acortamiento real de 1.2 cm). La piel sobre el CORA es completamente sana. ¿Qué técnica ofrece la corrección más limpia y directa?",
                        "opciones": [
                            {"t": "Osteotomía en cuña de apertura medial centrada exactamente EN el CORA (corrige los 14° de varo sin deformidad en bayoneta y recupera gran parte del acortamiento de 1.2 cm), fijada con placa bloqueada estable.", "ok": True, "next": "n3", "fb": "Correcto: operar en el CORA con cuña de apertura corrige simultáneamente el varo y gran parte del acortamiento sin tocar el peroné ni generar traslación secundaria."},
                            {"t": "Osteotomía en cuña de cierre lateral 8 cm lejos del CORA sin traslación.", "ok": False, "next": "n2", "fb": "Aumentaría aún más el acortamiento y dejaría una traslación secundaria por operar lejos del CORA."},
                            {"t": "Colocar una prótesis total de rodilla a los 32 años.", "ok": False, "next": "n2", "fb": "Totalmente contraindicada en un joven de 32 años con una deformidad extraarticular corregible."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "En quirófano abres la cuña medial de 14°. ¿Cómo confirmas objetivamente antes de terminar de bloquear los tornillos distales que lograste la alineación deseada?",
                        "opciones": [
                            {"t": "Con el cable del electrocauterio tenso bajo fluoroscopia desde el centro de la cabeza femoral hasta el centro del tobillo, verificando que cruce el centro/punto de Fujisawa de la rodilla y comprobando la pendiente sagital tibial.", "ok": True, "next": "fin", "fb": "Excelente: el control del eje mecánico global y la pendiente sagital en sala evita hipo o hipercorrecciones indeseadas."},
                            {"t": "Calculando el ángulo a ojo por el contorno externo de la pierna cubierta de campos.", "ok": False, "next": "n3", "fb": "La apreciación visual bajo campos estériles tiene errores de más de 5–8 grados."},
                            {"t": "Esperando a la radiografía postoperatoria del mes siguiente para ver si quedó derecha.", "ok": False, "next": "n3", "fb": "La verificación fluoroscópica intraoperatoria es obligatoria antes de cerrar."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: mediste con precisión mediante Paley y bloques, centraste una cuña de apertura en el CORA recuperando eje y longitud, y verificaste el eje mecánico global en quirófano.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "En esta clase aprendemos el lenguaje geométrico de la cirugía reconstructiva: consolidación viciosa y discrepancia de longitud. Vas a dominar las reglas de Dror Paley y el CORA, la escalera de manejo de discrepancias desde plantillas hasta clavos magnéticos, y las leyes biológicas de Ilizarov para alargar huesos de forma segura.",
                "puentes": [
                    "Empecemos por la telemetría en carga, los ángulos mecánicos normales y las dos reglas de oro del CORA.",
                    "Veamos los umbrales de tolerancia clínica por hueso, la diferencia entre cuña de apertura y cierre, y cómo cazar malrotaciones con TC.",
                    "Pasemos a la evaluación de la discrepancia de longitud con el test de los bloques y el método del multiplicador de Paley.",
                    "Ordenemos la escalera terapéutica: menos de dos centímetros, dos a cinco centímetros con epifisiodesis y más de cinco con alargamiento.",
                    "Entremos a la distracción osteogénica de Ilizarov, los fijadores hexápodos, los clavos magnéticos PRECICE y sus alertas críticas.",
                    "Revisemos brevemente la consolidación viciosa del radio distal y cómo la placa volar sirve como guía correctora.",
                    "Cerremos con el checklist preoperatorio y la comprobación intraoperatoria del eje mecánico con cable de electrocauterio.",
                ],
                "cierre": "Excelente dominio reconstructivo. Recuerda: osteotomía lejos del CORA exige traslación, el test de los bloques manda en consulta, de 2 a 5 cm en niños piensa en epifisiodesis y en Ilizarov el ritmo mágico es un milímetro al día dividido en cuatro. Cerremos el bloque cinco con SDRC y osificación heterotópica.",
            },
        },

        # =====================================================================
        # TEMA 5: Síndrome de dolor regional complejo (SDRC) y osificación heterotópica
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-comp-sdrc-oh",
            "titulo": "Síndrome de dolor regional complejo (SDRC) y osificación heterotópica",
            "anio": "R2",
            "bloque": 5,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Criterios de Budapest en SDRC y clasificación/profilaxis de OH",
            "minutos": 18,
            "preguntaInicial": "Una mujer de 58 años presenta a las 6 semanas de una fractura de radio distal dolor urente desproporcionado, alodinia al roce de la ropa, mano edematosa brillante y osteopenia moteada en la radiografía: ¿qué diagnóstico estableces con los criterios de Budapest y por qué NO debes operarla durante este brote?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "intro": "Dos complicaciones postraumáticas y postoperatorias pueden arruinar incluso una osteosíntesis radiográficamente perfecta si el residente no las previene ni las reconoce a tiempo: el síndrome de dolor regional complejo (SDRC), que paraliza la extremidad por dolor neuropático e inflamación neurogénica, y la osificación heterotópica (OH), que encierra una articulación sana en un bloque sólido de hueso ectópico.",
                "secciones": [
                    {
                        "titulo": "Síndrome de dolor regional complejo (SDRC): fisiopatología, tipos y criterios de Budapest",
                        "rotulos": [
                            "SDRC tipo I (distrofia simpática refleja) frente a tipo II (causalgia)",
                            "Los criterios clínicos de Budapest: cuatro categorías de síntomas y signos",
                            "Fase caliente inflamatoria frente a fase fría atrófica y signo de Sudeck",
                        ],
                        "puntos": [
                            "El síndrome de dolor regional complejo (SDRC) es una condición dolorosa regional crónica multifactorial (inflamación neurogénica exagerada, disfunción vasomotora autonómica y sensibilización central medular/cortical) que aparece característicamente tras un trauma menor o fractura —su disparador ortopédico número uno es la fractura de radio distal (incidencia de 1–8%), seguido de fracturas de tobillo/pie y cirugías de mano/rodilla, especialmente cuando hubo inmovilización apretada o dolor mal controlado—. Se divide en Tipo I (~90%, antes llamado distrofia simpática refleja o atrofia de Sudeck: sin lesión demostrable de un tronco nervioso mayor) y Tipo II (~10%, causalgia: tras lesión confirmada de un nervio periférico específico como el mediano o el ciático).",
                            "El diagnóstico es estrictamente CLÍNICO mediante los Criterios de Budapest (IASP, sensibilidad 99% y especificidad ~68–79%), que exigen cuatro condiciones: 1) dolor continuo desproporcionado en intensidad o duración al evento desencadenante; 2) el paciente debe reportar al menos UN SÍNTOMA en tres de las cuatro categorías —sensitiva (hiperestesia o alodinia), vasomotora (asimetría de temperatura o cambios de coloración), sudomotora/edema (edema o cambios de sudoración) y motora/trófica (debilidad, temblor, distonía, rigidez articular o cambios en piel, vello o uñas)—; 3) el médico debe objetivar en la exploración al menos UN SIGNO en dos o más de esas cuatro categorías; y 4) que ningún otro diagnóstico explique mejor los hallazgos (descartando siempre infección oculta, trombosis, síndrome del túnel carpiano agudo o compresión mecánica de un tornillo).",
                            "Clínicamente suele evolucionar desde una fase temprana 'caliente' (extremidad roja, tibia, muy edematosa y sudorosa por inflamación neurogénica) hacia una fase tardía 'fría' (extremidad pálida o cianótica, fría, piel lisa brillante, atrofia muscular y rigidez articular severa). Aunque ninguna prueba de laboratorio o imagen es indispensable para el diagnóstico, las radiografías simples a partir de las 4–8 semanas muestran clásicamente osteopenia periarticular parcheada o moteada ('osteoporosis manchada de Sudeck') y la gammagrafía ósea trifásica muestra hipercaptación periarticular difusa en la fase tardía.",
                        ],
                        "figura": fig_svg("r2-comp-sdrc-oh", "Criterios diagnósticos de Budapest en SDRC y clasificación/profilaxis de la osificación heterotópica."),
                    },
                    {
                        "titulo": "Prevención basada en evidencia y manejo multidisciplinario del SDRC",
                        "rotulos": [
                            "Prevención primaria: vitamina C 500–1,000 mg/día (ensayos Zollinger) y yesos cómodos",
                            "Los cuatro pilares del tratamiento: rehabilitación activa, fármacos, intervencionismo y psicología",
                            "Regla quirúrgica de oro: evitar cirugías electivas durante un brote activo de SDRC",
                        ],
                        "puntos": [
                            "La mejor herramienta del traumatólogo contra el SDRC es la prevención temprana: primero, jamás toleres un yeso apretado ni un dolor desproporcionado tras una reducción (un paciente que llama al día siguiente con dolor pulsátil incontrolable en un yeso necesita abrir el yeso HOY, no más analgésicos); segundo, fomenta movilidad activa temprana de los dedos no inmovilizados desde el día uno; y tercero, la guía AAOS de fracturas de radio distal respalda con evidencia moderada la prescripción de VITAMINA C oral (500 a 1,000 mg diarios durante 50 días desde el trauma, basada en los ensayos aleatorizados de Zollinger y cols.) por su efecto antioxidante estabilizador endotelial que reduce la incidencia de SDRC.",
                            "Una vez establecido el SDRC, el diagnóstico precoz (<3 meses) mejora dramáticamente la posibilidad de remisión completa mediante un enfoque MULTIDISCIPLINARIO en cuatro frentes: 1) rehabilitación funcional especializada (nunca estiramientos pasivos brutales que disparan el dolor; se utilizan desensibilización progresiva, baños de contraste, carga progresiva suave e IMAGINERÍA MOTORA GRADUADA / terapia en espejo para reentrenar la corteza somatosensorial); 2) farmacoterapia temprana: curso corto decreciente de corticoides orales en la fase caliente inflamatoria aguda, neuromoduladores para dolor neuropático (gabapentina, pregabalina o amitriptilina/duloxetina) y bifosfonatos (alendronato, neridronato o pamidronato, que han demostrado analgesia sustancial en ensayos clínicos de SDRC temprano); 3) manejo intervencionista con Clínica del Dolor (bloqueos del ganglio estrellado en miembro superior o simpático lumbar en inferior para abrir una ventana indolora de fisioterapia, o estimulación de cordones posteriores en casos refractarios); y 4) apoyo psicológico cognitivo-conductual.",
                            "Regla quirúrgica sagrada: EVITA realizar cirugías electivas (como retiro de placas o liberaciones tendinosas) en una extremidad con SDRC activo inflamatorio porque el trauma quirúrgico reenciende violentamente la cascada neurogénica. Si una cirugía es absolutamente inevitable (por ejemplo, atrapamiento demostrado del nervio mediano o infección), realízala únicamente tras apagar el brote agudo bajo bloqueo nervioso regional continuo y cobertura profiláctica con vitamina C.",
                        ],
                        "figura": fig_png("sup-nb3-radio-distal", "Prevención del SDRC tras fracturas de radio distal mediante reducción anatómica, yesos sin compresión y vitamina C."),
                        "ejercicio": {
                            "pregunta": "¿Qué dosis y duración de vitamina C oral cuenta con respaldo en ensayos aleatorizados (Zollinger) y guía AAOS para disminuir el riesgo de SDRC tras una fractura de radio distal?",
                            "respuesta": "Vitamina C 500 a 1,000 mg al día por vía oral durante 50 días iniciada desde el momento de la fractura.",
                        },
                    },
                    {
                        "titulo": "Osificación heterotópica (OH): fisiopatología y pacientes de altísimo riesgo",
                        "rotulos": [
                            "Definición: hueso lamelar maduro en tejidos blandos (diferente de calcificación distrófica)",
                            "Fenómeno zonal y diferenciación frente a osteosarcoma parostal",
                            "Los cinco grupos de riesgo extremo que exigen profilaxis activa",
                        ],
                        "puntos": [
                            "La osificación heterotópica (OH) es la formación anormal de HUESO LAMELAR MADURO histológicamente normal (con trabéculas y médula ósea) dentro de músculos, cápsulas o fascias donde normalmente no existe hueso, impulsada por la diferenciación aberrante de células madre mesenquimales locales bajo estímulo inflamatorio y de proteínas BMP tras trauma o cirugía. No debe confundirse con una simple calcificación distrófica amorfa (como en tendinitis calcificante) porque la OH posee arquitectura ósea verdadera.",
                            "Un concepto patológico y radiográfico clásico para no confundir la OH postraumática ('miositis osificante traumática') con un sarcoma óseo maligno (osteosarcoma parostal o extraesquelético) es el FENÓMENO ZONAL: en la OH benigna la maduración y calcificación ocurren DE AFUERA HACIA ADENTRO (una cáscara periférica bien osificada y delimitada rodeando un centro más radiolúcido e inmaduro, separada de la cortical ósea por una línea radiolúcida), exactamente lo opuesto al osteosarcoma (que calcifica densamente en el centro con bordes periféricos difusos e invasivos). Jamás biopsies innecesariamente una miositis osificante temprana en fase inmadura, pues su alta celularidad puede ser malinterpretada por el patólogo como sarcoma.",
                            "Identifica de inmediato a los cinco grupos de alto riesgo para OH: 1) fracturas de acetábulo operadas por abordajes posteriores/extensivos (Kocher-Langenbeck o iliofemoral extendido, con incidencia histórica >30–40% sin profilaxis); 2) traumatismo craneoencefálico (TCE) grave o lesión medular (SCI), que disparan OH masiva incluso en articulaciones no traumatizadas; 3) quemaduras térmicas extensas (>20–30% SCQ); 4) luxofracturas de codo (especialmente con retraso quirúrgico o múltiples manipulaciones) y 5) amputaciones de combate por explosión y artroplastias totales de cadera en pacientes con antecedente previo de OH, espondilitis anquilosante o hiperostosis esquelética difusa idiopática (DISH).",
                        ],
                        "figura": fig_svg("r2-comp-sdrc-oh", "Diferenciación de grupos de riesgo, clasificaciones y estrategias de profilaxis en osificación heterotópica."),
                    },
                    {
                        "titulo": "Clasificaciones de Brooker (cadera) y Hastings-Graham (codo) y diagnóstico temprano",
                        "rotulos": [
                            "Clasificación de Brooker I a IV en cadera (relevancia clínica en III y IV)",
                            "Clasificación funcional de Hastings y Graham en el codo",
                            "Clínica inflamatoria precoz: imitadora de trombosis venosa profunda e infección",
                        ],
                        "puntos": [
                            "En la cadera, la clasificación radiográfica universal es la de Brooker (grados I a IV sobre proyección AP de pelvis): Grado I (islotes óseos aislados en los tejidos blandos alrededor de la cadera); Grado II (espolones óseos que nacen de la pelvis o del fémur proximal dejando una brecha >=1 cm entre superficies opuestas); Grado III (espolones con brecha <1 cm entre pelvis y fémur); y Grado IV (anquilosis ósea completa formando puente rígido de pelvis a fémur). Clínicamente, los grados I y II suelen ser asintomáticos, mientras que los grados III y IV provocan rigidez incapacitante y dolor.",
                            "En el codo se utiliza la clasificación funcional de Hastings y Graham: Clase I (OH radiográfica sin limitación funcional); Clase IIA (limitación en el plano de flexo-extensión); Clase IIB (limitación en el plano de pronosupinación por sinostosis radiocubital); Clase IIC (limitación en ambos planos); y Clase III (anquilosis ósea completa en flexo-extensión y/o pronosupinación).",
                            "En su fase temprana (2 a 6 semanas postrauma/cirugía, ANTES de que aparezca hueso visible en la radiografía simple), la OH activa produce calor local, eritema, edema firme, dolor y pérdida rápida de movilidad que imitan a la perfección una trombosis venosa profunda (TVP), una celulitis o una infección articular profunda. En esa ventana precoz la fosfatasa alcalina sérica suele elevarse notablemente y la ecografía o la gammagrafía trifásica/TC precoz confirman el diagnóstico tras descartar TVP e infección.",
                        ],
                        "figura": fig_png("inf-nb3-cadera-fracturas", "Relación de la musculatura abductora y cápsula coxofemoral donde se desarrolla la osificación heterotópica Brooker I a IV."),
                    },
                    {
                        "titulo": "Profilaxis primaria de OH: AINEs (indometacina) frente a radioterapia en dosis única",
                        "rotulos": [
                            "Indometacina 75 mg/día y celecoxib: eficacia y alerta de pseudoartrosis",
                            "Radioterapia externa en dosis única (700–800 cGy dentro de las 72 horas)",
                            "Cómo elegir entre AINEs y radioterapia según cada paciente",
                        ],
                        "puntos": [
                            "Existen dos métodos profilácticos con eficacia comprobada comparable (~85–95% de prevención en pacientes de alto riesgo): los antiinflamatorios no esteroideos (clásicamente INDOMETACINA 25 mg tres veces al día o 75 mg liberación prolongada al día durante 3 a 6 semanas, o inhibidores selectivos COX-2 como celecoxib 200 mg cada 12 horas con menor toxicidad gástrica) y la RADIOTERAPIA EXTERNA DE BAJA DOSIS en dosis única de 700 a 800 cGy (7–8 Gy) administrada en una ventana crítica de hasta 24 horas preoperatorias o dentro de las primeras 72 horas postoperatorias (porque inhibe la diferenciación temprana de las células mesenquimales pluripotenciales).",
                            "La elección entre ambos depende de dos contraindicaciones prácticas que todo R2 debe dominar: primero, los estudios clásicos en fracturas acetabulares (como Burd y cols.) demostraron que 6 semanas de indometacina INCREMENTAN significativamente el riesgo de PSEUDOARTROSIS en fracturas concomitantes de huesos largos (fémur, tibia, húmero —hasta 26% frente a 7%—), además de riesgo de úlcera gástrica e insuficiencia renal; por ello, en un politraumatizado con fractura de acetábulo + fractura de fémur/tibia o antecedente de úlcera/falla renal, la RADIOTERAPIA en dosis única (protegiendo gónadas y prótesis sin cemento si aplica) es la opción de elección superior.",
                            "Por el contrario, la indometacina o celecoxib (siempre con protector gástrico IBP) es más barata, accesible y preferida en pacientes jóvenes con fractura acetabular aislada o tras resección de OH donde no existen fracturas diafisarias asociadas ni contraindicación gastrointestinal/renal. Recuerda también que la movilización pasiva brutal forzada en pacientes con TCE o trauma de codo agrava la formación de OH; la fisioterapia debe ser activa-asistida suave sin dolor agudo.",
                        ],
                        "figura": fig_svg("r2-comp-sdrc-oh", "Selección racional entre indometacina/celecoxib y radioterapia de dosis única según fracturas concomitantes y riesgo gástrico."),
                        "ejercicio": {
                            "pregunta": "Un motociclista de 30 años es operado de una fractura acetabular por vía posterior de Kocher-Langenbeck y tiene además una fractura diafisaria de fémur enclavada la misma semana. ¿Cuál es la mejor profilaxis contra osificación heterotópica de cadera en este paciente?",
                            "respuesta": "Radioterapia externa en dosis única (700–800 cGy dentro de las primeras 72 horas postoperatorias) dirigida a la cadera, evitando un curso prolongado de indometacina que elevaría significativamente el riesgo de pseudoartrosis del fémur diafisario.",
                        },
                    },
                    {
                        "titulo": "Resección quirúrgica de la osificación heterotópica madura y prevención de recidiva",
                        "rotulos": [
                            "Cuándo operar una OH: evolución histórica frente a evidencia moderna en codo",
                            "Mapeo obligatorio con angio-TC / TC 3D para proteger vasos y nervios englobados",
                            "Profilaxis secundaria y rehabilitación temprana inmediata tras la resección",
                        ],
                        "puntos": [
                            "La cirugía de resección de una osificación heterotópica está indicada únicamente cuando causa limitación funcional incapacitante (anquilosis o pérdida severa de arco útil de cadera o codo) o compresión neurovascular (ejemplo: nervio cubital atrapado en el codo). Históricamente se esperaba de 12 a 18 meses hasta que la fosfatasa alcalina se normalizara y la gammagrafía ósea se 'enfriara' por temor a recidivas masivas; ese criterio conservador (esperar al menos 6–12 meses y estabilidad neurológica) sigue vigente sobre todo en OH neurogénica por TCE o lesión medular.",
                            "Sin embargo, en la OH postraumática pura del CODO, estudios modernos demostraron que cuando la TC muestra hueso cortical periférico maduro bien delimitado (habitualmente a los 4 a 6 meses del trauma), la resección temprana logra arcos de movilidad superiores (menos retracción capsular y degeneración cartilaginosa) sin elevar las recidivas si se combina con profilaxis postoperatoria. Antes de entrar a quirófano solicita SIEMPRE TC con reconstrucción 3D (y angio-TC si la masa abraza la arteria femoral o braquial), planifica la identificación temprana y transposición/protección del nervio cubital en codo o nervio ciático en cadera, y realiza hemostasia meticulosa (cera ósea en bordes cortados).",
                            "Inmediatamente tras resecar una OH es OBLIGATORIO administrar profilaxis secundaria (radioterapia 700–800 cGy en <72 h y/o indometacina/celecoxib 3–6 semanas) junto con movilización activa-asistida temprana desde el primer día (o férulas dinámicas progresivas) para conservar el arco ganado y evitar que el puente óseo se forme de nuevo.",
                        ],
                        "figura": fig_png("r2-sup-nb3-humero-distal", "Planificación tridimensional en el codo para liberar bloqueos por osificación heterotópica protegiendo el nervio cubital."),
                    },
                    {
                        "titulo": "Resumen integrado de guardia y consulta externa: SDRC y OH",
                        "rotulos": [
                            "Dos reflejos inmediatos que salvan función en consulta postoperatoria",
                            "Diagnósticos diferenciales críticos que nunca debes omitir",
                            "Cierre del bloque de complicaciones de fracturas",
                        ],
                        "puntos": [
                            "Dos reflejos clínicos distinguen a un R2 brillante en consulta de seguimiento: primero, ante un paciente con dolor ardoroso desproporcionado, edema y alodinia tras radio distal o tobillo, aplica de inmediato los criterios de Budapest, descarta compresión mecánica/infección, inicia vitamina C + neuromodulador + fisioterapia suave en espejo y NO lo metas a quirófano durante el brote agudo; segundo, ante un paciente con acetábulo posterior, TCE o codo luxofracturado, prescribe profilaxis de OH en las primeras 72 horas y evita manipulaciones pasivas violentas.",
                            "Recuerda siempre los grandes imitadores: el SDRC puede enmascarar un síndrome del túnel carpiano agudo o una infección de bajo grado (descarta ambos); y la OH inflamatoria temprana imita una TVP o artritis séptica (descarta ambas con Doppler/laboratorio antes de dar AINEs).",
                            "Con estas cinco clases de infecciones complejas, pseudoartrosis, consolidación viciosa, discrepancia, SDRC y OH completas el dominio del manejo de complicaciones mayores del trauma ortopédico.",
                        ],
                        "figura": fig_png("bioetica-nb3-piramide-mbe", "Prevención proactiva y manejo multidisciplinario de las complicaciones complejas del trauma musculoesquelético."),
                    },
                ],
                "guias": [
                    {"nombre": "Harden RN et al. — Validation of Proposed Diagnostic Criteria (Budapest Criteria) for Complex Regional Pain Syndrome (Pain)", "anio": 2010, "url": "https://pubmed.ncbi.nlm.nih.gov/20493633/"},
                    {"nombre": "Zollinger PE et al. — Can Vitamin C Prevent Complex Regional Pain Syndrome in Patients With Wrist Fractures? (JBJS RCT)", "anio": 2007, "url": "https://pubmed.ncbi.nlm.nih.gov/17606778/"},
                    {"nombre": "Burd TA et al. — Heterotopic Ossification Prophylaxis With Indomethacin Increases the Risk of Long-Bone Nonunion (JBJS)", "anio": 2003, "url": "https://pubmed.ncbi.nlm.nih.gov/12728035/"},
                ],
            },
            "tarjetas": [
                card(1, "¿Qué diferencia al SDRC tipo I del SDRC tipo II?", "Tipo I (~90%, distrofia simpática refleja): sin lesión confirmada de un nervio mayor. Tipo II (~10%, causalgia): con lesión confirmada de un tronco nervioso periférico."),
                card(2, "Resume los requisitos cuantitativos de los Criterios de Budapest para diagnosticar SDRC.", "Dolor desproporcionado + >=1 síntoma en 3/4 categorías + >=1 signo exploratorio en 2/4 categorías (sensitiva, vasomotora, sudomotora/edema, motora/trófica) sin otro diagnóstico que lo explique."),
                card(3, "¿Qué es la 'osteoporosis manchada de Sudeck' y cuándo aparece en SDRC?", "Osteopenia periarticular parcheada o moteada en radiografías simples que aparece a partir de las 4–8 semanas de evolución del SDRC."),
                card(4, "¿Qué medida preventiva farmacológica cuenta con ensayos aleatorizados (Zollinger) para reducir SDRC en fractura de radio distal?", "Vitamina C oral 500 a 1,000 mg diarios durante 50 días desde el trauma (sumado a evitar yesos apretados y movilizar dedos temprano)."),
                card(5, "¿Qué tratamientos han demostrado mayor beneficio en el SDRC temprano (<3 meses)?", "Fisioterapia suave + imaginería motora graduada/terapia en espejo, curso corto de corticoides en fase caliente, neuromoduladores (gabapentina/pregabalina), bifosfonatos y bloqueos simpáticos si refractario."),
                card(6, "¿Por qué deben evitarse las cirugías electivas en una extremidad con SDRC activo?", "Porque el estímulo nociceptivo quirúrgico reenciende violentamente la inflamación neurogénica y agrava irreversiblemente el dolor y la rigidez."),
                card(7, "¿Qué es el 'fenómeno zonal' que distingue la miositis osificante / OH benigna del osteosarcoma parostal?", "La OH madura y calcifica de AFUERA hacia ADENTRO (cáscara periférica densa y centro radiolúcido), lo opuesto al osteosarcoma (centro denso y periferia invasiva)."),
                card(8, "Resume los cuatro grados de la clasificación de Brooker de osificación heterotópica en cadera.", "I: islotes en tejidos blandos; II: espolones con brecha >=1 cm; III: espolones con brecha <1 cm; IV: anquilosis ósea completa pelvis-fémur (III y IV son clínicamente limitantes)."),
                card(9, "¿Cuáles son los cinco grandes grupos de riesgo elevado para osificación heterotópica?", "Fractura acetabular (abordaje posterior/extensivo), TCE o lesión medular, quemaduras extensas, luxofracturas de codo y amputaciones por explosión/artroplastia en DISH o EA."),
                card(10, "¿Cuáles son los dos regímenes estándar de profilaxis primaria de OH?", "Indometacina 75 mg/día (o celecoxib) por 3–6 semanas, O radioterapia externa dosis única de 700–800 cGy dentro de las primeras 72 horas postoperatorias."),
                card(11, "¿Por qué se prefiere radioterapia sobre indometacina en un paciente con fractura acetabular MÁS fractura de fémur o tibia?", "Porque 6 semanas de indometacina elevan significativamente la tasa de pseudoartrosis en huesos largos concomitantes (estudio de Burd)."),
                card(12, "¿Qué dos medidas son obligatorias inmediatamente después de resecar quirúrgicamente una OH madura?", "Profilaxis secundaria (radioterapia 700–800 cGy en <72 h y/o AINE) y movilización activa-asistida temprana para prevenir la recurrencia del puente óseo."),
            ],
            "preguntas": [
                preg(1, "Una mujer de 60 años a las 7 semanas de una fractura de radio distal tratada con yeso refiere dolor urente severo, alodinia al simple roce de la sábana, mano hinchada con sudoración excesiva, piel brillante y rigidez de todos los dedos. En la exploración confirmas asimetría térmica, edema, hiperalgesia y limitación articular, sin infección ni compresión del túnel carpiano. ¿Qué criterio diagnóstico se cumple?", [
                    ("Criterios clínicos de Budapest para SDRC tipo I (cumple dolor desproporcionado, síntomas en >=3/4 categorías y signos en >=2/4 categorías sin lesión de nervio mayor).", True, "Correcto: diagnóstico estrictamente clínico mediante Budapest; el manejo precoz multidisciplinario mejora radicalmente el pronóstico."),
                    ("SDRC tipo II por haber sido tratada con yeso.", False, "El tipo II requiere lesión demostrada de un tronco nervioso periférico mayor."),
                    ("Osificación heterotópica Hastings III.", False, "No hay masa ósea heterotópica ni bloqueo mecánico óseo."),
                    ("Consolidación viciosa simple sin compromiso neuropático.", False, "El dolor urente, alodinia, cambios sudomotores y vasomotores son patognomónicos de SDRC."),
                ]),
                preg(2, "En la paciente anterior con SDRC tipo I en fase aguda caliente (7 semanas de evolución), ¿cuál de las siguientes conductas es INCORRECTA y empeoraría gravemente su cuadro?", [
                    ("Programar cirugía electiva inmediata para exploración abierta y manipulaciones pasivas forzadas bajo anestesia.", True, "Correcto (es la conducta incorrecta): operar o manipular agresivamente durante un brote activo de SDRC dispara la inflamación neurogénica y agrava el dolor y la rigidez."),
                    ("Iniciar un curso corto decreciente de corticoides orales y neuromodulador (gabapentina o pregabalina).", False, "Es una estrategia farmacológica adecuada en la fase inflamatoria caliente."),
                    ("Referir a fisioterapia especializada en desensibilización, imaginería motora graduada y terapia en espejo.", False, "Es el pilar rehabilitador basado en evidencia."),
                    ("Considerar bifosfonatos o bloqueo del ganglio estrellado con Clínica del Dolor si no responde.", False, "Ambas son intervenciones respaldadas en SDRC refractario."),
                ]),
                preg(3, "Una paciente de 55 años llega a urgencias con fractura cerrada de radio distal que reduces anatómicamente e inmovilizas sin compresión. ¿Qué medida profiláctica farmacológica sencilla ha demostrado en ensayos aleatorizados reducir el riesgo de SDRC?", [
                    ("Vitamina C oral 500 a 1,000 mg diarios durante 50 días.", True, "Correcto: respaldada por los ensayos aleatorizados de Zollinger y recomendada por la guía AAOS de radio distal."),
                    ("Indometacina 75 mg diarios durante 6 semanas.", False, "La indometacina es profilaxis de osificación heterotópica, no de SDRC, y puede frenar la consolidación."),
                    ("Radioterapia de 800 cGy en la muñeca.", False, "Inapropiada para SDRC."),
                    ("Dicloxacilina oral durante 30 días.", False, "No tiene ningún papel en la prevención del SDRC."),
                ]),
                preg(4, "Un paciente de 40 años operado hace 3 semanas de una fractura acetabular por abordaje posterior desarrolla dolor, aumento de volumen firme, calor y pérdida rápida de movilidad en la cadera operada, con fosfatasa alcalina elevada. El Doppler venoso descarta TVP y los cultivos/PCR no sugieren sepsis. ¿Qué entidad temprana sospechas?", [
                    ("Osificación heterotópica (OH) en fase inflamatoria precoz.", True, "Correcto: a las 2–6 semanas la OH activa imita clínicamente una TVP o infección antes de osificarse claramente en la radiografía."),
                    ("Osteosarcoma parostal fulminante.", False, "No aparece a las 3 semanas de una cirugía acetabular."),
                    ("Síndrome de dolor regional complejo tipo II.", False, "No cursa con masa profunda firme y fosfatasa alcalina elevada tras acetábulo posterior."),
                    ("Necrosis avascular tardía colapsada.", False, "La NAV tarda meses o años en colapsar."),
                ]),
                preg(5, "Al revisar una radiografía AP de pelvis de un paciente con antecedente de traumatismo craneoencefálico y cirugía de cadera observas dos grandes espolones óseos que nacen del ilíaco y del trocánter mayor dejando una brecha de 4 mm (<1 cm) entre ellos, sin puente óseo continuo. ¿Qué grado de Brooker corresponde?", [
                    ("Brooker grado III.", True, "Correcto: brecha <1 cm entre espolones opuestos sin anquilosis completa corresponde a Brooker III (clínicamente limitante)."),
                    ("Brooker grado I.", False, "Grado I son islotes óseos aislados en tejidos blandos."),
                    ("Brooker grado II.", False, "Grado II deja una brecha >=1 cm entre superficies opuestas."),
                    ("Brooker grado IV.", False, "Grado IV implica anquilosis ósea completa formando un puente sólido."),
                ]),
                preg(6, "Un paciente politraumatizado de 28 años tiene una fractura acetabular fijada hoy por abordaje de Kocher-Langenbeck y una fractura diafisaria de tibia fijada ayer con clavo intramedular. Quieres prevenir osificación heterotópica en la cadera sin perjudicar la consolidación tibial. ¿Qué profilaxis indicas?", [
                    ("Radioterapia externa en dosis única de 700–800 cGy sobre la cadera dentro de las primeras 72 horas postoperatorias.", True, "Correcto: logra ~90% de eficacia preventiva local en cadera sin aumentar el riesgo de pseudoartrosis de la tibia diafisaria."),
                    ("Indometacina 75 mg/día por 6 semanas.", False, "Los estudios de Burd demostraron que 6 semanas de indometacina elevan significativamente la tasa de pseudoartrosis en huesos largos concomitantes."),
                    ("Esperar 3 semanas antes de aplicar radioterapia.", False, "La radioterapia profiláctica pierde su eficacia si se administra después de las primeras 72 horas."),
                    ("Movilización pasiva forzada bajo anestesia cada tercer día.", False, "Los estiramientos pasivos forzados agravan la inflamación y estimulan más OH."),
                ]),
                preg(7, "En la tomografía de una masa osificada en el músculo braquial 8 semanas después de una luxación de codo, observas una cáscara periférica densa bien cortificada rodeando un centro más radiolúcido y separada de la cortical humeral por un plano libre. ¿Cómo se llama este patrón y qué significa?", [
                    ("Fenómeno zonal; confirma osificación heterotópica benigna (miositis osificante) diferenciándola del osteosarcoma parostal.", True, "Correcto: la maduración de afuera hacia adentro es patognomónica de miositis osificante/OH benigna y evita biopsias innecesarias."),
                    ("Triángulo de Codman; confirma osteosarcoma de alto grado.", False, "El triángulo de Codman es elevación perióstica maligna; el osteosarcoma calcifica de adentro hacia afuera."),
                    ("Signo del fragmento caído; confirma quiste óseo simple.", False, "Corresponde a quiste óseo unicameral fracturado."),
                    ("Osteoporosis manchada de Sudeck; confirma SDRC.", False, "Es osteopenia periarticular, no masa osificada en músculo."),
                ]),
                preg(8, "Un paciente de 35 años presenta anquilosis ósea completa del codo (Hastings III) por OH postraumática 6 meses después de una tríada terrible. La TC 3D confirma hueso cortical periférico maduro bien delimitado. Tras resecar completamente el bloque óseo y liberar la cápsula, ¿qué paso inmediato es indispensable para evitar que el hueso vuelva a formarse?", [
                    ("Administrar profilaxis secundaria inmediata (radioterapia 700–800 cGy en <72 h y/o indometacina/celecoxib) e iniciar movilización activa-asistida precoz.", True, "Correcto: sin profilaxis secundaria tras resección de OH, la tasa de recurrencia es muy elevada."),
                    ("Inmovilizar el codo con yeso braquipalmar rígido durante 8 semanas.", False, "La inmovilización prolongada garantiza rigidez fibrosa y recidiva."),
                    ("No dar ninguna profilaxis porque la OH nunca recurre después de operada.", False, "El antecedente previo de OH es uno de los factores de riesgo más fuertes para recidiva."),
                    ("Prescribir vitamina C 500 mg como única medida anti-OH.", False, "La vitamina C previene SDRC, no osificación heterotópica."),
                ]),
            ],
            "caso": {
                "titulo": "Dolor desproporcionado y mano brillante tras fractura de radio distal",
                "intro": "Una mujer de 56 años sufrió una fractura de radio distal tratada con reducción cerrada y yeso hace 5 semanas; durante la primera semana refirió que el yeso estaba muy apretado pero no acudió a urgencias. Hoy retiras el yeso.",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "La radiografía muestra consolidación en posición aceptable, pero la mano está francamente edematosa, roja, caliente, sudorosa y le produce dolor eléctrico insoportable el simple roce de tu dedo (alodinia), con rigidez severa de todos los dedos. ¿Cuál es tu primer paso diagnóstico?",
                        "opciones": [
                            {"t": "Aplicar los criterios clínicos de Budapest (confirmando SDRC tipo I en fase aguda caliente) tras descartar clínicamente infección o síndrome del túnel carpiano agudo.", "ok": True, "next": "n2", "fb": "Exacto: cumple dolor desproporcionado, síntomas en las cuatro categorías y signos objetivos vasomotores, sudomotores, sensitivos y motores."},
                            {"t": "Diagnosticar infección profunda de muñeca y pasarla a quirófano hoy para lavar el hueso.", "ok": False, "next": "n1", "fb": "No hubo cirugía previa ni herida abierta; operar una extremidad en brote agudo de SDRC empeora dramáticamente el cuadro."},
                            {"t": "Decirle que es solo 'baja tolerancia al dolor' y que mueva la mano a la fuerza en casa.", "ok": False, "next": "n1", "fb": "Desestimar un SDRC temprano pierde la ventana dorada (<3 meses) donde el tratamiento logra remisión completa."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "Confirmado el SDRC tipo I en fase temprana caliente (5 semanas), ¿qué plan integral inicias de inmediato?",
                        "opciones": [
                            {"t": "Curso corto decreciente de corticoides orales + neuromodulador (gabapentina o pregabalina) + vitamina C + rehabilitación especializada suave (desensibilización, terapia en espejo e imaginería motora graduada), coordinando Clínica del Dolor si no mejora.", "ok": True, "next": "n3", "fb": "Correcto: el ataque temprano multidisciplinario sobre la inflamación neurogénica, la sensibilización central y la corteza motora ofrece la mejor tasa de recuperación."},
                            {"t": "Manipulación forzada bajo anestesia de todos los dedos hasta romper las adherencias.", "ok": False, "next": "n2", "fb": "Las manipulaciones forzadas reencienden la cascada inflamatoria del SDRC."},
                            {"t": "Volver a colocar un yeso cerrado apretado por 6 semanas más para que no le duela mover.", "ok": False, "next": "n2", "fb": "La inmovilización prolongada agrava la rigidez, la atrofia y la osteopenia de Sudeck."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "Cuatro semanas después, la paciente redujo el dolor un 60% pero persiste alodinia moderada que limita avanzar en la terapia de mano. ¿Qué recurso complementario respaldado en evidencia puedes sumar con Clínica del Dolor?",
                        "opciones": [
                            {"t": "Valorar ciclo de bifosfonatos (analgesia comprobada en SDRC temprano) y/o bloqueo del ganglio estrellado para abrir una ventana indolora que potencie la fisioterapia.", "ok": True, "next": "fin", "fb": "Excelente: tanto los bifosfonatos como los bloqueos simpáticos selectivos facilitan la recuperación funcional en casos parcialmente refractarios."},
                            {"t": "Indicar amputación de los dedos rígidos.", "ok": False, "next": "n3", "fb": "La amputación en SDRC tiene altísima tasa de dolor de miembro fantasma y recurrencia en el muñón."},
                            {"t": "Administrar radioterapia de 800 cGy en la mano.", "ok": False, "next": "n3", "fb": "La radioterapia es para profilaxis de osificación heterotópica, no para SDRC."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: aplicaste los criterios de Budapest precozmente, evitaste el error de operar en brote activo e instauraste manejo multidisciplinario completo con seguimiento oportuno con Clínica del Dolor.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "Cerramos nuestro bloque cinco de complicaciones mayores con dos entidades que ponen a prueba tu ojo clínico en consulta y postoperatorio: el síndrome de dolor regional complejo y la osificación heterotópica. Aprender a prevenirlas y frenarlas a tiempo salva por completo la función de la extremidad.",
                "puentes": [
                    "Empecemos por el SDRC: diferencia entre tipo uno y tipo dos, los criterios clínicos de Budapest y la osteoporosis manchada de Sudeck.",
                    "Revisemos cómo prevenir el SDRC con vitamina C y yesos sin compresión, el manejo multidisciplinario y por qué nunca debes operar en brote activo.",
                    "Pasemos ahora a la osificación heterotópica: hueso lamelar en tejidos blandos, el fenómeno zonal frente al osteosarcoma y los cinco grupos de alto riesgo.",
                    "Conozcamos las clasificaciones de Brooker en cadera y Hastings-Graham en codo, y cómo la fase temprana imita una TVP o infección.",
                    "Analicemos la profilaxis primaria de OH: cuándo elegir indometacina o celecoxib y cuándo elegir radioterapia en dosis única para no frenar huesos largos.",
                    "Veamos el momento moderno de resecar una OH madura, la importancia de la TC 3D y la profilaxis secundaria obligatoria.",
                    "Cerremos integrando los dos reflejos de guardia que distinguen a un R2 preventivo y resolutivo.",
                ],
                "cierre": "¡Bloque 5 de TyO R2 completado! Ya dominas osteomielitis crónica, FRI, pseudoartrosis, consolidación viciosa, discrepancia, SDRC y osificación heterotópica. En el bloque seis cambiamos de escenario hacia la Medicina Deportiva y Artroscopía Básica.",
            },
        },
    ]


def main() -> None:
    build_svgs()
    lessons = build_lessons()
    save_r2_block(5, lessons)


if __name__ == "__main__":
    main()
