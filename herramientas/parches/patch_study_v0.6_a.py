# Resident Study v0.6 (lote A): correcciones aprobadas por el médico (DECISIONES-MEDICO fila 48, 6 dic 2026)
# a 5 temas de apps/study/contenido/tyo/, que pasan de «borrador» a «en revisión».
# Los archivos usan LF.
import io, json, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TYO = os.path.join(ROOT, "apps", "study", "contenido", "tyo")

def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def E(x): return x  # los archivos usan LF

def rep(s, viejo, nuevo, n=1):
    viejo, nuevo = E(viejo), E(nuevo)
    c = s.count(viejo)
    assert c == n, (viejo[:80], c, n)
    return s.replace(viejo, nuevo)

def estado(s):
    s = rep(s, '"estado": "borrador"', '"estado": "en_revision"', 1)
    assert s.count('"aprobado": null') == 1
    return s

def abrir(slug): return rd(os.path.join(TYO, slug + ".json"))
def guardar(slug, s): wr(os.path.join(TYO, slug + ".json"), s)

# ======================= fractura-cadera =======================
s = abrir("fractura-cadera")
s = estado(s)
# 4. ASRA 5.ª ed. 2025
s = rep(s, 'Thrombolytic Therapy (4.ª ed.)",\n      "anio": 2018', 'Thrombolytic Therapy, 5.ª ed.",\n      "anio": 2025')
s = rep(s, "(ASRA 2018)", "(ASRA 2025)", 2)
# 1 y 2. Enoxaparina con TFG < 30 y duración 28-35 días (secciones[4].puntos[0], puntos[1])
s = rep(s, "Con depuración de creatinina menor de 30 mL/min usar 30 mg cada 24 h (ficha de EE. UU.; otras fichas indican 20 mg, POR PRECISAR protocolo local).",
           "Con TFG o depuración de creatinina menor de 30 mL/min usar 20 mg SC cada 24 h según su ficha técnica (la etiqueta de EE. UU. indica 30 mg); alternativa: heparina no fraccionada 5,000 UI SC cada 8–12 h.")
s = rep(s, "Duración mínima de 10–14 días, y extender hasta 35 días (CHEST 2012). Sumar medidas mecánicas.",
           "Duración de 28–35 días. Sumar medidas mecánicas.")
# t13
s = rep(s, "Con depuración de creatinina menor de 30 mL/min: 30 mg cada 24 h según ficha de EE. UU. (POR PRECISAR protocolo local).",
           "Con TFG o depuración de creatinina menor de 30 mL/min: 20 mg SC cada 24 h según su ficha técnica (la etiqueta de EE. UU. indica 30 mg); alternativa: heparina no fraccionada 5,000 UI SC cada 8–12 h.")
s = rep(s, "Mínimo 10–14 días, hasta 35 (CHEST 2012).", "Duración de 28–35 días.")
# p6
s = rep(s, "30 mg SC cada 24 h con ajuste renal (la ficha de EE. UU. indica esa dosis; confirmar con el protocolo local), por al menos 10–14 días y extendiendo hasta 35",
           "20 mg SC cada 24 h con ajuste renal (según su ficha técnica; la etiqueta de EE. UU. indica 30 mg), por 28–35 días")
s = rep(s, "Con depuración menor de 30 mL/min se reduce la dosis profiláctica. CHEST 2012 sugiere mínimo 10–14 días y extender hasta 35.",
           "Con TFG menor de 30 mL/min se reduce la dosis profiláctica a 20 mg SC cada 24 h según la ficha técnica (la etiqueta de EE. UU. usa 30 mg); la alternativa es heparina no fraccionada 5,000 UI SC cada 8–12 h. La tromboprofilaxis en cadera dura 28–35 días.")
s = rep(s, "Es una dosis mayor al máximo profiláctico habitual y es inadecuada con función renal reducida.",
           "Supera el máximo profiláctico (40 mg al día) y es inadecuada con TFG menor de 30 mL/min, donde corresponden 20 mg cada 24 h.")
