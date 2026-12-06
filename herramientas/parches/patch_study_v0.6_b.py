# Resident Study v0.6 (lote b) - correcciones aprobadas por el medico (DECISIONES-MEDICO fila 48, 6 dic 2026)
# a 5 temas del temario TyO; pasan de «borrador» a «en_revision». Solo toca contenido/tyo/<5 temas>.json.
import io, json, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TYO = os.path.join(ROOT, "apps", "study", "contenido", "tyo")
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, viejo, nuevo, n=1):
    c = s.count(viejo)
    assert c == n, (viejo[:80], c, n)
    return s.replace(viejo, nuevo)

def tema(slug, fn):
    p = os.path.join(TYO, slug + ".json")
    s = rd(p)
    assert "\r" not in s, slug
    s = rep(s, '"estado": "borrador"', '"estado": "en_revision"', 1)
    s = rep(s, '"aprobado": null', '"aprobado": null', 1)
    s = fn(s)
    return p, s

# ---------------------------------------------------------------- fémur
def femur(s):
    # 1 analgesia
    s = rep(s, "(evitar o ajustar en enfermedad renal crónica o riesgo de sangrado; dosis pediátrica POR PRECISAR) o paracetamol 1 g IV cada 6 horas con máximo diario de 4 g en adulto sano (reducir máximo diario a 2 g en hepatopatía o desnutrición; pediátrico 15 mg/kg/dosis máximo 60 mg/kg/día sin rebasar 4 g/día).",
            "(evitar o ajustar en enfermedad renal crónica o riesgo de sangrado; en ≥ 65 años, < 50 kg o enfermedad renal: 15 mg cada 6 h, máx. 60 mg/día) o paracetamol: en adulto de 50 kg o más, 1 g IV cada 6–8 h con máximo de 4 g/día (reducir el máximo diario a 2 g en hepatopatía o desnutrición); con menos de 50 kg, 15 mg/kg por toma con tope diario POR PRECISAR.")
    # 2 Early Appropriate Care
    s = rep(s, "dentro de las primeras 24 horas (Cuidado Total Temprano / Early Appropriate Care).",
            "Early Appropriate Care (Vallier 2013): fijar en 24–36 h si el lactato es < 4 mmol/L, el pH ≥ 7.25 y el exceso de base ≥ −5.5.")
    s = rep(s, "Enclavado intramedular acerrojado en las primeras 24 horas (Cuidado Total Temprano).",
            "Enclavado intramedular acerrojado. Early Appropriate Care (Vallier 2013): fijar en 24–36 h si el lactato es < 4 mmol/L, el pH ≥ 7.25 y el exceso de base ≥ −5.5.")
    s = rep(s, "Enclavado intramedular acerrojado definitivo en las primeras 24 horas",
            "Enclavado intramedular acerrojado definitivo en 24–36 h si cumple los criterios de Early Appropriate Care")
    s = rep(s, "La fijación dentro de las primeras 24 horas en el paciente bien reanimado reduce",
            "La fijación temprana (24–36 h, Early Appropriate Care) en el paciente bien reanimado reduce")
    s = rep(s, "decide entre cuidado total temprano y control de daños según fisiología",
            "decide entre fijación temprana (Early Appropriate Care) y control de daños según fisiología")
    s = rep(s, '"nombre": "NICE NG37 Fractures (complex): assessment and management",',
            '"nombre": "Vallier et al. Early Appropriate Care: a protocol to standardize resuscitation assessment and expedite fracture care (J Orthop Trauma)",\n'
            '      "anio": 2013\n    },\n    {\n      "nombre": "NICE NG37 Fractures (complex): assessment and management",')
    # 3 enoxaparina
    s = rep(s, "máximo profiláctico y ajuste en depuración menor de 30 mL/min a 20–30 mg cada 24 h o heparina no fraccionada, esquema pediátrico POR PRECISAR)",
            "con depuración de creatinina menor de 30 mL/min, 20 mg SC cada 24 h según su ficha técnica, pues la etiqueta de EE. UU. usa 30 mg; alternativa: heparina no fraccionada 5,000 UI SC cada 8–12 h)")
    # 4 cefazolina
    s = rep(s, "cefazolina 2 g IV cada 8 h en adulto, máximo 6 g/día, con ajuste renal según depuración de creatinina POR PRECISAR; en tipo III",
            "cefazolina 2 g IV (3 g si pesa 120 kg o más) como dosis inicial y cada 8 h; ajuste renal POR PRECISAR; en tipo III")
    s = rep(s, "Cefazolina 2 g IV cada 8 h en adulto (máximo 6 g/día; ajustar intervalo en falla renal y dosis por peso en pediatría POR PRECISAR) iniciada",
            "Cefazolina 2 g IV (3 g si pesa 120 kg o más) como dosis inicial y cada 8 h en adulto; ajuste renal POR PRECISAR; iniciada")
    # 5 redaccion
    s = rep(s, "antes de llevarlo a placa definitiva?", "antes de llevarlo a cirugía definitiva?")
    s = rep(s, "anticoagulación trombolítica inmediata sin soporte ventilatorio", "trombólisis inmediata sin soporte ventilatorio")
    s = rep(s, "Alinear suavemente la extremidad y colocar férula de tracción (como férula de Hare o Sager) o tracción cutánea temporal en urgencias si está contraindicada la de tracción sobre la pelvis (descartar antes fractura de pelvis, cadera ipsilateral o fractura abierta grave de pierna).",
            "Alinear suavemente la extremidad y colocar férula de tracción (como férula de Hare o Sager); usar tracción cutánea temporal en urgencias si la férula de tracción está contraindicada (fractura de pelvis, de cadera ipsilateral o fractura abierta grave de pierna, que se descartan antes).")
    return s

