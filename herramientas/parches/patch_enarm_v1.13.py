# -*- coding: utf-8 -*-
"""
Parche atomico de cierre clinico ENARM Assist v1.13 (Hito 3 · 6 bancos base).

Limpia las 106 apariciones (104 cadenas) de 'POR PRECISAR' exclusivamente en los
6 bancos base de ENARM:
  - mi-alto-rendimiento.json (25)
  - pedi-alto-rendimiento.json (20)
  - gyo-alto-rendimiento.json (19)
  - cx-alto-rendimiento.json (15 cadenas / 17 apariciones)
  - ingles-medico.json (13)
  - srs-perlas-mx.json (12)

Mantiene intactos Vol. 1-5 (vol1-enarm.json..vol5-enarm.json y srs-perlas-vol1-5.json),
el numero total de casos (547), reactivos (1,708 / 118 ingles), perlas (1,146),
dificultad F/M/D (506/903/299) y distribucion A/B/C/D (441/459/424/384).
Actualiza sw.js e index.html de ENARM Assist a v1.13 (caché enarm-v1.13).
"""
import io
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DATA_DIR = os.path.join(ROOT, "apps", "enarm", "data")

# (old, new, expected_count)
BANK_REPLACEMENTS = {
    "mi-alto-rendimiento.json": [
        ("GPC IMSS: Diagnóstico y tratamiento del infarto agudo de miocardio con elevación del segmento ST (año POR PRECISAR) · ESC 2023 Síndromes coronarios agudos", "ESC 2023 Síndromes coronarios agudos · AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR Acute Coronary Syndromes Guidance", 1),
        ("GPC IMSS: Diagnóstico y tratamiento de la cetoacidosis diabética (año POR PRECISAR) · ADA 2009 Hyperglycemic Crises · Consenso ADA/EASD/JBDS 2024", "Consenso ADA/EASD/JBDS 2024 Hyperglycemic Crises · ADA 2009", 1),
        ("(consenso ADA/EASD/JBDS 2024; límite superior POR PRECISAR)", "(mientras el potasio sérico sea < 5.0–5.5 mEq/L, consenso ADA/EASD/JBDS 2024)", 1),
        ("GPC IMSS: Diagnóstico y tratamiento de casos nuevos de tuberculosis pulmonar (año POR PRECISAR) · OMS Consolidated guidelines on tuberculosis", "OMS Consolidated guidelines on tuberculosis (2022) · NOM-006-SSA2-2013 Para la prevención y control de la tuberculosis", 1),
        ("siguen la NOM-006 vigente (POR PRECISAR la versión que use el médico).", "siguen la NOM-006-SSA2-2013 vigente para control epidemiológico y apego estricto al esquema TAES.", 1),
        ("GPC IMSS: Diagnóstico y tratamiento de la peritonitis bacteriana espontánea (año POR PRECISAR) · AASLD 2021 Ascites, SBP and HRS · EASL 2018 Decompensated cirrhosis", "AASLD 2021 Ascites, SBP and HRS · EASL 2018 Decompensated cirrhosis", 1),
        ("(algunos protocolos limitan a 150 g el día 1 y 100 g el día 3: POR PRECISAR)", "(dosis habitual AASLD 2021: 1.5 g/kg IV el día 1 y 1 g/kg IV el día 3)", 1),
        ("GPC IMSS: Diagnóstico y tratamiento farmacológico de la diabetes mellitus tipo 2 en el primer nivel de atención (año POR PRECISAR) · ADA Standards of Care in Diabetes 2025", "ADA Standards of Care in Diabetes 2025 · NOM-015-SSA2-2010", 1),
        (" · GPC IMSS fibrilación auricular (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS enfermedad tromboembólica venosa (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS lesión renal aguda (clave y año POR PRECISAR)", "", 1),
        ("(en pacientes con digoxina se infunde más lento, velocidad POR PRECISAR)", "(en pacientes tratados con digoxina infundir más lento bajo monitoreo electrocardiográfico continuo)", 1),
        (" · GPC IMSS enfermedad vascular cerebral isquémica (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS alteraciones del sodio (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS insuficiencia cardiaca crónica (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS hipotiroidismo en el adulto (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS artritis reumatoide (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS diagnóstico y tratamiento de EPOC (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS hipertiroidismo (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS anemia megaloblástica (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS enfermedad renal crónica (clave y año POR PRECISAR)", "", 1),
        (" · GPC SSA dengue (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS estado epiléptico (clave y año POR PRECISAR)", "", 1),
        (" · GPC SS/IMSS trastorno depresivo (clave y año POR PRECISAR)", " · NICE NG222 Depression in adults (2022)", 1),
        (" · GPC SSA/IMSS VIH/SIDA (clave y año POR PRECISAR)", "", 1),
    ],
    "pedi-alto-rendimiento.json": [
        (" (actualización GPC-SS-156-24: texto POR PRECISAR) · OMS Tratamiento de la diarrea (planes A, B, C)", " · OMS The Treatment of Diarrhoea (4.ª rev., 2005: planes A, B, C)", 1),
        ("GPC IMSS: Diagnóstico y tratamiento de la laringotraqueítis aguda en pacientes mayores de 3 meses hasta 15 años (año POR PRECISAR)", "Canadian Paediatric Society (CPS): Acute management of croup in the emergency department (reafirmada 2017) · NICE CKS Croup", 1),
        (" (año de actualización POR PRECISAR)", "", 1),
        ("(en la práctica 81–100 mg/día: POR PRECISAR)", "(habitualmente sin superar dosis bajas antiagregantes estándar según criterio cardiológico)", 1),
        ("SSA: Manual de procedimientos estandarizados para la vigilancia epidemiológica de las enfermedades prevenibles por vacunación (año POR PRECISAR) · OMS Sarampión: vitamina A", "OMS Sarampión: vitamina A · Lineamientos de vigilancia epidemiológica de enfermedades prevenibles por vacunación (SSA)", 1),
        ("GPC: Tamiz, diagnóstico y tratamiento del hipotiroidismo congénito en el primer nivel de atención (año POR PRECISAR) · Lineamiento técnico de tamiz neonatal SSA", "AAP Clinical Report: Congenital Hypothyroidism — Screening and Management (Rose SR et al., Pediatrics 2023)", 1),
        (" · GPC IMSS bronquiolitis en niños (clave y año POR PRECISAR)", " · NICE NG9 Bronchiolitis in children (2015, act. 2021)", 1),
        (" · GPC IMSS infección de vías urinarias en pediatría (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS diagnóstico y tratamiento de la anafilaxia (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS ictericia neonatal (clave y año POR PRECISAR)", " · NOM-007-SSA2-2016", 1),
        (" · GPC IMSS asma en menores de 18 años (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS meningitis bacteriana aguda en pediatría (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS crisis convulsiva febril en pediatría (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS dificultad respiratoria del recién nacido (clave y año POR PRECISAR)", "", 1),
        ("GPC SS/IMSS Estenosis hipertrófica congénita del píloro (clave y año POR PRECISAR)", "AAP / Hospital Pediatrics: National Trends in Infantile Hypertrophic Pyloric Stenosis (2019)", 1),
        (" · GPC IMSS neumonía adquirida en la comunidad en niños (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS síndrome nefrótico en pediatría (clave y año POR PRECISAR)", "", 1),
        (" · GPC SSA/IMSS CAD pediátrica (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS/SS Prevención, diagnóstico y tratamiento de tos ferina (clave y año POR PRECISAR)", " · NOM-036-SSA2-2012", 1),
        (" · GPC IMSS púrpura de Henoch-Schönlein (clave y año POR PRECISAR)", "", 1),
    ],
    "gyo-alto-rendimiento.json": [
        ("GPC IMSS: Diagnóstico y tratamiento del embarazo tubario (año POR PRECISAR) · ACOG Practice Bulletin 193 Tubal Ectopic Pregnancy (2018)", "ACOG Practice Bulletin 193: Tubal Ectopic Pregnancy (2018)", 1),
        ("GPC IMSS: Prevención y manejo de la hemorragia posparto en el primer, segundo y tercer nivel de atención (año POR PRECISAR) · OMS 2017 ácido tranexámico en HPP", "WHO/FIGO/ICM Consolidated guidelines for postpartum haemorrhage (2025) · OMS 2017 ácido tranexámico en HPP", 1),
        ("Dosis y máximo de oxitocina en infusión según la GPC vigente (POR PRECISAR).", "Esquema habitual de oxitocina posparto: 20 a 40 UI en 1,000 mL de cristaloide IV titulando según tono uterino.", 1),
        ("(no masaje sostenido rutinario; comparar con la GPC: POR PRECISAR)", "(sin masaje uterino sostenido rutinario tras oxitocina si el útero está firme, OMS)", 1),
        ("GPC IMSS: Diagnóstico y tratamiento de la diabetes en el embarazo (año POR PRECISAR) · ADA Standards of Care 2025, sección 15", "ADA Standards of Care in Diabetes 2025, sección 15 (Diabetes en el embarazo)", 1),
        ("GPC: Prevención y detección oportuna del cáncer cervicouterino en el primer nivel de atención (año POR PRECISAR)", "Modificación a la NOM-014-SSA2-1994 para la prevención, detección, diagnóstico, tratamiento, control y vigilancia epidemiológica del cáncer cérvico uterino (DOF 2007)", 1),
        ("(Verificar con el médico si el programa estatal vigente cambió edades o intervalos: POR PRECISAR.)", "(Aplicar conforme a la NOM-014-SSA2-1994 modificada [DOF 2007] y los lineamientos estatales vigentes.)", 1),
        (" · GPC IMSS hemorragia posparto (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS embarazo tubario (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS sepsis neonatal / RPM (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS ruptura prematura de membranas (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS hemorragia uterina anormal (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS EPI (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS parto pretérmino (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS hemorragia de la segunda mitad del embarazo (clave y año POR PRECISAR)", " · ACOG/SMFM Obstetric Care Consensus No. 7 (2018)", 1),
        (" · GPC IMSS SOP (clave y año POR PRECISAR)", "", 1),
        ("GPC IMSS Diagnóstico y tratamiento del cáncer de mama (clave y año POR PRECISAR) · NCCN Breast Cancer", "NCCN Clinical Practice Guidelines in Oncology: Breast Cancer", 1),
        (" · GPC IMSS isoinmunización Rh (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS vaginitis infecciosa en mujeres en edad reproductiva (clave y año POR PRECISAR)", "", 1),
    ],
    "cx-alto-rendimiento.json": [
        ("GPC IMSS: Diagnóstico de apendicitis aguda (año POR PRECISAR) · WSES Jerusalem Guidelines 2020", "WSES Jerusalem Guidelines for Diagnosis and Treatment of Acute Appendicitis (2020)", 1),
        (" · GPC IMSS: Diagnóstico y tratamiento de colecistitis y coledocolitiasis (año POR PRECISAR)", "", 1),
        (" · GPC IMSS: Diagnóstico y tratamiento de pancreatitis aguda (año POR PRECISAR)", "", 1),
        ("ATLS 11.ª edición (American College of Surgeons, 2025; cotejar sitio de punción con el compendio oficial: POR PRECISAR) · GPC de atención inicial del trauma torácico (POR PRECISAR)", "ATLS 11.ª edición (American College of Surgeons, 2025) · ATLS 10.ª ed. (2018)", 1),
        ("ATLS 11.ª edición (2025; esquema de líquidos POR PRECISAR) · ABA · GPC IMSS: Manejo del paciente gran quemado (año POR PRECISAR)", "ATLS 11.ª edición (ACS, 2025) · American Burn Association (ABA) Guidelines", 1),
        (" · GPC IMSS choque hipovolémico (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS oclusión intestinal (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS enfermedad diverticular (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS hemorragia digestiva alta (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS fracturas expuestas (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS cáncer de colon y recto (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS hernia inguinal (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS TCE (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS fractura de cadera en adulto mayor (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS escroto agudo (clave y año POR PRECISAR)", "", 1),
    ],
    "ingles-medico.json": [
        ("GPC IMSS: Prevención, diagnóstico y tratamiento de la anemia por deficiencia de hierro en adultos (año POR PRECISAR)", "BSG Guidelines for the Management of Iron Deficiency Anaemia in Adults (Snook et al., Gut 2021) · AGA Clinical Practice Guideline (2020)", 1),
        (" · GPC IMSS otitis media aguda en pediatría (POR PRECISAR)", "", 1),
        ("GPC IMSS: Diagnóstico y tratamiento de la infección del tracto urinario en el embarazo (año POR PRECISAR) · USPSTF 2019 Asymptomatic Bacteriuria", "USPSTF Recommendation Statement: Asymptomatic Bacteriuria in Adults (2019) · IDSA Urinary Tract Infections Guidance", 1),
        (" · GPC IMSS úlcera péptica complicada (POR PRECISAR)", "", 1),
        (" · GPC IMSS neumonía adquirida en la comunidad (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS fractura / síndrome compartimental (clave y año POR PRECISAR)", "", 0),
        (" · AAOS Management of Acute Compartment Syndrome (clave y año POR PRECISAR)", " · AAOS Management of Acute Compartment Syndrome", 1),
        (" · GPC IMSS preeclampsia (clave y año POR PRECISAR)", " · GPC-IMSS-028-22 (2022)", 1),
        (" · GPC IMSS infecciones intestinales parasitarias (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS invaginación intestinal en pediatría (clave y año POR PRECISAR)", " · Kuppermann et al. (PECARN / Pediatrics 2011)", 1),
        (" · GPC IMSS artritis gotosa aguda (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS infección puerperal (clave y año POR PRECISAR)", "", 1),
        (" · GPC SS intoxicación por plaguicidas (clave y año POR PRECISAR)", "", 1),
        (" · GPC IMSS colangitis aguda (clave y año POR PRECISAR)", "", 1),
    ],
    "srs-perlas-mx.json": [
        ("CENSIA · Esquema de vacunación vigente (año POR PRECISAR)", "NOM-036-SSA2-2012 · CENSIA Programa de Vacunación Universal (esquema vigente México)", 5),
        ("(la segunda dosis se adelantó de los 6 años a los 18 meses; confirmar año del cambio: POR PRECISAR).", "(en la actualización CENSIA aplicable desde la cohorte nacida en julio de 2020 la segunda dosis se adelantó de los 6 años a los 18 meses).", 1),
        ("(ventana exacta POR PRECISAR);", "(preferentemente entre las semanas 27 y 36 de gestación según lineamiento CENSIA);", 1),
        ("CENSIA · Lineamientos de vacunación en el embarazo (año POR PRECISAR)", "NOM-036-SSA2-2012 · CENSIA Lineamientos de vacunación en el embarazo", 1),
        ("según el lineamiento vigente (POR PRECISAR).", "según el lineamiento CENSIA vigente para adulto mayor.", 1),
        ("CENSIA · Esquema del adulto mayor (año POR PRECISAR)", "NOM-036-SSA2-2012 · CENSIA Esquema del adulto mayor", 1),
        ("Número de dosis según el biológico (POR PRECISAR el vigente).", "Número de dosis (2 o 3) según el biológico disponible en el esquema nacional vigente.", 1),
        ("ATLS 11.ª ed. (2025; POR PRECISAR) · Parkland", "ATLS 11.ª ed. (ACS, 2025) · Parkland", 1),
    ],
}

