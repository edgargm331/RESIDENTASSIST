# -*- coding: utf-8 -*-
"""Quita del banco base de ENARM las notas internas que veía el público en «Las 5 de hoy» y en ENARM Assist
(«fila 67», «DECISIONES-MEDICO fila 68», «implementada en MI Assist»). Solo texto: ninguna dosis, criterio, opción ni
respuesta cambia. Cada reemplazo debe aparecer exactamente una vez.   python herramientas/parches/patch_banco_notas_internas.py"""
import io, json, os
D = os.path.join(os.environ.get("RA_ROOT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")), "apps", "enarm", "data")
CAMBIOS = {
    "mi-alto-rendimiento.json": [
        ("la guía europea ESE 2014 (implementada en MI Assist, fila 69) indica", "la guía europea ESE 2014 indica"),
        ("según ficha técnica y consenso (DECISIONES-MEDICO filas 17 y 29)?", "según ficha técnica y consenso?"),
        ("Conforme a los candados de seguridad renal en MG/MI Assist (filas 17 y 29): con TFGe", "Con TFGe"),
        ("(NOM-025 / candado Psiq Assist)?", "(NOM-025)?"),
        ("AGS Beers Criteria (2023) · DECISIONES-MEDICO fila 71", "AGS Beers Criteria (2023)"),
        ("(Beers 2023 / Geri Assist)?", "(Beers 2023)?"),
        ("ACR Giant Cell Arteritis Guideline (2021) · DECISIONES-MEDICO fila 35", "ACR Giant Cell Arteritis Guideline (2021)"),
        ("para prevenir ceguera permanente (DECISIONES-MEDICO fila 35)?", "para prevenir ceguera permanente?"),
        ("Regla de oro clínica (fila 35; EULAR/ACR)", "Regla de oro clínica (EULAR/ACR)")],
    "pedi-alto-rendimiento.json": [
        ("(criterio bloqueado para receta oral en Pedi Assist, fila 67; AAP 2011/2016)", "(AAP 2011/2016)"),
        ("la guía WAO 2020 (homologada en Urgencias, Dermatología y Pediatría de Resident Assist, fila 14), la dosis", "la guía WAO 2020, la dosis"),
        ("la guía AAP 2022 (fila 67) exige", "la guía AAP 2022 exige"),
        ("(GINA 2025, fila 67)", "(GINA 2025)"),
        ("Conforme al esquema GINA adoptado en Pedi Assist (fila 67): prednisolona", "Conforme al esquema GINA: prednisolona"),
        ("Guidelines: DKA (2022) · DECISIONES-MEDICO filas 36–37", "Guidelines: DKA (2022)"),
        ("(ISPAD / MI & Urg Assist filas 36–37)?", "(ISPAD)?"),
        ("Candado crítico en MI, Urg y ENARM (filas 36 y 37; ISPAD 2022): iniciar", "Regla de seguridad (ISPAD 2022): iniciar"),
        ("Acetaminophen Toxicity Guidelines · DECISIONES-MEDICO fila 26", "Acetaminophen Toxicity Guidelines"),
        ("de paracetamol en niños (DECISIONES-MEDICO fila 26)?", "de paracetamol en niños?"),
        ("Conforme a Pedi Assist y DECISIONES-MEDICO fila 26: la dosis", "La dosis")],
    "gyo-alto-rendimiento.json": [
        ("OMS/FIGO/ICM 2025 (adoptada en GyO Assist v1.16, fila 76) redefine", "OMS/FIGO/ICM 2025 redefine"),
        ("(OMS 2012/2023, FIGO 2022, fila 51)", "(OMS 2012/2023, FIGO 2022)"),
        ("Según ACOG PB 193 (2018, fila 68)", "Según ACOG PB 193 (2018)"),
        ("ACOG CO 797, fila 68)", "ACOG CO 797)"),
        ("según ACOG CO 767 (fila 68)?", "según ACOG CO 767?"),
        ("(2019, integrado en GyO Assist v1.15, fila 68)", "(2019)"),
        ("Sepsis During Pregnancy (2019) · DECISIONES-MEDICO fila 68", "Sepsis During Pregnancy (2019)"),
        ("(SMFM Consult 47, 2019; GyO Assist fila 68)?", "(SMFM Consult 47, 2019)?"),
        ("Conforme a SMFM Consult #47 (2019) y GyO Assist fila 68: la gestante", "Conforme a SMFM Consult #47 (2019): la gestante")],
    "cx-alto-rendimiento.json": [
        ("signos vitales de ATLS y el criterio clínico aprobado (fila 1), ¿cómo", "signos vitales de ATLS, ¿cómo"),
        ("(Crit Care 2013) y la decisión en Cx Assist (fila 1), un índice", "(Crit Care 2013), un índice"),
        ("el ensayo MINT (2023, fila 69)", "el ensayo MINT (2023)")],
    "ingles-medico.json": [
        ("(decisión clínica de Resident Assist, fila 23; evita reducir", "(evita reducir"),
        ("ACOG PB 222 (2020) y la regla en GyO Assist v1.13 (fila 52), la dosis", "ACOG PB 222 (2020), la dosis"),
        ("Red Book 2024 (implementado en Pedi Assist v1.17, fila 67) indica", "Red Book 2024 indica"),
        ("(Red Book 2024, fila 67)", "(Red Book 2024)"),
        ("Tokio TG18 (implementada en Cx Assist), el grado", "Tokio TG18, el grado")]}


def huesos(j):
    """Lo que no puede cambiar: ids, respuestas, opciones, viñetas, estado y todos los números del texto."""
    return [(c["id"], c["vineta"], [(r["correcta"], r["opciones"]) for r in c["reactivos"]]) for c in j["casos_seriados"]], j["estado"]


total = 0
for f, pares in CAMBIOS.items():
    ruta = os.path.join(D, f); s = io.open(ruta, encoding="utf-8", newline="").read(); antes = huesos(json.loads(s))
    for a, b in pares:
        assert s.count(a) == 1, (f, s.count(a), a); s = s.replace(a, b); total += 1
    assert huesos(json.loads(s)) == antes, f; io.open(ruta, "w", encoding="utf-8", newline="").write(s)
print(total, "textos corregidos")