# ---------------------------------------------------------------- tobillo
def tobillo(s):
    # 1 analgesia
    s = rep(s, "paracetamol 1 g VO o IV cada 6 horas (máximo diario 4 g en adulto sin hepatopatía; pediátrico 15 mg/kg/dosis máximo 60 mg/kg/día sin rebasar 4 g/día)",
            "paracetamol, en adulto de 50 kg o más, 1 g VO o IV cada 6–8 h (máximo 4 g/día en adulto sin hepatopatía); con menos de 50 kg, 15 mg/kg por toma con tope diario POR PRECISAR")
    s = rep(s, "o ketorolaco por máximo 5 días en adulto sano.",
            "o ketorolaco por máximo 5 días en adulto sano (dosis del adulto POR PRECISAR; en ≥ 65 años, < 50 kg o enfermedad renal: 15 mg cada 6 h, máx. 60 mg/día).")
    # 2 enoxaparina y guía
    s = rep(s, "(ajustar en depuración de creatinina menor de 30 mL/min a 20–30 mg cada 24 h; esquema pediátrico POR PRECISAR) mientras dure la descarga.",
            "(con depuración de creatinina menor de 30 mL/min, 20 mg SC cada 24 h según su ficha técnica, pues la etiqueta de EE. UU. usa 30 mg; alternativa: heparina no fraccionada 5,000 UI SC cada 8–12 h) mientras dure la descarga; con yeso o férula, valorar el riesgo según NICE NG89 (2018).")
    s = rep(s, '"nombre": "GPC mexicana (CENETEC/IMSS) sobre fractura de tobillo en el adulto: clave y año",',
            '"nombre": "NICE NG89 Venous thromboembolism in over 16s: reducing the risk of hospital-acquired deep vein thrombosis or pulmonary embolism (tromboprofilaxis con yeso)",\n'
            '      "anio": 2018\n    },\n    {\n      "nombre": "GPC mexicana (CENETEC/IMSS) sobre fractura de tobillo en el adulto: clave y año",')
    # 3 Ottawa
    s = rep(s, "incapacidad para dar cuatro pasos inmediatos o en urgencias,",
            "incapacidad para apoyar (dar cuatro pasos) inmediatamente después de la lesión y en urgencias,")
    s = rep(s, "Dolor en zona maleolar más incapacidad de caminar 4 pasos (inmediatos o en urgencias) O dolor",
            "Dolor en zona maleolar más incapacidad para apoyar (4 pasos) inmediatamente después de la lesión y en urgencias, O dolor")
    # 4 sedacion
    s = rep(s, "reducir suavemente bajo sedoanalgesia en urgencias ANTES de enviar a rayos X (BOAST 2016),",
            "reducir suavemente en urgencias, con sedación para la reducción (fármaco y dosis POR PRECISAR), ANTES de enviar a rayos X (BOAST 2016: POR PRECISAR),")
    s = rep(s, "Reducirlo suavemente de inmediato bajo sedoanalgesia en urgencias antes de enviarlo a rayos X,",
            "Reducirlo suavemente de inmediato en urgencias, con sedación para la reducción (fármaco y dosis POR PRECISAR), antes de enviarlo a rayos X (BOAST 2016: POR PRECISAR),")
    s = rep(s, "Reducir suavemente la luxofractura bajo sedoanalgesia en urgencias antes de enviarla",
            "Reducir suavemente la luxofractura en urgencias, con sedación para la reducción (fármaco y dosis POR PRECISAR), antes de enviarla")
    # 5 BOAST
    s = rep(s, "(British Orthopaedic Association)\",\n      \"anio\": 2016",
            "(British Orthopaedic Association); lo atribuido a esta guía en el tema: POR PRECISAR\",\n      \"anio\": 2016")
    s = rep(s, "o esperar a la resolución de partes blandas.", "o esperar a la resolución de partes blandas (BOAST 2016: POR PRECISAR).")
    s = rep(s, "ni flictenas (BOAST 2016), o bien diferir", "ni flictenas (BOAST 2016: POR PRECISAR), o bien diferir")
    s = rep(s, "antes de perder tiempo en el servicio de rayos X (BOAST 2016).", "antes de perder tiempo en el servicio de rayos X (BOAST 2016: POR PRECISAR).")
    # 6 mecanismo
    s = rep(s, "Mujer de 42 años que sufrió caída con inversión del tobillo derecho.",
            "Mujer de 42 años que sufrió caída con eversión y rotación externa del tobillo derecho.")
    # 7 erratas
    s = rep(s, "Midiento únicamente", "Midiendo únicamente")
    s = rep(s, "Incindir sobre", "Incidir sobre")
    s = rep(s, "epitalicen", "epitelicen")
    return s

