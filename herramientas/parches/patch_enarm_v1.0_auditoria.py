# ENARM Assist v1.0 · correcciones del auditor clínico al banco en borrador (antes de publicar).
# Uso: python -I herramientas/parches/patch_enarm_v1.0_auditoria.py   (desde la raíz del repo)
import io, os, sys

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "apps", "enarm", "data")


def rep(name, old, new, n=1):
    path = os.path.join(BASE, name)
    s = io.open(path, encoding="utf-8").read()
    c = s.count(old)
    if c != n:
        sys.exit(f"{name}: esperaba {n}, hay {c}: {old[:70]}")
    io.open(path, "w", encoding="utf-8", newline="\n").write(s.replace(old, new))


MI, GYO, PE, CX, EN, SR = "mi-alto-rendimiento.json", "gyo-alto-rendimiento.json", "pedi-alto-rendimiento.json", "cx-alto-rendimiento.json", "ingles-medico.json", "srs-perlas-mx.json"

# Crítico 1 · CAD: la viñeta debe corresponder a «moderada»
rep(MI, "HCO3 9 mEq/L, brecha aniónica 24", "HCO3 12 mEq/L, brecha aniónica 24")
rep(MI, " Con pH 7.00–7.24 y bicarbonato 10–15 se clasifica como moderada (grave: pH < 7.00 o HCO3 < 10, o estupor); aquí el HCO3 de 9 y la somnolencia la acercan a grave, lo que exige vigilancia estrecha.",
    " Con pH 7.00–7.24 y bicarbonato 10–15 se clasifica como moderada (grave: pH < 7.00, HCO3 < 10 o estupor/coma).")
rep(MI, "glucosa habitualmente > 600 mg/dL, osmolaridad > 320 y sin acidosis", "glucosa habitualmente ≥ 600 mg/dL, osmolalidad efectiva > 300 mOsm/kg (total > 320) y sin acidosis")
# Crítico 3 · potasio: GPC/ADA 2009 (3.3) frente a consenso 2024 (3.5)
rep(MI, '"gpc_ref": "GPC IMSS: Diagnóstico y tratamiento de la cetoacidosis diabética (año POR PRECISAR) · ADA Consensus Report: Hyperglycemic Crises in Adults 2024"',
    '"gpc_ref": "GPC IMSS: Diagnóstico y tratamiento de la cetoacidosis diabética (año POR PRECISAR) · ADA 2009 Hyperglycemic Crises · Consenso ADA/EASD/JBDS 2024"')
rep(MI, "La insulina mete potasio a la célula; si el K es < 3.3 mEq/L se repone primero y se difiere la insulina para evitar arritmias graves. Con K entre 3.3 y 5.2 se agrega potasio a las soluciones.",
    "La insulina mete potasio a la célula; si el K es < 3.3 mEq/L se repone primero y se difiere la insulina para evitar arritmias graves; con K entre 3.3 y 5.2 se agrega potasio a las soluciones (cortes de ADA 2009 y GPC). El consenso 2024 usa K > 3.5 para iniciar insulina: corte a enseñar POR PRECISAR.")
rep(MI, "La prioridad es restituir el volumen con cristaloide isotónico (15–20 mL/kg/h la primera hora, ajustado a estado cardiovascular).",
    "La prioridad es restituir el volumen con cristaloide isotónico: 15–20 mL/kg (≈ 1–1.5 L en el adulto) en la primera hora, con solución salina 0.9 % o cristaloide balanceado, ajustado al estado cardiovascular.")
rep(MI, "(resolución: pH ≥ 7.3 y HCO3 ≥ 15–18 según guía)", "(resolución según el consenso 2024: cetonemia < 0.6 mmol/L y pH venoso ≥ 7.3 o HCO3 ≥ 18)")
rep(MI, "A los menores de 5 años (y a personas con VIH) se les da terapia preventiva con isoniazida tras descartar enfermedad activa.",
    "A los contactos menores de 5 años, de 5 a 14 años sin BCG y a personas con VIH se les da terapia preventiva con isoniazida tras descartar enfermedad activa.")
rep(MI, "en especial si creatinina > 1 mg/dL o bilirrubina > 4 mg/dL.", "en especial si creatinina > 1 mg/dL o bilirrubina > 4 mg/dL (algunos protocolos limitan a 150 g el día 1 y 100 g el día 3: POR PRECISAR).")
rep(MI, "Según comorbilidades (enfermedad cardiovascular, renal, insuficiencia cardiaca) se agregan iSGLT2 o arGLP-1.",
    "Con enfermedad cardiovascular, renal o insuficiencia cardiaca se agregan iSGLT2 o arGLP-1 por su beneficio cardiorrenal, independientemente de la HbA1c.")

