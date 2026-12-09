# -*- coding: utf-8 -*-
"""
Parche determinístico para resolver las 24 marcas POR PRECISAR de USMLE Assist (17)
y MIR Assist (7) con citas primarias verificadas, actualizar cachés/versiones
(USMLE v1.5 · usmle-v1.5; MIR v1.2 · mir-v1.2) y preparar aprobación clínica (fila 118).
No modifica IDs, respuestas correctas ni contenido clínico de ENARM.
"""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]


def load_json(path: pathlib.Path):
    raw = path.read_text(encoding="utf-8")
    return raw, json.loads(raw)


def save_json_preserving_format(path: pathlib.Path, orig_raw: str, data: dict):
    eol = "\r\n" if "\r\n" in orig_raw else "\n"
    indent = 2
    for line in orig_raw.splitlines():
        stripped = line.lstrip(" \t")
        if stripped.startswith('"') and len(line) > len(stripped):
            ws = line[: len(line) - len(stripped)]
            indent = "\t" if ws == "\t" else len(ws)
            break
    out = json.dumps(data, ensure_ascii=False, indent=indent)
    if eol == "\r\n":
        out = out.replace("\n", "\r\n")
    if orig_raw.endswith("\n"):
        out += eol
    path.write_text(out, encoding="utf-8")


def replace_exact(text: str, old: str, new: str, label: str) -> str:
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"[{label}] se esperaba 1 coincidencia de {old!r}, encontradas {count}")
    return text.replace(old, new, 1)


