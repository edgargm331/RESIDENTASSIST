"""Utilidades compartidas para generadores de Medicina Interna (MI R1-R4, B1-B7):
- Reutiliza write_clinical_svg, _normalize_topic, _canonicalize_r3_topic, card, preg, fig_png y fig_svg.
- Registra los bloques de MI en apps/study/galeria/mi.json con lote mi-r{anio}-b{bnum}.
- Genera pósteres SVG con rótulo MI · R{N} · BLOQUE {bnum}.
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
    "save_mi_block",
]


def save_mi_block(bnum: int, lessons: list[dict], anio: str = "R1") -> pathlib.Path:
    from poster_svg import write_poster

    anio_u = anio.upper()
    yr = int(anio_u[1])
    for t in lessons:
        _canonicalize_r3_topic(t)
        _normalize_topic(t)
        write_poster(
            t["slug"],
            t["titulo"],
            t["bloque"],
            t["numero"],
            t["ilustracion"],
            anio=anio_u,
            esp_label="MI",
        )

    dst = GALERIA / f"mi-{anio_u.lower()}-b{bnum}.json"
    dst.write_bytes((json.dumps(lessons, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))

    mi_path = GALERIA / "mi.json"
    mi_blocks = json.loads(mi_path.read_text(encoding="utf-8"))
    idx = (yr - 1) * 7 + (bnum - 1)
    lote = f"mi-{anio_u.lower()}-b{bnum}"
    if mi_blocks[idx].get("lote") != lote:
        mi_blocks[idx]["lote"] = lote
        raw = (json.dumps(mi_blocks, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
        tmp = mi_path.with_suffix(".json.tmp")
        tmp.write_bytes(raw)
        tmp.replace(mi_path)

    print(f"OK: {dst.name} guardado ({len(lessons)} temas + pósteres SVG + lote en mi.json).")
    return dst
