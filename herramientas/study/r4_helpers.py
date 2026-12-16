"""Utilidades compartidas para generadores de TyO R4 (B1-B7):
- Reutiliza write_clinical_svg, card, preg, fig_png, fig_svg y _canonicalize_r3_topic de r3_helpers/r2_helpers.
- Registra los 7 bloques R4 en apps/study/galeria/tyo.json (índices 21..27) con lote tyo-r4-b{1..7}.
"""
from __future__ import annotations

import json
import pathlib

from r2_helpers import GALERIA, ROOT, _normalize_topic, write_clinical_svg
from r3_helpers import _canonicalize_r3_topic, card, fig_png, fig_svg, preg

__all__ = [
    "GALERIA",
    "ROOT",
    "card",
    "fig_png",
    "fig_svg",
    "preg",
    "write_clinical_svg",
    "save_r4_block",
]


def save_r4_block(bnum: int, lessons: list[dict]) -> pathlib.Path:
    from poster_svg import write_poster

    for t in lessons:
        _canonicalize_r3_topic(t)
        _normalize_topic(t)
        write_poster(t["slug"], t["titulo"], t["bloque"], t["numero"], t["ilustracion"], anio="R4")

    dst = GALERIA / f"tyo-r4-b{bnum}.json"
    dst.write_bytes((json.dumps(lessons, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))

    tyo_path = GALERIA / "tyo.json"
    tyo = json.loads(tyo_path.read_text(encoding="utf-8"))
    idx = 21 + (bnum - 1)  # R4 blocks are indices 21..27
    lote = f"tyo-r4-b{bnum}"
    if tyo[idx].get("lote") != lote:
        tyo[idx]["lote"] = lote
        raw = (json.dumps(tyo, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
        tmp = tyo_path.with_suffix(".json.tmp")
        tmp.write_bytes(raw)
        tmp.replace(tyo_path)

    print(f"OK: {dst.name} guardado ({len(lessons)} temas + pósteres SVG + lote en tyo.json).")
    return dst
