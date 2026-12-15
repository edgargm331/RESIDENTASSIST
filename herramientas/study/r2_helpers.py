"""Utilidades compartidas para generadores de TyO R2 (B1-B7):
- Registro limpio de bloques en tyo.json
- Generación de láminas SVG clínicas de alta legibilidad sobre fondo #0a1b24 (cuando no se dispone aún de NB3)
- Helpers compactos para tarjetas, preguntas y figuras.
"""
from __future__ import annotations

import html
import json
import pathlib
import textwrap

ROOT = pathlib.Path(__file__).resolve().parents[2]
GALERIA = ROOT / "apps" / "study" / "galeria"


def fig_png(archivo: str, descripcion: str) -> dict:
    return {"archivo": archivo, "formato": "png", "descripcion": descripcion}


def fig_svg(archivo: str, descripcion: str) -> dict:
    return {"archivo": archivo, "descripcion": descripcion}


def card(i: int, f: str, r: str) -> dict:
    return {"id": f"t{i}", "f": f, "r": r}


def preg(i: int, pregunta: str, opciones: list[tuple[str, bool, str]]) -> dict:
    return {
        "id": f"p{i}",
        "pregunta": pregunta,
        "opciones": [{"t": t, "ok": ok, "e": e} for t, ok, e in opciones],
    }


def write_clinical_svg(
    archivo: str,
    titulo: str,
    subtitulo: str,
    tarjetas: list[tuple[str, str, str]],
    nota: str = "",
) -> pathlib.Path:
    """Crea una lámina didáctica clínica SVG (840x540) sobre fondo #0a1b24 con
    tarjetas estructuradas que clase3/build_bloque además puede resaltar por paso.
    tarjetas: lista de 3 o 4 tuplas (etiqueta, titulo_bloque, detalle)
    """
    n = len(tarjetas)
    top0 = 112
    usable = 356 if nota else 390
    gap = 14
    bh = (usable - gap * (n - 1)) / n
    palette = ["#6cd0b2", "#f5ce87", "#88c6ff", "#f39c88"]

    blocks_svg = []
    for idx, (tag, head, detail) in enumerate(tarjetas):
        y = top0 + idx * (bh + gap)
        col = palette[idx % len(palette)]
        d_lines = textwrap.wrap(detail, width=78)[:2]
        d_svg = "".join(
            f'<text x="52" y="{y + 52 + li * 20:.1f}" font-family="Arial,sans-serif" font-size="15.5" fill="#d5e7ef">{html.escape(dl)}</text>'
            for li, dl in enumerate(d_lines)
        )
        blocks_svg.append(
            f'  <rect x="28" y="{y:.1f}" width="784" height="{bh:.1f}" rx="14" fill="#112a36" stroke="#2c5360" stroke-width="1.6"/>\n'
            f'  <rect x="28" y="{y:.1f}" width="7" height="{bh:.1f}" rx="3.5" fill="{col}"/>\n'
            f'  <text x="52" y="{y + 26:.1f}" font-family="Arial,sans-serif" font-size="13.5" font-weight="700" letter-spacing="1.2" fill="{col}">{html.escape(tag.upper())}</text>\n'
            f'  <text x="235" y="{y + 27:.1f}" font-family="Georgia,serif" font-size="19" font-weight="700" fill="#fffff4">{html.escape(head)}</text>\n'
            f'  {d_svg}'
        )

    nota_svg = (
        f'  <text x="420" y="512" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#9bc0cb">{html.escape(nota)}</text>\n'
        if nota
        else ""
    )
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 540" role="img">\n'
        f'  <title>{html.escape(titulo)}</title>\n'
        '  <rect width="840" height="540" fill="#0a1b24"/>\n'
        '  <rect x="16" y="16" width="808" height="508" rx="18" fill="none" stroke="#244856" stroke-width="1.5"/>\n'
        f'  <text x="36" y="54" font-family="Georgia,serif" font-size="25" font-weight="700" fill="#fffff4">{html.escape(titulo)}</text>\n'
        f'  <text x="36" y="82" font-family="Arial,sans-serif" font-size="15.5" fill="#82dac3">{html.escape(subtitulo)}</text>\n'
        '  <line x1="28" y1="96" x2="812" y2="96" stroke="#294e5b" stroke-width="1.5"/>\n'
        + "\n".join(blocks_svg)
        + "\n"
        + nota_svg
        + "</svg>\n"
    )
    dst = GALERIA / f"{archivo}.svg"
    dst.write_text(svg, encoding="utf-8")
    return dst


