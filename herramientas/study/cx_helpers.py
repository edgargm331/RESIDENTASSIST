"""Utilidades compartidas para generadores de Cirugía General (Cx R1-R4, B1-B7):
- Reutiliza write_clinical_svg, _normalize_topic, _canonicalize_r3_topic, card, preg, fig_png y fig_svg.
- Registra los bloques de Cx en apps/study/galeria/cx.json con lote cx-r{anio}-b{bnum}.
- Genera pósteres SVG con rótulo Cx · R{N} · BLOQUE {bnum}.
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
    "save_cx_block",
]


def save_cx_block(bnum: int, lessons: list[dict], anio: str = "R1") -> pathlib.Path:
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
            esp_label="Cx",
        )

    dst = GALERIA / f"cx-{anio_u.lower()}-b{bnum}.json"
    dst.write_bytes((json.dumps(lessons, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))

    cx_path = GALERIA / "cx.json"
    cx_blocks = json.loads(cx_path.read_text(encoding="utf-8"))
    idx = (yr - 1) * 7 + (bnum - 1)
    lote = f"cx-{anio_u.lower()}-b{bnum}"
    if cx_blocks[idx].get("lote") != lote:
        cx_blocks[idx]["lote"] = lote
        raw = (json.dumps(cx_blocks, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
        tmp = cx_path.with_suffix(".json.tmp")
        tmp.write_bytes(raw)
        tmp.replace(cx_path)

    print(f"OK: {dst.name} guardado ({len(lessons)} temas + pósteres SVG + lote en cx.json).")
    return dst