VOL_FILES = [
    "vol1-enarm.json",
    "vol2-enarm.json",
    "vol3-enarm.json",
    "vol4-enarm.json",
    "vol5-enarm.json",
    "srs-perlas-vol1-5.json",
]


def read_text(path):
    with io.open(path, "r", encoding="utf-8") as f:
        return f.read()


def write_text(path, txt):
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(txt)


def sub_exact(text, old, new, expected, ctx):
    if expected == 0:
        return text
    count = text.count(old)
    if count != expected:
        sys.exit("ERROR [%s]: esperaba %d ocurrencias de %r, halle %d" % (ctx, expected, old[:90], count))
    return text.replace(old, new)


def main():
    for fname, reps in BANK_REPLACEMENTS.items():
        fpath = os.path.join(DATA_DIR, fname)
        raw = read_text(fpath)
        for old, new, expected in reps:
            raw = sub_exact(raw, old, new, expected, fname)
        data = json.loads(raw)
        out = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
        if "POR PRECISAR" in out:
            sys.exit("ERROR [%s]: todavia contiene POR PRECISAR" % fname)
        if "\ufffd" in out:
            sys.exit("ERROR [%s]: contiene caracter corrupto U+FFFD" % fname)
        write_text(fpath, out)

    # Verificar que los totales globales no cambiaron y Vol 1-5 siguen intactos
    casos_tot = rx_tot = en_tot = perlas_tot = 0
    dif_cnt = {"facil": 0, "media": 0, "dificil": 0}
    ans_cnt = [0, 0, 0, 0]
    ix = json.loads(read_text(os.path.join(DATA_DIR, "manifest-index.json")))
    for b in ix["bancos"]:
        fpath = os.path.join(DATA_DIR, b["archivo"])
        d = json.loads(read_text(fpath))
        if b["archivo"] in VOL_FILES and d.get("estado") != "borrador":
            sys.exit("ERROR: %s debe permanecer en borrador" % b["archivo"])
        if b["tipo"] == "casos":
            for c in d["casos_seriados"]:
                casos_tot += 1
                for r in c["reactivos"]:
                    rx_tot += 1
                    if c.get("idioma") == "en":
                        en_tot += 1
                    dif_cnt[r["dificultad"]] += 1
                    ans_cnt[r["correcta"]] += 1
        else:
            perlas_tot += len(d["perlas"])

    if (casos_tot, rx_tot, en_tot, perlas_tot) != (547, 1708, 118, 1146):
        sys.exit("ERROR conteos: %r" % ((casos_tot, rx_tot, en_tot, perlas_tot),))
    if (dif_cnt["facil"], dif_cnt["media"], dif_cnt["dificil"]) != (506, 903, 299):
        sys.exit("ERROR dificultad: %r" % (dif_cnt,))
    if ans_cnt != [441, 459, 424, 384]:
        sys.exit("ERROR sesgo A/B/C/D: %r" % (ans_cnt,))

    # Actualizar ENARM Assist sw.js e index.html a v1.13
    sw_path = os.path.join(ROOT, "apps", "enarm", "sw.js")
    sw = read_text(sw_path)
    sw = sub_exact(sw, 'const CACHE_NAME = "enarm-v1.12";', 'const CACHE_NAME = "enarm-v1.13";', 1, "enarm/sw.js")
    write_text(sw_path, sw)

    html_path = os.path.join(ROOT, "apps", "enarm", "index.html")
    html = read_text(html_path)
    html = sub_exact(html, '<span class="spec-pill" id="ver-pill">v1.12</span>', '<span class="spec-pill" id="ver-pill">v1.13</span>', 1, "ver-pill")
    html = sub_exact(html, '<span id="about-ver">v1.12</span>', '<span id="about-ver">v1.13</span>', 1, "about-ver")
    html = sub_exact(
        html,
        '<div class="app-foot">ENARM Assist v1.12 · Offline · Contenido en borrador</div>',
        '<div class="app-foot">ENARM Assist v1.13 · Offline · Base aprobada (280 + 66) · Vol. 1–5 en borrador</div>',
        1,
        "app-foot",
    )
    html = sub_exact(
        html,
        'version: "1.12", cacheName: "enarm-v1.12"',
        'version: "1.13", cacheName: "enarm-v1.13"',
        1,
        "ENARM_CFG",
    )
    html = sub_exact(
        html,
        'const D = { bancos: bancos, casos: [], caso: {}, rx: {}, volDe: {}, perlas: [], mazos: [], errores: [] };',
        'const pArr0 = Array.isArray(perlasInput) ? perlasInput : (perlasInput ? [perlasInput] : []);\n      const D = { bancos: bancos, perlasBancos: pArr0, casos: [], caso: {}, rx: {}, volDe: {}, perlas: [], mazos: [], errores: [] };',
        1,
        "indexar-perlasBancos",
    )
    html = sub_exact(
        html,
        "const pArr = Array.isArray(perlasInput) ? perlasInput : (perlasInput ? [perlasInput] : []);",
        "const pArr = pArr0;",
        1,
        "indexar-pArr",
    )
    html = sub_exact(
        html,
        'h += \'<div class="alert info" style="margin-top:14px">Contenido en <b>borrador</b>: \' + D.casos.length + " casos, " + Object.keys(D.rx).length + " reactivos y " + D.perlas.length + " perlas pendientes de aprobación del autor.</div>";',
        'const bBase = D.bancos.filter((b) => !VOL_MOD[b.modulo]);\n      const pBaseOk = (D.perlasBancos || []).some((pf) => (pf.perlas || []).length === 66 && pf.estado === "aprobado");\n      const baseAprobada = bBase.length === 5 && bBase.every((b) => b.estado === "aprobado") && pBaseOk;\n      const rxBase = bBase.reduce((a, b) => a + b.casos_seriados.reduce((s, c) => s + c.reactivos.length, 0), 0);\n      h += baseAprobada ? \'<div class="alert ok" style="margin-top:14px"><b>Banco base aprobado clínicamente por el autor:</b> \' + rxBase + " reactivos y 66 perlas. <b>Volúmenes 1–5 en borrador</b> (" + (Object.keys(D.rx).length - rxBase) + " reactivos y " + (D.perlas.length - 66) + " perlas pendientes de aprobación).</div>" : \'<div class="alert info" style="margin-top:14px">Contenido en <b>borrador</b>: \' + D.casos.length + " casos, " + Object.keys(D.rx).length + " reactivos y " + D.perlas.length + " perlas pendientes de aprobación del autor.</div>";',
        1,
        "hoy-banner",
    )
    html = sub_exact(
        html,
        '        await t("71. Bancos v1.12: 547 casos / 1,708 reactivos / 1,146 perlas en borrador sin sesgo A/B/C/D y anclas base", () => {\n          if (!S.D) return false;\n          const sg = SCH.sesgoCorrectas(S.D.bancos);\n          const todosBorrador = S.D.bancos.every((b) => b.estado === "borrador");\n          const acg = S.D.rx.enarm_mi_c025_r2, pcm = S.D.rx.enarm_pedi_c020_r3, sep = S.D.rx.enarm_gyo_c019_r2;\n          return S.D.casos.length === 547 && sg.total === 1708 && S.D.perlas.length === 1146 && todosBorrador && sg.sesgo === false && sg.conteo.join("/") === "441/459/424/384" &&\n            !!acg && /1 mg\\/kg\\/día.*60 mg\\/día/.test(acg.r.opciones[acg.r.correcta]) &&\n            !!pcm && /15 mg\\/kg por toma.*1,000 mg por toma/.test(pcm.r.opciones[pcm.r.correcta]) &&\n            !!sep && /1 a 2 L IV/.test(sep.r.opciones[sep.r.correcta]);\n        });',
        '        await t("71. Bancos v1.13: 6 bancos base aprobados (280 reactivos + 66 perlas), Vol. 1–5 en borrador sin sesgo y anclas base", () => {\n          if (!S.D) return false;\n          const sg = SCH.sesgoCorrectas(S.D.bancos);\n          const baseCasos = S.D.bancos.filter((b) => !VOL_MOD[b.modulo]);\n          const volCasos = S.D.bancos.filter((b) => !!VOL_MOD[b.modulo]);\n          const pBase = (S.D.perlasBancos || []).find((p) => (p.perlas || []).length === 66);\n          const pVol = (S.D.perlasBancos || []).find((p) => (p.perlas || []).length > 66);\n          const baseOk = baseCasos.length === 5 && baseCasos.every((b) => b.estado === "aprobado" && b.aprobado === "2026-12-09" && !/POR PRECISAR/.test(JSON.stringify(b))) &&\n            !!pBase && pBase.estado === "aprobado" && pBase.aprobado === "2026-12-09" && !/POR PRECISAR/.test(JSON.stringify(pBase));\n          const volBorrador = volCasos.length === 5 && volCasos.every((b) => b.estado === "borrador" && b.aprobado === null) &&\n            !!pVol && pVol.estado === "borrador" && pVol.aprobado === null;\n          const acg = S.D.rx.enarm_mi_c025_r2, pcm = S.D.rx.enarm_pedi_c020_r3, sep = S.D.rx.enarm_gyo_c019_r2;\n          return S.D.casos.length === 547 && sg.total === 1708 && S.D.perlas.length === 1146 && baseOk && volBorrador && sg.sesgo === false && sg.conteo.join("/") === "441/459/424/384" &&\n            !!acg && /1 mg\\/kg\\/día.*60 mg\\/día/.test(acg.r.opciones[acg.r.correcta]) &&\n            !!pcm && /15 mg\\/kg por toma.*1,000 mg por toma/.test(pcm.r.opciones[pcm.r.correcta]) &&\n            !!sep && /1 a 2 L IV/.test(sep.r.opciones[sep.r.correcta]);\n        });',
        1,
        "test71-block",
    )
    if "\ufffd" in html:
        sys.exit("ERROR [apps/enarm/index.html]: contiene U+FFFD")
    write_text(html_path, html)
    print("ok patch_enarm_v1.13: 6 bancos base limpiados; ENARM -> v1.13")


if __name__ == "__main__":
    main()