# Crítico 2 · ectópico: zona discriminatoria no confiable
rep(GYO, "masa anexial izquierda de 2.5 cm sin actividad cardiaca", "masa anexial izquierda extraovárica, heterogénea, de 2.5 cm (signo del anillo tubario) sin actividad cardiaca")
rep(GYO, '"Con hCG de 1,800 suele verse saco intrauterino por vía transvaginal (zona discriminatoria ~1,500–3,500 según guía)."',
    '"Con hCG de 1,800 la ausencia de saco no excluye por sí sola un embarazo intrauterino temprano (el saco puede no verse hasta ~3,500 mUI/mL, ACOG 2018); lo que orienta a ectópico es la masa anexial extraovárica."')
rep(GYO, "hCG positiva con útero vacío por ultrasonido transvaginal y masa anexial en una paciente", "hCG positiva con útero vacío por ultrasonido transvaginal y masa anexial extraovárica (anillo tubario) en una paciente")
# Importantes GyO
rep(GYO, "El sulfato de magnesio (esquema de Zuspan) es el fármaco de elección para prevenir y tratar la eclampsia; se mantiene 24 h después del nacimiento.",
    "El sulfato de magnesio (esquema de Zuspan) es el fármaco de elección para prevenir y tratar la eclampsia; se mantiene 24 h después del nacimiento. Vigilar reflejos patelares, FR ≥ 12 rpm y diuresis ≥ 30 mL/h; con oliguria o creatinina > 1.1 mg/dL se reduce o suspende el mantenimiento y se mide magnesio sérico.")
rep(GYO, "reduce la preeclampsia pretérmino. El calcio se suma si la ingesta es baja.", "reduce la preeclampsia pretérmino (ACOG: 81 mg; FIGO/ISSHP: 150 mg; esquema a enseñar POR PRECISAR). El calcio se suma si la ingesta es baja.")
rep(GYO, "El ácido tranexámico 1 g IV dentro de las 3 h reduce la mortalidad por sangrado.",
    "El ácido tranexámico 1 g IV en 10 minutos dentro de las 3 h reduce la mortalidad por sangrado; segunda dosis de 1 g si persiste a los 30 min o reaparece en 24 h. Dosis y máximo de oxitocina en infusión según la GPC vigente (POR PRECISAR).")
rep(GYO, '"Manejo activo del tercer periodo: oxitocina 10 UI IM al nacimiento, tracción controlada del cordón y masaje uterino"',
    '"Manejo activo del tercer periodo: oxitocina 10 UI IM al nacimiento, tracción controlada del cordón y vigilancia del tono uterino"')
rep(GYO, "El manejo activo del alumbramiento, con oxitocina como uterotónico de elección, es la principal medida preventiva de hemorragia posparto.",
    "El manejo activo del alumbramiento, con oxitocina como uterotónico de elección, es la principal medida preventiva de hemorragia posparto. Tras la oxitocina, la OMS recomienda vigilar el tono y dar masaje si hay atonía (no masaje sostenido rutinario; comparar con la GPC: POR PRECISAR).")

# Pediatría
rep(PE, "Se agrega AAS a dosis moderada-alta y, al ceder la fiebre, a dosis baja (3–5 mg/kg/día) hasta descartar daño coronario.",
    "Se agrega AAS a dosis moderada (30–50 mg/kg/día) o alta (80–100 mg/kg/día) dividido en 4 dosis hasta 48–72 h sin fiebre, y después a dosis baja (3–5 mg/kg/día; máximo POR PRECISAR) hasta descartar daño coronario.")
rep(PE, "(Volumen según GPC mexicana; la OMS propone 75 mL/kg — verificar con el médico la cifra a enseñar: POR PRECISAR.)",
    "(Volumen según NOM-031-SSA2-1999; la OMS propone 75 mL/kg — numeral y cifra a enseñar POR PRECISAR.)")

# Cirugía · ATLS 11.ª (2025)
rep(CX, '"gpc_ref": "ATLS 10.ª edición (American College of Surgeons, 2018) · GPC de atención inicial del trauma torácico (POR PRECISAR)"',
    '"gpc_ref": "ATLS 11.ª edición (American College of Surgeons, 2025; cotejar sitio de punción con el compendio oficial: POR PRECISAR) · GPC de atención inicial del trauma torácico (POR PRECISAR)"')