def _normalize_caso(caso: dict) -> dict:
    """Normaliza un caso clínico al esquema canónico {titulo, inicio, nodos: {id: ...}}."""
    nodos = caso.get("nodos")
    if isinstance(nodos, list):
        intro = (caso.get("intro") or "").strip()
        ndict = {}
        first_id = None
        for idx, item in enumerate(nodos):
            nid = item["id"]
            if idx == 0:
                first_id = nid
            texto = item["texto"]
            if idx == 0 and intro and not texto.startswith(intro):
                texto = f"{intro} {texto}"
            ops = item.get("opciones") or []
            if not ops:
                ndict[nid] = {"fin": True, "texto": texto}
            else:
                norm_ops = []
                for o in ops:
                    norm_ops.append({
                        "t": o["t"],
                        "fb": o["fb"],
                        "ir": o.get("ir", o.get("next")),
                        "ok": bool(o.get("ok")),
                    })
                ndict[nid] = {"texto": texto, "opciones": norm_ops}
        return {"titulo": caso["titulo"], "inicio": caso.get("inicio") or first_id, "nodos": ndict}
    return caso


def _normalize_topic(t: dict) -> dict:
    """Normaliza un tema R2 al esquema canónico completo exigido por index.html, motor_voz y pruebas."""
    if "caso" in t:
        t["caso"] = _normalize_caso(t["caso"])
    res = t.get("resumen") or {}
    # Hoist guias from resumen -> top level & normalize keys (nombre, anio, url)
    raw_guias = t.get("guias") or res.pop("guias", None) or []
    norm_guias = []
    for g in raw_guias:
        norm_guias.append({
            "nombre": g.get("nombre") or g.get("texto") or "Guía clínica",
            "anio": int(g.get("anio") or 2024),
            "url": g["url"],
        })
    t["guias"] = norm_guias
    # Ensure resumen.intro and resumen.perlas
    if not res.get("intro") and res.get("objetivo"):
        res["intro"] = res.pop("objetivo")
    elif "objetivo" in res:
        res.pop("objetivo", None)
    if not res.get("perlas"):
        cards = t.get("tarjetas") or []
        res["perlas"] = [f"{c['f']} {c['r']}" for c in cards[:4]]
    t["resumen"] = res
    t.setdefault("minutos", 18)
    if not t.get("preguntaInicial"):
        p0 = (t.get("preguntas") or [{}])[0]
        t["preguntaInicial"] = p0.get("pregunta") or f"¿Qué decisiones clínicas y quirúrgicas definen el manejo de {t['titulo']}?"
    t.setdefault("video", {"archivo": t["slug"], "duracion": 960})
    return t


def save_r2_block(bnum: int, lessons: list[dict]) -> pathlib.Path:
    from poster_svg import write_poster

    for t in lessons:
        _normalize_topic(t)
        write_poster(t["slug"], t["titulo"], t["bloque"], t["numero"], t["ilustracion"], anio="R2")

    dst = GALERIA / f"tyo-r2-b{bnum}.json"
    dst.write_bytes((json.dumps(lessons, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))

    tyo_path = GALERIA / "tyo.json"
    tyo = json.loads(tyo_path.read_text(encoding="utf-8"))
    idx = 7 + (bnum - 1)  # R2 blocks are indices 7..13
    lote = f"tyo-r2-b{bnum}"
    if tyo[idx].get("lote") != lote:
        tyo[idx]["lote"] = lote
        raw = (json.dumps(tyo, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
        tmp = tyo_path.with_suffix(".json.tmp")
        tmp.write_bytes(raw)
        tmp.replace(tyo_path)

    print(f"OK: {dst.name} guardado ({len(lessons)} temas + pósteres SVG + lote en tyo.json).")
    return dst
