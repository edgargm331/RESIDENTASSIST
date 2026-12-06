# ENARM v1.1 -> v1.2: Plan B (NOM-031), aspirina en Kawasaki (GPC IMSS-395-10) y AAS en preeclampsia (GPC-IMSS-028-22).
# Decisiones escritas del médico: docs/DECISIONES-MEDICO.md filas 44, 45 y 46 (6 dic 2026).
# Los tres cambios corrigen el mismo banco de reactivos; ningún cambio de esquema ni de claves.
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:70], c, n); return s.replace(a, b)
A = os.path.join(ROOT, "apps", "enarm")
# 1. Pediatría: Plan B (fila 44) y Kawasaki (fila 45)
J = os.path.join(A, "data", "pedi-alto-rendimiento.json"); j = rd(J)
j = rep(j, '"gpc_ref": "GPC IMSS: Prevención, diagnóstico y tratamiento de diarrea aguda en niños de 2 meses a 5 años en el primer y segundo nivel de atención (año POR PRECISAR) · OMS Tratamiento de la diarrea (planes A, B, C)",',
           '"gpc_ref": "GPC SSA-156-08: Prevención, diagnóstico y tratamiento de diarrea aguda en niños de 2 meses a 5 años en el primer y segundo nivel de atención (actualización GPC-SS-156-24: texto POR PRECISAR) · OMS Tratamiento de la diarrea (planes A, B, C)",')
j = rep(j, '"nom_ref": "NOM-031-SSA2-1999",', '"nom_ref": "NOM-031-SSA2-1999 (numeral 7.2.6.2.1, modificado DOF 26 sep 2006)",')
j = rep(j, '"Vida Suero Oral a 100 mL/kg en 4 horas, fraccionado cada 30 minutos (≈ 1,000 mL), y revalorar cada hora"',
           '"Vida Suero Oral a 50–100 mL/kg en 4 horas, fraccionado cada 30 minutos (500–1,000 mL), y revalorar cada hora"')
j = rep(j, '"explicacion": "El Plan B se da en la unidad de salud con suero oral (Vida Suero Oral) a 100 mL/kg en 4 horas, en tomas fraccionadas; si vomita se espera 10 minutos y se continúa más lento. Al terminar se revalora y se pasa a Plan A. (Volumen según NOM-031-SSA2-1999; la OMS propone 75 mL/kg — numeral y cifra a enseñar POR PRECISAR.)",',
           '"explicacion": "El Plan B se da en la unidad de salud con Vida Suero Oral a 50–100 mL/kg en 4 horas, en tomas fraccionadas cada 30 minutos (NOM-031-SSA2-1999, numeral 7.2.6.2.1, modificado en 2006; la OMS calcula 75 mL/kg). Si vomita, se espera 10 minutos y se sigue más despacio. Al terminar se revalora y se pasa a Plan A.",')
j = rep(j, '"gpc_ref": "AHA 2017 Diagnosis, Treatment, and Long-Term Management of Kawasaki Disease · GPC mexicana de enfermedad de Kawasaki (POR PRECISAR)",',
           '"gpc_ref": "GPC IMSS-395-10: Diagnóstico y tratamiento de la enfermedad de Kawasaki (síndrome mucocutáneo linfonodular) (año de actualización POR PRECISAR) · AHA 2024 (Jone, Circulation 2024;150:e481) · AHA 2017",')
j = rep(j, '"explicacion": "La IGIV 2 g/kg (en 10–12 h), idealmente en los primeros 10 días de fiebre, reduce los aneurismas coronarios. Se agrega AAS a dosis moderada (30–50 mg/kg/día) o alta (80–100 mg/kg/día) dividido en 4 dosis hasta 48–72 h sin fiebre, y después a dosis baja (3–5 mg/kg/día; máximo POR PRECISAR) hasta descartar daño coronario. Kawasaki es una de las pocas indicaciones de AAS en niños.",',
           '"explicacion": "La IGIV 2 g/kg en 10–12 h, idealmente en los primeros 10 días de fiebre, reduce los aneurismas coronarios. Se agrega AAS 80–100 mg/kg/día en 4 dosis hasta 48 h sin fiebre (GPC IMSS-395-10; la AHA 2024 acepta 30–50 mg/kg/día) y después 3–5 mg/kg/día en una dosis por 6–8 semanas si no hay daño coronario. Ni la GPC ni la AHA fijan un tope en mg para la dosis baja (en la práctica 81–100 mg/día: POR PRECISAR). Kawasaki es una de las pocas indicaciones de AAS en niños.",')
wr(J, j)
# 2. GyO: AAS en preeclampsia (fila 46)
G = os.path.join(A, "data", "gyo-alto-rendimiento.json"); g = rd(G)
g = rep(g, '"gpc_ref": "GPC IMSS: Prevención, diagnóstico y tratamiento de la preeclampsia en segundo y tercer nivel de atención (año POR PRECISAR) · ACOG Practice Bulletin 222 (2020)",',
           '"gpc_ref": "GPC IMSS-020-08: Prevención, diagnóstico y tratamiento de la preeclampsia en segundo y tercer nivel de atención (actualización 2017) · GPC-IMSS-028-22: Atención y cuidados multidisciplinarios en el embarazo (2022) · ACOG Practice Bulletin 222 (2020)",')
