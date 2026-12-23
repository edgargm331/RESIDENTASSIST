"""Utilidades compartidas para generadores de Ginecología y Obstetricia (GyO R1-R4, B1-B7):
- Reutiliza write_clinical_svg, _normalize_topic, _canonicalize_r3_topic, card, preg, fig_png y fig_svg.
- Registra los bloques de GyO en apps/study/galeria/gyo.json con lote gyo-r{anio}-b{bnum}.
- Genera pósteres SVG con rótulo GyO · R{N} · BLOQUE {bnum}.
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
    "save_gyo_block",
]


def save_gyo_block(bnum: int, lessons: list[dict], anio: str = "R1") -> pathlib.Path:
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
            esp_label="GyO",
        )

    dst = GALERIA / f"gyo-{anio_u.lower()}-b{bnum}.json"
    dst.write_bytes((json.dumps(lessons, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))

    gyo_path = GALERIA / "gyo.json"
    gyo_blocks = json.loads(gyo_path.read_text(encoding="utf-8"))
    idx = (yr - 1) * 7 + (bnum - 1)
    lote = f"gyo-{anio_u.lower()}-b{bnum}"
    if gyo_blocks[idx].get("lote") != lote:
        gyo_blocks[idx]["lote"] = lote
        raw = (json.dumps(gyo_blocks, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
        tmp = gyo_path.with_suffix(".json.tmp")
        tmp.write_bytes(raw)
        tmp.replace(gyo_path)

    print(f"OK: {dst.name} guardado ({len(lessons)} temas + pósteres SVG + lote en gyo.json).")
    return dst