# ---------------------------------------------------------------- luxación
def luxacion(s):
    s = rep(s, "sedación y analgesia para procedimientos (con monitorización,",
            "sedación para la reducción (fármaco y dosis POR PRECISAR; con monitorización,")
    s = rep(s, "Lesión de la arteria axilar: reducir pronto, reevaluar el pulso y solicitar valoración vascular urgente si no se recupera",
            "Sospecha de lesión de la arteria axilar: reducir pronto y, en paralelo, solicitar valoración vascular urgente y reevaluar el pulso tras la reducción")
    s = rep(s, "Correcto: la isquemia es urgencia; la reducción puede restablecer el flujo, pero si no, se requiere angiotomografía o cirugía vascular.",
            "Correcto: la isquemia es urgencia; la valoración vascular urgente va en paralelo a la reducción, sin esperar a ver si el pulso se recupera, y puede requerir angiotomografía o cirugía vascular.")
    s = rep(s, '"nombre": "ATLS Advanced Trauma Life Support, 10.ª edición (American College of Surgeons)", "anio": 2018',
            '"nombre": "ATLS Advanced Trauma Life Support, 11.ª ed. (American College of Surgeons)", "anio": 2025')
    return s

# ---------------------------------------------------------------- pelvis
def pelvis(s):
    s = rep(s, "angioembolización aunque la presión esté normal (EAST 2011).",
            "considerar angiografía y embolizar si se confirma sangrado arterial, sin importar el estado hemodinámico (EAST 2011); no es obligatoria.")
    s = rep(s, '"r": "Angioembolización, aunque la presión sea normal (EAST 2011)."',
            '"r": "Considerar angiografía y embolizar si se confirma sangrado arterial, sin importar el estado hemodinámico (EAST 2011)."')
    s = rep(s, '"t": "Angioembolización",', '"t": "Considerar angiografía y embolizar si se confirma sangrado arterial",')
    s = rep(s, "La EAST la recomienda ante fuga arterial en la tomografía, sin importar el estado hemodinámico.",
            "La EAST (2011) propone considerar angiografía y embolizar si se confirma sangrado arterial, sin importar el estado hemodinámico; no es obligatoria en todos los casos.")
    s = rep(s, "Tromboprofilaxis en cuanto el sangrado esté controlado; el riesgo de trombosis en la fractura pélvica es alto.",
            "Tromboprofilaxis en cuanto el sangrado esté controlado, con el esquema de enoxaparina 40 mg SC cada 24 h del tema de fractura diafisaria de fémur (momento de inicio y ajuste renal POR PRECISAR); el riesgo de trombosis en la fractura pélvica es alto.")
    s = rep(s, "Fractura pélvica abierta; antibiótico, lavado y desbridamiento, y valorar derivación fecal",
            "Fractura pélvica abierta; antibiótico como en fracturas expuestas (ver ese tema), lavado y desbridamiento, y valorar derivación fecal")
    s = rep(s, "La pelvis es una de las cinco fuentes de sangrado oculto (tórax, abdomen, pelvis, huesos largos y suelo).",
            "La pelvis es uno de los cinco sitios de hemorragia (suelo, tórax, abdomen, pelvis y huesos largos); el suelo es hemorragia externa, no oculta.")
    return s