g = rep(g, '"Ácido acetilsalicílico a dosis baja (100–150 mg por la noche) iniciado entre las 12 y 16 semanas, hasta las 36 semanas"',
           '"Ácido acetilsalicílico 150 mg por la noche, desde la semana 12 (antes de la 16) hasta la 36"')
g = rep(g, '"explicacion": "En mujeres con alto riesgo (preeclampsia previa, hipertensión crónica, diabetes, enfermedad renal, autoinmune, embarazo múltiple) el AAS a dosis baja iniciado antes de la semana 16 reduce la preeclampsia pretérmino (ACOG: 81 mg; FIGO/ISSHP: 150 mg; esquema a enseñar POR PRECISAR). El calcio se suma si la ingesta es baja.",',
           '"explicacion": "En mujeres con alto riesgo de preeclampsia (preeclampsia previa, hipertensión crónica, diabetes, enfermedad renal, autoinmune, embarazo múltiple) se da AAS 150 mg/día por la noche, desde la semana 12 (antes de la 16) hasta la 36: reduce la preeclampsia pretérmino (GPC-IMSS-028-22, 2022; igual que FIGO e ISSHP). La GPC IMSS-020-08 (2017) indica 100 mg/día antes de la semana 16; ACOG y USPSTF usan 81 mg. El calcio se suma si la ingesta es baja.",')
wr(G, g)
# 3. App: prueba nueva, versión y contador
H = os.path.join(A, "index.html"); s = rd(H)
s = rep(s, "ENARM Assist v1.1", "ENARM Assist v1.2", 2)
s = rep(s, '<span class="spec-pill" id="ver-pill">v1.1</span>', '<span class="spec-pill" id="ver-pill">v1.2</span>')
s = rep(s, '<span id="about-ver">v1.1</span>', '<span id="about-ver">v1.2</span>')
s = rep(s, 'version: "1.1", cacheName: "enarm-v1.1", prefix: "ra_v1_enarm_", tests: 50,', 'version: "1.2", cacheName: "enarm-v1.2", prefix: "ra_v1_enarm_", tests: 51,')
s = rep(s, "Autodiagnóstico (50 pruebas)", "Autodiagnóstico (51 pruebas)")
s = rep(s, "Ejecutar pruebas (50)", "Ejecutar pruebas (51)")
ancla = '        await t("50. Sin diálogos nativos'
s = rep(s, ancla,
  '        await t("50. Filas 44–46: Plan B 50–100 mL/kg (NOM-031), Kawasaki AAS 80–100 → 3–5 mg/kg/día (IMSS-395-10), preeclampsia AAS 150 mg semanas 12–36 (IMSS-028-22)", () => {\n'
  '          const pb = S.D && S.D.rx.enarm_pedi_c001_r2, kw = S.D && S.D.rx.enarm_pedi_c003_r2, pe = S.D && S.D.rx.enarm_gyo_c001_r4;\n'
  '          if (!pb || !kw || !pe) return false;\n'
  '          const pbOk = /50–100 mL\\/kg/.test(pb.r.opciones[pb.r.correcta]) && /7\\.2\\.6\\.2\\.1/.test(pb.r.explicacion) && !/a 100 mL\\/kg/.test(pb.r.opciones.join(" ") + pb.r.explicacion) && pb.r.explicacion.indexOf("POR PRECISAR") === -1;\n'
  '          const kwOk = /80–100 mg\\/kg\\/día en 4 dosis hasta 48 h/.test(kw.r.explicacion) && /6–8 semanas/.test(kw.r.explicacion) && /IMSS-395-10/.test(kw.c.gpc_ref) && !/máximo POR PRECISAR/.test(kw.r.explicacion);\n'
  '          const peOk = pe.r.opciones[pe.r.correcta].indexOf("150 mg") !== -1 && /semana 12/.test(pe.r.opciones[pe.r.correcta]) && /IMSS-028-22/.test(pe.r.explicacion) && pe.r.explicacion.indexOf("POR PRECISAR") === -1;\n'
  '          return pbOk && kwOk && peOk;\n'
  '        });\n'
  '        await t("51. Sin diálogos nativos')
wr(H, s)
W = os.path.join(A, "sw.js"); w = rd(W)
w = rep(w, 'const CACHE_NAME = "enarm-v1.1";', 'const CACHE_NAME = "enarm-v1.2";')
wr(W, w)
# 4. E2E (solo las líneas de ENARM)
E2E = [("  // ENARM Assist v1.1: tarjeta en Hub, abre sin errores, autodiagnóstico 50/50, caché enarm-v1.1", "  // ENARM Assist v1.2: tarjeta en Hub, abre sin errores, autodiagnóstico 51/51, caché enarm-v1.2"),
       ("ok('ENARM v1.1 abre en apps/enarm/'", "ok('ENARM v1.2 abre en apps/enarm/'"),
       ("ok('ENARM: autodiagnóstico 50/50 + integridad', enSelf === '51/51'", "ok('ENARM: autodiagnóstico 51/51 + integridad', enSelf === '52/52'"),
       ("caches.open('enarm-v1.1')", "caches.open('enarm-v1.2')"),
       ("ok('ENARM: caché enarm-v1.1 con", "ok('ENARM: caché enarm-v1.2 con")]
E = os.path.join(ROOT, "pruebas", "e2e_ra.cjs"); e = rd(E)
for a, b in E2E:
    e = rep(e, a, b)
wr(E, e)
print("ok enarm v1.2")
