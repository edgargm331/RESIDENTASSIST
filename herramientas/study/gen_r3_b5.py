"""Generador de TyO R3 Bloque 5: Cirugía de Mano, Muñeca y Microcirugía Básica.
Produce apps/study/galeria/tyo-r3-b5.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en tyo.json (>=1,850 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from r3_helpers import card, fig_png, fig_svg, preg, save_r3_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "r3-man-neuropatias-compresivas",
        "Neuropatías compresivas de miembro superior: túnel carpiano, cubital y Guyon",
        "Anatomía de los túneles · Signos clínicos y electrodiagnóstico · Puntos de liberación segura",
        [
            ("Túnel Carpiano", "9 tendones flexores + nervio mediano bajo el ligamento transverso del carpo", "Sensibilidad palmar tenar PRESERVADA (rama cutánea palmar sale proximal al túnel). Incisión sobre línea cardinal/4.° dedo (borde cubital) protegiendo rama motora recurrente."),
            ("Túnel Cubital", "2.ª neuropatía más frecuente · Compresión bajo arcada de Osborne, Struthers o cabezas del FCU", "Afecta sensibilidad DORSAL cubital de la mano (la rama cutánea dorsal sale proximal a la muñeca -> diferencia de Guyon). Descompresión in situ vs transposición si subluxa."),
            ("Canal de Guyon", "Zona I (proximal: motor + sensitivo) · Zona II (rama profunda: MOTOR puro) · Zona III (sensitivo puro)", "Sensibilidad dorsal cubital intacta. Causa clásica en ciclistas o quiste ganglionar / fractura del gancho del ganchoso."),
            ("Electrodiagnóstico", "Latencia motora distal >4.2 ms o sensitiva >3.5 ms; bloqueo de conducción >10 m/s a través del codo", "En compresión leve: férula nocturna en neutro. En atrofia tenar/intrínseca, pérdida sensitiva constante o falla conservadora: descompresión quirúrgica."),
        ],
        nota="La sensibilidad del dorso cubital de la mano es el mapa instantáneo: alterada = compresión en codo (túnel cubital); normal = compresión en muñeca (Guyon).",
    )
    write_clinical_svg(
        "r3-man-degenerativa-dupuytren",
        "Patología degenerativa de mano y muñeca: rizartrosis, Kienböck, SLAC/SNAC y Dupuytren",
        "Eaton-Littler I-IV · Lichtman I-IV · Colapso carpal · Cuerdas de Dupuytren (Hueston)",
        [
            ("Rizartrosis (CMC-1)", "Eaton-Littler I-IV · Prueba de molienda (grind test) + dolor en base del pulgar al hacer pinza", "Manejo: férula + AINE/infiltración. Cirugía estándar en estadios II-IV: trapeciectomía + reconstrucción ligamentaria e interposición tendinosa (LRTI) o suspensión."),
            ("Kienböck (Semilunar)", "Osteonecrosis avascular del semilunar asociada frecuentemente a varianza cubital NEGATIVA", "Lichtman: I normal Rx (RM diagnóstica), II esclerosis, IIIA colapso sin rotación escafoides, IIIB colapso + escafoides flexionado, IV artrosis pancarpal."),
            ("SLAC / SNAC", "Artrosis progresiva por lesión escafolunar (SLAC) o no unión de escafoides (SNAC) -> RESPETA fosa semilunar", "Estadio I estiloides radial · II toda fosa escafoidea · III mediocarpal. Cirugía preservadora: carpectomía fila proximal (PRC) o artrodesis 4 esquinas."),
            ("Dupuytren", "Fibromatosis palmar (miofibroblastos, colágeno tipo III) · Cuerdas espirales desplazan el haz neurovascular", "Criterio quirúrgico (prueba de la mesa de Hueston): contractura MCF >=30° o cualquier contractura IFP. Fasciectomía parcial selectiva (estándar) vs aponeurotomía."),
        ],
        nota="En SLAC y SNAC la articulación radiolunar casi siempre se preserva, permitiendo artrodesis de 4 esquinas o carpectomía de fila proximal.",
    )
    write_clinical_svg(
        "r3-man-plexo-nervio-transferencias",
        "Lesiones de plexo braquial, nervio periférico y transferencias tendinosas",
        "Seddon y Sunderland · Regeneración 1 mm/día · Principios de transferencias (Brand)",
        [
            ("Seddon / Sunderland", "Neuropraxia (I: desmielinización, recupera 100 %) · Axonotmesis (II-IV: axón roto) · Neurotmesis (V: sección)", "Signo de Tinel que avanza ~1 mm/día confirma regeneración axonal. La placa motora degenera irreversiblemente tras 12–18 meses de denervación."),
            ("Reparación Nerviosa", "Sección limpia aguda -> neurorrafia epineural primaria SIN tensión (<72 h); defecto -> autoinjerto (nervio sural)", "Lesión cerrada de plexo/nervio: vigilar 3 meses con clínica + EMG a las 3–4 semanas; si no hay reinervación a los 3–6 meses -> exploración / transferencia nerviosa."),
            ("Plexo Braquial", "Lesión preganglionar (avulsión radicular: Horner, escápula alada, mielocele en RM -> NO reparable directo)", "Lesión posganglionar (ruptura distal al ganglio -> injertos o transferencias nerviosas como Oberlin: fascículo FCU a bíceps para flexión de codo)."),
            ("Transferencias Tend.", "Reglas: articulaciones flexibles, músculo donante fuerza >=4/5 (pierde 1 grado), línea de tracción recta, 1 función", "Parálisis radial clásica: PT -> ECRB (muñeca), FCR -> EDC (dedos) y PL -> EPL (extensión del pulgar)."),
        ],
        nota="La regla del reloj biológico en nervio periférico: la reinervación debe llegar al músculo antes de 12–18 meses o la placa motora muere.",
    )
    write_clinical_svg(
        "r3-man-cobertura-colgajos",
        "Reconstrucción de defectos de tejidos blandos: escala reconstructiva y colgajos en pierna",
        "Regla de los tercios de tibia · Gastrocnemio (proximal) · Sóleo (medio) · Colgajo libre (distal)",
        [
            ("Escala Reconstructiva", "Cierre directo -> Injerto piel (parcial/total) -> Colgajo local/regional -> Colgajo libre microvascular", "Los injertos de piel requieren lecho vascularizado (músculo, paratenon, periostio): JAMÁS prenden sobre hueso cortical desnudo o tendón sin paratenon."),
            ("Tercio Proximal Tibia", "Colgajo muscular pediculado de GASTROCNEMIO (cabeza medial más larga y versátil; arteria sural medial)", "Cubre defectos de rodilla, tuberosidad tibial y tercio proximal de tibia (también estándar en fracturas Gustilo IIIB proximales y megaprótesis)."),
            ("Tercio Medio Tibia", "Colgajo muscular pediculado de SÓLEO (o hemisóleo medial preservando función plantar; irrigación segmentaria)", "Requiere comprobar integridad del músculo en la zona de trauma (si el sóleo está contundido/necrótico, pasar a colgajo libre)."),
            ("Tercio Distal / Tobillo", "Escaso tejido local -> Colgajo libre microvascular (ALT anterolateral de muslo, gracilis o dorsal ancho)", "Alternativa regional en defectos pequeños-medianos de tobillo/talón: colgajo fasciocutáneo sural de flujo reverso (nervio sural + vena safena menor)."),
        ],
        nota="El tiempo óptimo de cobertura definitiva en fracturas abiertas Gustilo IIIB ('fix and flap') es dentro de los primeros 5 a 7 días para minimizar osteomielitis.",
    )
    write_clinical_svg(
        "r3-man-microcirugia-charcot",
        "Principios de microcirugía básica y reconstrucción ortopédica del pie de Charcot",
        "Anastomosis microvascular · Reimplante (tiempos isquemia) · Estadios de Eichenholtz · Superconstructo",
        [
            ("Microcirugía Básica", "Anastomosis término-terminal con nylon 9-0/10-0 bajo microscopio · Evitar torsión, tensión y coágulos", "Test de patencia de Acland (dos pinzas) verifica flujo permeable. Vigilar colgajo/reimplante: color, temperatura, turgencia, llenado capilar y Doppler."),
            ("Reimplante Digital", "Tiempos máximos de isquemia fría: dedos ~12–24 h (sin músculo); extremidad proximal ~6 h (masa muscular)", "Indicaciones absolutas: pulgar, múltiples dedos, cualquier amputación en niño, mano/muñeca. Contraindicada en dedo único zona II en adulto (salvo pulgar)."),
            ("Pie de Charcot", "Neuroartropatía diabética (neuropatía periférica + buena perfusión) · Pie rojo, caliente y edematoso sin fiebre", "Eichenholtz: 0 inflamatorio (Rx normal, RM edema) · I fragmentación · II coalescencia · III remodelación ('pie en mecedora' por colapso mediopie)."),
            ("Manejo Charcot", "Fase aguda (0–I): descarga absoluta con YESO DE CONTACTO TOTAL (TCC) seriado hasta enfriar (<2 °C diferencia)", "Cirugía reconstructiva ('superconstructo'): artrodesis extendida más allá de la zona enferma con vigas intramedulares/placas fuertes para lograr pie plantígrado."),
        ],
        nota="Un pie diabético rojo, caliente e hinchado sin herida ni fiebre es Charcot agudo hasta demostrar lo contrario: descarga inmediata con yeso de contacto total.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Neuropatías compresivas de miembro superior
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-man-neuropatias-compresivas",
            "titulo": "Neuropatías compresivas de miembro superior",
            "anio": "R3",
            "bloque": 5,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Túnel del carpo, túnel cubital y canal de Guyon; electrodiagnóstico y liberación",
            "minutos": 19,
            "preguntaInicial": "Un paciente de 52 años presenta parestesias en el meñique y la mitad cubital del anular, debilidad para separar los dedos y dificultad para sujetar una llave entre pulgar e índice (signo de Froment positivo). Al explorar el dorso cubital de la mano notas hipoestesia clara: ¿el nervio cubital está comprimido en el canal de Guyon o en el túnel cubital del codo, y qué determina si realizas descompresión in situ o transposición anterior?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Las neuropatías compresivas periféricas del miembro superior —encabezadas por el síndrome del túnel del carpo, el síndrome del túnel cubital y la compresión en el canal de Guyon— constituyen uno de los motivos más frecuentes de cirugía electiva en traumatología y ortopedia. Su éxito quirúrgico depende menos de la rapidez de la incisión y mucho más de la localización anatómica precisa del sitio de atrapamiento, la interpretación crítica de los estudios electrodiagnósticos y la protección absoluta de ramas motoras vulnerables durante la liberación.",
                "secciones": [
                    {
                        "h": "1. Fisiopatología de la compresión nerviosa crónica y el fenómeno de doble aplastamiento",
                        "rotulos": ["Isquemia intraneural", "Desmielinización -> Axonal", "Double crush"],
                        "puntos": [
                            "La compresión crónica de un nervio periférico dentro de un túnel osteofibroso desencadena una cascada fisiopatológica progresiva: primero ocurre estasis venosa intraneural y edema endoneural (síntomas intermitentes y parestesias nocturnas), luego desmielinización segmentaria focal (enlentecimiento en las velocidades de conducción nerviosa) y finalmente degeneración axonal walleriana (pérdida sensitiva constante y atrofia muscular irreversible si se retrasa la descompresión).",
                            "El síndrome de doble aplastamiento ('double crush', Upton y McComas) explica que una compresión proximal en la raíz cervical (radiculopatía C6–C8) o el opérculo torácico altera el transporte axoplásmico y vuelve al nervio mucho más susceptible a una segunda compresión distal en el codo o la muñeca; por ello, el examen del cuello (maniobra de Spurling) es obligatorio antes de operar un túnel carpiano o cubital.",
                            "Las condiciones sistémicas que predisponen a compresión bilateral o multifocal (diabetes mellitus, hipotiroidismo, artritis reumatoide, amiloidosis por transtiretina —especialmente túnel carpiano bilateral en varones mayores de 60 años precediendo cardiomiopatía—, embarazo y enfermedad renal en hemodiálisis) deben investigarse activamente en la historia clínica.",
                            "La exploración sensorial cuantitativa moderna prioriza el umbral de percepción (monofilamentos de Semmes-Weinstein, que se alteran precozmente en compresión crónica) y la discriminación de dos puntos estática/móvil (alterada >6 mm en fases moderadas a avanzadas), junto con valoración motora de abductor corto del pulgar (mediano) e interóseos/primer interóseo dorsal (cubital).",
                            "En el diagnóstico diferencial de las neuropatías del antebrazo no deben olvidarse dos síndromes menos frecuentes pero clásicos de examen: el síndrome del pronador redondo (compresión proximal del mediano CON hipoestesia de la eminencia tenar) y el síndrome del nervio interóseo anterior (motor puro: incapacidad para formar la 'O' de OK por parálisis del FPL, FDP del índice y pronador cuadrado, sin pérdida sensitiva).",
                        ],
                        "figura": fig_png(
                            "r3-man-nb3-tunel-carpo.png",
                            "Anatomía quirúrgica del túnel del carpo (9 tendones flexores, nervio mediano y rama motora recurrente) y del túnel cubital bajo la arcada de Osborne.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "2. Síndrome del túnel del carpo (STC): anatomía, diagnóstico y tratamiento",
                        "rotulos": ["9 tendones + mediano", "Rama cutánea palmar", "Liberación cubital segura"],
                        "puntos": [
                            "El túnel del carpo es un conducto rígido delimitado en su piso por el arco carpal y en su techo por el ligamento transverso del carpo (retináculo flexor, insertado en pisiforme/gancho del ganchoso a cubital y escafoides/trapecio a radial); contiene exactamente 10 estructuras: 4 tendones FDS, 4 tendones FDP, 1 tendón FPL y el nervio mediano (estructura más superficial y volar).",
                            "Clave anatómica diagnóstica fundamental: la rama cutánea palmar del nervio mediano (que inerva la piel de la eminencia tenar) nace ~5 cm proximal al pliegue de la muñeca y pasa SUPERFICIAL al ligamento transverso del carpo; por lo tanto, en un STC verdadero la sensibilidad sobre la eminencia tenar está PRESERVADA (su pérdida sugiere compresión más proximal como pronador redondo o raíz C6).",
                            "Clínicamente se manifiesta con parestesias nocturnas en pulgar, índice, dedo medio y mitad radial del anular ('signo del sacudido' o flick sign al despertar). Las pruebas provocadoras más útiles son la compresión directa del carpo de Durkan (mayor sensibilidad ~85 %), la prueba de Phalen (flexión sostenida 60 s) y el signo de Tinel sobre el túnel.",
                            "El tratamiento conservador de primera línea en STC leve a moderado sin atrofia tenar es la férula nocturna de muñeca en posición NEUTRA (0°, donde la presión intracarpal es mínima) y, opcionalmente, una infiltración única con corticosteroide (que también posee valor pronóstico positivo si alivia los síntomas); no se recomiendan infiltraciones repetidas ni inyección intraneural.",
                            "La liberación quirúrgica del ligamento transverso del carpo (abierta mini-invasiva o endoscópica, con resultados equivalentes a largo plazo según la guía AAOS) está indicada ante falla conservadora, parestesias constantes, alteración electrofisiológica moderada-severa o atrofia tenar. Regla quirúrgica de seguridad: incidir a lo largo de la línea radial del cuarto dedo (eje intertenar, siempre en el borde CUBITAL del túnel) para proteger la rama motora recurrente tenar (que en ~10–20 % tiene variante transligamentaria) y no cruzar el pliegue palmar distal (arco palmar superficial).",
                        ],
                        "figura": fig_svg(
                            "r3-man-neuropatias-compresivas.svg",
                            "Mapa anatómico y decisorio de las compresiones del nervio mediano y del nervio cubital.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Síndrome del túnel cubital: sitios de atrapamiento, signos y cirugía",
                        "rotulos": ["5 sitios compresión", "Rama cutánea dorsal", "In situ vs transposición"],
                        "puntos": [
                            "El síndrome del túnel cubital es la segunda neuropatía compresiva más frecuente del miembro superior y se produce por atrapamiento y tracción del nervio cubital a su paso posterior al epicóndilo medial del codo, donde la flexión prolongada aumenta la presión intraneural hasta 7 veces y estira el nervio varios milímetros.",
                            "Los cinco sitios anatómicos potenciales de compresión de proximal a distal son: 1) Arcada de Struthers (banda fibrosa ~8 cm proximal al epicóndilo medial, principal causa de recurrencia tras transposición si no se libera), 2) Tabique intermuscular medial, 3) Surco epitroclear-olecraneano, 4) Ligamento de Osborne (techo del túnel cubital, sitio más frecuente) y 5) Fascia profunda entre las dos cabezas del flexor cubital del carpo (FCU).",
                            "Signos clínicos clásicos de déficit motor cubital avanzado: signo de Froment (flexión compensatoria de la IF del pulgar por el FPL inervado por el mediano al fallar el aductor del pulgar), signo de Wartenberg (abducción persistente del meñique por debilidad del 3.er interóseo palmar), atrofia del primer interóseo dorsal y garra cubital de 4.° y 5.° dedos (paradoja cubital: la garra es más marcada en lesiones distales que proximales porque el FDP de 4.° y 5.° dedos permanece fuerte).",
                            "Prueba diagnóstica diferencial instantánea: la rama cutánea dorsal del nervio cubital nace ~5–7 cm proximal a la muñeca; si existe hipoestesia en el DORSO cubital de la mano, la compresión está en el CODO (túnel cubital), no en la muñeca (canal de Guyon).",
                            "Manejo: en casos leves (estadio McGowan I) basta modificar posturas, evitar apoyar los codos y usar codera nocturna manteniendo flexión <45°–60°. En casos moderados-graves o refractarios, la descompresión simple in situ es el estándar inicial de elección (igual eficacia y menor tasa de complicaciones vasculares que la transposición); se reserva la transposición anterior (subcutánea o submuscular) para subluxación franca del nervio sobre el epicóndilo medial al flexionar el codo, deformidad en cubitus valgus severo, osteofitos postraumáticos del surco o cirugía de revisión.",
                        ],
                        "figura": fig_png(
                            "r3-man-nb3-tunel-carpo.png",
                            "Recorrido del nervio cubital en el túnel cubital bajo el ligamento de Osborne y su relación con las cabezas del FCU.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "4. Síndrome del canal de Guyon: zonas de Shea-McClain y etiologías locales",
                        "rotulos": ["Zonas I, II y III", "Quiste ganglionar #1", "Gancho del ganchoso"],
                        "puntos": [
                            "El canal de Guyon (túnel cubital de la muñeca) está delimitado por el pisiforme (medial), el gancho del ganchoso (lateral), el ligamento transverso del carpo/pisiganchoso (piso) y el ligamento palmar del carpo (techo), alojando al nervio cubital y a la arteria cubital.",
                            "La clasificación de Shea y McClain divide el canal en tres zonas con correlación clínico-anatómica exacta: Zona I (proximal a la bifurcación: déficit MIXTO motor y sensitivo palmar), Zona II (alrededor del arco fibroso del gancho del ganchoso por donde corre la rama motora profunda: déficit MOTOR PURO de intrínsecos sin alteración sensitiva) y Zona III (rama sensitiva superficial: déficit SENSITIVO PURO palmar de 4.° y 5.° dedos sin debilidad).",
                            "En las tres zonas del canal de Guyon la sensibilidad del DORSO cubital de la mano está intacta, y la fuerza del flexor cubital del carpo (FCU) y del FDP del 4.° y 5.° dedos permanece completamente normal.",
                            "A diferencia del túnel carpiano (mayormente idiopático), la compresión en el canal de Guyon suele tener una causa anatómica identificable que debe buscarse con RM o TC (proyección del túnel carpal): ganglión carpiano (causa #1 en zonas I y II), fractura o pseudoartrosis del gancho del ganchoso (golfistas, beisbolistas, tenistas), trombosis o pseudoaneurisma de la arteria cubital ('síndrome del martillo hipotenar' en trabajadores que golpean con la palma), músculos accesorios o compresión crónica en ciclistas.",
                            "El tratamiento exige corregir la causa subyacente: en ciclistas basta reposo y guantes acolchados; ante ganglión, fractura de gancho del ganchoso o déficit motor progresivo se realiza exploración abierta del canal de Guyon con liberación del arco fibroso de los músculos hipotenares (arco pisiganchoso) y extirpación de la masa o del gancho fracturado.",
                        ],
                        "figura": fig_svg(
                            "r3-man-neuropatias-compresivas.svg",
                            "Correlación entre las zonas I, II y III del canal de Guyon y la preservación de la rama cutánea dorsal.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Interpretación clínica del electrodiagnóstico (ENG/EMG) y ultrasonido de alta resolución",
                        "rotulos": ["Velocidades de conducción", "Ondas de denervación EMG", "Ultrasonido >=10 mm2"],
                        "puntos": [
                            "Los estudios de electrodiagnóstico (electroneurografía o velocidades de conducción nerviosa + electromiografía con aguja) confirman el sitio exacto de compresión, cuantifican gravedad (leve, moderada, severa) y descartan polineuropatía diabética o radiculopatía cervical; sin embargo, tienen ~10–15 % de falsos negativos en compresiones tempranas dinámicas.",
                            "Criterios electrofisiológicos clásicos en STC: latencia sensitiva distal >3.5 ms (o diferencia mediano-cubital >0.5 ms en el dedo anular) indica compromiso leve; latencia motora distal >4.2–4.5 ms indica compromiso moderado; y caída de amplitud del potencial motor/sensitivo o potenciales de fibrilación y ondas agudas positivas en la EMG del abductor corto del pulgar confirman daño axonal severo.",
                            "En el síndrome del túnel cubital, el criterio diagnóstico más confiable en conducción nerviosa es una caída de la velocidad de conducción motora >10 m/s en el segmento a través del codo (o velocidad absoluta <50 m/s a través del codo) comparada con el antebrazo, evaluado con el codo flexionado a 70°–90°.",
                            "El ultrasonido neuromuscular de alta resolución ha ganado papel protagónico como complemento rápido, indoloro y dinámico: un área de sección transversal del nervio mediano >=10–12 mm2 a la entrada del túnel del carpo (pisiforme) posee sensibilidad y especificidad >85 % para STC, y en el codo permite visualizar en tiempo real la subluxación del nervio cubital al flexionar o detectar masas ocupativas (gangliones, músculo ancóneo epitroclear).",
                            "Principio de guía AAOS: el diagnóstico del STC puede establecerse clínicamente mediante escalas validadas (CTS-6), pero solicitar electrodiagnóstico resulta altamente recomendable antes de cirugía en casos atípicos, duda diagnóstica, litigio laboral, diabetes severa o revisiones.",
                        ],
                        "figura": fig_png(
                            "r3-man-nb3-tunel-carpo.png",
                            "Relación entre hallazgos electrofisiológicos, engrosamiento nervioso proximal a la compresión y liberación completa del retináculo.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "6. Complicaciones quirúrgicas y manejo de síntomas persistentes o recurrentes",
                        "rotulos": ["Liberación incompleta", "Dolor en pilar tenar", "Lesión rama cutánea palmar"],
                        "puntos": [
                            "La causa más frecuente de persistencia de síntomas inmediatamente después de una liberación del túnel del carpo es la liberación INCOMPLETA del borde distal (en la almohadilla grasa palmar) o proximal (fascia antebraquial distal) del ligamento transverso del carpo; en cambio, una mejoría inicial completa seguida de recaída años después sugiere cicatrización perineural verdadera o enfermedad sistémica subyacente.",
                            "El 'dolor en el pilar' ('pillar pain': dolor profundo en las eminencias tenar e hipotenar al apoyar la palma, acompañado de debilidad transitoria de la fuerza de prensión) es la molestia posoperatoria más común tras liberar el túnel carpiano y suele resolverse espontáneamente en 3 a 6 meses con terapia de desensibilización y fortalecimiento.",
                            "La lesión iatrogénica de la rama cutánea palmar del mediano ocurre cuando la incisión se traza demasiado hacia radial; produce un neuroma extremadamente doloroso sobre el talón de la palma. Por su parte, la lesión de la rama motora recurrente ocasiona pérdida aguda de la oposición del pulgar y exige exploración y reparación microquirúrgica inmediata.",
                            "Tras una cirugía de túnel cubital, el error técnico clásico es lesionar las ramas terminales del nervio cutáneo antebraquial medial (MABC) al disecar el tejido subcutáneo medial del codo, dejando un neuroma incapacitante en la cara posteromedial del antebrazo; identificar y proteger estas ramas bajo lupa evita esta secuela.",
                            "En casos de fracaso de descompresión in situ del nervio cubital o compresión recurrente tras transposición (por ejemplo, atrapamiento residual en la arcada de Struthers o el tabique intermuscular medial), la cirugía de revisión consiste en neurolisis completa de proximal a distal, resección del tabique intermuscular y transposición anterior submuscular.",
                        ],
                        "figura": fig_svg(
                            "r3-man-neuropatias-compresivas.svg",
                            "Zonas de riesgo quirúrgico: protección de rama motora recurrente, rama cutánea palmar y nervio cutáneo antebraquial medial.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Neuropatía", "Territorio sensitivo clave", "Signo motor / clínico", "Cirugía de elección"],
                    "filas": [
                        ["Túnel carpiano", "1.°-3.° + ½ 4.°; eminencia tenar SANA", "Durkan +, Phalen +, atrofia tenar", "Liberación LTC por borde cubital"],
                        ["Túnel cubital (codo)", "4.°-5.° palmar Y DORSO cubital", "Froment +, Wartenberg +, 1.er IOD", "Descompresión in situ (transp. si subluxa)"],
                        ["Canal de Guyon", "Palmar 4.°-5.° (Zona I/III); dorso SANO", "Zona II: motor puro de intrínsecos", "Liberar Guyon + tratar causa (ganglión/gancho)"],
                        ["Interóseo anterior", "SIN alteración sensitiva (motor puro)", "Incapaz de hacer 'O' (FPL + FDP II)", "Observación 3–6 m (neuritis) vs liberación"],
                    ],
                },
                "banderas_rojas": [
                    "Atrofia progresiva de la eminencia tenar o del primer interóseo dorsal con pérdida sensitiva constante: indica degeneración axonal avanzada; no prolongues manejo conservador.",
                    "Compresión aislada en el canal de Guyon (especialmente zona II motor puro): solicita RM/TC para descartar ganglión, fractura de gancho del ganchoso o trombosis de arteria cubital.",
                    "Síndrome del túnel carpiano bilateral en varones mayores de 60 años (especialmente con dedo en gatillo o estenosis lumbar): considera despistaje de amiloidosis por transtiretina (biopsia sinovial rojo Congo).",
                    "Pérdida aguda de la oposición del pulgar inmediatamente después de cirugía de túnel carpiano: sospecha sección de rama motora recurrente y reexplora de inmediato.",
                ],
                "perlas": [
                    "Sensibilidad de la eminencia tenar intacta = túnel carpiano; alterada = compresión proximal del mediano (pronador redondo) o radiculopatía C6.",
                    "Sensibilidad del dorso cubital de la mano alterada = túnel cubital (codo); intacta = canal de Guyon (muñeca).",
                    "En la cirugía del túnel del carpo, mantente SIEMPRE del lado cubital (eje del borde radial del 4.° dedo) para blindar la rama motora recurrente y la rama cutánea palmar.",
                    "La descompresión simple in situ del nervio cubital iguala a la transposición con menos morbilidad, salvo que el nervio subluxe sobre el epicóndilo al flexionar el codo.",
                    "Ante un signo de Froment positivo en el pulgar, el músculo paralizado es el aductor del pulgar (cubital) y el músculo que compensa flexionando la IF es el FPL (mediano).",
                ],
            },
            "guion": {
                "entrada": "Aunque muchos ven la liberación del túnel del carpo como una cirugía 'pequeña', una incisión desviada tres milímetros hacia radial o un diagnóstico mal localizado entre codo y muñeca pueden arruinar la función de la mano de tu paciente. Hoy vas a dominar las tres grandes neuropatías compresivas del miembro superior con precisión anatómica y electrofisiológica de R3.",
                "puentes": [
                    "Empecemos entendiendo cómo se daña un nervio atrapado y por qué el fenómeno de doble aplastamiento te obliga siempre a explorar el cuello.",
                    "Entremos al síndrome del túnel del carpo: las diez estructuras del túnel, por qué la eminencia tenar conserva su sensibilidad y la línea segura de incisión cubital.",
                    "Subamos al codo para analizar el síndrome del túnel cubital, los cinco sitios de atrapamiento y cuándo basta descomprimir in situ frente a transponer.",
                    "Bajemos ahora a la muñeca cubital: las tres zonas de Shea-McClain en el canal de Guyon y las causas estructurales ocultas que debes buscar en imagen.",
                    "Veamos cómo interpretar sin confusión las velocidades de conducción, la electromiografía y el ultrasonido de alta resolución.",
                    "Cerramos revisando las complicaciones quirúrgicas clásicas —liberación incompleta, pillar pain y lesiones de ramas cutáneas— y cómo prevenirlas.",
                ],
                "cierre": "Guarda estas dos brújulas anatómicas que nunca fallan: eminencia tenar sana apunta al túnel carpiano, y dorso cubital hipoestésico apunta al codo y descarta Guyon. Ponlo a prueba ahora en el caso clínico y las preguntas.",
            },
            "guias": [
                {"t": "AAOS Clinical Practice Guideline — Management of Carpal Tunnel Syndrome (2016/2024)", "u": "https://www.aaos.org/quality/quality-programs/upper-extremity-programs/carpal-tunnel-syndrome/"},
                {"t": "Caliandro et al. — Treatment for Ulnar Neuropathy at the Elbow (Cochrane Review)", "u": "https://pubmed.ncbi.nlm.nih.gov/27845501/"},
                {"t": "Padua et al. — Carpal Tunnel Syndrome: Clinical Features, Diagnosis, and Management (Lancet Neurol 2016)", "u": "https://pubmed.ncbi.nlm.nih.gov/27751557/"},
                {"t": "AAOS / OrthoInfo — Cubital Tunnel Syndrome & Carpal Tunnel Syndrome", "u": "https://orthoinfo.aaos.org/en/diseases--conditions/ulnar-nerve-entrapment-at-the-elbow-cubital-tunnel-syndrome/"},
            ],
            "tarjetas": [
                card("¿Cuántas y cuáles estructuras atraviesan el túnel del carpo?", "10 estructuras: 9 tendones flexores (4 FDS, 4 FDP, 1 FPL) y 1 nervio (nervio mediano, el más volar)."),
                card("¿Por qué la sensibilidad sobre la eminencia tenar está conservada en el síndrome del túnel del carpo?", "Porque la rama cutánea palmar del mediano nace proximal a la muñeca y viaja superficial al ligamento transverso del carpo."),
                card("¿Cuál es la prueba clínica provocadora con mayor sensibilidad para el síndrome del túnel del carpo?", "La prueba de compresión directa del carpo de Durkan (~85 % sensibilidad), junto con Phalen y signo del sacudido nocturno."),
                card("¿Sobre qué eje anatómico debe incidirse en la liberación abierta del túnel del carpo para evitar dañar la rama motora recurrente?", "Alineado con el borde radial del 4.° dedo (siempre por el lado CUBITAL del túnel), sin cruzar distalmente la línea cardinal de Kaplan."),
                card("¿Qué hallazgo sensitivo distingue una compresión cubital en el codo (túnel cubital) de una compresión en la muñeca (canal de Guyon)?", "La hipoestesia en el DORSO cubital de la mano indica compresión en el codo, porque la rama cutánea dorsal sale proximal a la muñeca."),
                card("¿Qué evalúa el signo de Froment y qué músculo compensa la debilidad?", "Evalúa debilidad del aductor del pulgar (cubital): al sostener un papel, el paciente flexiona la articulación IF usando el FPL (nervio mediano)."),
                card("¿Cuándo se prefiere la transposición anterior sobre la descompresión simple in situ en el túnel cubital?", "Cuando existe subluxación franca del nervio sobre el epicóndilo medial al flexionar el codo, deformidad severa en cubitus valgus, osteofitos o cirugía de revisión."),
                card("¿Cuál es el déficit clínico en cada una de las 3 zonas del canal de Guyon (Shea-McClain)?", "Zona I: mixto (motor + sensitivo palmar); Zona II: MOTOR puro (rama profunda); Zona III: SENSITIVO puro palmar."),
                card("¿Cuál es la causa anatómica más frecuente de compresión del nervio cubital en el canal de Guyon?", "Un quiste ganglionar del carpo (seguido por fractura del gancho del ganchoso y trombosis de arteria cubital en síndrome del martillo hipotenar)."),
                card("¿Qué déficit produce el síndrome del nervio interóseo anterior (rama del mediano)?", "Déficit MOTOR PURO (sin alteración sensitiva): incapacidad para hacer el signo 'OK' por debilidad del FPL, FDP del índice y pronador cuadrado."),
                card("¿Qué criterio en velocidades de conducción confirma compresión cubital significativa en el codo?", "Caída >10 m/s en la velocidad de conducción motora a través del codo (o velocidad absoluta <50 m/s en el segmento del codo)."),
                card("¿Qué nervio superficial corre riesgo de lesionarse en la disección subcutánea del túnel cubital causando un neuroma doloroso?", "Las ramas terminales del nervio cutáneo antebraquial medial (MABC)."),
            ],
            "preguntas": [
                preg("Un paciente de 52 años tiene hormigueo en el 4.° y 5.° dedos, signo de Froment positivo e hipoestesia clara en el DORSO cubital de la mano. ¿Dónde se localiza la compresión nerviosa?", ["En el codo (síndrome del túnel cubital), proximal a la salida de la rama cutánea dorsal", "En la zona II del canal de Guyon", "En la zona III del canal de Guyon", "En el túnel del carpo"], 0, "La rama cutánea dorsal del cubital se desprende en el tercio distal del antebrazo antes de entrar a Guyon; su afección localiza la lesión en el codo."),
                preg("Un golfista de 36 años acude por debilidad progresiva para abrir frascos y atrofia del primer interóseo dorsal, pero con sensibilidad completamente NORMAL en toda la palma y dorso de la mano. ¿Qué zona del canal de Guyon está comprimida y qué fractura debes descartar?", ["Zona II (rama motora profunda); descartar fractura/pseudoartrosis del gancho del ganchoso (o ganglión)", "Zona III; fractura de escafoides", "Túnel carpiano; fractura de estiloides radial", "Nervio radial en el surco espiral"], 0, "La zona II comprime exclusivamente la rama motora profunda del cubital junto al gancho del ganchoso, preservando toda la sensibilidad."),
                preg("En un paciente con diagnóstico clínico de compresión del nervio mediano que además presenta hipoestesia en la piel de la eminencia tenar y dolor en la cara volar proximal del antebrazo al pronar contra resistencia, ¿cuál es el diagnóstico más probable?", ["Síndrome del pronador redondo (compresión proximal del nervio mediano)", "Síndrome del túnel del carpo clásico aislado", "Síndrome del nervio interóseo anterior", "Síndrome del canal de Guyon"], 0, "El STC respeta la rama cutánea palmar (eminencia tenar); su compromiso junto con dolor a la pronación indica compresión proximal en el antebrazo."),
                preg("Durante una liberación abierta del túnel del carpo, ¿por qué se incide siempre el ligamento transverso en su porción CUBITAL (eje del borde radial del 4.° dedo)?", ["Para evitar lesionar la rama motora recurrente tenar y la rama cutánea palmar del nervio mediano ubicadas hacia radial", "Para abrir intencionalmente el canal de Guyon al mismo tiempo", "Para seccionar el tendón del flexor largo del pulgar", "Para exponer el nervio radial superficial"], 0, "La rama motora recurrente (con posibles variantes transligamentarias) y la rama cutánea palmar se localizan en el lado radial del túnel."),
                preg("Al descomprimir in situ el nervio cubital en el codo de un paciente con túnel cubital moderado, flexionas el codo a 110° y observas que el nervio salta completamente por encima del epicóndilo medial (subluxación franca). ¿Cuál es la conducta intraoperatoria indicada?", ["Realizar una transposición anterior del nervio cubital (liberando también la arcada de Struthers y el tabique intermuscular medial)", "Suturar el nervio directamente al hueso del epicóndilo", "Cerrar sin modificar nada porque la subluxación mejora sola", "Seccionar la rama sensitiva dorsal"], 0, "La subluxación intraoperatoria franca del nervio cubital sobre el epicóndilo medial es indicación clara de transposición anterior."),
                preg("Un hombre de 67 años presenta síndrome del túnel del carpo bilateral severo, dedos en gatillo múltiples y antecedente de estenosis de canal lumbar. ¿Qué patología sistémica potencialmente mortal conviene investigar mediante biopsia tenosinovial durante la cirugía?", ["Amiloidosis sistémica por transtiretina (ATTR) con tinción rojo Congo", "Osteoma osteoide carpiano", "Enfermedad de Kienböck", "Artritis séptica tuberculosa"], 0, "El STC bilateral en varones >60 años (con estenosis lumbar o dedos en gatillo) es una bandera roja reconocida que precede años a la cardiomiopatía por ATTR."),
                preg("Un paciente consulta porque de forma súbita no puede flexionar la articulación interfalángica del pulgar ni la IFD del índice (signo de 'OK' plano), sin ninguna pérdida de sensibilidad en la mano. ¿Qué nervio está afectado?", ["Nervio interóseo anterior (rama motora pura del mediano)", "Rama cutánea palmar del mediano", "Rama sensitiva superficial del cubital", "Nervio radial superficial"], 0, "El nervio interóseo anterior inerva FPL, FDP del índice/medio y pronador cuadrado sin componente sensitivo cutáneo."),
                preg("¿Cuál es la causa más frecuente de persistencia inmediata de las parestesias nocturnas sin ninguna mejoría tras una cirugía de liberación del túnel del carpo?", ["Liberación incompleta del ligamento transverso del carpo (generalmente en su porción más distal)", "Dolor en el pilar tenar ('pillar pain')", "Uso de férula nocturna en posición neutra", "Preservación de la rama cutánea palmar"], 0, "Si el paciente nunca experimentó alivio posoperatorio, la causa #1 es una liberación incompleta del retináculo flexor."),
            ],
            "caso": {
                "titulo": "Neuropatía cubital severa con subluxación intraoperatoria del nervio",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un mecánico de 54 años con 9 meses de entumecimiento constante en el 4.° y 5.° dedos, torpeza para girar llaves, atrofia evidente del primer interóseo dorsal, signo de Froment positivo e hipoestesia en el dorso cubital de la mano. Las velocidades de conducción muestran caída de 18 m/s a través del codo y ondas agudas positivas en la EMG del primer interóseo dorsal. ¿Cuál es el diagnóstico anatómico y la indicación terapéutica?",
                        "opciones": [
                            {"t": "Síndrome del túnel cubital severo en el codo con daño axonal activo; indicar descompresión quirúrgica pronta sin prolongar manejo conservador", "ok": True, "ir": "n2", "fb": "Correcto: la hipoestesia del dorso cubital y el bloqueo de conducción en el codo confirman túnel cubital, y la atrofia/denervación en EMG exigen cirugía oportuna."},
                            {"t": "Síndrome del canal de Guyon zona II; indicar descompresión exclusiva en la muñeca", "ok": False, "ir": "n1", "fb": "Error de localización: la pérdida sensitiva del dorso cubital y el enlentecimiento a través del codo descartan Guyon aislado."},
                            {"t": "Neuropatía leve; prescribir únicamente complejo B oral y revalorar en 12 meses", "ok": False, "ir": "n1", "fb": "Error: con atrofia muscular y signos de denervación axonal en la EMG, retrasar un año provoca pérdida irreversible de los intrínsecos de la mano."},
                        ],
                    },
                    "n2": {
                        "texto": "En quirófano proteges las ramas del nervio cutáneo antebraquial medial y liberas el ligamento de Osborne y la fascia del FCU. Al probar dinámicamente la flexión del codo a 100°, notas que el nervio cubital se desliza y salta completamente por delante del epicóndilo medial. ¿Cuál es el paso técnico correcto?",
                        "opciones": [
                            {"t": "Convertir a transposición anterior (subcutánea o submuscular), asegurándote de resecar el tabique intermuscular medial y liberar la arcada de Struthers proximal para evitar nuevos puntos de acodamiento", "ok": True, "ir": "fin", "fb": "Técnica impecable: la subluxación franca indica transposición y resecar el tabique intermuscular + arcada de Struthers evita el acodamiento proximal recurrente."},
                            {"t": "Cerrar inmediatamente sin transponer porque el nervio se acostumbrará a saltar sobre el hueso", "ok": False, "ir": "n2", "fb": "Dejar un nervio subluxando libremente sobre el epicóndilo produce neuritis friccional dolorosa y persistencia de los síntomas."},
                            {"t": "Transponer el nervio hacia adelante dejando intacto el tabique intermuscular medial", "ok": False, "ir": "n2", "fb": "Error clásico de cirugía de revisión: el tabique intermuscular medial intacto forma un filo agudo que vuelve a comprimir el nervio transpuesto."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completas la transposición anterior sin tensión y verificas el trayecto libre en todo el arco de flexoextensión. El paciente recupera sensibilidad protectora a los 3 meses y mejora sustancialmente la fuerza de pinza al año.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 2: Artrosis y patología degenerativa de mano y muñeca
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-man-degenerativa-muneca",
            "titulo": "Artrosis y patología degenerativa de mano y muñeca",
            "anio": "R3",
            "bloque": 5,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Rizartrosis (Eaton-Littler), Kienböck, colapso SLAC/SNAC y enfermedad de Dupuytren",
            "minutos": 19,
            "preguntaInicial": "Un carpintero de 56 años consulta por dolor crónico en el lado radial de la muñeca 10 años después de una caída mal tratada. La radiografía muestra colapso carpal con artrosis en la fosa escafoidea y en la articulación capitolunar, pero la articulación radiolunar se ve completamente preservada (muñeca SLAC estadio III): ¿por qué la carpectomía de fila proximal ya no es ideal en este estadio y qué cirugía preservadora de movimiento eliges?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La patología degenerativa y fibrosante de la mano y la muñeca compromete las dos funciones humanas más finas: la pinza de precisión del pulgar y la plataforma estable e indolora del carpo. Para el residente de tercer año, dominar cuatro entidades emblemáticas —rizartrosis trapeciometacarpiana, enfermedad de Kienböck, colapso carpal progresivo SLAC/SNAC y contractura de Dupuytren— permite seleccionar cirugías preservadoras de movimiento con alta satisfacción funcional y evitar fusiones totales innecesarias o lesiones neurovasculares evitables.",
                "secciones": [
                    {
                        "h": "1. Rizartrosis trapeciometacarpiana (CMC-1): clasificación de Eaton-Littler y opciones quirúrgicas",
                        "rotulos": ["Eaton-Littler I–IV", "Prueba de molienda", "Trapeciectomía + LRTI"],
                        "puntos": [
                            "La artrosis de la articulación trapeciometacarpiana del pulgar (rizartrosis) es la segunda artrosis sintomática más frecuente de la mano (tras las interfalángicas distales), con fuerte predominio en mujeres posmenopáusicas (~10:1) por laxitud progresiva del ligamento oblicuo palmar ('beak ligament') y fuerzas de compresión que multiplican por 12 la carga de la pinza lateral.",
                            "Clínicamente cursa con dolor en la base del pulgar al abrir frascos o girar llaves, prominencia dorsal en 'hombro cuadrado' por subluxación dorsorradial de la base del 1.er metacarpiano, hiperextensión compensatoria secundaria de la articulación MCF ('deformidad en Z') y prueba de molienda axial positiva ('grind test': compresión axial + rotación que reproduce dolor y crepitación).",
                            "La clasificación radiográfica de Eaton-Littler (usando proyección de Robert o Bett) divide la enfermedad en cuatro estadios: Estadio I (espacio articular normal o ensanchado por sinovitis, subluxación <1/3), Estadio II (estrechamiento leve CMC-1, osteofitos <2 mm), Estadio III (estrechamiento marcado, esclerosis/quistes subcondrales, osteofitos >2 mm, articulación escafotrapeciotrapezoidea STT conservada) y Estadio IV (artrosis combinada CMC-1 y STT pantrapecial).",
                            "El manejo conservador (férula termoplástica estabilizadora de la base del pulgar, AINE tópicos/orales, terapia ocupacional con utensilios ergonómicos e infiltración intraarticular de corticosteroide) controla satisfactoriamente a la mayoría de los pacientes durante años.",
                            "Ante dolor refractario en estadios II–IV, el procedimiento quirúrgico más consolidado es la trapeciectomía total combinada con reconstrucción ligamentaria e interposición tendinosa (LRTI, usando la mitad o totalidad del FCR), o bien trapeciectomía + suspensión con botón/hilo o trapeciectomía simple (estudios Cochrane y aleatorizados muestran resultados de dolor y función muy similares a largo plazo, con menos morbilidad tendinosa en la simple/suspensión). En trabajadores manuales jóvenes sin artrosis STT puede considerarse artrodesis CMC-1 (mayor fuerza de pinza a costa de incapacidad para apoyar la palma plana), y en casos seleccionados artroplastia de doble movilidad.",
                        ],
                        "figura": fig_png(
                            "r3-man-nb3-rizartrosis-dupuytren.png",
                            "Rizartrosis trapeciometacarpiana avanzada (subluxación del primer metacarpiano) y anatomía de las cuerdas fibrosas en la enfermedad de Dupuytren.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "2. Enfermedad de Kienböck (osteonecrosis del semilunar): varianza cubital y clasificación de Lichtman",
                        "rotulos": ["Varianza cubital negativa", "Lichtman I–IV", "Nivelación radial"],
                        "puntos": [
                            "La enfermedad de Kienböck es la osteonecrosis avascular idiopática del hueso semilunar, más frecuente en adultos jóvenes (20–40 años, predominio masculino en trabajos manuales con vibración). Su factor anatómico mecánico mejor documentado es la varianza cubital NEGATIVA (cúbito más corto que el radio, presente en ~75 % de los pacientes), que concentra fuerzas de cizallamiento entre la esquina cubital del radio y el semilunar.",
                            "Se manifiesta con dolor dorsal central insidioso de la muñeca, pérdida de extensión y fuerza de prensión, y dolor exquisito a la palpación inmediatamente distal al tubérculo de Lister.",
                            "La clasificación de Lichtman dicta directamente el tratamiento: Estadio I (radiografías normales; diagnóstico exclusivo por RM con hipointensidad difusa del semilunar en T1), Estadio II (esclerosis densa del semilunar manteniendo altura y morfología normales), Estadio IIIA (colapso/fragmentación del semilunar CON alineamiento carpal normal, ángulo radioescafoideo <60°), Estadio IIIB (colapso + flexión fija del escafoides con 'signo del anillo' y ángulo radioescafoideo >60°), Estadio IIIC (fractura coronal completa del semilunar) y Estadio IV (artrosis radiocarpiana o mediocarpiana avanzada).",
                            "Algoritmo quirúrgico por estadio: Estadio I -> inmovilización temporal + AINE (vigilancia); Estadios II y IIIA con varianza cubital NEGATIVA -> osteotomía de acortamiento del radio distal ('procedimiento de nivelación articular' para descargar el semilunar en ~45 %); Estadios II y IIIA con varianza cubital NEUTRA o POSITIVA -> acortamiento del hueso grande o injerto óseo vascularizado (arteria suprarretinacular 4+5 extensor).",
                            "En estadio IIIB (colapso con malrotación carpal fija) las nivelaciones articulares ya no bastan y se requieren cirugías de salvamento preservadoras de movimiento: carpectomía de fila proximal (PRC, si la cabeza del grande y la fosa lunar están sanas) o artrodesis parciales (STT o escafocapitada); en estadio IV con artrosis pancarpal se indica artrodesis total de muñeca o denervación selectiva.",
                        ],
                        "figura": fig_svg(
                            "r3-man-degenerativa-dupuytren.svg",
                            "Algoritmos por estadios de rizartrosis (Eaton-Littler), Kienböck (Lichtman), colapso SLAC/SNAC y Dupuytren.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Colapso carpal avanzado (SLAC y SNAC): patrón predecible y cirugías de salvamento",
                        "rotulos": ["Respeto radiolunar", "Estadios I, II y III", "PRC vs 4 esquinas"],
                        "puntos": [
                            "El colapso avanzado escafolunar (SLAC: secuela de disociación crónica del ligamento escafolunar, causa #1 de artrosis degenerativa de muñeca) y el colapso avanzado por no unión de escafoides (SNAC) siguen una progresión artrósica notablemente predecible descrita por Watson y Ballet.",
                            "Progresión anatómica por estadios: Estadio I (artrosis entre la estiloides radial y el polo distal/radial del escafoides), Estadio II (artrosis de toda la fosa escafoidea del radio; en SNAC el fragmento proximal del escafoides suele mantenerse intacto) y Estadio III (artrosis mediocarpiana entre el hueso grande y el semilunar conforme el grande migra proximalmente). Clave anatómica salvadora: la articulación RADIOLUNAR (fosa lunar del radio con el semilunar) es casi esférica y permanece PRESERVADA incluso en estadio III.",
                            "Esta preservación radiolunar permite dos grandes cirugías preservadoras de movimiento (que conservan ~50–60 % del arco de movilidad normal sin dolor): la carpectomía de la fila proximal (PRC: escisión de escafoides, semilunar y piramidal, articulando la cabeza del grande contra la fosa lunar del radio) y la escisión del escafoides + artrodesis de cuatro esquinas (fusión de grande, ganchoso, semilunar y piramidal).",
                            "Regla decisoria clásica entre PRC y artrodesis de 4 esquinas: en SLAC/SNAC Estadio II (cabeza del grande y fosa lunar intactas), la PRC es más sencilla, tiene recuperación más rápida y cero riesgo de pseudoartrosis o retiro de implantes, aunque la artrodesis de 4 esquinas conserva ligeramente más fuerza de prensión en trabajadores pesados. En Estadio III (donde la articulación capitolunar ya está artrósica y la cabeza del grande perdió su cartílago), la PRC está contraindicada y el procedimiento de elección es escisión del escafoides + ARTRODESIS DE CUATRO ESQUINAS (corrigiendo siempre la deformidad DISI del semilunar al fijar).",
                            "En el raro Estadio IV (artrosis pancarpal que destruyó incluso la articulación radiolunar) o fracaso de cirugías previas, las opciones son artrodesis total de muñeca (fijada en ~10°–15° de extensión y ligera desviación cubital para máxima fuerza de prensión) o artroplastia total de muñeca en pacientes de baja demanda (artritis reumatoide).",
                        ],
                        "figura": fig_png(
                            "r3-man-nb3-rizartrosis-dupuytren.png",
                            "Concepto de colapso carpal degenerativo y protección del movimiento funcional de la muñeca y el pulgar.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "4. Enfermedad de Dupuytren: fisiopatología, anatomía de cuerdas y criterios quirúrgicos",
                        "rotulos": ["Miofibroblastos colágeno III", "Cuerda espiral y haz NV", "Prueba de Hueston"],
                        "puntos": [
                            "La enfermedad de Dupuytren es una proliferación fibroproliferativa benigna de la fascia palmar mediada por miofibroblastos (con cambio de colágeno tipo I a predominio de colágeno tipo III) que forma inicialmente nódulos palmares y posteriormente cuerdas longitudinales retráctiles que flexionan progresivamente los dedos (anular #1 y meñique #2). Tiene herencia autosómica dominante de penetrancia variable (predominio en varones >50 años de ascendencia europea, asociada a diabetes, tabaquismo, alcoholismo y anticonvulsivantes).",
                            "Diátesis de Dupuytren (factores que predicen enfermedad agresiva y alta tasa de recurrencia): inicio temprano (<40–50 años), sexo masculino, historia familiar marcada, afectación bilateral, afectación radial (pulgar/índice) y lesiones fibromatosas ectópicas (almohadillas de Garrod en dorso de IFP, enfermedad de Ledderhose en fascia plantar y enfermedad de Peyronie en pene).",
                            "Anatomía quirúrgica obligatoria de las bandas normales convertidas en cuerdas patológicas: la cuerda pretendinosa flexiona la MCF; la cuerda natatoria produce contractura de la comisura; y la temible CUERDA ESPIRAL (formada por banda pretendinosa + banda espiral + hoja digital lateral + ligamento de Grayson —NUNCA por el ligamento de Cleland, que queda dorsal—) envuelve y desplaza el paquete neurovascular digital hacia CENTRAL (línea media) y SUPERFICIAL justo bajo la piel, convirtiéndolo en blanco fácil del bisturí si no se identifica primero proximalmente.",
                            "Criterio de intervención (prueba de la mesa de Hueston positiva: el paciente ya no logra apoyar plana la palma sobre una mesa): contractura en flexión de la articulación MCF >=30° o CUALQUIER contractura progresiva de la articulación IFP (la IFP desarrolla rápidamente retracción capsular secundaria difícil de corregir).",
                            "Opciones terapéuticas actuales: 1) Fasciectomía parcial selectiva abierta (estándar de oro con menor tasa de recurrencia a 5 años ~20–30 %, usando incisiones en zigzag de Brunner o incisiones longitudinales convertidas en Z-plastias, o técnica de palma abierta de McCash); 2) Aponeurotomía percutánea con aguja (mínimamente invasiva y rápida recuperación, ideal en cuerdas MCF aisladas en pacientes mayores, pero mayor recurrencia ~50–70 % a 5 años); y 3) Colagenasa de Clostridium histolyticum (donde esté disponible comercialmente; evitar inyectar sobre tendones flexores por riesgo de ruptura).",
                        ],
                        "figura": fig_svg(
                            "r3-man-degenerativa-dupuytren.svg",
                            "Anatomía de la cuerda espiral de Dupuytren y desplazamiento central/superficial del nervio digital.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Artrosis interfalángica (Heberden/Bouchard) y artritis reumatoide en la mano",
                        "rotulos": ["Heberden y Bouchard", "Artrodesis IFD", "Secuencia en mano reumatoide"],
                        "puntos": [
                            "La osteoartrosis primaria de los dedos produce osteofitos dorsolaterales clásicos llamados nódulos de Heberden en las interfalángicas distales (IFD, acompañados frecuentemente de quistes mucoides dorsales que pueden deformar la matriz ungueal) y nódulos de Bouchard en las interfalángicas proximales (IFP).",
                            "Cuando la artrosis de la IFD produce dolor refractario, deformidad angular o inestabilidad, el tratamiento estándar y definitivo es la artrodesis de la IFD (con tornillo sin cabeza canulado intramedular en 0°–15° de flexión); en la IFP del 4.° y 5.° dedos (claves para la prensión de poder), la artroplastia de silicona o pirocarbono preserva movimiento, mientras que en el índice (clave para la pinza lateral contra el pulgar) suele preferirse artrodesis IFP en ~30°–40° de flexión por mayor estabilidad.",
                            "En la mano reumatoide (cuya incidencia quirúrgica severa ha bajado gracias a los FAME biológicos), sigue vigente la regla jerárquica de reconstrucción de proximal a distal: corregir primero la alineación y estabilidad de la MUÑECA (sinovectomía, procedimiento de Sauvé-Kapandji o artrodesis parcial radiolunar) antes de operar las MCF o los dedos, porque el colapso radial de la muñeca perpetúa la desviación cubital de las MCF.",
                            "Dos deformidades clásicas reumatoides que debes distinguir: cuello de cisne (hiperextensión de IFP + flexión de IFD, generalmente por tensión de intrínsecos o falla de la placa volar) y dedo en ojal o boutonnière (flexión de IFP + hiperextensión de IFD por ruptura de la bandeleta central del extensor con migración volar de las bandas laterales).",
                            "El síndrome de Vaughan-Jackson en artritis reumatoide es la ruptura secuencial por atrición de los tendones extensores (empezando por el meñique y avanzando hacia radial) sobre una cabeza cubital luxada dorsalmente y erosionada ('signo de la tecla de piano'), requiriendo resección de la cabeza cubital (Darrach o Sauvé-Kapandji) más transferencia tendinosa (EIP al meñique/anular), nunca reparación término-terminal directa sobre tendón necrótico.",
                        ],
                        "figura": fig_png(
                            "r3-man-nb3-rizartrosis-dupuytren.png",
                            "Equilibrio biomecánico entre pulgar, carpo y arcos digitales en la reconstrucción degenerativa de la mano.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "6. Rehabilitación especializada de mano y prevención de rigidez",
                        "rotulos": ["Edema y posición intrínseco plus", "Férula nocturna en Dupuytren", "Protección de nervios"],
                        "puntos": [
                            "La rigidez digital es el enemigo silencioso de toda cirugía de mano y muñeca: los ligamentos colaterales de las MCF están tensos en flexión y laxos en extensión, mientras que los de las IFP están tensos en extensión; por ello, toda inmovilización temporal debe mantener la 'posición intrínseco plus' (muñeca en 20°–30° de extensión, MCF en 70°–90° de flexión e IFP/IFD en 0° de extensión completa).",
                            "Tras una fasciectomía parcial de Dupuytren, las complicaciones principales son hematoma palmar (mayor riesgo de necrosis cutánea e infección; usar hemostasia tras soltar el torniquete o técnica de palma abierta), lesión del nervio digital (2–5 %, mayor en revisiones) y recidiva de contractura IFP; la terapia temprana con férula nocturna en extensión durante 3 a 6 meses ayuda a mantener la ganancia lograda.",
                            "Después de una trapeciectomía + LRTI, el pulgar se inmoviliza en espica durante ~4 semanas para permitir la cicatrización ligamentaria y luego se inicia movilización activa suave evitando pinzas forzadas hasta las 10–12 semanas; la mejoría definitiva del dolor y la fuerza suele continuar progresando hasta los 6–12 meses.",
                            "Tras una artrodesis de cuatro esquinas se verifica la consolidación en TC o radiografías seriadas a las 6–8 semanas antes de retirar la férula y cargar fuerza, vigilando la ausencia de pinzamiento dorsal por tornillos o placa (uno de los motivos de dolor residual más prevenibles hundiendo la placa en el hueso grande).",
                            "En toda cirugía de muñeca y mano, la elevación estricta por encima del nivel del corazón durante las primeras 72 horas y el movimiento activo inmediato de los dedos libres previenen el edema crónico y el síndrome doloroso regional complejo (SDRC).",
                        ],
                        "figura": fig_svg(
                            "r3-man-degenerativa-dupuytren.svg",
                            "Principios de protección posoperatoria, posición intrínseco plus y seguimiento radiográfico en cirugía de mano y muñeca.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Patología", "Clasificación / hallazgo", "Estadio preservador", "Cirugía de elección"],
                    "filas": [
                        ["Rizartrosis CMC-1", "Eaton-Littler I–IV, grind test +", "Estadios II–IV refractarios", "Trapeciectomía (+/- LRTI o suspensión)"],
                        ["Kienböck", "Lichtman I–IV, varianza cubital -", "II / IIIA con varianza negativa", "Osteotomía de acortamiento radial"],
                        ["SLAC / SNAC", "Respeto articulación radiolunar", "Estadio II vs Estadio III", "II: PRC o 4 esq. · III: Artrodesis 4 esquinas"],
                        ["Dupuytren", "Hueston +, MCF >=30° o IFP >0°", "Cuerda espiral desplaza haz NV", "Fasciectomía parcial selectiva"],
                    ],
                },
                "banderas_rojas": [
                    "Disecar una cuerda espiral de Dupuytren sin identificar primero el paquete neurovascular en tejido sano proximal: altísimo riesgo de seccionar el nervio digital desplazado superficial y centralmente.",
                    "Indicar carpectomía de fila proximal (PRC) en una muñeca SLAC/SNAC estadio III con artrosis de la cabeza del grande: provoca dolor persistente precoz por choque hueso sobre hueso.",
                    "Intentar sutura directa término-terminal de tendones extensores rotos por atrición en síndrome de Vaughan-Jackson sin resecar la cabeza cubital luxada: re-ruptura garantizada.",
                    "Inmovilizar la mano con las MCF en extensión y las IFP en flexión ('posición intrínseco minus'): genera contracturas articulares rígidas casi imposibles de rehabilitar.",
                ],
                "perlas": [
                    "En rizartrosis Eaton-Littler II–IV refractaria, la trapeciectomía (con LRTI, suspensión o simple) alivia el dolor en >90 % de los pacientes.",
                    "Kienböck II/IIIA con varianza cubital NEGATIVA -> acortamiento radial; con varianza neutra/positiva -> acortamiento del grande o injerto vascularizado.",
                    "SLAC y SNAC respetan la fosa semilunar del radio: en estadio II valen PRC o 4 esquinas; en estadio III (cabeza del grande artrósica) elige ARTRODESIS DE 4 ESQUINAS.",
                    "En la cuerda espiral de Dupuytren participa el ligamento de Grayson (volar al haz NV), NUNCA el ligamento de Cleland (dorsal al haz NV).",
                    "Criterio quirúrgico de Dupuytren: prueba de la mesa de Hueston positiva, contractura MCF >=30° o cualquier contractura progresiva de la IFP.",
                ],
            },
            "guion": {
                "entrada": "La mano y la muñeca exigen una combinación especial de paciencia diagnóstica y precisión geométrica. Hoy vamos a dominar las cuatro grandes patologías degenerativas y fibrosantes que verás en consulta de R3: rizartrosis del pulgar, osteonecrosis del semilunar o Kienböck, colapso carpal SLAC y SNAC, y enfermedad de Dupuytren.",
                "puentes": [
                    "Arrancamos por la base del pulgar: cómo estadificar la rizartrosis con Eaton-Littler y por qué la trapeciectomía sigue siendo el estándar imbatible.",
                    "Pasemos al centro del carpo con la enfermedad de Kienböck: el papel clave de la varianza cubital negativa y el algoritmo exacto de Lichtman.",
                    "Ahora revisemos el colapso carpal SLAC y SNAC y el detalle anatómico salvador que permite conservar movimiento: el respeto de la articulación radiolunar.",
                    "Entremos a la enfermedad de Dupuytren, donde conocer la anatomía exacta de la cuerda espiral y del ligamento de Grayson te evita seccionar un nervio digital.",
                    "Repasemos también la artrosis interfalángica y las reglas clave de la mano reumatoide, incluido el síndrome de Vaughan-Jackson.",
                    "Cerramos con la rehabilitación de mano, la posición intrínseco plus y los cuidados que previenen la rigidez posoperatoria.",
                ],
                "cierre": "Llévate cuatro reglas de oro en el bolsillo: trapeciectomía para rizartrosis refractaria, acortamiento radial en Kienböck II-IIIA con varianza negativa, artrodesis de cuatro esquinas en SLAC estadio III, y busca siempre el nervio digital en zona sana proximal antes de cortar una cuerda de Dupuytren. Resuelve el caso clínico ahora.",
            },
            "guias": [
                {"t": "Wajon et al. — Surgery for Thumb (Trapeziometacarpal Joint) Osteoarthritis (Cochrane Review)", "u": "https://pubmed.ncbi.nlm.nih.gov/25702783/"},
                {"t": "Lichtman et al. — Kienböck Disease: The State of the Art (JAAOS / J Hand Surg 2016)", "u": "https://pubmed.ncbi.nlm.nih.gov/27177916/"},
                {"t": "Watson HK, Ballet FL — The SLAC Wrist: Scapholunate Advanced Collapse Pattern of Degenerative Arthritis (J Hand Surg 1984)", "u": "https://pubmed.ncbi.nlm.nih.gov/6725894/"},
                {"t": "AAOS / OrthoInfo — Dupuytren's Disease & Arthritis of the Thumb", "u": "https://orthoinfo.aaos.org/en/diseases--conditions/dupuytrens-disease/"},
            ],
            "tarjetas": [
                card("¿Qué ligamento principal falla en la fisiopatología de la rizartrosis trapeciometacarpiana?", "El ligamento oblicuo palmar ('beak ligament'), produciendo subluxación dorsorradial del 1.er metacarpiano."),
                card("¿Qué diferencia al estadio III del estadio IV de Eaton-Littler en la rizartrosis?", "El estadio IV añade artrosis pantrapecial afectando también la articulación escafotrapeciotrapezoidea (STT)."),
                card("¿Qué variante anatómica radiográfica se asocia en ~75 % de los pacientes con enfermedad de Kienböck?", "Varianza cubital NEGATIVA (cúbito más corto que el radio, sobrecargando el semilunar)."),
                card("¿Cómo se diagnostica la enfermedad de Kienböck en estadio I de Lichtman si las radiografías son normales?", "Mediante resonancia magnética de muñeca (hipointensidad difusa del semilunar en T1)."),
                card("¿Cuál es el tratamiento quirúrgico de elección para Kienböck estadios II y IIIA con varianza cubital negativa?", "Osteotomía de acortamiento del radio distal (nivelación articular que descarga el semilunar)."),
                card("¿Qué articulación del carpo permanece clásicamente PRESERVADA en los patrones artrósicos SLAC y SNAC?", "La articulación radiolunar (semilunar con la fosa lunar del radio)."),
                card("¿Por qué está contraindicada la carpectomía de fila proximal (PRC) en un SLAC/SNAC estadio III?", "Porque en el estadio III la cabeza del hueso grande ya tiene pérdida de cartílago (artrosis mediocarpiana) y fallaría al articular contra la fosa lunar; se indica artrodesis de 4 esquinas."),
                card("¿Qué huesos se fusionan en la artrodesis de cuatro esquinas y qué hueso se reseca?", "Se reseca el escafoides y se fusionan grande, ganchoso, semilunar y piramidal (corrigiendo la deformidad DISI)."),
                card("¿Qué ligamento digital participa en la cuerda espiral de Dupuytren y cuál NO participa?", "Participa el ligamento de Grayson (volar); NO participa el ligamento de Cleland (dorsal al paquete neurovascular)."),
                card("¿Hacia dónde desplaza la cuerda espiral de Dupuytren al paquete neurovascular digital?", "Hacia CENTRAL (línea media del dedo) y SUPERFICIAL justo debajo de la piel palmar."),
                card("¿Cuáles son los criterios quirúrgicos clásicos en la enfermedad de Dupuytren?", "Prueba de la mesa de Hueston positiva: contractura MCF >=30° o cualquier contractura progresiva de la articulación IFP."),
                card("¿Qué es el síndrome de Vaughan-Jackson en la artritis reumatoide?", "Ruptura secuencial por atrición de los tendones extensores (empezando por el meñique hacia radial) sobre la cabeza cubital luxada dorsalmente."),
            ],
            "preguntas": [
                preg("Una mujer de 61 años presenta dolor severo en la base del pulgar al abrir frascos, prueba de molienda positiva y radiografía con estrechamiento marcado CMC-1 y osteofitos >2 mm con articulación STT sana (Eaton-Littler III), refractaria a férula e infiltración. ¿Cuál es el tratamiento quirúrgico más ampliamente aceptado?", ["Trapeciectomía total (con LRTI, suspensión tendinosa o simple)", "Carpectomía de la fila proximal", "Osteotomía de acortamiento radial", "Artrodesis total de muñeca"], 0, "En rizartrosis Eaton-Littler II–IV refractaria, la trapeciectomía ofrece >90 % de alivio doloroso y excelente función de la mano."),
                preg("Un hombre de 31 años refiere dolor dorsal central de muñeca de 8 meses; la radiografía muestra esclerosis densa del semilunar sin colapso ni malrotación (Lichtman II) y varianza cubital negativa de -3 mm. ¿Qué cirugía descarga eficazmente el semilunar?", ["Osteotomía de acortamiento del radio distal", "Artrodesis total de muñeca", "Resección del escafoides", "Liberación del túnel del carpo"], 0, "En Kienböck Lichtman II–IIIA con varianza cubital negativa, acortar el radio nivela la articulación y reduce ~45 % la carga sobre el semilunar."),
                preg("Un paciente de 55 años presenta muñeca SLAC estadio III (artrosis radioescafoidea y capitolunar con fosa radiolunar completamente preservada) y desea conservar parte del movimiento de la muñeca. ¿Cuál es la cirugía de elección?", ["Escisión del escafoides más artrodesis de cuatro esquinas (corrigiendo el DISI)", "Carpectomía de la fila proximal (PRC)", "Osteotomía de acortamiento cubital", "Estiloidectomía radial aislada"], 0, "En estadio III la cabeza del grande ya está dañada y contraindica la PRC; la artrodesis de 4 esquinas aprovecha la articulación radiolunar intacta."),
                preg("Durante una fasciectomía parcial selectiva por contractura de Dupuytren del anular con cuerda espiral, ¿dónde debes esperar encontrar desplazado el paquete neurovascular digital?", ["Desplazado hacia la línea media (central) y más superficial, inmediatamente bajo la piel", "Desplazado profundamente al dorso detrás del tendón extensor", "Completamente ausente por reabsorción fibrosa", "Pegado al ligamento de Cleland en la cara dorsal"], 0, "La cuerda espiral envuelve el haz neurovascular y lo tracciona hacia central y volar-superficial, exigiendo disección cuidadosa de proximal a distal."),
                preg("¿Qué hallazgo clínico constituye indicación quirúrgica formal en la enfermedad de Dupuytren?", ["Contractura en flexión de MCF >=30° o cualquier contractura progresiva de la articulación IFP (prueba de Hueston positiva)", "Presencia aislada de un nódulo palmar indoloro sin contractura", "Dolor nocturno en los tres primeros dedos", "Rigidez matutina sin cuerdas palmares"], 0, "Los nódulos aislados sin contractura se observan; la cirugía se indica al alcanzar MCF >=30° o cualquier flexión progresiva de la IFP."),
                preg("¿Cuál de las siguientes estructuras anatómicas de la fascia digital NO forma parte de la cuerda espiral en la enfermedad de Dupuytren?", ["Ligamento de Cleland", "Ligamento de Grayson", "Banda pretendinosa", "Hoja digital lateral"], 0, "El ligamento de Cleland es dorsal al paquete neurovascular y clásicamente NO se involucra en Dupuytren."),
                preg("Una paciente con artritis reumatoide presenta incapacidad súbita e indolora para extender el meñique y el anular, acompañada de prominencia dorsal dolorosa de la cabeza del cúbito ('tecla de piano'). ¿Cuál es el diagnóstico y el plan quirúrgico correcto?", ["Síndrome de Vaughan-Jackson; resecar/estabilizar la cabeza cubital (Darrach o Sauvé-Kapandji) + transferencia tendinosa (ej. EIP)", "Lesión del nervio interóseo posterior; observación 6 meses", "Enfermedad de Dupuytren; fasciectomía palmar", "Tenosinovitis de De Quervain; liberar 1.er compartimento"], 0, "En Vaughan-Jackson debe eliminarse primero la espícula cubital que desgarró los extensores y reconstruir la extensión mediante transferencia o injerto."),
                preg("¿Cuál es la posición correcta de inmovilización temporal de la mano ('posición intrínseco plus' o segura) para prevenir rigidez articular irreversible?", ["Muñeca en 20°–30° de extensión, MCF en 70°–90° de flexión e IFP/IFD en 0° de extensión completa", "Muñeca en flexión palmar máxima y MCF en hiperextensión", "MCF en 0° de extensión e IFP en 90° de flexión", "Todos los dedos completamente cerrados en puño"], 0, "Flexionar las MCF tensa sus ligamentos colaterales y extender las IFP tensa la placa volar y colaterales, evitando contracturas retráctiles."),
            ],
            "caso": {
                "titulo": "Colapso carpal SLAC estadio III en un trabajador activo",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Un técnico electricista de 56 años consulta por dolor incapacitante en la muñeca derecha y pérdida de fuerza de prensión 12 años después de un esguince grave de muñeca nunca operado. Las radiografías muestran ensanchamiento escafolunar de 5 mm, colapso carpal con deformidad en DISI, artrosis severa radioescafoidea Y capitolunar (cabeza del grande erosionada), pero con la articulación radiolunar completamente conservada. ¿Cómo clasificas esta muñeca y qué cirugía preservadora de movimiento eliges?",
                        "opciones": [
                            {"t": "Muñeca SLAC estadio III; indicar escisión del escafoides más artrodesis de cuatro esquinas (grande, ganchoso, semilunar y piramidal) reduciendo el DISI", "ok": True, "ir": "n2", "fb": "Elección exacta: al estar dañada la cabeza del grande (estadio III), la PRC está contraindicada y la artrodesis de 4 esquinas aprovecha la fosa radiolunar sana preservando fuerza y ~50 % de movilidad."},
                            {"t": "Muñeca SLAC estadio III; realizar carpectomía de la fila proximal (PRC)", "ok": False, "ir": "n1", "fb": "Error de indicación: en estadio III el cartílago de la cabeza del grande ya está destruido; al apoyarlo en la fosa lunar producirá dolor precoz."},
                            {"t": "Enfermedad de Kienböck estadio II; realizar osteotomía de acortamiento radial", "ok": False, "ir": "n1", "fb": "El semilunar no está necrótico ni esclerosado; existe disociación escafolunar crónica con artrosis radioescafoidea y capitolunar (SLAC III)."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante la artrodesis de cuatro esquinas tras resecar el escafoides y decorticar las superficies mediocarpianas, notas que el semilunar sigue extendido dorsalmente (DISI de 25°). ¿Qué debes hacer ANTES de colocar el injerto y fijar la placa/tornillos?",
                        "opciones": [
                            {"t": "Reducir y flexionar el semilunar a posición neutra (alineando colinealmente radio-semilunar-hueso grande con clavija temporal) y hundir adecuadamente el implante para evitar pinzamiento dorsal en extensión", "ok": True, "ir": "fin", "fb": "Clave técnica definitiva: fijar el semilunar en DISI limita severamente la extensión de la muñeca y favorece el choque dorsal doloroso."},
                            {"t": "Fijar el semilunar tal como está en 25° de extensión dorsal porque la posición no afecta la movilidad final", "ok": False, "ir": "n2", "fb": "Error técnico clásico: fusionar en DISI bloquea la extensión funcional de la muñeca y produce dolor por pinzamiento radiocarpiano dorsal."},
                            {"t": "Dejar la placa dorsal sobresaliendo sobre el borde del radio para dar más palanca", "ok": False, "ir": "n2", "fb": "Una placa prominente provoca pinzamiento dorsal doloroso y tenosinovitis o ruptura de tendones extensores."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Reduces el semilunar a neutro, empaquetas autoinjerto de radio distal/escafoides y fijas con placa dorsal hundida. A las 8 semanas la TC confirma fusión sólida y a los 6 meses el paciente regresa a su trabajo sin dolor y con 75° de arco flexoextensión útil.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 3: Lesiones complejas de plexo braquial y nervio periférico
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-man-plexo-nervio",
            "titulo": "Lesiones complejas de plexo braquial y nervio periférico",
            "anio": "R3",
            "bloque": 5,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Seddon/Sunderland, exploración, injertos nerviosos, transferencias nerviosas y tendinosas",
            "minutos": 19,
            "preguntaInicial": "Un motociclista de 24 años llega 4 meses después de un traumatismo de alta energía con avulsión preganglionar de C5-C6 confirmada en mielo-RM (sin abducción de hombro ni flexión de codo, pero mano y muñeca C8-T1 normales): ¿por qué NO se puede reparar directamente la raíz en el foramen y qué transferencia nerviosa clásica devuelve la flexión del codo en el menor tiempo posible?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Las lesiones de nervio periférico y del plexo braquial adulto representan una carrera contrarreloj biológica: desde el momento de la denervación, las placas motoras neuromusculares se degradan progresivamente y pierden su capacidad de reinervación funcional al cabo de 12 a 18 meses. El residente de tercer año debe dominar las clasificaciones de Seddon y Sunderland, distinguir lesiones preganglionares de posganglionares del plexo braquial, elegir entre reparación primaria, injertos nerviosos y transferencias nerviosas distales, y aplicar con maestría los principios de las transferencias tendinosas cuando la recuperación nerviosa ya no es viable.",
                "secciones": [
                    {
                        "h": "1. Biología de la lesión nerviosa: Seddon, Sunderland y degeneración walleriana",
                        "rotulos": ["Seddon vs Sunderland I–V", "Degeneración walleriana", "Reloj 12–18 meses"],
                        "puntos": [
                            "La anatomía microscópica de un nervio periférico se organiza en tres capas conectivas concéntricas: endoneuro (rodea cada axón individual), perineuro (agrupa fascículos y forma la barrera hematonerviosa responsable de la fuerza tensil) y epineuro (envoltura externa que permite la sutura quirúrgica).",
                            "La clasificación de Seddon y su correspondencia más precisa en Sunderland (grados I a V) predicen la recuperación espontánea: Neuropraxia (Sunderland I: bloqueo focal de conducción por desmielinización con axón intacto; SIN degeneración walleriana; recuperación completa en semanas a 3 meses); Axonotmesis (Sunderland II: axón roto con endoneuro intacto -> recuperación completa ~1 mm/día; III: daño endoneural -> recuperación parcial incompleta; IV: daño perineural formando neuroma en continuidad -> requiere resección e injerto); y Neurotmesis (Sunderland V: transección completa del tronco nervioso -> nula recuperación sin cirugía). Mackinnon añadió el Grado VI (lesión mixta por fascículos).",
                            "Cuando se interrumpe el axón (grados II–V), el segmento distal sufre degeneración walleriana en las primeras 48–72 horas (las células de Schwann fagocitan la mielina y forman las bandas de Büngner que guían los brotes axonales a velocidad promedio de ~1 mm/día o ~2.5–3 cm/mes).",
                            "El signo de Tinel (parestesia distal al percutir el trayecto nervioso) que AVANZA progresivamente hacia distal indica regeneración axonal en curso; un Tinel estacionario sobre el sitio de lesión después de 3 meses sugiere un neuroma en continuidad (Sunderland IV) o transección (V).",
                            "Regla crítica de tiempos biológicos: los receptores sensitivos cutáneos pueden reinervarse incluso años después de la lesión, pero las placas motoras musculares sufren atrofia y fibrosis irreversible tras ~12 a 18 meses de denervación; por tanto, cualquier reconstrucción nerviosa debe garantizar que los axones alcancen el músculo blanco antes de ese límite.",
                        ],
                        "figura": fig_svg(
                            "r3-man-plexo-nervio-transferencias.svg",
                            "Clasificación de Seddon/Sunderland, algoritmo de plexo braquial y esquema de transferencias tendinosas clásicas.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "2. Principios de reparación nerviosa primaria, injertos y tiempos de exploración",
                        "rotulos": ["Neurorrafia sin tensión", "Autoinjerto de nervio sural", "Conductos vs aloinjertos"],
                        "puntos": [
                            "Toda herida abierta limpia por objeto cortante (vidrio, cuchillo) con déficit neurológico distal se asume neurotmesis (Sunderland V) y tiene indicación de exploración y reparación primaria temprana (idealmente dentro de las primeras 72 horas, antes de que los cabos se retraigan y fibrosen y mientras el cabo distal aún responde al neuroestimulador).",
                            "En contraste, en lesiones CERRADAS de baja energía o contusiones (por ejemplo, parálisis radial en fractura cerrada de húmero diafisario), la gran mayoría son neuropraxias o axonotmesis grado II que recuperan espontáneamente en 3 a 4 meses: se vigilan con examen clínico seriado, electromiografía basal a las 3–4 semanas (nunca antes de 3 semanas porque las ondas de fibrilación aún no aparecen) y ultrasonido/RM si hay duda; si a los 3–6 meses no hay signos clínicos ni EMG de reinervación, se explora quirúrgicamente.",
                            "Técnica de neurorrafia microquirúrgica: preparar los cabos bajo microscopio resecando tejido cicatricial hasta ver fascículos sanos protuberantes, alinear los vasos longitudinales epineurales y grupos fasciculares (sin rotar) y suturar el epineuro con nylon 8-0 a 10-0 SIN TENSIÓN (un cabo debe sostenerse unido con un solo punto de 9-0 sin desgarrarse; la tensión provoca isquemia intraneural y cicatriz infranqueable).",
                            "Cuando existe un defecto nervioso que impide la coaptación sin tensión: defectos cortos (<2–3 cm) en nervios sensitivos pequeños pueden puentearse con conductos biológicos o aloinjertos nerviosos procesados descelularizados; en cambio, para defectos mayores (>3 cm) o en nervios motores/mixtos mayores (mediano, cubital, radial, plexo), el estándar de oro sigue siendo el autoinjerto nervioso en cable (donante #1: nervio sural, aporta 30–40 cm con mínima secuela sensitiva en el borde lateral del pie; alternativas: nervio cutáneo antebraquial medial o interóseo posterior).",
                            "Recordatorio sobre orientación del autoinjerto: clásicamente se invierte el injerto nervioso (extremo distal a proximal) para evitar que los axones en regeneración se escapen por ramas colaterales laterales en lugar de llegar al cabo distal.",
                        ],
                        "figura": fig_png(
                            "r3-man-nb3-microcirugia.png",
                            "Principios microquirúrgicos de coaptación sin tensión y reconstrucción fascicular bajo aumento óptico.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "3. Lesiones del plexo braquial en el adulto: anatomía y preganglionar vs posganglionar",
                        "rotulos": ["Erb C5-C6 vs Klumpke C8-T1", "Signos preganglionares", "Prioridades funcionales"],
                        "puntos": [
                            "El plexo braquial (raíces C5–T1 -> 3 troncos -> 6 divisiones -> 3 fascículos -> ramas terminales) suele lesionarse en el adulto por accidentes de motocicleta de alta energía con tracción violenta entre hombro y cabeza: la tracción caudal del hombro lesiona raíces superiores C5-C6 (parálisis tipo Erb-Duchenne: pérdida de abducción/rotación externa de hombro y flexión de codo, mano normal; ~20–25 %); la tracción craneal del brazo lesiona raíces inferiores C8-T1 (tipo Klumpke: pérdida de intrínsecos de mano y flexores digitales); y las fuerzas extremas producen lesión panplexular C5-T1 (~50 %).",
                            "La distinción diagnóstica más trascendental en plexo braquial es separar una lesión PREGANGLIONAR (avulsión de la raíz directamente de la médula espinal, proximal al ganglio de la raíz dorsal -> IRREPARABLE mediante injerto directo) de una lesión POSGANGLIONAR (ruptura distal al ganglio -> potencialmente reparable con injertos nerviosos si los cabos proximales son viables).",
                            "Cinco signos clínicos y de imagen de lesión PREGANGLIONAR (avulsión radicular): 1) Síndrome de Horner ipsilateral (ptosis, miosis, anhidrosis por lesión simpática T1); 2) Parálisis de músculos proximales inervados directamente por las raíces (escápula alada por serrato anterior/torácico largo, parálisis de romboides/dorsal de la escápula o elevación del hemidiafragma por nervio frénico); 3) Pseudomeningoceles en mielo-TC o RM de alta resolución; 4) Dolor neuropático por desaferentación intenso y constante; y 5) En estudios electrofisiológicos, potenciales sensitivos (SNAP) CONSERVADOS en una extremidad completamente anestésica (porque el cuerpo neuronal sensitivo en el ganglio dorsal sigue intacto y conectado al nervio periférico).",
                            "Jerarquía internacional de prioridades reconstructivas en una lesión completa de plexo braquial (cuando los donantes son limitados): 1.ª prioridad absoluta = FLEXIÓN DEL CODO (bíceps/braquial); 2.ª prioridad = estabilidad y abducción/rotación externa del HOMBRO (supraescapular y axilar); 3.ª prioridad = sensibilidad protectora palmar y prensión rudimentaria de la mano.",
                            "La ventana óptima para cirugía nerviosa del plexo braquial cerrado sin recuperación espontánea es entre los 3 y 6 meses tras el trauma (antes de los 9–12 meses); pasada esa ventana se recurre a transferencias tendinosas, transferencias musculares libres funcionantes (músculo gracilis libre reinervado) o artrodesis.",
                        ],
                        "figura": fig_svg(
                            "r3-man-plexo-nervio-transferencias.svg",
                            "Diagnóstico diferencial entre avulsión preganglionar y ruptura posganglionar del plexo braquial y jerarquía reconstructiva.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "4. Transferencias nerviosas modernas (neurotizaciones): revolución en plexo y nervio periférico",
                        "rotulos": ["Transferencia de Oberlin", "Nervio espinal accesorio", "Tríceps -> Axilar"],
                        "puntos": [
                            "Las transferencias nerviosas (conectar un nervio o fascículo donante sano y prescindible cerca del músculo paralizado directamente al nervio receptor distal) han revolucionado la cirugía del plexo braquial y de nervios periféricos proximales porque acortan drásticamente la distancia de regeneración, permitiendo reinervar la placa motora mucho antes del límite de 12–18 meses.",
                            "Transferencia clásica #1 (Flexión de codo en parálisis C5-C6): procedimiento de OBERLIN — transferir 1 o 2 fascículos redundantes del nervio cubital (que inervan al FCU) directamente a la rama motora del músculo bíceps del nervio musculocutáneo, logrando flexión de codo MRC >=4/5 en >85–90 % de los pacientes sin déficit significativo en la mano. En la doble transferencia de Mackinnon se añade un fascículo del mediano (FCR) hacia la rama del braquial.",
                            "Transferencia clásica #2 (Abducción y rotación externa del hombro en C5-C6): transferir la rama distal del nervio espinal accesorio (XI par, preservando el trapecio superior) al nervio supraescapular (supraespinoso/infraespinoso), combinada con la transferencia de Leechavengvongs/Somsak (rama de la cabeza larga del tríceps del nervio radial hacia la división anterior del nervio axilar para reinervar el deltoides).",
                            "En lesiones panplexulares completas (C5-T1) donde faltan donantes intraplexulares, se recurre a donantes extraplexulares: nervios intercostales (T3–T6 hacia musculocutáneo o hacia un colgajo muscular libre de gracilis), nervio espinal accesorio o transferencia contralateral de C7 en centros especializados.",
                            "En lesiones altas del nervio cubital (en el codo o brazo), donde la distancia a los músculos intrínsecos de la mano supera los 35–40 cm y el pronóstico de recuperación motora con sutura proximal es pobre, la transferencia nerviosa supercargada término-lateral ('SETS': rama del pronador cuadrado del nervio interóseo anterior conectada a la rama motora profunda del cubital en la muñeca) ofrece 'niñera axonal' temprana para salvar los intrínsecos.",
                        ],
                        "figura": fig_png(
                            "r3-man-nb3-microcirugia.png",
                            "Concepto de coaptación microquirúrgica término-terminal en transferencias nerviosas distales cercanas a la placa motora.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "5. Principios de las transferencias tendinosas y esquemas clásicos (radial, mediano y cubital)",
                        "rotulos": ["Principios de Brand", "Tríada parálisis radial", "Oponentoplastia y garra"],
                        "puntos": [
                            "Cuando ha transcurrido demasiado tiempo (>12–18 meses), fracasó la reparación nerviosa o no existen nervios donantes, las transferencias tendinosas restauran función de forma inmediata y predecible si se cumplen los principios clásicos (Brand / Burkhalter): 1) Articulaciones pasivamente flexibles y tejidos blandos sin cicatriz (equilibrio de tejidos); 2) Músculo donante prescindible con fuerza MRC >=4/5–5/5 (todo músculo transferido pierde aproximadamente 1 grado de fuerza); 3) Excursión y fuerza adecuadas (flexores/extensores muñeca ~3 cm, extensores dedos ~5 cm, flexores dedos ~7 cm); 4) Línea de tracción recta; 5) Un solo tendón para una sola función; y 6) Preferiblemente músculos sinérgicos.",
                            "Esquema clásico de examen para PARÁLISIS DEL NERVIO RADIAL (mano caída: pérdida de extensión de muñeca, dedos y pulgar): 1) Pronador redondo (PT) -> Extensor radial corto del carpo (ECRB, para extensión neutra de muñeca sin desviación radial excesiva); 2) Flexor radial del carpo (FCR, variante de Brand) o Flexor cubital del carpo (FCU, evitando sacrificar el FCU si el paciente hace trabajo manual que requiere desviación cubital) -> Extensor común de los dedos (EDC); y 3) Palmar largo (PL) -> Extensor largo del pulgar (EPL, reencaminado volarmente).",
                            "Esquema para PARÁLISIS BAJA DEL NERVIO MEDIANO (pérdida de oposición del pulgar): oponentoplastia utilizando el extensor propio del índice (EIP, Burkhalter — excelente en lesiones combinadas), el palmar largo prolongado con fascia palmar (Camitz — ideal durante cirugía de túnel carpiano severo) o el FDS del 4.° dedo (Royle-Thompson/Bunnell) usando una polea en el pisiforme para reproducir el vector de abducción palmar-pronación.",
                            "Esquema para PARÁLISIS DEL NERVIO CUBITAL (mano en garra de 4.° y 5.° dedos y pérdida de pinza lateral fuerte): para corregir la garra dinámica (hiperextensión de MCF), si la prueba de Bouvier es positiva (al impedir pasivamente la hiperextensión MCF el paciente extiende las IF) basta un procedimiento estático (capsulodesis volar de Zancolli) o dinámico (transferencia de Zancolli lasso con FDS o transferencia de Stiles-Bunnell); para restaurar la pinza lateral (aductor del pulgar) se transfiere el ECRB prolongado con injerto tendinoso o el FDS del dedo medio.",
                            "Recuerda que el ECRB se elige como receptor de extensión de muñeca (y NO el ECRL) porque se inserta en el centro del 3.er metacarpiano logrando extensión equilibrada sin desviación radial excesiva.",
                        ],
                        "figura": fig_svg(
                            "r3-man-plexo-nervio-transferencias.svg",
                            "Tabla sinóptica de donantes, receptores y vectores biomecánicos en transferencias tendinosas de radial, mediano y cubital.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "6. Manejo del dolor neuropático, rehabilitación y reeducación cortical",
                        "rotulos": ["Dolor por desaferentación", "Reeducación motora", "Prevención contracturas"],
                        "puntos": [
                            "El dolor neuropático por desaferentación tras avulsión radicular del plexo braquial es uno de los dolores crónicos más intensos de la medicina y requiere manejo multimodal temprano con neuromoduladores (pregabalina, gabapentina, duloxetina o amitriptilina) y apoyo psicológico; en casos intratables seleccionados puede valorarse cirugía de zona de entrada de raíz dorsal (DREZ) por neurocirugía.",
                            "Mientras se espera la reinervación nerviosa (meses), la rehabilitación mantiene el arco pasivo de todas las articulaciones con estiramientos diarios y férulas dinámicas (por ejemplo, férula dinámica de extensión en parálisis radial) para que, cuando lleguen los axones, no encuentren una articulación anquilosada.",
                            "Tras una transferencia nerviosa como Oberlin, la reeducación cerebral (neuroplasticidad) comienza tan pronto aparecen contracciones MRC 1–2: el paciente entrena inicialmente flexionando la muñeca (activando el FCU donante) al tiempo que intenta doblar el codo, hasta que la corteza motora reasigna la función de manera independiente y automática.",
                            "Tras transferencias tendinosas se inmoviliza la extremidad durante 3 a 4 semanas protegiendo la tensión de las suturas (técnica de entrelazado de Pulvertaft, mucho más resistente que la sutura término-terminal en uniones tendinosas de distinto calibre) antes de iniciar movilización activa protegida.",
                            "La evaluación seriada mediante dinamometría, escalas MRC, DASH y pruebas de sensibilidad protectora documenta objetivamente el progreso y permite detectar precozmente cuándo complementar con cirugías secundarias.",
                        ],
                        "figura": fig_png(
                            "r3-man-nb3-microcirugia.png",
                            "Integración entre reconstrucción microquirúrgica, entrelazado de Pulvertaft y reeducación cortical en la recuperación funcional.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Escenario", "Criterio / tiempo clave", "Técnica de elección", "Perla anatómica"],
                    "filas": [
                        ["Sección limpia aguda", "Neurotmesis (Sunderland V), <72 h", "Neurorrafia epineural sin tensión", "Si defecto >3 cm -> autoinjerto sural"],
                        ["Avulsión plexo C5-C6", "Preganglionar, ventana 3–6 meses", "Oberlin (FCU->bíceps) + XI->supraesc.", "1.ª prioridad absoluta: flexión de codo"],
                        ["Parálisis radial tardía", ">12–18 m o sin recuperación", "PT->ECRB, FCR->EDC, PL->EPL", "Usar ECRB (central), no ECRL"],
                        ["Parálisis cubital baja", "Garra 4.°-5.° (Bouvier +) y pinza", "Zancolli lasso + ECRB->aductor pulgar", "Músculo donante pierde ~1 grado MRC"],
                    ],
                },
                "banderas_rojas": [
                    "Diferir >12 meses una reconstrucción nerviosa motora en una lesión de plexo braquial sin signos de reinervación: la degeneración irreversible de placas motoras anula el éxito de injertos o transferencias nerviosas.",
                    "Suturar un nervio periférico bajo tensión estirando los cabos o flexionando forzadamente la articulación: genera isquemia intraneural, cicatrización fibrosa y falla completa.",
                    "Intentar una reparación con injerto sobre una raíz avulsionada preganglionarmente (signo de Horner, pseudomeningocele, SNAP preservado): no existen axones motores centrales viables.",
                    "Realizar transferencias tendinosas antes de lograr articulaciones pasivamente móviles y piel sana: el tendón transferido quedará adherido sin mover la articulación.",
                ],
                "perlas": [
                    "La velocidad promedio de regeneración axonal es ~1 mm/día (~2.5–3 cm/mes), y el reloj biológico de las placas motoras expira a los 12–18 meses.",
                    "En avulsión preganglionar del plexo braquial, los SNAP (potenciales sensitivos) permanecen NORMALES a pesar de la anestesia clínica porque el ganglio dorsal sigue intacto.",
                    "Prioridades en plexo braquial completo: 1) Flexión de codo, 2) Estabilidad/abducción de hombro, 3) Sensibilidad protectora y prensión básica.",
                    "Procedimiento de Oberlin = fascículo del nervio cubital (FCU) -> rama del bíceps (musculocutáneo), estándar para flexión de codo en C5-C6.",
                    "Tríada clásica de transferencias tendinosas en parálisis radial: PT -> ECRB, FCR -> EDC y PL -> EPL (sutura con entrelazado de Pulvertaft).",
                ],
            },
            "guion": {
                "entrada": "Pocas áreas de la ortopedia combinan tanta biología fina y estrategia temporal como las lesiones del plexo braquial y los nervios periféricos. Aquí el reloj corre desde el primer día: si no devuelves axones al músculo antes de doce a dieciocho meses, la placa motora muere. Hoy vas a dominar desde Seddon y Sunderland hasta la transferencia de Oberlin y los esquemas clásicos de transferencias tendinosas.",
                "puentes": [
                    "Empecemos por la biología del nervio lesionado: las cinco categorías de Sunderland, la degeneración walleriana y la regla del milímetro por día.",
                    "Pasemos a la mesa de quirófano: cuándo reparar primariamente sin tensión, cuándo esperar tres meses y cuándo usar autoinjerto de nervio sural.",
                    "Entremos al reto mayor del adulto joven en motocicleta: el plexo braquial y los cinco datos infalibles que distinguen una avulsión preganglionar de una posganglionar.",
                    "Revisemos la gran revolución de las transferencias nerviosas distales, encabezadas por la transferencia de Oberlin y la reinervación del hombro.",
                    "Cuando la ventana nerviosa ya cerró, llegan las transferencias tendinosas: repasemos los principios de Brand y las tríadas clásicas de radial, mediano y cubital.",
                    "Cerramos integrando el manejo del dolor por desaferentación, el entrelazado de Pulvertaft y la reeducación cerebral tras una transferencia.",
                ],
                "cierre": "Lleva siempre presentes estas claves: avulsión preganglionar da Horner y SNAP normales, flexión de codo es la primera prioridad en plexo, Oberlin usa un fascículo del cubital para el bíceps, y en parálisis radial tardía PT va a ECRB, FCR a EDC y PL a EPL. Practícalo en el caso clínico.",
            },
            "guias": [
                {"t": "Oberlin et al. — Nerve Transfer to Biceps Muscle Using a Part of Ulnar Nerve for C5-C6 Avulsion (J Hand Surg 1994)", "u": "https://pubmed.ncbi.nlm.nih.gov/8201186/"},
                {"t": "Mackinnon SE — Nerve Surgery & Nerve Transfer Principles (Hand Clin / Plast Reconstr Surg 2016)", "u": "https://pubmed.ncbi.nlm.nih.gov/26906062/"},
                {"t": "Ratner et al. — Tendon Transfers for Radial, Median, and Ulnar Nerve Palsies (JAAOS)", "u": "https://pubmed.ncbi.nlm.nih.gov/21205764/"},
                {"t": "AAOS / OrthoInfo — Brachial Plexus Injuries & Nerve Injuries", "u": "https://orthoinfo.aaos.org/en/diseases--conditions/brachial-plexus-injuries/"},
            ],
            "tarjetas": [
                card("¿En qué grados de Sunderland ocurre recuperación espontánea completa sin cirugía?", "Grado I (neuropraxia: desmielinización) y Grado II (axonotmesis con endoneuro intacto, regenera ~1 mm/día)."),
                card("¿Cuándo debe solicitarse la primera electromiografía (EMG) tras una lesión nerviosa cerrada?", "A partir de las 3 a 4 semanas tras el trauma (antes no han aparecido todavía las fibrilaciones ni ondas agudas positivas de denervación)."),
                card("¿Cuál es la ventana máxima aproximada antes de que las placas motoras musculares sufran degeneración irreversible?", "12 a 18 meses desde la denervación (por ello las reparaciones o transferencias nerviosas deben realizarse idealmente entre los 3 y 6 meses)."),
                card("¿Qué nervio donante es el estándar de oro como autoinjerto en cable para defectos nerviosos >3 cm?", "El nervio sural (aporta 30–40 cm con mínima secuela sensitiva en el borde lateral del pie)."),
                card("¿Por qué en una avulsión PREGANGLIONAR del plexo braquial los potenciales sensitivos (SNAP) permanecen NORMALES?", "Porque la lesión es proximal al ganglio de la raíz dorsal, por lo que el cuerpo neuronal sensitivo y su axón periférico permanecen íntegros aunque desconectados de la médula."),
                card("¿Qué hallazgos clínicos y radiológicos indican lesión preganglionar (avulsión radicular) del plexo braquial?", "Síndrome de Horner, escápula alada/parálisis romboides o frénico, pseudomeningoceles en mielo-RM, dolor intenso y SNAP conservados."),
                card("¿Cuál es la primera prioridad funcional en la reconstrucción de una lesión completa de plexo braquial?", "1.ª prioridad absoluta: flexión del codo (seguida de estabilidad/abducción del hombro)."),
                card("¿En qué consiste la transferencia nerviosa de Oberlin?", "Transferir 1–2 fascículos del nervio cubital (FCU) directamente a la rama motora del bíceps del nervio musculocutáneo para restaurar flexión del codo en lesiones C5-C6."),
                card("¿Qué transferencias nerviosas restauran la abducción y rotación externa del hombro en parálisis C5-C6?", "Nervio espinal accesorio (XI) -> nervio supraescapular, y rama de la cabeza larga del tríceps (radial) -> división anterior del nervio axilar (Somsak/Leechavengvongs)."),
                card("¿Cuál es el esquema clásico de transferencias tendinosas para una parálisis definitiva del nervio radial?", "PT -> ECRB (extensión muñeca), FCR -> EDC (extensión dedos) y PL -> EPL (extensión pulgar)."),
                card("¿Cuánto pierde aproximadamente de fuerza un músculo transferido y qué fuerza mínima debe tener el donante?", "Pierde aproximadamente 1 grado en la escala MRC, por lo que el donante debe tener al menos MRC 4/5 (idealmente 5/5)."),
                card("¿Qué es el signo de Bouvier en la mano en garra cubital?", "Si al bloquear pasivamente la hiperextensión de las MCF el paciente logra extender activamente las IFP/IFD (Bouvier positivo), el mecanismo extensor está íntegro y sirve una plastia anti-garra simple."),
            ],
            "preguntas": [
                preg("Un paciente de 25 años tras accidente en motocicleta presenta brazo flácido C5-T1 con ptosis y miosis ipsilateral (Horner), elevación del hemidiafragma y anestesia total de los dedos, pero la electroneurografía muestra potenciales de acción sensitivos (SNAP) normales en el nervio cubital y mediano. ¿Qué tipo de lesión confirma este hallazgo?", ["Avulsión radicular PREGANGLIONAR (irreparable mediante injerto directo a las raíces)", "Neuropraxia leve grado I de recuperación espontánea", "Ruptura posganglionar distal a la clavícula", "Síndrome del túnel carpiano bilateral"], 0, "Horner + parálisis frénica + SNAP conservados en una extremidad anestésica confirman avulsión preganglionar proximal al ganglio dorsal."),
                preg("Un hombre de 24 años sufre avulsión C5-C6 confirmada en mielo-RM con función de mano y muñeca intactas (C8-T1). A los 4 meses sin recuperación de bíceps ni deltoides, ¿qué procedimiento ofrece la restauración más rápida y confiable de la flexión del codo?", ["Transferencia nerviosa de Oberlin (fascículo FCU del nervio cubital a la rama del bíceps)", "Injerto de nervio sural suturado directamente al foramen vacío de C5", "Observación durante 24 meses más", "Artrodesis del codo en 90° de primera intención"], 0, "En una avulsión preganglionar C5-C6 a los 4 meses, la transferencia distal de Oberlin reinerva el bíceps en pocos meses con >85–90 % de éxito."),
                preg("¿En qué grado de la clasificación de Sunderland se preserva el tubo endoneural pese a romperse el axón, permitiendo regeneración espontánea completa a ~1 mm/día?", ["Sunderland grado II", "Sunderland grado I", "Sunderland grado IV", "Sunderland grado V"], 0, "Grado II corresponde a axonotmesis pura con endoneuro íntegro que guía los brotes axonales hacia su objetivo original."),
                preg("Una paciente sufre una herida limpia por vidrio en la cara volar de la muñeca con pérdida inmediata de sensibilidad en los tres primeros dedos y parálisis del abductor corto del pulgar. ¿Cuál es la conducta recomendada?", ["Exploración quirúrgica temprana (<72 h) y neurorrafia epineural primaria sin tensión bajo microscopio", "Esperar 4 meses para realizar electromiografía", "Inmovilizar 6 semanas sin explorar la herida", "Realizar inmediatamente oponentoplastia de Camitz sin reparar el nervio"], 0, "Una lesión aguda por objeto cortante con déficit neurológico es neurotmesis hasta demostrar lo contrario y exige reparación primaria temprana."),
                preg("En una parálisis definitiva del nervio radial tras falla de reparación hace 2 años, ¿qué combinación clásica de transferencias tendinosas (esquema de Brand) restaura extensión de muñeca, dedos y pulgar?", ["Pronador redondo -> ECRB, FCR -> EDC y Palmar largo -> EPL", "Bíceps -> FCR, FCU -> FPL y Braquiorradial -> pronador cuadrado", "Pronador redondo -> ECRL exclusivamente", "FDS del meñique -> bíceps"], 0, "PT->ECRB da extensión central de muñeca, FCR->EDC extiende dedos preservando el FCU, y PL->EPL restaura la extensión y retropulsión del pulgar."),
                preg("¿Por qué en la transferencia tendinosa para parálisis radial se sutura el pronador redondo al ECRB y NO al ECRL?", ["Porque el ECRB se inserta en el eje central (3.er metacarpiano), logrando extensión neutra sin desviación radial excesiva", "Porque el ECRL está inervado por el nervio mediano", "Porque el ECRB tiene el doble de excursión que los flexores de los dedos", "Porque el ECRL no existe en el 30 % de la población"], 0, "El ECRB actúa en la línea media del carpo logrando una extensión biomecánicamente equilibrada."),
                preg("¿Cuál es la razón por la que se espera al menos 3 semanas tras una parálisis radial cerrada para solicitar la electromiografía basal?", ["Porque las ondas agudas positivas y potenciales de fibrilación por denervación muscular tardan 2 a 3 semanas en aparecer tras la degeneración walleriana", "Porque la EMG antes de 3 semanas rompe el nervio", "Porque los axones ya habrán regenerado por completo en 3 semanas", "Porque el yeso impide evaluar la fractura"], 0, "Hacer una EMG en los primeros días da falsos negativos respecto al grado de denervación axonal."),
                preg("¿Qué técnica de sutura tendinosa ofrece la mayor resistencia mecánica al unir un tendón donante con uno receptor durante una transferencia tendinosa?", ["Entrelazado tendinoso de Pulvertaft (múltiples pases perpendiculares)", "Un solo punto simple de nylon 6-0 término-terminal", "Grapas metálicas cutáneas", "Pegamento de cianoacrilato solo"], 0, "El entrelazado de Pulvertaft permite ajustar con exactitud la tensión y soporta cargas muy superiores a la sutura término-terminal."),
            ],
            "caso": {
                "titulo": "Avulsión preganglionar C5-C6 del plexo braquial a los 4 meses",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un motociclista de 24 años que sufrió un trauma de alta energía hace 4 meses. Presenta hombro flácido sin abducción ni rotación externa y ausencia completa de flexión del codo (bíceps y braquial 0/5), pero extensión de muñeca, tríceps y función intrínseca de la mano completamente normales (5/5). La mielo-RM demuestra pseudomeningoceles en C5 y C6, y la EMG confirma ausencia de unidades motoras en bíceps y deltoides. ¿Cuál es la estrategia reconstructiva óptima en este momento?",
                        "opciones": [
                            {"t": "Programar transferencias nerviosas distales pronto (ventana óptima 3–6 meses): transferencia de Oberlin (fascículo cubital FCU -> bíceps, más fascículo mediano -> braquial) y XI par -> supraescapular + rama cabeza larga tríceps -> axilar", "ok": True, "ir": "n2", "fb": "Plan reconstructivo de vanguardia: aprovecha la ventana ideal (<6 meses) y los donantes sanos cercanos para devolver flexión de codo y abducción de hombro en pocos meses."},
                            {"t": "Esperar 18 meses con rehabilitación antes de considerar cualquier cirugía", "ok": False, "ir": "n1", "fb": "Error irreversible: a los 18 meses las placas motoras del bíceps y deltoides habrán degenerado y ninguna transferencia nerviosa funcionará."},
                            {"t": "Explorar el cuello y colocar injertos de sural desde los forámenes vacíos de C5 y C6", "ok": False, "ir": "n1", "fb": "Error anatómico: los pseudomeningoceles indican avulsión preganglionar; no existen cabos radiculares centrales viables donde anclar injertos."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante la disección de la transferencia de Oberlin en el brazo medial, abres el epineuro del nervio cubital y utilizas un neuroestimulador intraoperatorio para seleccionar los fascículos donantes. ¿Qué respuesta motora buscas antes de seccionar el fascículo?",
                        "opciones": [
                            {"t": "Elegir 1 o 2 fascículos que produzcan contracción aislada del flexor cubital del carpo (FCU), preservando los fascículos de los intrínsecos de la mano y los sensitivos", "ok": True, "ir": "fin", "fb": "Precisión quirúrgica de manual: el FCU es redundante y prescindible, protegiendo al 100 % la fuerza de pinza y sensibilidad de la mano."},
                            {"t": "Seccionar la totalidad del tronco del nervio cubital para tener máxima potencia", "ok": False, "ir": "n2", "fb": "Catastrófico: sacrificar todo el nervio cubital deja una mano en garra paralítica e insensible."},
                            {"t": "Elegir el fascículo que contraiga más fuerte el primer interóseo dorsal", "ok": False, "ir": "n2", "fb": "Error: los fascículos de los intrínsecos deben preservarse siempre; el donante es el fascículo redundante del FCU."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completas la doble transferencia de Oberlin/Mackinnon y las transferencias de hombro sin tensión bajo microscopio. A los 5 meses aparece contracción activa del bíceps y al año logra flexión de codo 4+/5 y abducción de hombro de 110° sin déficit en la mano.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 4: Reconstrucción de defectos de tejidos blandos en extremidades
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-man-cobertura-tejidos-blandos",
            "titulo": "Reconstrucción de defectos de tejidos blandos en extremidades",
            "anio": "R3",
            "bloque": 5,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Escala reconstructiva, injertos cutáneos, colgajos fasciocutáneos y musculares (gastrocnemio/sóleo)",
            "minutos": 19,
            "preguntaInicial": "Un motociclista de 30 años sufre fractura expuesta de tibia Gustilo IIIB con pérdida de piel y periostio de 7×5 cm sobre la cara anteromedial del tercio PROXIMAL de la tibia tras desbridamiento limpio y enclavado endomedular: ¿por qué un injerto de piel de espesor parcial fracasará sobre el hueso expuesto, qué colgajo muscular pediculado es el estándar de oro para este tercio y en qué plazo debe lograrse la cobertura?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "En la traumatología moderna el éxito de una fractura expuesta compleja o de una cirugía oncológica no depende solo del hueso: el concepto 'ortoplástico' establece que hueso y partes blandas son una sola unidad funcional. Un clavo impecable cubierto por piel necrótica o un defecto expuesto durante tres semanas termina en osteomielitis crónica y amputación. El residente de tercer año debe dominar la escala reconstructiva, las reglas biológicas de los injertos cutáneos, la regla de los tercios de la pierna (gastrocnemio, sóleo y colgajos libres/sural) y el uso racional de la terapia de presión negativa (VAC).",
                "secciones": [
                    {
                        "h": "1. Principios ortoplásticos, escala reconstructiva y terapia de presión negativa (NPWT/VAC)",
                        "rotulos": ["Escalera vs ascensor", "Desbridamiento radical", "Plazo <=5–7 días"],
                        "puntos": [
                            "El enfoque ortoplástico (guías BOAST-4 británicas y estándares internacionales de trauma) combina desde el primer día al ortopedista y al cirujano reconstructivo para lograr fijación ósea estable y cobertura definitiva vascularizada idealmente dentro de las primeras 72 horas y SIEMPRE antes de los 5 a 7 días ('fix and flap'): superar los 7–10 días sin cobertura definitiva multiplica drásticamente la tasa de infección profunda y pseudoartrosis.",
                            "La escala reconstructiva clásica ordena las opciones de menor a mayor complejidad: cierre por segunda intención -> cierre primario directo -> cierre diferido -> injerto cutáneo (espesor parcial o total) -> colgajo local (avance, rotación, transposición) -> colgajo regional pediculado (muscular o fasciocutáneo) -> colgajo libre microvascular. Hoy se habla del 'ascensor reconstructivo': elegir directamente el peldaño más adecuado al defecto en lugar de fracasar en peldaños inferiores.",
                            "Regla innegociable antes de cualquier cobertura: un desbridamiento quirúrgico meticuloso y completo ('como si fuera un tumor') que retire todo hueso cortical avascular libre, músculo necrótico (criterios de Scully: color, consistencia, contractilidad y sangrado) y contaminación; cubrir tejido muerto con un colgajo caro solo crea un absceso cerrado.",
                            "La terapia de presión negativa (NPWT / VAC) ha transformado el manejo temporal de heridas traumáticas al reducir el edema intersticial, sellar el lecho contra bacterias nosocomiales, drenar exudado y estimular tejido de granulación. ¡Advertencia vital!: el VAC es un PUENTE TEMPORAL (no una cobertura definitiva para hueso expuesto ni material de osteosíntesis) y mantenerlo semanas para 'evitar un colgajo' sobre una fractura Gustilo IIIB aumenta la colonización polimicrobiana y la infección tardía.",
                            "Las matrices de regeneración dérmica (ej. Integra, colágeno bovino + condroitín-6-sulfato + lámina de silicona) pueden convertir pequeños lechos con tendón o hueso expuesto en una neodermis vascularizada apta para injerto cutáneo a las 3 semanas en pacientes no candidatos a colgajos mayores, pero requieren lecho absolutamente limpio sin infección.",
                        ],
                        "figura": fig_svg(
                            "r3-man-cobertura-colgajos.svg",
                            "Escala reconstructiva y regla anatómica de los tercios de la pierna (gastrocnemio, sóleo y colgajo libre/sural).",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "2. Injertos cutáneos (STSG vs FTSG): biología del prendimiento y contraindicaciones",
                        "rotulos": ["Imbibición, inosculación, revasc.", "STSG vs FTSG", "Lechos no injertables"],
                        "puntos": [
                            "Un injerto cutáneo es tejido desprovisto de su propio aporte vascular que sobrevive al revascularizarse desde el lecho receptor en tres fases biológicas secuenciales: 1) Imbibición plasmática (primeras 24–48 horas: difusión pasiva de nutrientes); 2) Inosculación (días 2–4: anastomosis entre capilares del lecho y del injerto); y 3) Revascularización/neovascularización (días 4–7: crecimiento de nuevos vasos hacia el injerto).",
                            "Regla biológica absoluta: un injerto cutáneo JAMÁS prende sobre estructuras avasculares: hueso cortical desprovisto de periostio, tendón sin paratenon, cartílago sin pericondrio, nervios desnudos ni implantes metálicos expuestos (placas, tornillos o prótesis). Esas estructuras exigen obligatoriamente un COLGAJO (que lleva su propio pedículo vascular).",
                            "Injerto de piel de espesor parcial (STSG: epidermis + parte variable de la dermis, tomado con dermatomo eléctrico del muslo, a menudo mallado 1.5:1 o 2:1): prende más fácilmente, cubre áreas extensas y el sitio donante reepiteliza espontáneamente desde los anexos dérmicos; sus desventajas son mayor contracción secundaria (riesgo de bridas sobre pliegues articulares), menor resistencia mecánica y peor estética.",
                            "Injerto de piel de espesor total (FTSG: epidermis + toda la dermis, tomado de pliegue inguinal, cara interna del brazo o muñeca con cierre primario del donante): presenta MÍNIMA contracción secundaria, mejor textura, color y resistencia al roce, siendo el injerto de elección para la PALMA de la mano, los dedos y los pliegues flexores (requiere un lecho receptor impecable).",
                            "Las tres causas principales de falla de un injerto cutáneo bien indicado son: 1) Hematoma o seroma interpuesto (separa el injerto de los capilares del lecho; se previene con hemostasia perfecta, mallado y apósito compresivo tipo bolster o VAC); 2) Fuerzas de cizallamiento (movimiento del injerto sobre el lecho -> inmovilizar con férula); y 3) Infección (especialmente Streptococcus beta-hemolítico o Pseudomonas con carga >10^5 UFC/g).",
                        ],
                        "figura": fig_png(
                            "r3-man-nb3-colgajo-gastrocnemio.png",
                            "Colgajo muscular pediculado de gastrocnemio medial cubriendo el tercio proximal tibial (base vascularizada apta para recibir injerto cutáneo encima).",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "3. Clasificación vascular de colgajos musculares (Mathes-Nahai) y colgajos fasciocutáneos",
                        "rotulos": ["Mathes-Nahai I–V", "Colgajos perforantes", "Muscular vs fasciocutáneo"],
                        "puntos": [
                            "A diferencia de un injerto, un colgajo transfiere tejido con su propia circulación sanguínea intacta; puede clasificarse según su composición (cutáneo, fasciocutáneo, muscular, musculocutáneo, osteocutáneo), proximidad (local, regional pediculado o libre microvascular) y patrón vascular.",
                            "La clasificación de Mathes y Nahai (tipos I a V) define la anatomía vascular de los músculos y determina cómo pueden rotarse sin necrosarse: Tipo I (un pedículo vascular dominante: GASTROCNEMIO, tensor de la fascia lata); Tipo II (un pedículo dominante + pedículos menores: GRACILIS, SÓLEO —ojo: aunque el sóleo es clásicamente tipo II con pedículos dominantes proximales y menores distales, depende de estos para la porción distal—); Tipo III (dos pedículos dominantes independientes: recto abdominal, glúteo mayor); Tipo IV (múltiples pedículos segmentarios pequeños: sartorio, tibial anterior -> arco de rotación muy limitado); y Tipo V (un pedículo dominante + pedículos segmentarios secundarios que permiten girar el músculo en ambos sentidos: DORSAL ANCHO y pectoral mayor).",
                            "Los colgajos musculares (cubiertos encima por un STSG) obliteran muy bien espacios muertos profundos en fracturas expuestas con pérdida ósea y tienen rica red capilar que aporta antibióticos y defensas; los colgajos fasciocutáneos (como el colgajo anterolateral del muslo ALT o el sural) son más delgados, contornean mejor tobillo/pie/mano y permiten reelevarlos fácilmente en una segunda cirugía (por ejemplo, injerto óseo de Masquelet o retiro de placa) sin adherirse tan rígidamente como el músculo.",
                            "En la mano y los dedos, los colgajos locales permiten salvar la longitud digital y la sensibilidad del pulpejo sin sacrificar extremidad: colgajo de avance V-Y de Atasoy (amputaciones transversas u oblicuas dorsales de punta digital), avance volar de Moberg (defectos del pulpejo del PULGAR <1.5–2 cm), colgajo cross-finger (defectos volares con tendón expuesto) y colgajo de la primera arteria metacarpiana dorsal (FDMA / colgajo en cometa de Foucher para el dorso o pulpejo del pulgar).",
                            "Un principio fundamental en colgajos locales aleatorios (sin arteria axial definida) es respetar la relación longitud:ancho (usualmente <=1.5:1 o 2:1 en extremidades) y nunca planear el pedículo dentro de la 'zona de lesión' contundida del trauma de alta energía.",
                        ],
                        "figura": fig_svg(
                            "r3-man-cobertura-colgajos.svg",
                            "Criterios de selección entre colgajo muscular pediculado, colgajo fasciocutáneo y colgajo libre según zona de lesión.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "4. Regla de los tercios de la pierna: gastrocnemio, sóleo y colgajo sural / libre",
                        "rotulos": ["Proximal: Gastrocnemio", "Medio: Sóleo", "Distal: Libre / Sural"],
                        "puntos": [
                            "La tibia carece de cobertura muscular en toda su cara anteromedial subcutánea, convirtiendo las fracturas Gustilo IIIB y las dehiscencias de prótesis de rodilla en el paradigma clásico de reconstrucción de extremidades, organizado pedagógicamente en la 'regla de los tercios':",
                            "TERCIO PROXIMAL DE TIBIA Y RODILLA -> Colgajo muscular pediculado de GASTROCNEMIO (Mathes-Nahai tipo I, irrigado por la arteria sural medial o lateral desde la poplítea). La cabeza MEDIAL es más larga, gruesa y segura (el nervio peroneo común corre cerca de la cabeza lateral y exige especial cuidado al elevar esta última). Para ganar 2–3 cm extra de alcance se incide transversalmente (scoring) la fascia profunda sin dañar el vientre muscular y se desinserta parcialmente su origen femoral si es necesario; se cubre después con STSG.",
                            "TERCIO MEDIO DE TIBIA -> Colgajo muscular pediculado de SÓLEO (preferiblemente hemisóleo medial basado proximalmente en pedículos de la arteria tibial posterior y poplítea, preservando la mitad lateral y el gastrocnemio para conservar la flexión plantar). Limitación crucial: en traumas de alta energía el sóleo suele estar contundido dentro de la zona de lesión; si no sangra rojo brillante ni se contrae al elevarlo, NO debe forzarse su rotación y se indica un colgajo libre.",
                            "TERCIO DISTAL DE TIBIA, TOBILLO Y PIE -> Carece de vientres musculares voluminosos locales (solo hay tendones y hueso subcutáneo); por ello el estándar de oro es el COLGAJO LIBRE MICROVASCULAR (colgajo fasciocutáneo anterolateral de muslo ALT —caballo de batalla actual por su largo pedículo y baja morbilidad—, colgajo libre de gracilis o dorsal ancho en defectos gigantes).",
                            "Alternativa regional valiosa en tercio distal de pierna, maléolos y talón (especialmente cuando no hay microcirugía disponible o en pacientes con comorbilidades vasculares para defectos pequeños a medianos): el colgajo fasciocutáneo SURAL de flujo reverso (basado en la red vascular perineural del nervio sural y la vena safena menor, con punto pivote situado >=5 cm por encima del maléolo lateral para preservar las perforantes peroneas distales; vigilar congestión venosa).",
                        ],
                        "figura": fig_png(
                            "r3-man-nb3-colgajo-gastrocnemio.png",
                            "Anatomía del colgajo muscular de gastrocnemio medial rotado sobre la cara anterior proximal de la tibia.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "5. Cobertura en extremidad superior y principios de la 'zona de lesión'",
                        "rotulos": ["Radial antebraquial", "Interóseo posterior", "Zona de lesión"],
                        "puntos": [
                            "En el antebrazo, la muñeca y la mano, los defectos complejos con exposición de tendones flexores/extensores, nervios o fracturas abiertas cuentan con colgajos regionales sumamente confiables: el colgajo radial antebraquial ('colgajo chino', de flujo reverso basado en la arteria radial; exige SIEMPRE realizar prueba de Allen previa para confirmar arco palmar permeable vía arteria cubital) y el colgajo de la arteria interósea posterior (PIA, gran ventaja: NO sacrifica ninguna de las dos arterias principales de la mano).",
                            "Para defectos voluminosos del codo o brazo con exposición articular o neurovascular, el colgajo muscular pediculado de dorsal ancho (Mathes-Nahai tipo V, irrigado por la arteria toracodorsal) alcanza hasta el tercio proximal del antebrazo con excelente volumen y viabilidad.",
                            "Para defectos grandes de antebrazo o dorso de mano donde se busca cobertura delgada y estética sin sacrificar la arteria radial, los colgajos libres fasciocutáneos delgados (ALT adelgazado, colgajo lateral del brazo o escapular/paraescapular) ofrecen resultados superiores.",
                            "Principio vital de la 'zona de lesión' en trauma de alta energía: la contusión endotelial, la trombosis microvascular y la fibrosis perivascular se extienden varios centímetros más allá del borde visible de la herida; por ello, las anastomosis de un colgajo libre deben efectuarse FUERA de la zona de lesión (proximalmente a la fractura o mediante puentes venosos si es necesario) y tras confirmar flujo pulsátil vigoroso ('spurt test').",
                            "Antes de planificar un colgajo libre en la pierna politraumatizada, la angio-TC de extremidad inferior identifica cuántos de los tres vasos infrapoplíteos (tibial anterior, tibial posterior, peronea) están permeables y si existe un vaso único remanente (en cuyo caso la anastomosis arterial debe ser TÉRMINO-LATERAL para no comprometer la perfusión del pie).",
                        ],
                        "figura": fig_svg(
                            "r3-man-cobertura-colgajos.svg",
                            "Criterios vasculares preoperatorios y principios de anastomosis fuera de la zona de lesión.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "6. Monitorización posoperatoria de colgajos y rescate temprano de trombosis",
                        "rotulos": ["Regla primeras 48–72 h", "Congestión venosa vs isquemia", "Rescate en quirófano"],
                        "puntos": [
                            "La vigilancia clínica estrecha durante las primeras 48 a 72 horas posoperatorias es el periodo crítico donde ocurren >80 % de las trombosis vasculares de un colgajo libre o pediculado (con la congestión venosa más frecuente que la oclusión arterial).",
                            "Diferenciación clínica inmediata al pie de la cama: un colgajo con ISQUEMIA ARTERIAL se ve pálido, frío, flácido (sin turgencia), con llenado capilar ausente o >4 s, ausencia de señal Doppler arterial y no sangra (o da escaso suero) al puncionarlo con aguja fina; un colgajo con CONGESTIÓN VENOSA se ve violáceo/azul oscuro, tenso y edematoso, con llenado capilar anormalmente rápido (<1 s) y sangrado oscuro profuso al puncionarlo.",
                            "Ante cualquier signo de compromiso vascular de un colgajo libre, la medida de rescate es REEXPLORACIÓN QUIRÚRGICA INMEDIATA en quirófano (soltar suturas tensas si hay hematoma compresivo, realizar trombectomía con catéter de Fogarty y rehacer la anastomosis), logrando tasas de salvamento de 60–75 % si se interviene dentro de las primeras horas.",
                            "Los cuidados generales que protegen todo colgajo incluyen normotermia (habitación tibia, evitando hipotermia que desencadena vasoespasmo), normovolemia con gasto urinario adecuado, analgesia óptima (el dolor libera catecolaminas vasoconstrictoras), suspensión estricta de tabaco/nicotina y cafeína, elevación sin compresión del pedículo y evitar fármacos vasoconstrictores alfa-adrenérgicos siempre que sea hemodinámicamente posible.",
                            "En el caso particular de colgajos pediculados regionales con congestión venosa marginal irreconstructible (como un colgajo sural o reimplante distal sin vena reparable), las sanguijuelas medicinales (Hirudo medicinalis, que secretan hirudina anticoagulante) pueden servir como rescate temporal bajo profilaxis antibiótica obligatoria contra Aeromonas hydrophila (ciprofloxacino o TMP-SMX).",
                        ],
                        "figura": fig_png(
                            "r3-man-nb3-colgajo-gastrocnemio.png",
                            "Vigilancia clínica y criterios de viabilidad de un colgajo vascularizado sobre la pierna.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Ubicación del defecto", "Tejido expuesto", "Cobertura de elección", "Clave anatómica / vascular"],
                    "filas": [
                        ["Cualquier zona (músculo sano)", "Músculo / granulación sana", "Injerto de piel (STSG o FTSG)", "FTSG en palma/dedos (menos contracción)"],
                        ["Tercio proximal de tibia", "Hueso / prótesis / placa", "Colgajo muscular gastrocnemio medial", "Mathes-Nahai I (arteria sural medial)"],
                        ["Tercio medio de tibia", "Hueso / clavo expuesto", "Colgajo de hemisóleo medial (o libre)", "Confirmar músculo fuera de zona contusa"],
                        ["Tercio distal tibia / tobillo", "Hueso / tendón sin paratenon", "Colgajo libre (ALT/gracilis) o sural", "Anastomosis fuera de zona de lesión"],
                    ],
                },
                "banderas_rojas": [
                    "Colocar un injerto cutáneo directamente sobre hueso cortical sin periostio, tendón sin paratenon o placa metálica: fracaso y necrosis garantizados al 100 %.",
                    "Prolongar terapia VAC durante semanas sobre una fractura expuesta Gustilo IIIB esperando que 'cierre sola': incrementa dramáticamente el riesgo de osteomielitis crónica.",
                    "Colgajo libre violáceo, tenso, con llenado capilar <1 segundo y sangrado oscuro rápido: congestión venosa aguda -> reexploración quirúrgica de urgencia inmediata.",
                    "Omitir la prueba de Allen antes de levantar un colgajo radial antebraquial: riesgo catastrófico de isquemia aguda de la mano si el arco palmar es incompleto.",
                ],
                "perlas": [
                    "Regla de los tercios de la pierna: Proximal = Gastrocnemio; Medio = Sóleo; Distal/Tobillo = Colgajo libre (ALT/gracilis) o sural reverso.",
                    "Las tres fases del prendimiento de un injerto de piel son imbibición plasmática (24–48 h), inosculación (días 2–4) y revascularización (días 4–7).",
                    "FTSG (espesor total) se contrae MENOS secundariamente que STSG (espesor parcial): úsalo siempre en palma de la mano, dedos y pliegues flexores.",
                    "En extremidad con un solo vaso infrapoplíteo permeable, la anastomosis arterial del colgajo libre debe ser TÉRMINO-LATERAL para no sacrificar el flujo al pie.",
                    "Al usar sanguijuelas medicinales por congestión venosa, indica SIEMPRE profilaxis antibiótica contra Aeromonas hydrophila (ciprofloxacino o TMP-SMX).",
                ],
            },
            "guion": {
                "entrada": "Una fractura expuesta de tibia con la mejor osteosíntesis del mundo fracasa si el hueso queda al descubierto. Hoy vamos a integrar el pensamiento ortoplástico: cuándo sirve un injerto de piel y cuándo fracasa irremediablemente, cómo aplicar la regla de los tercios de la pierna con gastrocnemio, sóleo y colgajos libres, y cómo detectar en segundos una trombosis venosa para salvar un colgajo.",
                "puentes": [
                    "Empecemos por el enfoque ortoplástico, la escala reconstructiva y el uso correcto —sin abusos— de la terapia de presión negativa.",
                    "Revisemos la biología del prendimiento de los injertos cutáneos y las diferencias prácticas entre espesor parcial y espesor total.",
                    "Entremos a la clasificación vascular de Mathes y Nahai para entender por qué algunos músculos giran fácilmente y otros no.",
                    "Apliquemos la famosa regla de los tercios de la pierna: gastrocnemio en proximal, sóleo en medio y colgajo libre o sural en distal.",
                    "Veamos también los colgajos clave de extremidad superior y las reglas vasculares de la zona de lesión.",
                    "Cerramos con la vigilancia crítica de las primeras 72 horas para distinguir isquemia arterial de congestión venosa y actuar de inmediato.",
                ],
                "cierre": "Recuerda siempre esta secuencia ortoplástica: desbridamiento radical, fijación estable, cobertura definitiva en menos de 7 días respetando la regla de los tercios, y jamás pongas un injerto sobre hueso desnudo o tendón sin paratenon. Ponlo en práctica en el caso clínico.",
            },
            "guias": [
                {"t": "British Orthopaedic Association & BAPRAS — BOAST Open Fractures Guidelines (Fix and Flap)", "u": "https://www.boa.ac.uk/standards-guidance/boasts.html"},
                {"t": "Mathes SJ, Nahai F — Classification of the Vascular Anatomy of Muscles (Plast Reconstr Surg 1981)", "u": "https://pubmed.ncbi.nlm.nih.gov/7465666/"},
                {"t": "Godina M — Early Microsurgical Reconstruction of Complex Trauma of the Extremities (Plast Reconstr Surg 1986)", "u": "https://pubmed.ncbi.nlm.nih.gov/3737751/"},
                {"t": "AO Surgery Reference — Soft Tissue Reconstruction in Open Tibial Fractures", "u": "https://surgeryreference.aofoundation.org/orthopedic-trauma/adult-trauma/tibial-shaft"},
            ],
            "tarjetas": [
                card("¿Cuál es la ventana temporal óptima ('fix and flap', BOAST) para lograr cobertura definitiva en fracturas abiertas Gustilo IIIB?", "Idealmente dentro de las primeras 72 horas y siempre antes de los 5 a 7 días tras un desbridamiento completo."),
                card("¿Sobre qué tejidos NUNCA prende un injerto cutáneo (exigiendo un colgajo vascularizado)?", "Hueso cortical sin periostio, tendón sin paratenon, cartílago sin pericondrio, nervio desnudo o material protésico/osteosíntesis expuesto."),
                card("¿Cuáles son las tres fases biológicas del prendimiento de un injerto cutáneo?", "1) Imbibición plasmática (24–48 h); 2) Inosculación (días 2–4); 3) Revascularización/neovascularización (días 4–7)."),
                card("¿Qué tipo de injerto cutáneo (STSG vs FTSG) sufre menor contracción secundaria y dónde es obligatorio preferirlo?", "El injerto de espesor total (FTSG) sufre mínima contracción secundaria; preferido en la palma de la mano, dedos y pliegues flexores."),
                card("¿Cuáles son las tres causas principales de fracaso de un injerto cutáneo?", "Hematoma/seroma bajo el injerto, fuerzas de cizallamiento (movimiento) e infección (ej. Streptococcus o Pseudomonas >10^5 UFC/g)."),
                card("¿Qué tipo de Mathes-Nahai es el músculo gastrocnemio y cuál es su pedículo vascular?", "Tipo I (un solo pedículo vascular dominante: arteria sural medial para cabeza medial y sural lateral para cabeza lateral)."),
                card("¿Cuál es la regla clásica de los tercios de la pierna para reconstrucción de defectos sobre tibia?", "Proximal: colgajo muscular de gastrocnemio medial; Medio: hemisóleo medial (si no contuso); Distal/tobillo: colgajo libre microvascular (ALT/gracilis) o sural reverso."),
                card("¿Qué prueba vascular preoperatoria es obligatoria antes de levantar un colgajo radial antebraquial?", "La prueba de Allen para confirmar perfusión adecuada de toda la mano a través de la arteria cubital y el arco palmar."),
                card("¿Cómo debe realizarse la anastomosis arterial de un colgajo libre en una pierna que conserva un solo vaso tibial permeable?", "Anastomosis TÉRMINO-LATERAL fuera de la zona de lesión para no interrumpir la irrigación distal del pie."),
                card("¿Qué signos clínicos distinguen la congestión venosa de la isquemia arterial en un colgajo libre?", "Congestión venosa: violáceo, tenso, llenado capilar <1 s y sangrado oscuro rápido. Isquemia arterial: pálido, frío, flácido, sin llenado ni sangrado."),
                card("¿Qué antibiótico profiláctico es obligatorio al emplear sanguijuelas medicinales (Hirudo medicinalis) en un colgajo congestionado?", "Profilaxis contra Aeromonas hydrophila (fluoroquinolona como ciprofloxacino o TMP-SMX)."),
                card("¿A qué distancia sobre el maléolo lateral se sitúa el punto pivote del colgajo sural de flujo reverso?", "Al menos 5 cm proximal al maléolo lateral para preservar las perforantes septocutáneas distales de la arteria peronea."),
            ],
            "preguntas": [
                preg("Un paciente de 30 años sufre fractura expuesta de tibia Gustilo IIIB con pérdida de piel y periostio de 6×5 cm en el tercio PROXIMAL de la tibia tras desbridamiento limpio y enclavado. ¿Cuál es la cobertura definitiva estándar de oro?", ["Colgajo muscular pediculado de gastrocnemio medial cubierto con injerto cutáneo de espesor parcial (STSG)", "Injerto cutáneo de espesor parcial directo sobre la cortical tibial desnuda", "Terapia VAC exclusiva durante 8 semanas hasta cierre espontáneo", "Cierre primario forzando los bordes cutáneos con puntos de tensión"], 0, "El gastrocnemio medial (Mathes-Nahai tipo I) es el colgajo estándar de oro para el tercio proximal de tibia y rodilla."),
                preg("¿En qué situación es preferible un injerto cutáneo de espesor TOTAL (FTSG) en lugar de espesor parcial (STSG)?", ["Defecto de 2×2 cm en la superficie palmar de un dedo con paratenon intacto, para evitar retracción en flexión", "Quemadura extensa del 30 % de la superficie corporal en muslo y espalda", "Cobertura sobre un colgajo muscular grande de dorsal ancho", "Hueso tibial cortical denudado sin periostio"], 0, "El FTSG tiene mucha menor contracción secundaria, evitando contracturas en los pliegues flexores de la mano."),
                preg("Un paciente con fractura abierta Gustilo IIIB del tercio DISTAL de la tibia y tobillo (tendón de Aquiles y tibia distal expuestos, defecto 9×6 cm) requiere cobertura definitiva. ¿Qué opción es la más confiable en un centro con microcirugía?", ["Colgajo libre microvascular (ej. fasciocutáneo anterolateral de muslo ALT o gracilis) anastomosado fuera de la zona de lesión", "Colgajo pediculado de gastrocnemio medial", "Injerto de piel de espesor total directo sobre el tendón desnudo", "Dejar cicatrizar por segunda intención"], 0, "Ni el gastrocnemio ni el sóleo alcanzan el tercio distal de la tibia/tobillo; el colgajo libre (como ALT) es el estándar."),
                preg("A las 14 horas de realizar un colgajo libre ALT para cubrir un tobillo, observas que el colgajo está de color púrpura oscuro, tenso y edematoso, con llenado capilar ultrarrápido (<1 segundo) y al puncionarlo sale sangre oscura abundante de inmediato. ¿Cuál es el diagnóstico y conducta urgente?", ["Congestión venosa aguda por trombosis o compresión del pedículo venoso; pasar de inmediato a quirófano para reexploración vascular", "Isquemia arterial pura; administrar heparina oral y revalorar mañana", "Evolución normal de la fase de imbibición plasmática; continuar observación", "Infección por Pseudomonas; retirar el colgajo en piso"], 0, "Un colgajo violáceo, tenso y con llenado capilar acelerado es congestión venosa aguda y exige reexploración quirúrgica inmediata para salvarlo."),
                preg("Antes de elevar un colgajo fasciocutáneo radial antebraquial ('colgajo chino') para cubrir un defecto dorsal de la mano, ¿qué evaluación clínica es indispensable?", ["Prueba de Allen para comprobar que la arteria cubital perfunde completamente toda la mano", "Prueba de Froment", "Prueba de Lachman", "Índice tobillo-brazo"], 0, "El colgajo radial sacrifica la arteria radial; si el arco palmar es incompleto, la mano puede sufrir isquemia grave."),
                preg("¿Qué músculo de la pierna se clasifica como Mathes-Nahai tipo I y cuál es su pedículo dominante?", ["Gastrocnemio (arteria sural medial o lateral)", "Sartorio (pedículos segmentarios)", "Tibial anterior (pedículos segmentarios)", "Dorsal ancho (toracodorsal + perforantes intercostales)"], 0, "Cada cabeza del gastrocnemio depende de un único pedículo vascular dominante (Mathes-Nahai tipo I)."),
                preg("Durante un colgajo libre en una pierna politraumatizada donde la angio-TC demostró que la arteria tibial anterior está seccionada y la arteria tibial posterior es el único vaso dominante permeable hacia el pie, ¿qué tipo de anastomosis arterial debes realizar?", ["Anastomosis arterial TÉRMINO-LATERAL sobre la tibial posterior fuera de la zona de lesión", "Seccionar completamente la tibial posterior y hacer anastomosis término-terminal", "Anastomosar directamente dentro del foco de fractura conminuto", "Ligar la tibial posterior para disminuir sangrado"], 0, "La anastomosis término-lateral preserva intacta la circulación distal al pie cuando existe un vaso único remanente."),
                preg("¿Cuál es el microorganismo específico que exige profilaxis antibiótica (ciprofloxacino o TMP-SMX) siempre que se utilizan sanguijuelas medicinales para rescatar congestión venosa?", ["Aeromonas hydrophila", "Staphylococcus epidermidis", "Mycobacterium tuberculosis", "Clostridium tetani"], 0, "Aeromonas hydrophila vive de forma simbiótica en el intestino de Hirudo medicinalis y causa infecciones necrosantes rápidas si no se da profilaxis."),
            ],
            "caso": {
                "titulo": "Fractura expuesta Gustilo IIIB del tercio medio-proximal de tibia",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Un repartidor de 29 años ingresa con fractura expuesta de tibia derecha Gustilo IIIB en la unión del tercio proximal con el medio tras colisión en motocicleta. Tras un primer desbridamiento exhaustivo y estabilización con fijador externo temporal en urgencias, queda un defecto de 8×6 cm con exposición directa de la cresta tibial denudada de periostio (sin exposición distal de tobillo). ¿Cuál es el plan ortoplástico más adecuado?",
                        "opciones": [
                            {"t": "Colocar VAC como puente temporal corto, completar segundo vistazo limpio y realizar enclavado definitivo + cobertura vascularizada con colgajo muscular de gastrocnemio medial (y STSG) dentro de los primeros 5 días", "ok": True, "ir": "n2", "fb": "Manejo ortoplástico ejemplar ('fix and flap'): el VAC solo sirve de puente breve y el gastrocnemio medial cubre el tercio proximal tibial dentro de la ventana ideal (<5–7 días)."},
                            {"t": "Aplicar directamente un injerto de piel de espesor parcial sobre la tibia denudada para cerrar hoy mismo", "ok": False, "ir": "n1", "fb": "Error biológico básico: un injerto cutáneo nunca prende sobre hueso cortical sin periostio y se necrosará en pocos días."},
                            {"t": "Mantener recambios de terapia VAC durante 6 semanas sin colgajo hasta que el hueso se cubra solo", "ok": False, "ir": "n1", "fb": "Error grave en Gustilo IIIB: retrasar la cobertura definitiva más allá de 7 días dispara la tasa de osteomielitis crónica y no unión."},
                        ],
                    },
                    "n2": {
                        "texto": "Al elevar la cabeza medial del gastrocnemio en quirófano, notas que el borde distal del músculo queda 1.5 cm corto para cubrir holgadamente el extremo inferior del defecto óseo sin tensión. ¿Qué maniobra anatómica segura aumenta su arco de rotación sin comprometer su irrigación?",
                        "opciones": [
                            {"t": "Realizar incisiones transversales cuidadosas ('scoring') sobre la aponeurosis profunda del músculo (protegiendo el pedículo sural medial proximal) y, si es necesario, liberar parcialmente su origen femoral", "ok": True, "ir": "fin", "fb": "Truco quirúrgico clásico y seguro: liberar la aponeurosis rígida y el origen femoral aporta 2–4 cm adicionales de alcance sin dañar la arteria sural medial."},
                            {"t": "Seccionar la arteria sural medial para que el músculo se estire más hacia distal", "ok": False, "ir": "n2", "fb": "Catastrófico: el gastrocnemio es Mathes-Nahai tipo I; ligar la arteria sural medial produce necrosis total inmediata del colgajo."},
                            {"t": "Estirar el músculo bajo máxima tensión y fijarlo con grapas al borde cutáneo necrótico", "ok": False, "ir": "n2", "fb": "La tensión excesiva colapsa la microcirculación distal del colgajo y causa dehiscencia con reexposición ósea."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Tras el scoring fascial el gastrocnemio medial cubre sin tensión toda la tibia expuesta y recibe un injerto STSG mallado. El injerto prende al 100 % al día 7 y la fractura consolida sin infección a los 5 meses.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 5: Principios de microcirugía y pie diabético reconstructivo
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-man-microcirugia-charcot",
            "titulo": "Principios de microcirugía y pie diabético reconstructivo",
            "anio": "R3",
            "bloque": 5,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Anastomosis microvascular básica, reimplante, pie de Charcot y preservación de extremidad",
            "minutos": 19,
            "preguntaInicial": "Un paciente diabético de 57 años con neuropatía periférica severa consulta por un pie derecho súbitamente rojo, caliente (+4 °C respecto al contralateral) e hinchado desde hace 10 días tras una caminata larga, SIN herida cutánea, SIN fiebre y con pulsos pedios amplios. La radiografía inicial parece casi normal: ¿cuál es el diagnóstico que no puedes pasar por alto, qué estudio lo confirma en estadio 0 y cuál es la medida inmediata que evita el colapso en 'pie en mecedora'?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Esta clase integra dos competencias de alto valor en la preservación de extremidades del residente R3: por un lado, los fundamentos técnicos de la microcirugía vascular y la toma de decisiones en amputaciones traumáticas susceptibles de reimplante; y por otro, el diagnóstico temprano y la reconstrucción ortopédica del pie diabético y la neuroartropatía de Charcot, una de las principales causas evitables de amputación mayor en México y el mundo. En ambos escenarios, reconocer el momento exacto de intervenir —y cuándo proteger biológicamente antes de operar— define la diferencia entre una extremidad funcional y una pérdida definitiva.",
                "secciones": [
                    {
                        "h": "1. Fundamentos de microcirugía vascular: instrumental, técnica de anastomosis y patencia",
                        "rotulos": ["Adventicectomía precisa", "Sutura 9-0/10-0 sin tensión", "Prueba de Acland"],
                        "puntos": [
                            "La microcirugía vascular exitosa descansa sobre cuatro pilares ergonómicos y técnicos: magnificación adecuada (microscopio quirúrgico con iluminación coaxial), antebrazos completamente apoyados para eliminar temblor, instrumental atraumático específico (pinzas de relojero Jeweler #3/#5, portaagujas curvo sin cremallera, tijeras de adventicia y clamp aproximador doble de Acland) y hemostasia impecable con irrigación continua de solución heparinizada (100 U/mL) y lidocaína al 2 % o papaverina contra el vasoespasmo.",
                            "Preparación del vaso antes de suturar: resecar la adventicia redundante a 2–3 mm de los bordes vasculares (si la adventicia queda atrapada dentro de la luz del vaso desencadena trombosis inmediata por exposición de colágeno al factor tisular), dilatar suavemente la luz con dilatador microvascular y confirmar flujo arterial pulsátil vigoroso en el cabo proximal ('spurt test').",
                            "La anastomosis término-terminal clásica (técnica de triangulación o pared posterior primero) coloca inicialmente dos puntos guía separados a 120°–180° para que la pared posterior caiga por gravedad lejos de la aguja (evitando el error mortal de 'atrapar la pared posterior'), completando puntos separados de nylon monofilamento 9-0 o 10-0 (usualmente 6–8 puntos en vasos de 1 mm) que toman íntima-media-adventicia con eversión sutil y cero tensión.",
                            "Para las venas de 1.5–4 mm (paredes finas y colapsables, mucho más propensas a trombosis), los dispositivos acopladores venosos microvasculares (venous coupler) han demostrado tiempos más rápidos y tasas de patencia iguales o superiores (>98 %) a la sutura manual.",
                            "Comprobación intraoperatoria obligatoria de permeabilidad: tras soltar primero el clamp distal y luego el proximal (verificando ausencia de fugas mayores), se ejecuta la prueba de patencia de Acland ('empty-and-refill test'): se ocluye el vaso distal a la anastomosis con dos pinzas, se vacía el segmento hacia distal y al soltar la pinza proximal la sangre debe rellenar instantáneamente el segmento vacío (un llenado lento o nulo obliga a revisar y rehacer la anastomosis en ese instante).",
                        ],
                        "figura": fig_png(
                            "r3-man-nb3-microcirugia.png",
                            "Anastomosis microvascular término-terminal bajo microscopio con sutura 9-0/10-0, eversión limpia de bordes y preservación de la luz.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "2. Amputaciones traumáticas y reimplante: tiempos de isquemia, indicaciones y secuencia quirúrgica",
                        "rotulos": ["Tiempos de isquemia", "Indicaciones absolutas", "Secuencia hueso -> vasos"],
                        "puntos": [
                            "El transporte correcto de la parte amputada desde el lugar del accidente es vital: envolverla en gasa ligeramente humedecida con solución salina isotónica, meterla en una bolsa plástica hermética sellada y colocar esa bolsa SOBRE un recipiente con agua y hielo (4 °C). JAMÁS sumergir el dedo directamente en agua ni ponerlo en contacto directo con hielo seco o hielo puro (provoca congelación y necrosis endotelial irreversible).",
                            "Tiempos máximos aproximados de isquemia aceptables para reimplante: en DEDOS (sin masa muscular, solo hueso/tendón/piel) hasta 12 horas de isquemia caliente y 24 horas de isquemia fría; en amputaciones PROXIMALES a la muñeca (antebrazo/brazo, con abundante músculo esquelético sensible a rabdomiólisis e hiperkalemia) máximo ~6 horas de isquemia caliente y ~12 horas de isquemia fría.",
                            "Indicaciones prioritarias de reimplante: 1) PULGAR (sin importar el nivel, pues aporta 40–50 % de la función de la mano); 2) Múltiples dedos amputados; 3) CUALQUIER amputación en niños; 4) Amputación a nivel palmar, muñeca o antebrazo limpia; y 5) Dedo único distal a la inserción del FDS (zona I). Contraindicaciones relativas/absolutas: lesiones graves con peligro vital, avulsión/aplastamiento severo multinivel ('signo de la cinta roja' por avulsión arterial extensa), isquemia prolongada y amputación de un dedo único (no pulgar) en zona II del adulto (donde la rigidez tendinosa deja un dedo menos funcional que la revisión del muñón).",
                            "Secuencia quirúrgica clásica en reimplante digital: 1) Desbridamiento e identificación/marcado de estructuras bajo microscopio (dos equipos en paralelo); 2) Acortamiento óseo controlado (5–10 mm para permitir reparaciones vasculares y nerviosas sin tensión) y osteosíntesis estable (clavijas K o miniplacas); 3) Reparación de tendones extensores y flexores; 4) Anastomosis ARTERIAL (1 o idealmente 2 arterias digitales); 5) Neurorrafia digital; 6) Anastomosis VENOSA (idealmente 2 venas dorsales por cada arteria para evitar congestión); y 7) Cierre cutáneo SIN tensión (dejando áreas abiertas o injerto sobre los vasos si hay edema).",
                            "Regla en amputaciones proximales (muñeca/antebrazo) con isquemia cercana al límite: realizar primero derivación arterial temporal (shunt) o anastomosis arterial precoz para restablecer perfusión muscular antes de la rabdomiólisis, y efectuar SIEMPRE fasciotomías profilácticas de todos los compartimentos del antebrazo y la mano.",
                        ],
                        "figura": fig_svg(
                            "r3-man-microcirugia-charcot.svg",
                            "Guía práctica de microcirugía, indicaciones de reimplante digital y algoritmo reconstructivo del pie de Charcot.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Pie diabético: evaluación vascular, infección y clasificación WIfI",
                        "rotulos": ["Neuropatía + isquemia", "Escala WIfI", "Prueba de sonda al hueso"],
                        "puntos": [
                            "El manejo ortopédico moderno del pie diabético en riesgo se fundamenta en evaluar sistemáticamente cuatro ejes: neuropatía sensitiva (pérdida de sensibilidad protectora con monofilamento de Semmes-Weinstein de 10 g), perfusión arterial (índice tobillo-brazo ITB —ojo: frecuentemente falsamente elevado >1.3 por calcificación medial de Mönckeberg en diabéticos -> medir presión del primer dedo / índice dedo-brazo IDB <0.7 o TcPO2 <30 mmHg—), infección profunda y deformidad biomecánica.",
                            "El sistema WIfI de la Society for Vascular Surgery (Wound = herida 0–3, Ischemia = isquemia 0–3, foot Infection = infección 0–3) estratifica objetivamente el riesgo de amputación mayor a 1 año y el beneficio esperado de revascularización endovascular o quirúrgica antes de cualquier cirugía reconstructiva ortopédica.",
                            "En úlceras diabéticas crónicas, la prueba de 'sonda al hueso' ('probe-to-bone': palpar hueso duro y arenoso con un estilete metálico estéril a través de la úlcera) tiene un altísimo valor predictivo positivo (>85 %) para osteomielitis subyacente en población de alto riesgo, complementándose con radiografías seriadas y RM con gadolinio cuando hay duda diagnóstica.",
                            "En infecciones graves del pie diabético (celulitis extensa, crepitación, absceso plantar profundo en compartimentos del pie o sepsis sistémica), el desbridamiento quirúrgico urgente ('control de la fuente' en <24 h) más antibiótico IV de amplio espectro salva la vida y la pierna; nunca cierres primariamente un pie diabético infectado ni operes una deformidad electiva sin confirmar antes perfusión arterial adecuada.",
                            "Recordatorio biomecánico esencial: la neuropatía motora diabética atrofia los intrínsecos generando dedos en garra, prominencia de cabezas metatarsianas y contractura del tendón de Aquiles (equino) que dispara la presión plantar en el antepié; el alargamiento percutáneo del tendón de Aquiles (Hoke) o la liberación del gastrocnemio reduce drásticamente las úlceras recurrentes plantares.",
                        ],
                        "figura": fig_png(
                            "r3-man-nb3-microcirugia.png",
                            "Criterios de preservación microvascular y equilibrio biomecánico para evitar amputaciones mayores.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "4. Neuroartropatía de Charcot: fisiopatología, diagnóstico precoz y estadios de Eichenholtz",
                        "rotulos": ["Pie rojo caliente SIN herida", "Estadios Eichenholtz 0–III", "Yeso de contacto total"],
                        "puntos": [
                            "La neuroartropatía de Charcot es una artropatía inflamatoria destructiva y progresiva de huesos y articulaciones en pacientes con neuropatía periférica (la diabetes mellitus es hoy la causa #1, afectando con mayor frecuencia el mediopié / articulación de Lisfranc y Chopart, clasificación anatómica de Brodsky tipo 1 en ~60 %) con perfusión arterial conservada (paradójicamente, la hiperemia mediada por neuropatía autonómica activa la vía RANKL -> osteoclastogénesis descontrolada -> osteólisis y colapso articular).",
                            "Regla clínica de oro que salva pies: todo paciente diabético neuropático que presenta un pie unilateral ROJO, CALIENTE (>2 °C de diferencia con el pie contralateral) y EDEMATOSO sin herida cutánea ni signos sistémicos de sepsis tiene un PIE DE CHARCOT AGUDO hasta demostrar lo contrario (hasta 50–75 % se confunden inicialmente con celulitis, gota o trombosis venosa, dejando caminar al paciente hasta destruir el arco).",
                            "Estadios clínico-radiográficos de Eichenholtz (modificados por Shibata con estadio 0): Estadio 0 (prodrómico/inflamatorio: pie rojo, caliente e hinchado con radiografías NORMALES, pero intenso edema óseo medular y microfracturas en la RM); Estadio I (desarrollo/fragmentación: destrucción articular rápida, subluxaciones, fracturas y detritos óseos, pie muy caliente); Estadio II (coalescencia: cede el eritema y el calor, se reabsorben detritos y comienza la fusión ósea); y Estadio III (reconstrucción/consolidación: hueso remodelado pero frecuentemente con deformidad fija en 'pie en mecedora' —rocker-bottom— por colapso plantar del cuboides o cuneiformes).",
                            "El tratamiento de emergencia y estándar de oro absoluto en los estadios agudos 0 y I es la DESCARGA E INMOVILIZACIÓN ESTRICTA mediante YESO DE CONTACTO TOTAL (TCC, Total Contact Cast) recambiado inicialmente cada 1–2 semanas conforme cede el edema, hasta que desaparece la inflamación, la diferencia térmica baja a <1–2 °C y las radiografías muestran consolidación en estadio II–III (usualmente 3 a 6 meses).",
                            "¿Cómo diferenciar Charcot agudo de osteomielitis en un pie diabético sin herida? En ausencia de úlcera cutánea (o cicatriz reciente), la osteomielitis es sumamente improbable; en casos con úlcera coexistente, el patrón poliarticular del mediopié favorece Charcot, mientras que la afectación focal contigua a la úlcera con 'signo fantasma' (desaparición cortical en T1 que reaparece en T2) o el gammagrama combinado con leucocitos marcados orienta a osteomielitis.",
                        ],
                        "figura": fig_svg(
                            "r3-man-microcirugia-charcot.svg",
                            "Progresión de los estadios de Eichenholtz (0 a III), rol del yeso de contacto total y estrategia quirúrgica de superconstructo.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Cirugía reconstructiva del pie de Charcot: exostectomía y principio del 'superconstructo'",
                        "rotulos": ["Pie plantígrado estable", "4 reglas del superconstructo", "Fijación externa circular"],
                        "puntos": [
                            "El objetivo final del manejo del pie de Charcot no es lograr una radiografía perfecta, sino obtener un pie PLANTÍGRADO, ESTABLE y CALZABLE libre de prominencias óseas que generen úlceras recurrentes e infección (causa real de la amputación).",
                            "En un pie en estadio III consolidado y estable que presenta únicamente una prominencia ósea plantar aislada (ej. cuboides o cuneiforme medial causando úlcera recurrente sin inestabilidad gruesa), una exostectomía simple (resección del pico óseo por abordaje medial o lateral evitando cicatrices plantares) combinada con alargamiento de Aquiles puede resolver el problema.",
                            "Cuando existe inestabilidad severa, deformidad en mecedora irreductible, subluxación severa de tobillo/retropié (Brodsky 3A) o úlcera recurrente por colapso mecánico, la reconstrucción quirúrgica exige aplicar los cuatro principios del 'SUPERCONSTRUCTO' de Sammarco: 1) Extender la artrodesis MÁS ALLÁ de la zona lesionada hacia hueso sano adyacente; 2) Resecar cuñas óseas suficientes para corregir completamente la deformidad sin generar tensión cutánea ni vascular; 3) Utilizar los implantes más resistentes que toleren los tejidos blandos (vigas/tornillos intramedulares largos en las columnas medial y lateral, placas bloqueadas de ángulo fijo de alto perfil o clavo retrógrado tibiotalocalcáneo TTC); y 4) Colocar los implantes en la posición biomecánicamente óptima (por ejemplo, placas plantares como banda de tensión cuando es factible).",
                            "En pacientes con úlcera infectada activa, osteomielitis coexistente o mala calidad cutánea donde el material interno conlleva riesgo prohibitivo de infección profunda, los fijadores externos circulares (Ilizarov o hexápodo de Taylor) permiten desbridar, corregir gradualmente la deformidad y lograr artrodesis estable sin dejar placas dentro de la zona infectada.",
                            "El alargamiento del complejo gastrocnemio-sóleo (técnica percutánea de Hoke en tres cortes o recesión de Strayer) es un gesto adyuvante casi obligatorio en toda reconstrucción de Charcot de mediopié para eliminar la fuerza deformante en equino que rompe las artrodesis.",
                        ],
                        "figura": fig_png(
                            "r3-man-nb3-microcirugia.png",
                            "Concepto de preservación de extremidad integrando perfusión vascular y estabilidad ósea de alta resistencia.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "6. Niveles de amputación funcional y prevención secundaria en el pie diabético",
                        "rotulos": ["Amputaciones parciales pie", "Transmetatarsiana y Syme", "Calzado y seguimiento"],
                        "puntos": [
                            "Cuando la destrucción ósea, la infección necrosante o la isquemia irreversible impiden el salvamento del pie completo, elegir el nivel correcto de amputación funcional conserva independencia y reduce el gasto energético de la marcha (una amputación transtibial consume ~25–40 % más energía al caminar; una transfemoral consume ~65–100 % más).",
                            "Niveles funcionales clave en pie diabético: 1) Amputación transmetatarsiana (TMA: excelente muñón funcional calzable si se realiza siempre alargamiento de Aquiles y balance tendinoso para evitar deformidad en equinovaro); 2) Evitar en lo posible la amputación aislada de Chopart sin tenodesis/alargamiento de Aquiles porque el tríceps sural sin oposición lleva el muñón a un equino severo que ulcera la punta anterior; 3) Amputación de Syme (desarticulación de tobillo preservando la almohadilla del talón, requiere arteria tibial posterior permeable); y 4) Amputación transtibial (Burgess con colgajo posterior largo) como estándar funcional más predecible ante falla de salvamento.",
                            "Criterios clásicos de cicatrización aceptable para amputaciones distales: presión sistólica en tobillo >60–70 mmHg (sin calcificación), TcPO2 >=30–40 mmHg, albúmina sérica >=3.0–3.5 g/dL, linfocitos totales >=1,500/mm3 y control glucémico adecuado.",
                            "La sobrevida a 5 años de un paciente diabético tras una amputación mayor supera en mortalidad a varios cánceres frecuentes (~40–50 % mortalidad a 5 años por enfermedad cardiovascular concomitante), lo que subraya la urgencia del manejo multidisciplinario preventivo.",
                            "Una vez lograda la cicatrización y consolidación de un pie de Charcot o una reconstrucción diabética, la prescripción obligatoria de calzado terapéutico extra-profundo con plantillas moldeadas a medida (CROW boot o zapato diabético rígido en balancín), inspección diaria de los pies con espejo y control estricto de HbA1c previenen la reulceración y protegen el pie contralateral (que desarrolla Charcot hasta en 20–30 % de los casos).",
                        ],
                        "figura": fig_svg(
                            "r3-man-microcirugia-charcot.svg",
                            "Criterios de viabilidad tisular, niveles funcionales de amputación y prevención secundaria en el pie diabético.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Escenario", "Criterio / estadio clave", "Acción prioritaria", "Error crítico a evitar"],
                    "filas": [
                        ["Anastomosis microvasc.", "Nylon 9-0/10-0, 0 tensión", "Adventicectomía + prueba Acland", "Atrapar pared posterior o dejar tensión"],
                        ["Amputación pulgar", "Isquemia fría <=24 h", "Bolsa sobre hielo + reimplante", "Contacto directo del dedo con hielo"],
                        ["Charcot agudo (0–I)", "Pie rojo, caliente (>2 °C), sin herida", "Yeso de contacto total (TCC) inmediato", "Dejar apoyar pensando en esguince/celulitis"],
                        ["Charcot colapsado (III)", "Pie en mecedora inestable/ulcerado", "Superconstructo + alargamiento Aquiles", "Fijación débil sin corregir equino"],
                    ],
                },
                "banderas_rojas": [
                    "Pie diabético neuropático súbitamente rojo, caliente (+2 °C) e hinchado sin herida cutánea: Charcot agudo hasta demostrar lo contrario; descarga inmediata con yeso de contacto total.",
                    "Colocar una parte amputada directamente sobre hielo o sumergida en agua: destruye el endotelio por congelación e imposibilita el reimplante.",
                    "Amputación proximal a la muñeca (antebrazo) con isquemia >6 horas calientes: altísimo riesgo de síndrome de reperfusión, hiperkalemia y rabdomiólisis mortal.",
                    "Confiar en un índice tobillo-brazo (ITB) normal o >1.3 en un diabético sin medir índice dedo-brazo o Doppler de ondas: la calcificación arterial de Mönckeberg oculta isquemia crítica.",
                ],
                "perlas": [
                    "Prueba de patencia de Acland: vaciar el segmento distal con dos pinzas y confirmar llenado inmediato al soltar la proximal; si no llena, rehacer la anastomosis.",
                    "Indicaciones absolutas de reimplante: pulgar, múltiples dedos, cualquier amputación en niño y mano/muñeca limpia; evitar dedo único en zona II del adulto.",
                    "En amputaciones digitales se acorta el hueso 5–10 mm para reparar vasos y nervios sin tensión, y se buscan idealmente 2 venas por cada arteria.",
                    "La vía biológica del pie de Charcot agudo es hiperemia neuropática + activación masiva de RANKL -> osteólisis rápida si el paciente sigue caminando.",
                    "Principio del superconstructo en Charcot: fusionar más allá de la zona enferma, resecar hueso para descomprimir la piel, usar implantes de máxima resistencia (vigas/clavos) y alargar el Aquiles.",
                ],
            },
            "guion": {
                "entrada": "Salvar un pulgar amputado bajo el microscopio y salvar el pie de un paciente diabético con neuroartropatía de Charcot comparten un mismo hilo conductor: preservar la extremidad mediante decisiones biológicas exactas y cero improvisación. Hoy vamos a revisar los fundamentos de la microcirugía, los criterios reales de reimplante y el manejo moderno del pie de Charcot.",
                "puentes": [
                    "Comenzamos en el microscopio: cómo preparar el vaso, cómo hacer una anastomosis sin tensión y cómo validar el flujo con la prueba de Acland.",
                    "Pasemos a la sala de urgencias con las amputaciones traumáticas: transporte correcto, tiempos de isquemia, indicaciones de reimplante y secuencia en quirófano.",
                    "Cambiemos de extremidad al pie diabético: por qué el ITB engaña en diabéticos, cómo usar WIfI y cuándo sospechar osteomielitis.",
                    "Entremos al diagnóstico que más se confunde en medicina interna y urgencias: el pie de Charcot agudo, los estadios de Eichenholtz y el poder salvador del yeso de contacto total.",
                    "Cuando el arco ya colapsó en pie en mecedora, toca reconstruir con criterio: revisemos los cuatro principios del superconstructo de Sammarco y el papel del fijador circular.",
                    "Cerramos revisando los niveles funcionales de amputación cuando el salvamento no es viable y la prevención secundaria que protege ambos pies.",
                ],
                "cierre": "Llévate estas tres reglas de oro: en microcirugía la adventicia limpia y la prueba de Acland mandan; en amputaciones jamás pongas el dedo directo en hielo y prioriza siempre el pulgar y los niños; y ante un pie diabético rojo y caliente sin herida, piensa en Charcot y coloca descarga total antes de que colapse. Resuelve ahora el caso clínico.",
            },
            "guias": [
                {"t": "IWGDF Guidelines on the Diagnosis and Treatment of Active Charcot Neuro-Osteoarthropathy (2023)", "u": "https://pubmed.ncbi.nlm.nih.gov/37221920/"},
                {"t": "Sammarco VJ — Superconstructs in the Treatment of Charcot Foot Deformity (Foot Ankle Clin 2009)", "u": "https://pubmed.ncbi.nlm.nih.gov/19712882/"},
                {"t": "Mills et al. — The Society for Vascular Surgery Lower Extremity Threatened Limb Classification (WIfI, J Vasc Surg 2014)", "u": "https://pubmed.ncbi.nlm.nih.gov/24126108/"},
                {"t": "AAOS / OrthoInfo — Replantation & Diabetic (Charcot) Foot", "u": "https://orthoinfo.aaos.org/en/diseases--conditions/diabetic-charcot-foot/"},
            ],
            "tarjetas": [
                card("¿Por qué debe resecarse la adventicia a 2–3 mm de los bordes antes de una anastomosis microvascular?", "Porque si la adventicia entra en la luz vascular expone colágeno y factor tisular provocando trombosis aguda inmediata."),
                card("¿Qué evalúa la prueba de patencia de Acland ('empty-and-refill') en microcirugía?", "Confirma flujo permeable a través de la anastomosis: se vacía el vaso distal con dos pinzas y al soltar la proximal debe rellenarse de golpe."),
                card("¿Cómo debe transportarse un dedo amputado candidato a reimplante?", "Envuelto en gasa húmeda con solución salina, dentro de una bolsa plástica hermética colocada SOBRE agua con hielo (NUNCA contacto directo con hielo ni agua)."),
                card("¿Cuáles son los tiempos máximos aproximados de isquemia fría para dedos vs amputaciones proximales con músculo?", "Dedos: hasta ~24 horas (sin músculo); brazo/antebrazo proximal: ~6 h caliente / ~12 h fría (por necrosis muscular y síndrome de reperfusión)."),
                card("¿Qué amputaciones digitales son indicaciones prioritarias de reimplante y cuál suele ser contraindicación relativa?", "Prioritarias: pulgar, múltiples dedos, cualquier niño y mano/muñeca. Contraindicación relativa: dedo único (no pulgar) en zona II del adulto."),
                card("¿Por qué se realiza acortamiento óseo controlado (5–10 mm) durante un reimplante digital?", "Para permitir anastomosis vasculares y neurorrafias limpias completamente libres de tensión sin necesidad de injertos innecesarios."),
                card("¿Por qué un índice tobillo-brazo (ITB) >1.3 NO garantiza buena perfusión en un paciente diabético?", "Por calcificación de la túnica media arterial (esclerosis de Mönckeberg) que vuelve incompresibles los vasos; requiere índice dedo-brazo (IDB) o Doppler/TcPO2."),
                card("¿Cuál es la tríada clínica de presentación del pie de Charcot agudo (Eichenholtz 0–I)?", "Pie unilateral rojo, caliente (>2 °C de diferencia) y edematoso en un paciente diabético con neuropatía, pulsos presentes y SIN herida cutánea."),
                card("¿Cuál es el tratamiento inmediato de elección en el pie de Charcot agudo estadios 0 y I de Eichenholtz?", "Descarga estricta e inmovilización con yeso de contacto total (TCC) recambiado seriamente hasta normalizar temperatura y consolidar."),
                card("¿Qué estudio confirma el pie de Charcot en estadio 0 de Eichenholtz cuando las radiografías son normales?", "Resonancia magnética del pie (demuestra edema óseo medular difuso subcondral y microfracturas del mediopié)."),
                card("¿Cuáles son los cuatro principios del 'superconstructo' de Sammarco para reconstruir un Charcot colapsado?", "1) Fusionar más allá de la zona lesionada; 2) Resecar hueso para reducir sin tensión cutánea; 3) Usar implantes máximos tolerados; 4) Colocarlos en posición biomecánica óptima."),
                card("¿Qué gesto tendinoso adyuvante es casi obligatorio al reconstruir un pie de Charcot de mediopié o una amputación transmetatarsiana?", "Alargamiento del tendón de Aquiles (o recesión de gastrocnemio) para neutralizar la fuerza deformante en equino que sobrecarga el mediopié/antepié."),
            ],
            "preguntas": [
                preg("Un carpintero de 32 años sufre amputación limpia del PULGAR derecho a nivel de la falange proximal hace 3 horas. ¿Cómo debe haberse preservado el pulgar y cuál es la conducta?", ["En gasa húmeda dentro de bolsa sellada sobre hielo y agua; indicación prioritaria de reimplante inmediato", "Sumergido directamente en hielo picado; revisión de muñón porque es un dedo único", "Seco a temperatura ambiente; esperar 24 horas para cirugía electiva", "Sumergido en alcohol antiséptico; reimplante diferido"], 0, "El pulgar aporta 40–50 % de la función de la mano y es indicación prioritaria absoluta de reimplante a cualquier nivel, evitando contacto directo con hielo."),
                preg("Al concluir una anastomosis arterial microquirúrgica de 1 mm, realizas la prueba de patencia de Acland: vacías el segmento distal y al soltar la pinza proximal el vaso NO se rellena. ¿Cuál es la conducta obligatoria?", ["Detenerte, abrir y revisar la anastomosis para corregir un trombo o una sutura de pared posterior antes de cerrar", "Cerrar la piel y administrar aspirina oral confiando en que abrirá sola", "Aplicar un torniquete compresivo por 2 horas", "Usar únicamente hielo local sobre el dedo"], 0, "Una prueba de Acland negativa indica oclusión inmediata (coágulo o pared posterior atrapada); si no se corrige en quirófano, el reimplante o colgajo morirá."),
                preg("Un hombre de 58 años con diabetes de 18 años de evolución y neuropatía severa acude por pie derecho rojo, hinchado y 4 °C más caliente que el izquierdo desde hace 12 días, sin fiebre, sin úlceras y con pulsos pedios fuertes. La radiografía inicial no muestra fractura evidente. ¿Cuál es el diagnóstico más probable y la acción inmediata?", ["Pie de Charcot agudo estadio 0 de Eichenholtz; colocar descarga inmediata con yeso de contacto total (TCC) y solicitar RM del pie", "Celulitis simple; recetar cefalexina oral y permitir apoyo libre", "Isquemia crítica aguda; amputación transtibial urgente", "Fascitis plantar; infiltrar esteroides y mandar a caminar"], 0, "Pie rojo, caliente y edematoso en diabético neuropático sin herida es Charcot agudo; la descarga inmediata con TCC evita el colapso del arco."),
                preg("En la evaluación vascular de un paciente diabético con úlcera plantar crónica, el ITB resulta de 1.48. ¿Qué significa este valor y qué estudio debes solicitar?", ["Arterias tibiales calcificadas e incompresibles (Mönckeberg) que hacen poco confiable el ITB; medir índice dedo-brazo (IDB), ondas Doppler o TcPO2", "Perfusión arterial supranormal garantizada sin necesidad de más estudios", "Trombosis venosa profunda aguda", "Confirmación de osteomielitis"], 0, "Un ITB >1.3–1.4 en diabéticos indica calcificación de la media arterial y puede enmascarar isquemia severa."),
                preg("Un paciente diabético con pie de Charcot en estadio III consolidado presenta un 'pie en mecedora' severamente inestable en el mediopié con úlcera plantar recurrente (sin infección activa y buena perfusión). Al planear la reconstrucción quirúrgica bajo el concepto de 'superconstructo', ¿cuál es el principio correcto?", ["Resecar una cuña correctora, alargar el tendón de Aquiles y extender la artrodesis más allá de la zona afectada usando vigas intramedulares/placas de alta resistencia", "Colocar dos clavijas de Kirschner finas solo a través del hueso fragmentado", "Resecar únicamente la piel ulcerada y dejar el colapso óseo intacto", "Usar tornillos pequeños absorbibles y apoyo libre inmediato"], 0, "El superconstructo extiende la fijación a hueso sano con implantes máximos, reseca hueso para cerrar sin tensión y elimina el equino."),
                preg("¿Qué amputación traumática aislada suele considerarse contraindicación RELATIVA para reimplante en un adulto trabajador por dejar frecuentemente un dedo rígido que estorba a la mano?", ["Amputación de un dedo único (no pulgar) a través de la zona II flexora (proximal a la inserción del FDS)", "Amputación del pulgar en cualquier nivel", "Amputación de los cuatro dedos largos simultáneamente", "Amputación de índice en un niño de 5 años"], 0, "En un dedo único en zona II del adulto, las adherencias tendinosas suelen limitar severamente la función; en niños, pulgar y múltiples dedos siempre se intenta reimplantar."),
                preg("En el protocolo quirúrgico de un reimplante digital, ¿cuál es la relación ideal recomendada entre venas y arterias anastomosadas?", ["Idealmente 2 venas dorsales reparadas por cada arteria digital para prevenir congestión venosa", "Ninguna vena porque la sangre drena por la piel", "Solo arterias cuando el dedo está caliente", "Una vena sin reparar ninguna arteria"], 0, "Asegurar drenaje venoso amplio (2:1 respecto a arteria) minimiza la congestión venosa, principal causa de pérdida posoperatoria."),
                preg("¿Por qué la prueba de 'sonda al hueso' ('probe-to-bone') positiva a través de una úlcera diabética plantar es clínicamente tan relevante?", ["Porque en un paciente diabético con úlcera crónica posee un alto valor predictivo positivo (>85 %) para osteomielitis subyacente", "Porque descarta completamente la presencia de infección", "Porque sustituye la evaluación vascular arterial", "Porque indica Charcot estadio 0 sin infección"], 0, "Palpar hueso duro/arenoso con estilete estéril en una úlcera diabética confirma con muy alta probabilidad osteomielitis subyacente."),
            ],
            "caso": {
                "titulo": "Pie de Charcot agudo en estadio 0–I mal diagnosticado como esguince",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes en consulta a un paciente de 57 años con diabetes mellitus tipo 2 y neuropatía periférica (no percibe monofilamento de 10 g). Hace 12 días notó el pie derecho súbitamente hinchado, rojo y muy caliente tras caminar varias cuadras; en otro centro le dijeron que era 'un esguince o celulitis leve' y le indicaron antibiótico oral y seguir caminando. Hoy no tiene fiebre ni herida cutánea, sus pulsos pedios son amplios y el pie derecho está 4 °C más caliente que el izquierdo. La radiografía muestra incipiente subluxación de la 2.ª articulación tarsometatarsiana. ¿Cuál es tu diagnóstico y medida inmediata?",
                        "opciones": [
                            {"t": "Neuroartropatía de Charcot aguda (Eichenholtz I inicial); suspender de inmediato el apoyo e instalar un yeso de contacto total (TCC) con recambios seriados y control térmico", "ok": True, "ir": "n2", "fb": "Intervención decisiva: el yeso de contacto total inmediato frena la cascada inflamatoria destructiva y evita el colapso en pie en mecedora."},
                            {"t": "Aumentar el antibiótico oral a ciprofloxacino + clindamicina y permitir que camine con tenis cómodos", "ok": False, "ir": "n1", "fb": "Error catastrófico: sin herida cutánea la infección es improbable, y cada paso sobre un Charcot agudo fragmenta el mediopié hasta colapsar el arco."},
                            {"t": "Pasarlo hoy mismo a quirófano para colocar una placa interna en el mediopié mientras el pie está rojo y edematoso", "ok": False, "ir": "n1", "fb": "Contraindicado en fase inflamatoria aguda hiperémica (salvo inestabilidad amenazante de piel): el hueso osteopénico se desmorona y el riesgo de dehiscencia e infección es altísimo."},
                        ],
                    },
                    "n2": {
                        "texto": "Cuatro meses después, el pie se enfrió (<1 °C de diferencia), la radiografía muestra consolidación en estadio III, pero persistió una subluxación plantar rígida e inestable del mediopié que amenaza ulcerar la planta al intentar calzarlo. Confirmas buena perfusión (IDB 0.88). ¿Qué estrategia quirúrgica reconstruye definitivamente un pie plantígrado duradero?",
                        "opciones": [
                            {"t": "Reconstrucción bajo principio de superconstructo: alargamiento percutáneo del tendón de Aquiles, cuña correctora medial/dorsal y artrodesis extendida de las columnas medial y lateral con vigas intramedulares/placas de alta resistencia", "ok": True, "ir": "fin", "fb": "Manejo de especialista: eliminar el equino y aplicar un superconstructo rígido logra un pie plantígrado estable con bajo riesgo de falla mecánica."},
                            {"t": "Fijar únicamente la 2.ª cuña con dos tornillos canulados de 3.5 mm sin tocar el tendón de Aquiles", "ok": False, "ir": "n2", "fb": "Fracaso predecible: la fijación limitada sin alargar el Aquiles se afloja y rompe rápidamente en hueso neuropático."},
                            {"t": "Indicar amputación transtibial directa sin intentar reconstrucción pese a buena perfusión y ausencia de infección", "ok": False, "ir": "n2", "fb": "Injustificado: en un paciente bien perfundido y sin infección activa, la reconstrucción con superconstructo logra tasas de salvamento >85–90 %."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Tras el alargamiento de Aquiles y la artrodesis en superconstructo de ambas columnas, la TC a las 12 semanas confirma consolidación sólida. El paciente deambula con calzado diabético a medida sin úlceras y con vigilancia preventiva del pie contralateral.",
                    },
                },
            },
        },
    ]


def main() -> None:
    build_svgs()
    lessons = build_lessons()
    save_r3_block(5, lessons)
    print("OK: tyo-r3-b5.json guardado (5 temas + pósteres SVG + lote en tyo.json).")


if __name__ == "__main__":
    main()