rep(CX, "El ATLS 10.ª edición recomienda en adultos el 4.º–5.º espacio intercostal por delante de la línea axilar media (en niños, 2.º espacio en la línea medioclavicular).",
    "El ATLS (10.ª y 11.ª ed.) recomienda en adultos el 4.º–5.º espacio intercostal por delante de la línea axilar media (en niños, 2.º espacio en la línea medioclavicular).")
rep(CX, '"gpc_ref": "ATLS 10.ª edición (2018) · GPC IMSS: Manejo del paciente gran quemado (año POR PRECISAR)"',
    '"gpc_ref": "ATLS 11.ª edición (2025; esquema de líquidos POR PRECISAR) · ABA · GPC IMSS: Manejo del paciente gran quemado (año POR PRECISAR)"')
rep(CX, "El ATLS 10.ª edición sugiere iniciar con 2 mL/kg/% SCQ en adultos con quemadura térmica y titular por diuresis; ambos esquemas se ajustan según la respuesta.",
    "El ATLS sugiere iniciar con 2 mL/kg/% SCQ en adultos con quemadura térmica (3 mL en niños, 4 mL en eléctrica) y titular por diuresis; ambos esquemas se ajustan según la respuesta.")
rep(CX, "escala de Alvarado alta (≈ 9)", "escala de Alvarado de 10")
rep(CX, '"Reanimación agresiva de 20 mL/kg/h por 24 horas"', '"Reanimación agresiva: bolo de 20 mL/kg y luego 3 mL/kg/h"')

# Perlas
rep(SR, '"r": "4 mL × kg × % SCQ en 24 h (mitad en las primeras 8 h desde la quemadura). Diuresis 0.5 mL/kg/h (niño < 30 kg: 1 mL/kg/h).", "ref": "ATLS 10.ª ed."',
    '"r": "Parkland clásica: 4 mL × kg × % SCQ en 24 h (mitad en las primeras 8 h desde la quemadura). ATLS: inicio con 2 mL/kg/% SCQ en adulto, 3 mL en niños, 4 mL en eléctrica. Diuresis 0.5 mL/kg/h (niño < 30 kg: 1 mL/kg/h).", "ref": "ATLS 11.ª ed. (2025; POR PRECISAR) · Parkland"')
rep(SR, '"ref": "ATLS 10.ª ed." }', '"ref": "ATLS 11.ª ed. (2025)" }', 2)
rep(SR, '"r": "Evitar después de la semana 30 (cierre prematuro del conducto arterioso) y desde la semana 20 si es prolongado (oligohidramnios)."',
    '"r": "Evitar desde la semana 20 (oligohidramnios); si son indispensables entre las 20 y 30, la menor dosis y el menor tiempo. Contraindicados después de la 30 (cierre del conducto arterioso). No aplica al AAS a dosis baja para prevenir preeclampsia."')
rep(SR, "< 11 embarazadas (a nivel del mar).", "< 11 en el 1.er y 3.er trimestre del embarazo y < 10.5 en el 2.º (a nivel del mar).")
rep(SR, "Tdpa entre las semanas 20 y 32 en cada embarazo; influenza estacional en cualquier trimestre.",
    "Tdpa en cada embarazo a partir de la semana 20 (ventana exacta POR PRECISAR); influenza estacional en cualquier trimestre; COVID-19 según el lineamiento vigente.")
rep(SR, "e influenza anual; Td de refuerzo cada 10 años.", "e influenza anual; Td de refuerzo cada 10 años; COVID-19 según el lineamiento vigente (POR PRECISAR).")
rep(SR, "Se prefiere heparina de bajo peso molecular.", "Se prefiere heparina de bajo peso molecular. Excepción: prótesis valvular mecánica (decide cardiología).")

# Inglés médico
rep(EN, "Si recibió amoxicilina en los últimos 30 días o hay conjuntivitis purulenta, se usa amoxicilina-clavulanato.",
    "Duración: 10 días en < 2 años, 7 días de 2 a 5 años (este caso), 5–7 días en ≥ 6 años. Si recibió amoxicilina en los últimos 30 días o hay conjuntivitis purulenta, se usa amoxicilina-clavulanato.")
rep(EN, "TMP-SMX en el primer trimestre y cerca del término; nitrofurantoína cerca del término.", "TMP-SMX en el primer trimestre y cerca del término; nitrofurantoína en el 1.er trimestre si hay alternativa y cerca del término.")
rep(EN, "la tomografía es más sensible si la radiografía es negativa y hay sospecha.", "la tomografía es más sensible (WSES 2020: estudio de elección si está disponible).")
print("Parche de auditoría aplicado.")