s = rep(s, "Dosis terapéutica sin indicación aumenta sangrado y es especialmente riesgosa con ERC.",
           "Dosis terapéutica sin indicación aumenta sangrado y es especialmente riesgosa con TFG menor de 30 mL/min, donde la enoxaparina se acumula.")
# 3. Paracetamol (secciones[3].puntos[2]) y t12
s = rep(s, "Paracetamol 1 g cada 6–8 h; máximo 3 g al día en fragilidad o peso menor de 50 kg.",
           "Paracetamol: adulto de 50 kg o más, 1 g cada 6–8 h, máximo 4 g al día; menos de 50 kg, 15 mg/kg por toma con tope diario POR PRECISAR.")
s = rep(s, '"f": "Dosis máxima de paracetamol en el adulto mayor frágil"', '"f": "Dosis de paracetamol en fractura de cadera"')
s = rep(s, "1 g cada 6–8 h y no más de 3 g al día; con peso menor de 50 kg ajustar por peso.",
           "Adulto de 50 kg o más: 1 g cada 6–8 h, máximo 4 g al día. Menos de 50 kg: 15 mg/kg por toma, con tope diario POR PRECISAR.")
# 5. p9.opciones[2].e
s = rep(s, "No hay que transfundir sin indicación; el umbral de transfusión es más bajo y se ajusta por síntomas (POR PRECISAR según protocolo local).",
           "No hay que transfundir sin indicación; AAOS 2021 recomienda transfundir con hemoglobina de 8 g/dL o menos si no hay síntomas, y antes si los hay.")
# 6. p2 aspirina -> ácido acetilsalicílico
s = rep(s, "para dosis bajas de aspirina.", "para dosis bajas de ácido acetilsalicílico.")
s = rep(s, "sin suspender la aspirina", "sin suspender el ácido acetilsalicílico")
s = rep(s, "El uso de aspirina a dosis", "El uso de ácido acetilsalicílico a dosis")
assert "aspirina" not in s.lower()
# 7. Osteoporosis (secciones[5].puntos[2]; el plan decía secciones[6])
s = rep(s, "Elegir según función renal y adherencia.",
           "Elegir según función renal y adherencia. Aplicar el zoledronato al menos 2 semanas después de la cirugía, con vitamina D repuesta (HORIZON-RFT).")
s = rep(s, "Primero medir y corregir vitamina D y calcio.",
           "Primero medir y corregir vitamina D y calcio; aplicarlo al menos 2 semanas después de la cirugía (HORIZON-RFT).")
guardar("fractura-cadera", s)

# ======================= fracturas-expuestas =======================
s = abrir("fracturas-expuestas")
s = estado(s)
# 3. guía BOA/BAPRAS 2020
s = rep(s, '"nombre": "AAOS/METRC Prevention of Surgical Site Infection after Major Extremity Trauma",\n      "anio": 2022\n    }',
           '"nombre": "AAOS/METRC Prevention of Surgical Site Infection after Major Extremity Trauma",\n      "anio": 2022\n    },\n    {\n      "nombre": "BOA/BAPRAS Standards for the Management of Open Fractures",\n      "anio": 2020\n    }')
# 1. secciones[2].puntos[1-4]
s = rep(s, "Tipos I y II: cefazolina. Adulto: 2 g IV cada 8 h (máximo diario según guía institucional; POR PRECISAR si el peso es mayor de 120 kg). Niño: dosis por peso sin pasar la dosis del adulto (rango habitual 25–50 mg/kg por dosis; POR PRECISAR). Ajustar intervalo en insuficiencia renal según depuración de creatinina (POR PRECISAR el umbral y el nuevo intervalo con guía institucional o farmacia).",
           "Tipos I y II: cefazolina 2 g IV como dosis inicial y luego cada 8 h; 3 g si pesa 120 kg o más. Niño: dosis por peso sin pasar la dosis del adulto (POR PRECISAR la dosis pediátrica). Ajuste renal de cefazolina: POR PRECISAR el umbral y el nuevo intervalo con guía institucional o farmacia.")