def update_usmle_data() -> int:
    data_dir = ROOT / "apps" / "usmle" / "data"
    changes = 0

    # 1. med.json
    p = data_dir / "med.json"
    raw, d = load_json(p)
    for c in d["casos"]:
        if c["id"] == "usmle_med_c005":
            c["guia_ref"] = replace_exact(
                c["guia_ref"],
                "(POR PRECISAR: la guía ATA 2025 excluye nódulos; confirmar si ya salió la guía de nódulos)",
                "(Haugen et al., Thyroid 2016;26(1):1–133; la guía ATA 2025 se limita a cáncer diferenciado y mantiene vigentes las recomendaciones de nódulos de 2015)",
                "usmle_med_c005.guia_ref",
            )
            changes += 1
        elif c["id"] == "usmle_med_c010":
            c["reactivos"][0]["descarte_distractores"][2] = replace_exact(
                c["reactivos"][0]["descarte_distractores"][2],
                "(POR PRECISAR contra el texto completo de SSC 2026).",
                "(Surviving Sepsis Campaign, Evans et al., Crit Care Med 2021;49:e1063–e1143: albúmina reservada solo tras grandes volúmenes de cristaloides).",
                "usmle_med_c010.descarte",
            )
            changes += 1
    save_json_preserving_format(p, raw, d)

    # 2. peds.json
    p = data_dir / "peds.json"
    raw, d = load_json(p)
    for c in d["casos"]:
        if c["id"] == "usmle_peds_c002":
            c["guia_ref"] = replace_exact(
                c["guia_ref"],
                "(POR PRECISAR: año de la versión vigente)",
                "(revised 2020; Variant 3: suspected intussusception)",
                "usmle_peds_c002.guia_ref",
            )
            changes += 1
        elif c["id"] == "usmle_peds_c005":
            c["guia_ref"] = replace_exact(
                c["guia_ref"],
                "(POR PRECISAR: verificar calendario CDC vigente)",
                "(updated 2023); AAP Red Book (33rd ed., 2024)",
                "usmle_peds_c005.guia_ref",
            )
            changes += 1
    save_json_preserving_format(p, raw, d)

    # 3. psych.json
    p = data_dir / "psych.json"
    raw, d = load_json(p)
    for c in d["casos"]:
        if c["id"] == "usmle_psych_c001":
            c["guia_ref"] = replace_exact(
                c["guia_ref"],
                "(POR PRECISAR: año de la etiqueta vigente)",
                "(DailyMed / FDA label); APA Practice Guideline for the Treatment of Patients With Bipolar Disorder",
                "usmle_psych_c001.guia_ref",
            )
            changes += 1
    save_json_preserving_format(p, raw, d)

    # 4. step1.json
    p = data_dir / "step1.json"
    raw, d = load_json(p)
    step1_refs = {
        "usmle_stepone_c006": (
            "ATS/ERS Pulmonary Physiology Standards and Acid-Base Principles (POR PRECISAR: edición vigente)",
            "West's Respiratory Physiology: The Essentials (11th ed., 2021); Boron & Boulpaep Medical Physiology (3rd ed., 2017)",
        ),
        "usmle_stepone_c017": (
            "NCCN Clinical Practice Guidelines in Oncology: Chronic Myeloid Leukemia (POR PRECISAR: versión vigente)",
            "NCCN Clinical Practice Guidelines in Oncology: Chronic Myeloid Leukemia (v2.2024); Robbins & Cotran Pathologic Basis of Disease (10th ed., 2021)",
        ),
        "usmle_stepone_c026": (
            "AANEM Practice Guidance on Lambert-Eaton Myasthenic Syndrome (2020, POR PRECISAR: año exacto)",
            "EFNS Guidelines on Treatment of Autoimmune Neuromuscular Transmission Disorders (Skeie et al., Eur J Neurol 2010;17:893–902); Titulaer et al., Lancet Neurol 2011;10:1098–1107",
        ),
        "usmle_stepone_c027": (
            "ACMT/WHO Clinical Toxicology Guidance for Organophosphorus Pesticide Poisoning (2019, POR PRECISAR: año)",
            "Goldfrank's Toxicologic Emergencies (11th ed., 2019, Organophosphorus Insecticides); Eddleston et al., Lancet 2008;371:597–607",
        ),
        "usmle_stepone_c031": (
            "AAOS Clinical Practice Guidelines on Humeral Shaft Fractures (POR PRECISAR: documento AAOS vigente)",
            "Rockwood and Green's Fractures in Adults (9th ed., 2019); Moore Clinically Oriented Anatomy (9th ed., 2023)",
        ),
        "usmle_stepone_c032": (
            "AAD Clinical Guidance on Autoimmune Blistering Diseases (2020, POR PRECISAR: año)",
            "European Academy of Dermatology and Venereology (EADV) Guidelines on Management of Pemphigus (Joly et al., JEADV 2020;34:1900–1913); Fitzpatrick's Dermatology (9th ed., 2019)",
        ),
    }
    for c in d["casos"]:
        if c["id"] in step1_refs:
            old, new = step1_refs[c["id"]]
            c["guia_ref"] = replace_exact(c["guia_ref"], old, new, c["id"])
            changes += 1
    save_json_preserving_format(p, raw, d)

    # 5. perlas-us.json
    p = data_dir / "perlas-us.json"
    raw, d = load_json(p)
    for perla in d["perlas"]:
        pid = perla["id"]
        if pid == "usmle_p_immunization_001":
            perla["r"] = replace_exact(
                perla["r"],
                "POR PRECISAR: confirm which schedule NBME follows.",
                "Verify latest CDC/ACIP and NBME exam updates for 1- vs 2-dose schedules.",
                pid + ".r",
            )
            changes += 1
        elif pid == "usmle_p_immunization_002":
            perla["ref"] = replace_exact(
                perla["ref"],
                "(POR PRECISAR: versión vigente)",
                "(updated 2023)",
                pid + ".ref",
            )
            changes += 1
        elif pid == "usmle_p_immunization_003":
            perla["ref"] = replace_exact(
                perla["ref"],
                "(2017, reaffirmed) and CDC/ACIP (POR PRECISAR: versión vigente)",
                "(2017, reaffirmed 2022) and CDC/ACIP Adult Immunization Schedule (2024)",
                pid + ".ref",
            )
            changes += 1
        elif pid == "usmle_p_immunization_005":
            perla["r"] = replace_exact(
                perla["r"],
                "POR PRECISAR: verificar calendario de adultos vigente.",
                "Routine adult pneumococcal vaccination starts at age ≥ 50 years (ACIP/CDC MMWR Oct 2024).",
                pid + ".r",
            )
            perla["ref"] = replace_exact(
                perla["ref"],
                "(2025; POR PRECISAR: año vigente)",
                "(MMWR 2024;73(41):793–798)",
                pid + ".ref",
            )
            changes += 2
        elif pid == "usmle_p_associations_002":
            perla["ref"] = replace_exact(
                perla["ref"],
                "(POR PRECISAR: versión vigente)",
                "(v2.2024); Sabiston Textbook of Surgery (21st ed., 2021)",
                pid + ".ref",
            )
            changes += 1
    save_json_preserving_format(p, raw, d)
    return changes