# ---------------------------------------------------------------- meseta
def meseta(s):
    s = rep(s, "Medir el índice tobillo-brazo y, si es menor de 0.9, solicitar angiotomografía y valoración vascular.",
            "Angiotomografía y valoración vascular: la asimetría de pulsos basta; medir también el índice tobillo-brazo.")
    s = rep(s, "Schatzker IV se comporta como luxación de rodilla; la asimetría de pulsos obliga a descartar lesión arterial.",
            "Schatzker IV puede comportarse como luxación de rodilla; la asimetría de pulsos basta para pedir estudio vascular y el índice tobillo-brazo se mide además.")
    s = rep(s, "Extremities (revisión julio 2025)\",\n      \"anio\": 2025",
            "Extremities (año de la revisión POR PRECISAR)\",\n      \"anio\": \"POR PRECISAR\"")
    s = rep(s, '"nombre": "GPC mexicana (CENETEC/IMSS) sobre fractura de meseta tibial en el adulto: clave y año no verificados",',
            '"nombre": "Luo et al. Three-column fixation for complex tibial plateau fractures (J Orthop Trauma)",\n'
            '      "anio": 2010\n    },\n    {\n      "nombre": "GPC mexicana (CENETEC/IMSS) sobre fractura de meseta tibial en el adulto: clave y año no verificados",')
    s = rep(s, "Iniciar antibiótico hasta tener cultivos de la herida.", "Esperar los cultivos para iniciar antibiótico.")
    return s

SLUGS = {"fractura-diafisaria-femur": femur, "fractura-tobillo": tobillo, "luxacion-glenohumeral": luxacion,
         "fracturas-pelvis": pelvis, "fractura-meseta-tibial": meseta}
res = [tema(sl, fn) for sl, fn in SLUGS.items()]
for p, s in res:
    wr(p, s)

for sl in SLUGS:
    t = json.loads(rd(os.path.join(TYO, sl + ".json")))
    assert t["slug"] == sl and t["estado"] == "en_revision" and t["aprobado"] is None, sl
print("OK: 5 temas en revision, JSON valido")
