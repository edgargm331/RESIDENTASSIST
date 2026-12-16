# -*- coding: utf-8 -*-
"""Pipeline determinístico local (0 tokens) para el Atlas Anatómico Nano Banana 3 de TyO Assist (v81).

Lee `herramientas/tyo/atlas_nb3_spec.json` (24 clasificaciones, 95 subtipos + 4 paneles de referencia
neurovascular + 24 placas comparativas completas = 123 láminas WebP en `apps/tyo/atlas/`).

Comandos:
  python herramientas/tyo/build_atlas_nb3.py --check-spec
  python herramientas/tyo/build_atlas_nb3.py --status
  python herramientas/tyo/build_atlas_nb3.py --print-prompts --batch 1
  python herramientas/tyo/build_atlas_nb3.py --crop [--ids garden neer] [--src-dir DIR]
  python herramientas/tyo/build_atlas_nb3.py --verify
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parents[2]
SPEC_PATH = pathlib.Path(__file__).resolve().parent / "atlas_nb3_spec.json"
TYO_HTML = ROOT / "apps" / "tyo" / "index.html"
BG_RGB = (13, 20, 24)  # #0d1418 clinical obsidian-slate


def load_spec() -> dict[str, Any]:
    return json.loads(SPEC_PATH.read_text(encoding="utf-8"))


def extract_tyo_catalog() -> list[dict[str, Any]]:
    html = TYO_HTML.read_text(encoding="utf-8")
    m = re.search(r"const FRACTURE_CLASSIFICATIONS = (\[.*?\n      \]);", html, re.S)
    if not m:
        raise RuntimeError("No se encontró FRACTURE_CLASSIFICATIONS en apps/tyo/index.html")
    block = m.group(1)
    ids = re.findall(
        r'id:\s*"([^"]+)",\s*\n\s*name:\s*"([^"]+)",\s*\n\s*bone:\s*"([^"]+)",\s*\n\s*region:\s*"([^"]+)"',
        block,
    )
    out = []
    for cid, name, bone, region in ids:
        sub_m = re.search(r'id:\s*"' + re.escape(cid) + r'".*?subtypes:\s*\[(.*?)\]', block, re.S)
        subs = re.findall(r'code:\s*"([^"]+)".*?svgKey:\s*"([^"]+)"', sub_m.group(1)) if sub_m else []
        out.append({"id": cid, "name": name, "bone": bone, "region": region, "subtypes": subs})
    return out


def cmd_check_spec(spec: dict[str, Any]) -> int:
    tyo_cat = extract_tyo_catalog()
    tyo_by_id = {c["id"]: c for c in tyo_cat}
    spec_cls = spec["classifications"]
    errors: list[str] = []

    if len(spec_cls) != len(tyo_cat):
        errors.append(f"Conteo distinto: spec={len(spec_cls)} vs index.html={len(tyo_cat)}")

    total_panels = 0
    total_subtypes = 0
    for c in spec_cls:
        cid = c["id"]
        if cid not in tyo_by_id:
            errors.append(f"ID inexistente en index.html: {cid}")
            continue
        rows, cols = int(c["rows"]), int(c["cols"])
        panels = c["panels"]
        captions = c["subtypeCaptions"]
        if len(panels) != rows * cols:
            errors.append(f"{cid}: len(panels)={len(panels)} != {rows}x{cols}")
        if len(captions) != len(panels):
            errors.append(f"{cid}: len(subtypeCaptions)={len(captions)} != len(panels)={len(panels)}")

        expected_keys = [k for _, k in tyo_by_id[cid]["subtypes"]]
        total_subtypes += len(expected_keys)
        total_panels += len(panels)
        if panels[: len(expected_keys)] != expected_keys:
            errors.append(f"{cid}: panels {panels[:len(expected_keys)]} != svgKeys {expected_keys}")
        if len(panels) > len(expected_keys):
            extra = panels[len(expected_keys) :]
            if extra != [f"{cid}-ref"]:
                errors.append(f"{cid}: panel extra inesperado {extra}")

        anat = c.get("anatomy", {})
        for field in ("view", "boneLandmarks", "ligaments", "vessels", "nerves", "pearl"):
            if not str(anat.get(field, "")).strip():
                errors.append(f"{cid}: falta anatomy.{field}")
        if not str(c.get("prompt", "")).strip():
            errors.append(f"{cid}: falta prompt")

    if errors:
        for e in errors:
            print(f"[ERROR] {e}", file=sys.stderr)
        return 1

    expected_files = total_panels + len(spec_cls)
    print(
        f"OK: spec validado contra apps/tyo/index.html — "
        f"{len(spec_cls)} clasificaciones, {total_subtypes} subtipos, "
        f"{total_panels - total_subtypes} paneles ref., {len(spec_cls)} placas comparativas "
        f"= {expected_files} archivos WebP finales."
    )
    return 0


def find_raw_image(raw_dir: pathlib.Path, cid: str) -> pathlib.Path | None:
    for ext in (".png", ".webp", ".jpg", ".jpeg"):
        p = raw_dir / f"{cid}{ext}"
        if p.exists() and p.stat().st_size > 1024:
            return p
    return None


def expected_outputs(spec: dict[str, Any]) -> list[str]:
    ext = spec.get("format", "webp")
    names: list[str] = []
    for c in spec["classifications"]:
        names.append(f"{c['id']}-full.{ext}")
        for p in c["panels"]:
            names.append(f"{p}.{ext}")
    return names


def cmd_status(spec: dict[str, Any], raw_dir: pathlib.Path) -> int:
    out_dir = ROOT / spec["outputDir"]
    ext = spec.get("format", "webp")
    raw_ok = 0
    out_ok = 0
    out_total = 0
    missing_raw: list[str] = []

    for idx, c in enumerate(spec["classifications"], 1):
        cid = c["id"]
        raw = find_raw_image(raw_dir, cid)
        if raw:
            raw_ok += 1
        else:
            missing_raw.append(cid)
        targets = [f"{cid}-full.{ext}"] + [f"{p}.{ext}" for p in c["panels"]]
        out_total += len(targets)
        have = sum(1 for t in targets if (out_dir / t).exists() and (out_dir / t).stat().st_size > 512)
        out_ok += have
        mark = "OK" if raw and have == len(targets) else ("RAW" if raw else "--")
        print(f"  {idx:2d}. [{mark:3s}] {cid:12s} ({c['grid']})  raw={'sí' if raw else 'no':2s}  webp={have}/{len(targets)}")

    print(f"\nResumen: {raw_ok}/{len(spec['classifications'])} grids crudos en {raw_dir}")
    print(f"         {out_ok}/{out_total} láminas WebP en {out_dir}")
    if missing_raw:
        print(f"Faltan {len(missing_raw)} grids crudos: {', '.join(missing_raw)}")
    return 0


def cmd_print_prompts(spec: dict[str, Any], batch: int | None, ids: list[str] | None) -> int:
    header = spec["styleHeader"]
    raw_dir = ROOT / spec["rawDir"]
    items = spec["classifications"]
    if ids:
        id_set = set(ids)
        items = [c for c in items if c["id"] in id_set]
    elif batch is not None:
        size = 6
        start = (batch - 1) * size
        items = items[start : start + size]

    for c in items:
        dst = raw_dir / f"{c['id']}.png"
        print("=" * 72)
        print(f"ID: {c['id']} | {c['name']} | Grid: {c['grid']} | Aspect: {c['aspect']}")
        print(f"OUTPUT: {dst}")
        print("-" * 72)
        print(f"{header}\n\n{c['prompt']}\n")
    return 0


def _estimate_border_bg(im) -> tuple[int, int, int]:
    """Estima el color de fondo oscuro usando píxeles del borde del panel (solo Pillow, sin numpy)."""
    w, h = im.size
    step_x = max(1, w // 32)
    step_y = max(1, h // 32)
    samples = []
    for x in range(0, w, step_x):
        samples.append(im.getpixel((x, 0)))
        samples.append(im.getpixel((x, h - 1)))
    for y in range(0, h, step_y):
        samples.append(im.getpixel((0, y)))
        samples.append(im.getpixel((w - 1, y)))
    rs = sorted(p[0] for p in samples)
    gs = sorted(p[1] for p in samples)
    bs = sorted(p[2] for p in samples)
    mid = len(samples) // 2
    est = (rs[mid], gs[mid], bs[mid])
    return est if (sum(est) / 3.0) < 48.0 else BG_RGB


def _detect_fg_bbox(im, tol: int = 24) -> tuple[int, int, int, int]:
    """Devuelve (x0, y0, x1, y1) de los píxeles que se separan del fondo oscuro."""
    from PIL import Image, ImageChops

    ref = _estimate_border_bg(im)
    bg = Image.new("RGB", im.size, ref)
    diff = ImageChops.difference(im, bg)
    # Máximo canal de diferencia > tol
    r, g, b = diff.split()
    mx = ImageChops.lighter(ImageChops.lighter(r, g), b)
    mask = mx.point(lambda v: 255 if v > tol else 0)
    bbox = mask.getbbox()
    if not bbox:
        return 0, 0, im.width, im.height
    return bbox


def _trim_and_pad(im, pad_ratio: float = 0.045):
    w, h = im.size
    x0, y0, x1, y1 = _detect_fg_bbox(im)
    cw, ch = max(1, x1 - x0), max(1, y1 - y0)
    # No recortar si la detección fue anormalmente pequeña (<25 % del panel)
    if ch < h * 0.25 or cw < w * 0.25:
        return im
    pad_x = max(6, int(round(cw * pad_ratio)))
    pad_y = max(6, int(round(ch * pad_ratio)))
    return im.crop((max(0, x0 - pad_x), max(0, y0 - pad_y), min(w, x1 + pad_x), min(h, y1 + pad_y)))


def _save_webp(im, dst: pathlib.Path, max_width: int, quality: int, max_kb: int) -> int:
    from PIL import Image

    if im.width > max_width:
        nh = max(1, int(round(im.height * (max_width / im.width))))
        im = im.resize((max_width, nh), Image.Resampling.LANCZOS)

    dst.parent.mkdir(parents=True, exist_ok=True)
    q = quality
    while q >= 68:
        im.save(dst, format="WEBP", quality=q, method=6)
        sz = dst.stat().st_size
        if sz <= max_kb * 1024 or q == 68:
            return sz
        q -= 4
    return dst.stat().st_size


def cmd_crop(spec: dict[str, Any], raw_dir: pathlib.Path, ids: list[str] | None) -> int:
    from PIL import Image

    out_dir = ROOT / spec["outputDir"]
    out_dir.mkdir(parents=True, exist_ok=True)
    ext = spec.get("format", "webp")
    panel_w = int(spec.get("panelMaxWidth", 680))
    full_w = int(spec.get("fullMaxWidth", 1120))
    quality = int(spec.get("webpQuality", 86))

    items = spec["classifications"]
    if ids:
        id_set = set(ids)
        items = [c for c in items if c["id"] in id_set]

    processed = 0
    total_files = 0
    total_bytes = 0
    missing = []

    for c in items:
        cid = c["id"]
        src = find_raw_image(raw_dir, cid)
        if not src:
            missing.append(cid)
            continue

        im = Image.open(src).convert("RGB")
        # Recorte suave del margen exterior global antes de dividir en filas/columnas
        ox0, oy0, ox1, oy1 = _detect_fg_bbox(im, tol=22)
        w, h = im.size
        margin_x = max(4, int(round(w * 0.015)))
        margin_y = max(4, int(round(h * 0.015)))
        inner = im.crop((
            max(0, ox0 - margin_x),
            max(0, oy0 - margin_y),
            min(w, ox1 + margin_x),
            min(h, oy1 + margin_y),
        ))

        # 1. Placa comparativa completa
        full_dst = out_dir / f"{cid}-full.{ext}"
        full_sz = _save_webp(inner, full_dst, full_w, quality, max_kb=240)
        total_files += 1
        total_bytes += full_sz

        # 2. Paneles individuales por subtipo
        rows, cols = int(c["rows"]), int(c["cols"])
        iw, ih = inner.size
        pw, ph = iw / cols, ih / rows
        panel_info = []
        for idx, pname in enumerate(c["panels"]):
            r, col = divmod(idx, cols)
            x0, x1 = int(round(col * pw)), int(round((col + 1) * pw))
            y0, y1 = int(round(r * ph)), int(round((r + 1) * ph))
            cell = _trim_and_pad(inner.crop((x0, y0, x1, y1)))
            pdst = out_dir / f"{pname}.{ext}"
            psz = _save_webp(cell, pdst, panel_w, quality, max_kb=120)
            total_files += 1
            total_bytes += psz
            panel_info.append(f"{pname}({psz // 1024}KB)")

        processed += 1
        print(f"  [OK] {cid:10s} ({c['grid']}) -> full({full_sz // 1024}KB) | " + ", ".join(panel_info))

    print(
        f"\nRecortadas {processed}/{len(items)} clasificaciones -> "
        f"{total_files} archivos WebP ({total_bytes / 1024 / 1024:.2f} MB total)."
    )
    if missing:
        print(f"Pendientes sin grid crudo ({len(missing)}): {', '.join(missing)}")
    return 0 if not missing else 2


def cmd_verify(spec: dict[str, Any]) -> int:
    from PIL import Image

    out_dir = ROOT / spec["outputDir"]
    files = expected_outputs(spec)
    missing = []
    bad = []
    total_bytes = 0

    for fname in files:
        p = out_dir / fname
        if not p.exists():
            missing.append(fname)
            continue
        sz = p.stat().st_size
        total_bytes += sz
        try:
            with Image.open(p) as im:
                w, h = im.size
                if w < 220 or h < 140:
                    bad.append(f"{fname} demasiado pequeña ({w}x{h})")
                lim = 260 * 1024 if fname.endswith("-full.webp") else 140 * 1024
                if sz > lim:
                    bad.append(f"{fname} excede límite ({sz // 1024}KB > {lim // 1024}KB)")
        except Exception as exc:
            bad.append(f"{fname} inválida ({exc})")

    if missing or bad:
        if missing:
            print(f"[ERROR] Faltan {len(missing)}/{len(files)} láminas en {out_dir}: {', '.join(missing[:12])}", file=sys.stderr)
        for b in bad:
            print(f"[ERROR] {b}", file=sys.stderr)
        return 1

    print(
        f"OK: {len(files)}/{len(files)} láminas WebP verificadas en {out_dir} "
        f"({total_bytes / 1024 / 1024:.2f} MB total)."
    )
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Pipeline local NB3 para Atlas de Fracturas TyO Assist v81.")
    ap.add_argument("--check-spec", action="store_true", help="Valida atlas_nb3_spec.json contra apps/tyo/index.html")
    ap.add_argument("--status", action="store_true", help="Muestra avance de grids crudos y láminas WebP")
    ap.add_argument("--print-prompts", action="store_true", help="Imprime prompts listos para Nano Banana 3")
    ap.add_argument("--batch", type=int, choices=[1, 2, 3, 4], help="Lote de 6 clasificaciones (1..4)")
    ap.add_argument("--crop", action="store_true", help="Recorta y optimiza grids crudos a WebP en apps/tyo/atlas/")
    ap.add_argument("--verify", action="store_true", help="Verifica integridad, tamaño y cobertura total de apps/tyo/atlas/")
    ap.add_argument("--ids", nargs="*", help="Filtrar por IDs de clasificación (ej. garden neer weber)")
    ap.add_argument("--src-dir", type=pathlib.Path, help="Carpeta alterna con grids crudos")
    args = ap.parse_args()

    spec = load_spec()
    raw_dir = args.src_dir or (ROOT / spec["rawDir"])

    if args.check_spec:
        return cmd_check_spec(spec)
    if args.status:
        return cmd_status(spec, raw_dir)
    if args.print_prompts:
        return cmd_print_prompts(spec, args.batch, args.ids)
    if args.crop:
        return cmd_crop(spec, raw_dir, args.ids)
    if args.verify:
        return cmd_verify(spec)

    ap.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