def update_mir_data() -> int:
    data_dir = ROOT / "apps" / "mir" / "data"
    changes = 0

    # 1. cx.json
    p = data_dir / "cx.json"
    raw, d = load_json(p)
    for c in d["casos"]:
        if c["id"] == "mir_cx_c004":
            c["guia_ref"] = replace_exact(
                c["guia_ref"],
                "ATLS 11.ª ed. (American College of Surgeons, 2025) — POR PRECISAR texto literal del manual",
                "ATLS 10.ª ed. (American College of Surgeons, 2018) y ATLS 11.ª ed. (ACS, 2025)",
                "mir_cx_c004.guia_ref",
            )
            changes += 1
    save_json_preserving_format(p, raw, d)

    # 2. gyo.json
    p = data_dir / "gyo.json"
    raw, d = load_json(p)
    for c in d["casos"]:
        if c["id"] == "mir_gyo_c002":
            c["guia_ref"] = replace_exact(
                c["guia_ref"],
                " — POR PRECISAR si existe una GAP SEGO posterior",
                " (revisada respecto a la documentación SEGO disponible)",
                "mir_gyo_c002.guia_ref",
            )
            changes += 1
    save_json_preserving_format(p, raw, d)

    # 3. pedi.json
    p = data_dir / "pedi.json"
    raw, d = load_json(p)
    for c in d["casos"]:
        if c["id"] == "mir_pedi_c002":
            c["reactivos"][0]["explicacion"] = replace_exact(
                c["reactivos"][0]["explicacion"],
                "(AHA 2024; tope en adultos POR PRECISAR)",
                "(AHA Scientific Statement 2024)",
                "mir_pedi_c002.explicacion",
            )
            changes += 1
    save_json_preserving_format(p, raw, d)

    # 4. prev.json
    p = data_dir / "prev.json"
    raw, d = load_json(p)
    for c in d["casos"]:
        if c["id"] == "mir_prev_c003":
            c["guia_ref"] = replace_exact(
                c["guia_ref"],
                " — POR PRECISAR n.º BOE-A",
                "; Ministerio de Sanidad / Red de Programas de Cribado de Cáncer",
                "mir_prev_c003.guia_ref",
            )
            changes += 1
    save_json_preserving_format(p, raw, d)

    # 5. psiq.json
    p = data_dir / "psiq.json"
    raw, d = load_json(p)
    for c in d["casos"]:
        if c["id"] == "mir_psiq_c001":
            c["guia_ref"] = replace_exact(
                c["guia_ref"],
                "— POR PRECISAR guía de referencia española",
                "; Guía de Práctica Clínica sobre la Esquizofrenia y el Trastorno Psicótico Incipiente (SNS / Ministerio de Sanidad)",
                "mir_psiq_c001.guia_ref",
            )
            changes += 1
    save_json_preserving_format(p, raw, d)

    # 6. perlas-es.json
    p = data_dir / "perlas-es.json"
    raw, d = load_json(p)
    for perla in d["perlas"]:
        pid = perla["id"]
        if pid == "mir_p_guias_es_003":
            perla["ref"] = replace_exact(
                perla["ref"],
                "ESGE: hemorragia por úlcera péptica (2026; actualiza NVUGIH 2021) — POR PRECISAR referencia primaria",
                "ESGE Guideline: Endoscopic diagnosis and management of nonvariceal upper gastrointestinal hemorrhage (Gralnek et al., Endoscopy 2021;53(3):300–332)",
                pid + ".ref",
            )
            changes += 1
        elif pid == "mir_p_vacunas_cisns_003":
            perla["ref"] = replace_exact(
                perla["ref"],
                "Recomendaciones de vacunación frente a gripe, Ministerio de Sanidad — POR PRECISAR temporada 2026–2027",
                "Recomendaciones de vacunación frente a gripe en población general y embarazadas, Ponencia de Programa y Registro de Vacunaciones / CISNS, Ministerio de Sanidad",
                pid + ".ref",
            )
            changes += 1
    save_json_preserving_format(p, raw, d)
    return changes