s = rep(s, "Tipo III: agregar cobertura gramnegativa a la cefazolina (por ejemplo un aminoglucósido o una cefalosporina de tercera generación; la elección depende de la guía local y de la función renal; POR PRECISAR). Evitar aminoglucósidos en insuficiencia renal o ajustar y vigilar niveles.",
           "Tipo III: agregar a la cefazolina gentamicina 5 mg/kg IV cada 24 h. Con TFG menor de 50 mL/min la gentamicina se bloquea por nefrotoxicidad y se sustituye por ceftriaxona 1–2 g IV cada 24 h.")
s = rep(s, "Contaminación agrícola, con tierra o fecal: agregar cobertura anaerobia, clásicamente penicilina cristalina (dosis y máximo POR PRECISAR por guía institucional) o alternativa con cobertura para Clostridium.",
           "Contaminación telúrica o agrícola (tierra o fecal): agregar penicilina G sódica cristalina 4 millones de UI IV cada 4 h (o metronidazol 500 mg IV cada 8 h).")
s = rep(s, "Alergia a betalactámicos: elegir alternativa según guía local (vancomicina, clindamicina u otra; POR PRECISAR).",
           "Alergia a betalactámicos: clindamicina 900 mg IV cada 8 h.")
# tarjetas y pregunta coherentes
s = rep(s, "Cefazolina IV (adulto 2 g cada 8 h; ajustar por peso, función renal y guía local; en niños por peso sin pasar la dosis del adulto; POR PRECISAR rangos exactos).",
           "Cefazolina IV: adulto 2 g como dosis inicial y luego cada 8 h (3 g si pesa 120 kg o más). Niño: dosis por peso sin pasar la del adulto (POR PRECISAR). Ajuste renal: POR PRECISAR.")
s = rep(s, "Cobertura gramnegativa (aminoglucósido o cefalosporina de tercera generación según guía local; cuidar la función renal con aminoglucósidos).",
           "Gentamicina 5 mg/kg IV cada 24 h; con TFG menor de 50 mL/min se sustituye por ceftriaxona 1–2 g IV cada 24 h.")
s = rep(s, '"f": "Contaminación agrícola, con tierra o fecal: ¿qué se añade?"', '"f": "Contaminación telúrica o agrícola (tierra o fecal): ¿qué se añade?"')
s = rep(s, "Cobertura anaerobia, clásicamente penicilina (dosis POR PRECISAR por guía institucional).",
           "Penicilina G sódica cristalina 4 millones de UI IV cada 4 h (o metronidazol 500 mg IV cada 8 h).")
s = rep(s, "El tipo III suma gramnegativos y la contaminación agrícola o con tierra suma cobertura anaerobia (EAST 2011); dosis exactas según guía institucional (POR PRECISAR).",
           "El tipo III suma gramnegativos (gentamicina, o ceftriaxona si la TFG es menor de 50 mL/min) y la contaminación telúrica o agrícola suma cobertura anaerobia (penicilina G sódica cristalina o metronidazol; EAST 2011).")
# 2. caso n2
s = rep(s, "No hay datos de hemorragia activa. Se plantea el siguiente paso.",
           "No hay datos de hemorragia activa y la herida no tiene contaminación agrícola, acuática ni de drenaje. Se plantea el siguiente paso.")
s = rep(s, "Correcto: desbridamiento formal inmediato por la contaminación grave (BOAST 2017; antes de 12 h si fuera alta energía sin contaminación grave), con plan de cobertura desde el inicio.",
           "Correcto: desbridamiento formal antes de 12 h por ser una lesión de alta energía (BOAST 2017); el desbridamiento inmediato se reserva para contaminación agrícola, acuática o de drenaje, o compromiso vascular. El plan de cobertura se hace desde el inicio.")
# 4. secciones[3].puntos[3]
s = rep(s, "Seguir la normativa mexicana vigente de prevención de tétanos; POR PRECISAR la norma y su año exacto.",
           "Seguir la NOM-036-SSA2-2012, Prevención y control de enfermedades: aplicación de vacunas, toxoides, faboterápicos (sueros) e inmunoglobulinas en el humano.")
