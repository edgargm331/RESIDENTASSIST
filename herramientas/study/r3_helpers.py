"""Utilidades compartidas para generadores de TyO R3 (B1-B7):
- Reutiliza write_clinical_svg y _normalize_topic de r2_helpers.
- Soporta tanto el estilo explícito (B1-B2) como el conciso (B3-B7) en card/preg/fig_png/fig_svg/guias/secciones/tabla_rapida.
- Registra los 7 bloques R3 en apps/study/galeria/tyo.json (índices 14..20) con lote tyo-r3-b{1..7}.
"""
from __future__ import annotations

import json
import pathlib
import re

from r2_helpers import (
    GALERIA,
    ROOT,
    _normalize_topic,
    write_clinical_svg,
)

__all__ = [
    "GALERIA",
    "ROOT",
    "card",
    "fig_png",
    "fig_svg",
    "preg",
    "write_clinical_svg",
    "save_r3_block",
]


def _strip_ext(archivo: str, ext: str) -> str:
    return archivo[: -len(ext)] if archivo.lower().endswith(ext) else archivo


def fig_png(archivo: str, descripcion: str, _credito: str | None = None) -> dict:
    return {"archivo": _strip_ext(archivo, ".png"), "formato": "png", "descripcion": descripcion}


def fig_svg(archivo: str, descripcion: str, _credito: str | None = None) -> dict:
    return {"archivo": _strip_ext(archivo, ".svg"), "descripcion": descripcion}


def card(*args) -> dict:
    if len(args) == 3:
        i, f, r = args
        return {"id": f"t{i}", "f": f, "r": r}
    if len(args) == 2:
        f, r = args
        return {"id": "", "f": f, "r": r}
    raise TypeError(f"card() esperaba 2 o 3 argumentos, recibió {len(args)}")


def preg(*args) -> dict:
    if len(args) == 3:
        i, pregunta, opciones = args
        return {
            "id": f"p{i}",
            "pregunta": pregunta,
            "opciones": [{"t": t, "ok": ok, "e": e} for t, ok, e in opciones],
        }
    if len(args) == 4:
        pregunta, textos, ok_idx, exp = args
        ops = []
        for idx, t in enumerate(textos):
            is_ok = idx == ok_idx
            ops.append({"t": t, "ok": is_ok, "e": exp if is_ok else f"No corresponde: {exp}"})
        return {"id": "", "pregunta": pregunta, "opciones": ops}
    raise TypeError(f"preg() esperaba 3 o 4 argumentos, recibió {len(args)}")


def _canonicalize_r3_topic(t: dict) -> None:
    res = t.get("resumen", {})
    for sec in res.get("secciones", []):
        if "h" in sec and "titulo" not in sec:
            sec["titulo"] = sec.pop("h")
        if "rotulos" in sec and "puntos" in sec:
            # Ensure rotulos matches puntos length if shorter/longer, or leave cleanly aligned
            rots = sec["rotulos"]
            pts = sec["puntos"]
            if len(rots) < len(pts):
                for j in range(len(rots), len(pts)):
                    # Derive concise label from start of bullet
                    head = pts[j].split(":")[0].strip()
                    rots.append(head[:60] if len(head) <= 60 else f"Clave clínica {j + 1}")
            elif len(rots) > len(pts):
                sec["rotulos"] = rots[: len(pts)]

    tr = res.get("tabla_rapida")
    if isinstance(tr, dict):
        if "encabezados" in tr and "columnas" not in tr:
            tr["columnas"] = tr.pop("encabezados")
        if "titulo" not in tr:
            tr["titulo"] = f"Resumen operativo: {t.get('titulo', '')}"

    new_guias = []
    for g in t.get("guias", []):
        if "nombre" in g and "url" in g:
            new_guias.append(g)
        else:
            nombre = g.get("t", "").strip()
            url = g.get("u", "").strip()
            years = re.findall(r"\b(19\d{2}|20\d{2})\b", nombre)
            anio = int(years[-1]) if years else 2024
            new_guias.append({"nombre": nombre, "anio": anio, "url": url})
    t["guias"] = new_guias

    for idx, c in enumerate(t.get("tarjetas", []), 1):
        if not c.get("id"):
            c["id"] = f"t{idx}"
    for idx, q in enumerate(t.get("preguntas", []), 1):
        if not q.get("id"):
            q["id"] = f"p{idx}"


def save_r3_block(bnum: int, lessons: list[dict]) -> pathlib.Path:
    from poster_svg import write_poster

    for t in lessons:
        _canonicalize_r3_topic(t)
        _normalize_topic(t)
        write_poster(t["slug"], t["titulo"], t["bloque"], t["numero"], t["ilustracion"], anio="R3")

    dst = GALERIA / f"tyo-r3-b{bnum}.json"
    dst.write_bytes((json.dumps(lessons, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))

    tyo_path = GALERIA / "tyo.json"
    tyo = json.loads(tyo_path.read_text(encoding="utf-8"))
    idx = 14 + (bnum - 1)  # R3 blocks are indices 14..20
    lote = f"tyo-r3-b{bnum}"
    if tyo[idx].get("lote") != lote:
        tyo[idx]["lote"] = lote
        raw = (json.dumps(tyo, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
        tmp = tyo_path.with_suffix(".json.tmp")
        tmp.write_bytes(raw)
        tmp.replace(tyo_path)

    print(f"OK: {dst.name} guardado ({len(lessons)} temas + pósteres SVG + lote en tyo.json).")
    return dst