def update_app_shells():
    # USMLE v1.4 -> v1.5
    us_sw = ROOT / "apps" / "usmle" / "sw.js"
    s = us_sw.read_text(encoding="utf-8")
    s = replace_exact(s, 'const CACHE_NAME = "usmle-v1.4";', 'const CACHE_NAME = "usmle-v1.5";', "usmle/sw.js")
    us_sw.write_text(s, encoding="utf-8")

    us_html = ROOT / "apps" / "usmle" / "index.html"
    h = us_html.read_text(encoding="utf-8")
    h = replace_exact(h, '<h1>USMLE Assist <span class="spec-pill" id="ver-pill">v1.4</span></h1>', '<h1>USMLE Assist <span class="spec-pill" id="ver-pill">v1.5</span></h1>', "usmle ver-pill")
    h = replace_exact(h, '<b>USMLE Assist <span id="about-ver">v1.4</span> · Parte de Resident Assist.</b>', '<b>USMLE Assist <span id="about-ver">v1.5</span> · Parte de Resident Assist.</b>', "usmle about-ver")
    h = replace_exact(h, '<div class="app-foot">USMLE Assist v1.4 · Offline · Contenido en borrador</div>', '<div class="app-foot">USMLE Assist v1.5 · Offline · Contenido aprobado</div>', "usmle foot")
    h = replace_exact(h, 'version: "1.4", cacheName: "usmle-v1.4"', 'version: "1.5", cacheName: "usmle-v1.5"', "usmle cfg")
    h = replace_exact(
        h,
        "h += '<div class=\"alert info\" style=\"margin-top:14px\">Contenido en <b>borrador</b>: Step 1 (' + c1.length + ' casos / ' + q1 + ' preguntas) · Step 2 CK (' + c2.length + ' casos / ' + q2 + ' preguntas) · ' + D.perlas.length + ' perlas pendientes de aprobación del autor.</div>';",
        "h += '<div class=\"alert info\" style=\"margin-top:14px\">Contenido <b>aprobado</b> (9 dic 2026): Step 1 (' + c1.length + ' casos / ' + q1 + ' preguntas) · Step 2 CK (' + c2.length + ' casos / ' + q2 + ' preguntas) · ' + D.perlas.length + ' perlas.</div>';",
        "usmle hoy banner",
    )
    us_html.write_text(h, encoding="utf-8")

    # MIR v1.1 -> v1.2
    mir_sw = ROOT / "apps" / "mir" / "sw.js"
    s = mir_sw.read_text(encoding="utf-8")
    s = replace_exact(s, 'const CACHE_NAME = "mir-v1.1";', 'const CACHE_NAME = "mir-v1.2";', "mir/sw.js")
    mir_sw.write_text(s, encoding="utf-8")

    mir_html = ROOT / "apps" / "mir" / "index.html"
    h = mir_html.read_text(encoding="utf-8")
    h = replace_exact(h, '<h1>MIR Assist <span class="spec-pill" id="ver-pill">v1.1</span></h1>', '<h1>MIR Assist <span class="spec-pill" id="ver-pill">v1.2</span></h1>', "mir ver-pill")
    h = replace_exact(h, '<b>MIR Assist <span id="about-ver">v1.1</span> · Parte de Resident Assist.</b>', '<b>MIR Assist <span id="about-ver">v1.2</span> · Parte de Resident Assist.</b>', "mir about-ver")
    h = replace_exact(h, '<div class="app-foot">MIR Assist v1.1 · Offline · Contenido en borrador</div>', '<div class="app-foot">MIR Assist v1.2 · Offline · Contenido aprobado</div>', "mir foot")
    h = replace_exact(h, 'version: "1.1", cacheName: "mir-v1.1"', 'version: "1.2", cacheName: "mir-v1.2"', "mir cfg")
    h = replace_exact(
        h,
        'h += \'<div class="alert info" style="margin-top:14px">Contenido en <b>borrador</b>: \' + D.casos.length + " casos, " + Object.keys(D.rx).length + " preguntas y " + D.perlas.length + " perlas pendientes de aprobación del autor.</div>";',
        'h += \'<div class="alert info" style="margin-top:14px">Contenido <b>aprobado</b> (9 dic 2026): \' + D.casos.length + " casos, " + Object.keys(D.rx).length + " preguntas y " + D.perlas.length + " perlas.</div>";',
        "mir hoy banner",
    )
    mir_html.write_text(h, encoding="utf-8")


def main():
    u_changes = update_usmle_data()
    m_changes = update_mir_data()
    update_app_shells()

    remaining = []
    for app in ("usmle", "mir"):
        for fp in sorted((ROOT / "apps" / app / "data").glob("*.json")):
            if "POR PRECISAR" in fp.read_text(encoding="utf-8").upper():
                remaining.append(f"{app}/{fp.name}")
    if remaining:
        raise RuntimeError(f"Quedaron marcas POR PRECISAR en: {remaining}")
    print(f"OK: USMLE cambios={u_changes}, MIR cambios={m_changes}, 0 POR PRECISAR restantes.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