guardar("fracturas-expuestas", s)

# ======================= politrauma-control-danos =======================
s = abrir("politrauma-control-danos")
s = estado(s)
# 2. guías: quitar ATLS 10.ª; ATLS 11.ª (xABCDE)
s = rep(s, '    {\n      "nombre": "ATLS (Advanced Trauma Life Support), American College of Surgeons, 10.ª edición",\n      "anio": 2018\n    },\n', '')
s = rep(s, '"nombre": "ATLS Advanced Trauma Life Support, 11.ª ed., American College of Surgeons"',
           '"nombre": "ATLS (Advanced Trauma Life Support), American College of Surgeons, 11.ª ed. (xABCDE)"')
# 1. p3.opciones[1]
s = rep(s, '"t": "2 g en bolo, sin segunda dosis",\n          "ok": false,\n          "e": "No es el esquema validado."',
           '"t": "2 g en bolo, sin segunda dosis",\n          "ok": false,\n          "e": "En este caso, sin TCE, corresponde 1 g en 10 min y 1 g en 8 h; el bolo de 2 g se acepta solo en traumatismo craneoencefálico (ATLS 11.ª, 2025)."')
# 3. términos en inglés
s = rep(s, "Early total care (ETC)", "Atención total temprana (ETC)", 2)
s = rep(s, "Damage control orthopaedics (DCO)", "Control de daños ortopédico (DCO)", 2)
s = rep(s, "Early appropriate care (EAC)", "Atención temprana apropiada (EAC)", 2)
guardar("politrauma-control-danos", s)

# ======================= fractura-radio-distal =======================
s = abrir("fractura-radio-distal")
s = estado(s)
# 1. guías
s = rep(s, '"nombre": "AAOS Clinical Practice Guideline: Management of Distal Radius Fractures",\n      "anio": 2020\n    }',
           '"nombre": "AAOS/ASSH Management of Distal Radius Fractures",\n      "anio": 2020\n    },\n    {\n      "nombre": "BOAST Distal radial fractures",\n      "anio": "POR PRECISAR"\n    }')
# 2. ulnar -> cubital
s = rep(s, "ulnar", "cubital", 7)
# 3. p7.opciones[3]
s = rep(s, '"t": "Que el paciente tiene una artritis reumatoide",\n          "ok": false,\n          "e": "No hay datos para inferirlo."',
           '"t": "Que hay una lesión del ligamento escafolunar que explica la inestabilidad",\n          "ok": false,\n          "e": "La lesión escafolunar es una lesión asociada que se busca por separado; no explica la luxación de la articulación radiocubital distal al rotar el antebrazo."')
guardar("fractura-radio-distal", s)

# ======================= sindrome-compartimental =======================
s = abrir("sindrome-compartimental")
s = estado(s)
# 1. frase repetida (se conserva la de puntos[1])
s = rep(s, "poiquilotermia (frialdad); la hipoestesia o parestesia puede aparecer antes. Su presencia", "poiquilotermia (frialdad). Su presencia")
# 2. p3.opciones[2]
s = rep(s, '"t": "La presión del compartimento casi nunca supera la presión diastólica, así que el pulso siempre desaparece al inicio.",\n          "ok": false,\n          "e": "Falso: el flujo capilar se compromete antes de que se pierda el pulso."',
           '"t": "El pulso siempre desaparece al inicio, porque la presión del compartimento supera la presión arterial sistólica.",\n          "ok": false,\n          "e": "Falso: el flujo capilar se compromete cuando la presión del compartimento se acerca a la diastólica, mucho antes de superar la sistólica y de que se pierda el pulso."')
guardar("sindrome-compartimental", s)

# ======================= verificación =======================
for slug in ["fractura-cadera", "fractura-radio-distal", "fracturas-expuestas", "sindrome-compartimental", "politrauma-control-danos"]:
    t = json.loads(abrir(slug))
    assert t["slug"] == slug and t["estado"] == "en_revision" and t["aprobado"] is None, slug
    print("OK", slug)
