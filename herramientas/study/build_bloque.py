"""Orquestador determinístico de bloques TyO R1 para Resident Study.

Automatiza en local (0 tokens de LLM):
  --validate : valida esquema, palabras, preguntas, tarjetas, casos, figuras y videos
  --crop     : recorta grids Nano Banana 3 (fuentes-nb3/) a PNG optimizados (<220 KB) en apps/study/galeria/
  --audio    : sintetiza narración neuronal (es-MX-DaliaNeural + respaldo Kokoro + caché SHA-256)
  --video    : renderiza diapositivas HD (1280x720) + FFmpeg MP4 (<24 MB) + VTT + actualiza video{} en JSON
  --sync-sw  : recalcula CORE_ASSETS y HUELLAS_MULTIMEDIA (SHA-256) en apps/study/sw.js
  --package  : genera cuaderno PDF, tarjetas Anki (.txt) y paquete offline (.zip) en Downloads
  --all      : ejecuta validate -> crop -> audio -> video -> sync-sw -> package

Uso:
  python herramientas/study/build_bloque.py b1 --validate
  python herramientas/study/build_bloque.py b1 --crop
  python herramientas/study/build_bloque.py b1 --audio --video --sync-sw --slugs bases-consolidacion
  python herramientas/study/build_bloque.py b5 --all
"""
from __future__ import annotations

import argparse
import base64
import csv
import hashlib
import html
import io
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import time
import wave
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
STUDY = ROOT / "apps" / "study"
GALERIA = STUDY / "galeria"
STUDY_TOOLS = ROOT / "herramientas" / "study"
PIPELINE_DIR = STUDY_TOOLS / "pipeline"
DOWNLOADS = pathlib.Path.home() / "Downloads" / "Resident-Study-TyO-R1"
NB3_DIR = DOWNLOADS / "fuentes-nb3"
MANIFEST_NB3 = STUDY_TOOLS / "nb3_manifest.json"
TEMP_DIR = pathlib.Path(os.environ.get("TEMP", "/tmp")) / "ra-pdf_tools"
CHROME_EXE = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

for _p in (
    str(STUDY_TOOLS),
    str(PIPELINE_DIR),
    str(TEMP_DIR),
    str(TEMP_DIR / "voces" / "lib"),
    str(TEMP_DIR / "voces" / "runtime"),
):
    if _p not in sys.path:
        sys.path.insert(0, _p)


def _persist(destino: pathlib.Path, contenido: bytes) -> None:
    for intento in range(18):
        try:
            destino.write_bytes(contenido)
            return
        except OSError:
            if intento == 17:
                raise
            time.sleep(0.16)


def _bloque_num(bloque_arg: str) -> int:
    m = re.fullmatch(r"b?([1-7])", bloque_arg.strip().lower())
    if not m:
        raise SystemExit(f"Bloque inválido: {bloque_arg!r} (usa b1..b7)")
    return int(m.group(1))


def _anio_norm(anio_arg: str) -> str:
    m = re.fullmatch(r"r?([1-4])", anio_arg.strip().lower())
    if not m:
        raise SystemExit(f"Año inválido: {anio_arg!r} (usa r1..r4)")
    return f"R{m.group(1)}"


def _esp_norm(esp_arg: str) -> str:
    e = esp_arg.strip().lower()
    if not re.fullmatch(r"[a-z]{2,10}", e):
        raise SystemExit(f"Especialidad inválida: {esp_arg!r}")
    return e


_ESP_LABELS = {
    "tyo": "TyO",
    "mi": "MI",
    "cx": "Cx",
    "gyo": "GyO",
    "pedi": "Pedi",
    "urg": "Urg",
    "anest": "Anest",
    "psiq": "Psiq",
    "geri": "Geri",
    "uci": "UCI",
    "oftalmo": "Oftalmo",
    "orl": "ORL",
    "radio": "Radio",
}


def _esp_label(esp: str) -> str:
    return _ESP_LABELS.get(esp, esp.upper())


def _json_path(bnum: int, anio: str = "R1", esp: str = "tyo") -> pathlib.Path:
    return GALERIA / f"{esp}-{anio.lower()}-b{bnum}.json"


def _downloads_dir(anio: str = "R1", esp: str = "tyo") -> pathlib.Path:
    return pathlib.Path.home() / "Downloads" / f"Resident-Study-{_esp_label(esp)}-{anio}"


def _resumen_words(t: dict) -> int:
    r = t.get("resumen", {})
    parts = [r.get("intro", "")]
    for s in r.get("secciones", []):
        parts.append(s.get("titulo", ""))
        parts.extend(s.get("puntos", []))
        ex = s.get("ejercicio")
        if isinstance(ex, dict):
            parts.append(ex.get("pregunta", ""))
            parts.append(ex.get("respuesta", ""))
    parts.extend(r.get("perlas", []))
    return len(" ".join(str(x) for x in parts if x).split())


def _mp4_duration(mp4_path: pathlib.Path) -> float | None:
    buf = mp4_path.read_bytes()
    idx = buf.find(b"mvhd")
    if idx < 0 or idx + 24 > len(buf):
        return None
    ver = buf[idx + 4]
    if ver == 1:
        scale = int.from_bytes(buf[idx + 24 : idx + 28], "big")
        dur = int.from_bytes(buf[idx + 28 : idx + 36], "big")
    else:
        scale = int.from_bytes(buf[idx + 16 : idx + 20], "big")
        dur = int.from_bytes(buf[idx + 20 : idx + 24], "big")
    return dur / scale if scale else None


def cmd_validate(
    bnum: int,
    slugs: list[str] | None = None,
    strict_words: bool = False,
    anio: str = "R1",
    esp: str = "tyo",
) -> int:
    jf = _json_path(bnum, anio, esp)
    if not jf.exists():
        print(f"[ERROR] No existe {jf}")
        return 1
    bloques = json.loads((GALERIA / f"{esp}.json").read_text(encoding="utf-8"))
    anio_idx = int(anio[1]) - 1
    bmeta = bloques[anio_idx * 7 + (bnum - 1)]
    data = json.loads(jf.read_text(encoding="utf-8"))
    errors: list[str] = []
    warnings: list[str] = []

    print(f"=== VALIDACIÓN {_esp_label(esp)} {anio} B{bnum}: {bmeta['titulo']} ({len(data)} temas) ===")
    if len(data) != 5:
        errors.append(f"Se esperan 5 temas en {anio} B{bnum}, hallados {len(data)}")

    for idx, t in enumerate(data):
        slug = t.get("slug", "?")
        if slugs and slug not in slugs:
            continue
        wc = _resumen_words(t)
        expected_title = bmeta["temas"][idx].split(":")[0] if idx < len(bmeta["temas"]) else ""
        if t.get("titulo") != expected_title:
            errors.append(f"{slug}: titulo != temario ({t.get('titulo')!r} vs {expected_title!r})")
        if t.get("anio") != anio or t.get("bloque") != bnum or t.get("numero") != idx + 1:
            errors.append(f"{slug}: anio/bloque/numero inconsistente")
        if t.get("estado") != "educativo" or t.get("aprobado") is not None:
            errors.append(f"{slug}: estado/aprobado debe ser educativo/None")

        tarjetas = t.get("tarjetas", [])
        if len(tarjetas) != 12 or len({c.get("f") for c in tarjetas}) != 12:
            errors.append(f"{slug}: requiere 12 tarjetas únicas (tiene {len(tarjetas)})")

        pregs = t.get("preguntas", [])
        if len(pregs) != 8:
            errors.append(f"{slug}: requiere 8 preguntas (tiene {len(pregs)})")
        for qi, q in enumerate(pregs):
            ops = q.get("opciones", [])
            if len(ops) != 4 or sum(1 for o in ops if o.get("ok")) != 1 or len({o.get("t") for o in ops}) != 4:
                errors.append(f"{slug}: pregunta {qi+1} mal formada")

        caso = t.get("caso", {})
        nodos = caso.get("nodos", {})
        if caso.get("inicio") not in nodos:
            errors.append(f"{slug}: caso.inicio inválido")
        else:
            for nid, nd in nodos.items():
                if not nd.get("fin"):
                    ops = nd.get("opciones", [])
                    if sum(1 for o in ops if o.get("ok")) != 1:
                        errors.append(f"{slug}: caso nodo {nid} debe tener 1 ok=True")

        secs = t.get("resumen", {}).get("secciones", [])
        guion = t.get("guion")
        if guion:
            if len(guion.get("puentes", [])) != len(secs):
                errors.append(f"{slug}: guion.puentes ({len(guion.get('puentes', []))}) != secciones ({len(secs)})")
        else:
            warnings.append(f"{slug}: sin campo 'guion' didáctico separado")

        fig_count = 0
        for si, s in enumerate(secs):
            if len(s.get("rotulos", [])) != len(s.get("puntos", [])):
                errors.append(f"{slug}: S{si+1} rotulos != puntos")
            figs = []
            if s.get("figura"):
                figs.append(s["figura"])
            if s.get("vistas"):
                figs.extend(s["vistas"])
            if figs:
                fig_count += 1
            for f in figs:
                fmt = f.get("formato", "svg")
                fname = f"{f['archivo']}.{fmt}"
                if not re.fullmatch(r"[a-z0-9-]+\.(svg|png|jpg)", fname):
                    errors.append(f"{slug}: nombre de figura inválido {fname}")
                fp = GALERIA / fname
                if not fp.exists():
                    errors.append(f"{slug}: falta figura {fname}")
                elif fmt in ("png", "jpg") and fp.stat().st_size > 260_000:
                    warnings.append(f"{slug}: figura pesada {fname} ({fp.stat().st_size//1024}KB)")
        if fig_count < 3:
            errors.append(f"{slug}: requiere >=3 secciones con figura (tiene {fig_count})")

        svg_poster = GALERIA / f"{slug}.svg"
        if not svg_poster.exists():
            errors.append(f"{slug}: falta póster {slug}.svg")

        mp4 = GALERIA / f"{slug}.mp4"
        vtt = GALERIA / f"{slug}.vtt"
        vinfo = t.get("video", {})
        dur_str = "sin video"
        if mp4.exists() and vtt.exists():
            dur = _mp4_duration(mp4)
            sz_mb = mp4.stat().st_size / 1e6
            dur_str = f"v{vinfo.get('version','?')} {int(dur or 0)}s {sz_mb:.1f}MB ({vinfo.get('narracion','legacy')})"
            if dur and abs(round(dur) - vinfo.get("segundos", 0)) > 1:
                errors.append(f"{slug}: video.segundos ({vinfo.get('segundos')}) != mp4 ({round(dur)})")
            if dur and dur < 600:
                errors.append(f"{slug}: video < 600s ({dur:.1f}s)")
            if sz_mb >= 24:
                errors.append(f"{slug}: mp4 >= 24MB ({sz_mb:.2f}MB)")
        else:
            warnings.append(f"{slug}: falta mp4/vtt")

        if wc < 1700:
            msg = f"{slug}: resumen corto ({wc} palabras, objetivo >=1800)"
            (errors if strict_words else warnings).append(msg)

        print(f"  [{idx+1}] {slug}: {wc}w | {len(secs)} secs ({fig_count} figs) | {dur_str}")

    if warnings:
        print(f"Avisos ({len(warnings)}):")
        for w in warnings[:15]:
            print(f"  ! {w}")
    if errors:
        print(f"ERRORES ({len(errors)}):")
        for e in errors:
            print(f"  X {e}")
        return 1
    print("OK: esquema válido.")
    return 0


def _trim_panel(img_arr, tol: int = 18):
    """Recorta márgenes uniformes (blancos o muy oscuros) alrededor de un panel."""
    import numpy as np

    h, w, _ = img_arr.shape
    # Detecta filas/columnas con varianza muy baja en los bordes (hasta 12% del borde)
    max_y = max(4, int(h * 0.12))
    max_x = max(4, int(w * 0.12))

    def is_border_line(line):
        return float(np.std(line)) < tol

    top = 0
    while top < max_y and is_border_line(img_arr[top]):
        top += 1
    bot = h
    while bot > h - max_y and is_border_line(img_arr[bot - 1]):
        bot -= 1
    left = 0
    while left < max_x and is_border_line(img_arr[:, left]):
        left += 1
    right = w
    while right > w - max_x and is_border_line(img_arr[:, right - 1]):
        right -= 1

    # Dejar un margen respirable de 10 px alrededor de la ilustración sin cortar bordes
    pad = 10
    t0 = max(0, top - pad)
    b0 = min(h, bot + pad)
    l0 = max(0, left - pad)
    r0 = min(w, right + pad)
    if b0 - t0 > 40 and r0 - l0 > 40:
        return img_arr[t0:b0, l0:r0]
    return img_arr


def _save_optimized_png(im, dst: pathlib.Path, max_width: int = 960, max_kb: int = 210) -> int:
    from PIL import Image

    if im.width > max_width:
        nh = round(im.height * max_width / im.width)
        im = im.resize((max_width, nh), Image.Resampling.LANCZOS)

    for colors in (256, 192, 128, 96):
        q = im.convert("RGB").quantize(colors=colors, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.FLOYDSTEINBERG)
        buf = io.BytesIO()
        q.save(buf, format="PNG", optimize=True)
        raw = buf.getvalue()
        if len(raw) <= max_kb * 1024 or colors == 96:
            _persist(dst, raw)
            return len(raw)
    return dst.stat().st_size


def cmd_crop(bnum: int, anio: str = "R1", esp: str = "tyo") -> int:
    import numpy as np
    from PIL import Image

    if not MANIFEST_NB3.exists():
        print(f"[ERROR] No existe {MANIFEST_NB3}")
        return 1
    manifest = json.loads(MANIFEST_NB3.read_text(encoding="utf-8"))
    if esp == "tyo":
        bkey = f"b{bnum}" if anio == "R1" else f"{anio.lower()}-b{bnum}"
    else:
        bkey = f"{esp}-{anio.lower()}-b{bnum}"
    nb3_dir = _downloads_dir(anio, esp) / "fuentes-nb3"
    entries = manifest.get(bkey, [])
    if not entries:
        print(f"[WARN] Sin entradas para {bkey} en {MANIFEST_NB3.name}")
        return 0

    total = 0
    for item in entries:
        src = nb3_dir / item["grid"]
        if not src.exists():
            print(f"[ERROR] No existe grid {src}")
            return 1
        rows, cols = int(item["rows"]), int(item["cols"])
        panels = item["panels"]
        assert len(panels) == rows * cols, (item["grid"], len(panels), rows * cols)
        im = Image.open(src).convert("RGB")
        arr = np.asarray(im)
        H, W, _ = arr.shape
        # Respeta posibles márgenes exteriores configurables
        m_top = int(item.get("margin_top", 0))
        m_bot = int(item.get("margin_bottom", 0))
        m_left = int(item.get("margin_left", 0))
        m_right = int(item.get("margin_right", 0))
        inner = arr[m_top : H - m_bot if m_bot else H, m_left : W - m_right if m_right else W]
        ih, iw, _ = inner.shape
        ph, pw = ih // rows, iw // cols
        for idx, out_name in enumerate(panels):
            if not out_name:
                continue
            r, c = divmod(idx, cols)
            crop = inner[r * ph : (r + 1) * ph, c * pw : (c + 1) * pw]
            crop = _trim_panel(crop)
            out_im = Image.fromarray(crop)
            fname = out_name if out_name.endswith(".png") else f"{out_name}.png"
            dst = GALERIA / fname
            sz = _save_optimized_png(out_im, dst, max_width=int(item.get("max_width", 900)), max_kb=int(item.get("max_kb", 190)))
            total += 1
            print(f"  [NB3] {item['grid']}[{r},{c}] -> {fname} ({out_im.width}x{out_im.height}, {sz//1024}KB)")
    print(f"OK: {total} láminas NB3 recortadas para B{bnum}.")
    return 0


def cmd_audio(
    bnum: int,
    slugs: list[str] | None = None,
    voice: str = "es-MX-DaliaNeural",
    anio: str = "R1",
    esp: str = "tyo",
) -> int:
    import motor_voz

    motor_voz.p = GALERIA
    jf = _json_path(bnum, anio, esp)
    data = json.loads(jf.read_text(encoding="utf-8"))
    targets = [t["slug"] for t in data if not slugs or t["slug"] in slugs]
    print(f"=== AUDIO v4 ({voice}) {_esp_label(esp)} {anio} B{bnum}: {len(targets)} temas ===")
    motor_voz.voz(targets, precargar=False, voice=voice)
    return 0


_SLIDE_CSS = """<style>
*{box-sizing:border-box}body{margin:0;font-family:Arial,sans-serif;color:#f8f4e8;background:#0a1b24}
main{padding:30px 44px;height:720px;display:flex;flex-direction:column;justify-content:space-between}
header,footer{display:flex;align-items:center;justify-content:space-between;gap:20px}
header{font-size:23px;font-weight:700;height:46px}
header b{letter-spacing:2.4px;color:#82dac3;font-size:21px;white-space:nowrap}
header span{color:#f5ce87;text-align:right;font-weight:500;line-height:1.08;max-width:834px}
section{display:grid;grid-template-columns:1fr 560px;gap:26px;align-items:center;height:520px}
figure{width:100%;margin:0;position:relative;display:flex;flex-direction:column;align-items:center;justify-content:center}
figure img{width:100%;max-height:460px;object-fit:contain;display:block;border-radius:18px;border:1px solid #315361;background:#0e2531}
aside{max-width:100%;padding-right:6px}
small{color:#81e0c0;font-size:21px;font-weight:700;letter-spacing:1.6px;line-height:1.3;display:block}
h1{font:normal 46px/1.1 Georgia,serif;color:#fffff4;margin:14px 0;text-wrap:balance;overflow-wrap:anywhere}
p{font:30px/1.28 Arial,sans-serif;color:#d6e7ef;margin:8px 0 0;text-wrap:pretty}
footer{border-top:2px solid #34505b;padding-top:12px;color:#a5c5cf;font-size:20px}
footer span{white-space:nowrap}
nav{display:flex;align-items:center;height:11px;gap:6px;width:100%}
nav i{height:6px;flex:1;background:#38505a;border-radius:9px}
nav .past{background:#6cd0b2}nav .on{background:#f2c372;height:11px}
.capitulo h1,.pregunta h1{font-size:52px}
.capitulo h1{color:#ffda87}
.pregunta small,.opcion small{color:#f9c26b}
.apertura h1{font-size:41px}
.caso section,.opcion section,.respuesta section,.cierre section{grid-template-columns:1fr 520px}
.respuesta aside,.caso aside,.opcion aside{border-left:5px solid #79d0b4;padding:8px 5px 8px 24px}
.caso aside,.opcion aside{border-color:#f4cc80}
</style>"""

_LABELS = {
    "concepto": "CLAVE",
    "paso": "PASO",
    "apertura": "PREGUNTA INICIAL",
    "capitulo": "CAPÍTULO",
    "pregunta": "PIENSA ANTES DE SEGUIR",
    "respuesta": "RAZONAMIENTO",
    "caso": "CASO CLÍNICO",
    "opcion": "ELIGE UNA OPCIÓN",
    "cierre": "PARA RECORDAR",
}


def _stamp(t: float) -> str:
    m = round(t * 1000)
    return f"{m // 3600000:02d}:{m // 60000 % 60:02d}:{m // 1000 % 60:02d}.{m % 1000:03d}"


def _caption(words: list[str], a: float, b: float) -> str:
    chunks: list[str] = []
    w = list(words)
    while w:
        k = 1
        while k < len(w) and len(" ".join(w[: k + 1])) < 68:
            k += 1
        if k < len(w):
            if len(w) - k <= 2:
                k = max(1, k - 3)
            for j in range(k, max(3, int(0.6 * k)), -1):
                if w[j - 1].endswith((".", ",", "?", "!")):
                    k = j
                    break
        chunks.append(" ".join(w[:k]))
        w = w[k:]
    length = sum(len(c) for c in chunks) or 1
    pos = 0
    out = ""
    for chunk in chunks:
        first = a + (b - a) * pos / length
        pos += len(chunk)
        last = a + (b - a) * pos / length
        out += f"{_stamp(first)} --> {_stamp(last)}\n{html.escape(chunk)}\n\n"
    return out


def _compose_video(slug: str, page, audio_dir: pathlib.Path, creditos: dict) -> tuple[float, float]:
    import imageio_ffmpeg
    import motor_voz

    ff = imageio_ffmpeg.get_ffmpeg_exe()
    motor_voz.p = GALERIA
    t, data, jf = motor_voz.getlesson(slug)
    scenes = motor_voz.draft(t)

    outdir = TEMP_DIR / f"curso-{slug}"
    if outdir.exists():
        shutil.rmtree(outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    # 1. Concatenar WAV + VTT + capítulos
    vtt = "WEBVTT\n\n"
    chapters: list[dict] = []
    ch = ""
    with wave.open(str(outdir / "voz.wav"), "wb") as out:
        for j, s in enumerate(scenes):
            wpath = audio_dir / f"{s['key']}.wav"
            if not wpath.exists():
                raise FileNotFoundError(f"Falta audio {wpath} — ejecuta --audio primero")
            with wave.open(str(wpath), "rb") as w:
                if j == 0:
                    out.setparams(w.getparams())
                rate = w.getframerate()
                a = out.getnframes() / rate
                if ch != s["ch"]:
                    ch = s["ch"]
                    chapters.append({"titulo": ch, "inicio": round(a, 2)})
                s["start"] = a
                s["index"] = len(chapters)
                out.writeframes(w.readframes(w.getnframes()))
                b = out.getnframes() / rate
                s["stop"] = b
                out.writeframes(bytes(round(rate * s["gap"]) * w.getsampwidth() * w.getnchannels()))
                s["end"] = out.getnframes() / rate
            vtt += _caption(s["script"].split(), a, b)

    duration = scenes[-1]["end"]
    voice_total = sum(z["stop"] - z["start"] for z in scenes)
    assert voice_total >= 600, f"{slug}: voz={voice_total:.1f}s (<600s)"
    (outdir / "video.vtt").write_bytes((vtt.strip() + "\n").encode("utf-8"))

    # 2. Renderizar slides PNG con Chrome headless
    parts = ["ffconcat version 1.0"]
    imagecache: dict[str, str] = {}
    for i, s in enumerate(scenes):
        fig = s["fig"]
        if fig not in imagecache:
            ext = "svg+xml" if fig.endswith(".svg") else "jpeg" if fig.endswith(".jpg") else "png"
            imagecache[fig] = f"data:image/{ext};base64," + base64.b64encode((GALERIA / fig).read_bytes()).decode()
        src = imagecache[fig]
        caption = ""
        credit = creditos.get(pathlib.Path(fig).stem)
        if credit:
            caption = (
                f'<figcaption style="color:#cce0ef;font:18px/1.2 Arial;text-align:center;margin-top:6px">'
                f'{html.escape(credit["autor"])} · Wikimedia Commons · {html.escape(credit["licencia"])}'
                f'<br>{html.escape(credit["url"].removeprefix("https://"))}</figcaption>'
            )
        kind = s["kind"]
        title = html.escape(s["title"])
        head = html.escape(t["titulo"] if kind == "capitulo" else s["ch"])
        subtitle = _LABELS[kind] + " " + (str(s["index"]).zfill(2) if kind == "capitulo" else s.get("focus", ""))
        body = html.escape(s["script"])
        if kind in ("pregunta", "capitulo"):
            body = ""
        if kind == "capitulo" and len(s["script"]) <= 158 and not s["ch"].startswith("Caso · "):
            body = html.escape(s["script"])
        if kind == "capitulo" and len(t["titulo"]) > 68:
            head = html.escape(t["titulo"].split(" y ")[0])
        if kind in ("paso", "concepto") and s.get("focus") and fig.endswith(".svg"):
            svg_txt = (GALERIA / fig).read_text(encoding="utf-8")
            blocks = re.findall(r'<rect x="28" y="([0-9.]+)" width="784" height="([0-9.]+)"', svg_txt)
            idx_f, nrow = [int(k) for k in s["focus"].split(" / ")]
            if len(blocks) == nrow:
                top, altura = blocks[idx_f - 1]
                borde = f'<rect x="28" y="{top}" width="784" height="{altura}" rx="16" stroke="#f5cc83" fill="none" stroke-width="5"/>'
                src = "data:image/svg+xml;base64," + base64.b64encode(svg_txt.replace("</svg>", borde + "</svg>").encode()).decode()
        if kind == "apertura" and t.get("guion", {}).get("entrada"):
            body = html.escape(t["guion"]["entrada"].split(". ")[0].rstrip(".") + ".")
        if kind == "opcion" and ". " in s["script"]:
            body = html.escape(s["script"].split(". ", 1)[1])
        if kind == "respuesta" and s["script"].startswith(s["title"] + ". "):
            body = html.escape(s["script"][len(s["title"]) + 2 :])

        bars = "".join(
            '<i class="' + ("on" if j + 1 == s["index"] else "past" if j < s["index"] else "") + '"></i>'
            for j in range(len(chapters))
        )
        content = (
            f'<!doctype html><html lang="es-MX"><meta charset="utf-8">{_SLIDE_CSS}'
            f'<body class="{kind}"><main>'
            f'<header><b>RESIDENT STUDY · {t["anio"]}</b><span>{head}</span></header>'
            f'<section><aside><small>{html.escape(subtitle)}</small><h1>{title}</h1><p>{body}</p></aside>'
            f'<figure><img src="{src}" alt="">{caption}</figure></section>'
            f'<footer><span>Capítulo {s["index"]} de {len(chapters)}</span><nav>{bars}</nav>'
            f'<span>Narración neuronal · Educación médica</span></footer>'
            f"</main></body></html>"
        )
        page.set_content(content)
        page.evaluate(
            """async () => {
              await document.images[0].decode();
              const aside = document.querySelector('aside');
              const h1 = aside.querySelector('h1');
              const p = aside.querySelector('p');
              let hs = parseFloat(getComputedStyle(h1).fontSize);
              let ps = parseFloat(getComputedStyle(p).fontSize);
              for (let k = 0; k < 14 && aside.scrollHeight > 515; k++) {
                hs = Math.max(28, hs - 2.5);
                ps = Math.max(20, ps - 1.8);
                h1.style.fontSize = hs + 'px';
                p.style.fontSize = ps + 'px';
              }
            }"""
        )
        frame = f"s{i:03d}.png"
        page.screenshot(path=str(outdir / frame))
        n_ticks = round(s["end"] * 25) - round(s["start"] * 25)
        parts.append(f"file '{frame}'")
        parts.append(f"duration {n_ticks / 25:.4f}")
    parts.append(f"file 's{len(scenes) - 1:03d}.png'")
    (outdir / "slides.ffconcat").write_text("\n".join(parts) + "\n", encoding="utf-8")

    # 3. Ensamblar MP4 con FFmpeg (VFR rápido + audio filtrado limpio + sincronía exacta)
    mp4_tmp = outdir / "video.mp4"
    subprocess.run(
        [
            ff, "-v", "error", "-y",
            "-f", "concat", "-safe", "0", "-i", str(outdir / "slides.ffconcat"),
            "-i", str(outdir / "voz.wav"),
            "-fps_mode:v", "vfr",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-bf", "0", "-threads", "2", "-g", "6",
            "-preset", "fast", "-crf", "22",
            "-af", "highpass=f=65,alimiter=limit=0.93:level=0",
            "-c:a", "aac", "-b:a", "64k", "-ac", "1", "-ar", "22050",
            "-metadata:s:a:0", "language=spa",
            "-metadata", f"title={t['titulo']}",
            "-metadata", "artist=Resident Study",
            "-movflags", "+faststart",
            str(mp4_tmp),
        ],
        check=True,
    )
    measured = _mp4_duration(mp4_tmp) or duration
    sz = mp4_tmp.stat().st_size
    assert abs(measured - duration) < 0.8 and measured >= 600 and sz < 24 * 1024 * 1024, (slug, measured, duration, sz)

    _persist(GALERIA / f"{slug}.mp4", mp4_tmp.read_bytes())
    _persist(GALERIA / f"{slug}.vtt", (outdir / "video.vtt").read_bytes())

    t["video"] = {
        "segundos": round(measured),
        "capitulos": chapters,
        "version": 3,
        "voz": "es-MX",
        "narracion": "neuronal",
    }
    _persist(jf, (json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
    return measured, sz / 1e6


def cmd_video(bnum: int, slugs: list[str] | None = None, anio: str = "R1", esp: str = "tyo") -> int:
    from playwright.sync_api import sync_playwright
    import motor_voz

    jf = _json_path(bnum, anio, esp)
    data = json.loads(jf.read_text(encoding="utf-8"))
    targets = [t["slug"] for t in data if not slugs or t["slug"] in slugs]
    creditos_f = TEMP_DIR / "creditos.json"
    creditos = json.loads(creditos_f.read_text(encoding="utf-8")) if creditos_f.exists() else {}

    print(f"=== VIDEO HD {_esp_label(esp)} {anio} B{bnum}: {len(targets)} temas ===")
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=CHROME_EXE)
        page = browser.new_page(viewport={"width": 1280, "height": 720})
        for slug in targets:
            t0 = time.perf_counter()
            dur, mb = _compose_video(slug, page, motor_voz.audio, creditos)
            print(f"  [MP4] {slug}: {dur:.1f}s, {mb:.2f}MB ({time.perf_counter()-t0:.1f}s)", flush=True)
        browser.close()
    return 0


def cmd_sync_sw(version: str | None = None) -> int:
    sw_path = STUDY / "sw.js"
    txt = sw_path.read_text(encoding="utf-8")

    # 1. Mantener activos base y de contenido, regenerar entradas ./galeria/* ordenadas (sin .mp4, que van en HUELLAS_VIDEO bajo demanda)
    m_core = re.search(r"const CORE_ASSETS = \[\n(.*?)\n\];", txt, re.S)
    assert m_core, "No se halló CORE_ASSETS en sw.js"
    existing = re.findall(r'"([^"]+)"', m_core.group(1))
    prefix_assets = [a for a in existing if not a.startswith("./galeria/") and not a.startswith("./contenido/")]
    contenido_assets = [a for a in existing if a.startswith("./contenido/")]
    galeria_assets = [
        f"./galeria/{p.name}"
        for p in sorted(GALERIA.iterdir(), key=lambda x: x.name)
        if p.is_file() and p.suffix.lower() != ".mp4" and not p.name.endswith("-portada.jpg")  # la portada se guarda al verla
    ]
    new_core = prefix_assets + galeria_assets + contenido_assets
    core_block = "const CORE_ASSETS = [\n" + ",\n".join(f'  "{a}"' for a in new_core) + "\n];"
    txt = txt[: m_core.start()] + core_block + txt[m_core.end() :]

    # 2. Recalcular HUELLAS_MULTIMEDIA para todos los .png y .jpg en galeria/
    m_hash = re.search(r"const HUELLAS_MULTIMEDIA = \{\n(.*?)\n\};", txt, re.S)
    assert m_hash, "No se halló HUELLAS_MULTIMEDIA en sw.js"
    img_files = sorted(
        (p for p in GALERIA.iterdir() if p.is_file() and p.suffix.lower() in (".png", ".jpg") and not p.name.endswith("-portada.jpg")),
        key=lambda x: x.name,
    )
    img_entries = [f'  "./galeria/{p.name}": "{hashlib.sha256(p.read_bytes()).hexdigest()}"' for p in img_files]
    hash_block = "const HUELLAS_MULTIMEDIA = {\n" + ",\n".join(img_entries) + "\n};"
    txt = txt[: m_hash.start()] + hash_block + txt[m_hash.end() :]

    # 3. Recalcular HUELLAS_VIDEO para todos los .mp4 en galeria/
    m_vid = re.search(r"const HUELLAS_VIDEO = \{\n(.*?)\n\};", txt, re.S)
    assert m_vid, "No se halló HUELLAS_VIDEO en sw.js"
    vid_files = sorted(
        (p for p in GALERIA.iterdir() if p.is_file() and p.suffix.lower() == ".mp4"),
        key=lambda x: x.name,
    )
    vid_entries = [f'  "./galeria/{p.name}": "{hashlib.sha256(p.read_bytes()).hexdigest()}"' for p in vid_files]
    vid_block = "const HUELLAS_VIDEO = {\n" + ",\n".join(vid_entries) + "\n};"
    txt = txt[: m_vid.start()] + vid_block + txt[m_vid.end() :]

    # 4. Huella corta de cada lección de texto (./galeria/ sin imágenes ni índices), en el orden de CORE_ASSETS
    txt_ok = [a for a in galeria_assets if not a.endswith((".png", ".jpg")) and not re.fullmatch(r"\./galeria/[a-z]+\.json", a)]
    huellas = "".join(hashlib.sha256((GALERIA / a.split("/")[-1]).read_bytes()).hexdigest()[:12] for a in txt_ok)
    txt, n_txt = re.subn(r'const HUELLAS_TEXTO = "[0-9a-f]*";', f'const HUELLAS_TEXTO = "{huellas}";', txt)
    assert n_txt == 1, "No se halló HUELLAS_TEXTO en sw.js"

    if version:
        txt = re.sub(r'const CACHE_NAME = "study-v[^"]+";', f'const CACHE_NAME = "study-v{version}";', txt, count=1)

    _persist(sw_path, txt.encode("utf-8"))
    print(f"OK: sw.js sincronizado ({len(new_core)} CORE_ASSETS, {len(img_entries)} HUELLAS_MULTIMEDIA, {len(vid_entries)} HUELLAS_VIDEO).")
    return 0


def cmd_package(bnum: int, anio: str = "R1", esp: str = "tyo") -> int:
    """Genera Anki TSV, Cuaderno PDF ilustrado y paquete ZIP offline en Downloads."""
    from playwright.sync_api import sync_playwright

    jf = _json_path(bnum, anio, esp)
    data = json.loads(jf.read_text(encoding="utf-8"))
    dl_dir = _downloads_dir(anio, esp)
    dl_dir.mkdir(parents=True, exist_ok=True)
    elabel = _esp_label(esp)
    stem = f"{elabel}-{anio}-B{bnum}-Ilustrado"

    # 1. Anki TSV
    buf = io.StringIO()
    buf.write("#separator:tab\n#html:false\n#tags column:3\n")
    tsv = csv.writer(buf, delimiter="\t", lineterminator="\n")
    for t in data:
        for c in t["tarjetas"]:
            tsv.writerow([c["f"], c.get("r", c.get("b", "")), f"{elabel}::{anio}::B{bnum}::{t['slug']}"])
    anki_path = dl_dir / f"{stem}-Anki.txt"
    _persist(anki_path, buf.getvalue().encode("utf-8"))

    # 2. Cuaderno HTML -> PDF
    sections_html = []
    for t in data:
        blocks = [f'<article class="lesson"><h1>{html.escape(t["titulo"])}</h1>']
        blocks.append(f'<p class="lead"><b>Pregunta guía:</b> {html.escape(t["preguntaInicial"])}</p>')
        blocks.append(f'<p>{html.escape(t["resumen"]["intro"])}</p>')
        for s in t["resumen"]["secciones"]:
            blocks.append(f'<h2>{html.escape(s["titulo"])}</h2>')
            fig = s.get("figura")
            if fig:
                fmt = fig.get("formato", "svg")
                fp = GALERIA / f"{fig['archivo']}.{fmt}"
                if fp.exists():
                    mime = "svg+xml" if fmt == "svg" else "jpeg" if fmt == "jpg" else "png"
                    b64 = base64.b64encode(fp.read_bytes()).decode()
                    blocks.append(
                        f'<figure><img src="data:image/{mime};base64,{b64}" alt=""/>'
                        f'<figcaption>{html.escape(fig.get("descripcion",""))}</figcaption></figure>'
                    )
            for rot, pt in zip(s.get("rotulos", []), s.get("puntos", [])):
                blocks.append(f"<p><strong>{html.escape(rot)}:</strong> {html.escape(pt)}</p>")
            ex = s.get("ejercicio")
            if ex:
                blocks.append(
                    f'<aside><b>Ejercicio:</b> {html.escape(ex["pregunta"])}<br>'
                    f'<i>Respuesta:</i> {html.escape(ex["respuesta"])}</aside>'
                )
        blocks.append("<h2>Perlas clave</h2><ul>" + "".join(f"<li>{html.escape(x)}</li>" for x in t["resumen"]["perlas"]) + "</ul></article>")
        sections_html.append("\n".join(blocks))

    doc = (
        '<!doctype html><html lang="es-MX"><meta charset="utf-8"><style>'
        '@page{size:A4;margin:14mm 15mm}body{font:11pt/1.42 Arial,sans-serif;color:#172a33}'
        'h1{font:bold 20pt/1.15 Georgia,serif;color:#0f4c45;border-bottom:2px solid #147163;padding-bottom:6px;page-break-before:always}'
        'article:first-child h1{page-break-before:auto}h2{font:bold 13pt Georgia,serif;color:#165f55;margin:12px 0 4px}'
        'figure{margin:10px 0;text-align:center;break-inside:avoid}figure img{max-width:92%;max-height:95mm;border-radius:8px}'
        'figcaption{font-size:9pt;color:#465963;margin-top:4px}'
        'aside{background:#eff6f2;border-left:4px solid #147163;padding:8px 12px;margin:8px 0;break-inside:avoid}'
        '.lead{background:#fbf7eb;border-left:4px solid #b07d24;padding:8px 12px}'
        '</style><body>' + "\n".join(sections_html) + "</body></html>"
    )
    pdf_path = dl_dir / f"{stem}.pdf"
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=CHROME_EXE)
        page = browser.new_page()
        page.set_content(doc, wait_until="load")
        page.pdf(path=str(pdf_path), format="A4", print_background=True)
        browser.close()

    # 3. ZIP offline con PDF, Anki, videos, subtítulos y figuras del bloque
    zip_path = dl_dir / f"{stem}.zip"
    figs = set()
    for t in data:
        figs.add(f"{t['slug']}.svg")
        figs.add(f"{t['slug']}.mp4")
        figs.add(f"{t['slug']}.vtt")
        for s in t["resumen"]["secciones"]:
            for f in ([s["figura"]] if s.get("figura") else []) + list(s.get("vistas", [])):
                figs.add(f"{f['archivo']}.{f.get('formato', 'svg')}")
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.write(pdf_path, pdf_path.name)
        zf.write(anki_path, anki_path.name)
        for name in sorted(figs):
            fp = GALERIA / name
            if fp.exists():
                zf.write(fp, f"medios/{name}")
    print(f"OK: {pdf_path.name} ({pdf_path.stat().st_size//1024}KB), {anki_path.name}, {zip_path.name} ({zip_path.stat().st_size//1048576}MB).")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Orquestador determinístico de bloques Resident Study R1-R4")
    ap.add_argument("bloque", help="b1..b7 (o 1..7)")
    ap.add_argument("--esp", default="tyo", help="Especialidad: tyo, mi, cx, gyo, pedi... (default tyo)")
    ap.add_argument("--anio", default="r1", help="r1..r4 (default r1)")
    ap.add_argument("--validate", action="store_true")
    ap.add_argument("--strict-words", action="store_true")
    ap.add_argument("--crop", action="store_true")
    ap.add_argument("--audio", action="store_true")
    ap.add_argument("--video", action="store_true")
    ap.add_argument("--sync-sw", action="store_true")
    ap.add_argument("--package", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--slugs", nargs="*", help="Limitar a slugs específicos")
    ap.add_argument("--voice", default="es-MX-DaliaNeural")
    ap.add_argument("--version", default=None, help="Versión para CACHE_NAME en sw.js")
    args = ap.parse_args()

    bnum = _bloque_num(args.bloque)
    anio = _anio_norm(args.anio)
    esp = _esp_norm(args.esp)
    if not any((args.validate, args.crop, args.audio, args.video, args.sync_sw, args.package, args.all)):
        args.validate = True

    rc = 0
    if args.crop or args.all:
        rc = cmd_crop(bnum, anio=anio, esp=esp)
        if rc:
            return rc
    if args.validate or args.all:
        rc = cmd_validate(bnum, args.slugs, strict_words=args.strict_words, anio=anio, esp=esp)
        if rc and not args.audio and not args.video:
            return rc
    if args.audio or args.all:
        rc = cmd_audio(bnum, args.slugs, voice=args.voice, anio=anio, esp=esp)
        if rc:
            return rc
    if args.video or args.all:
        rc = cmd_video(bnum, args.slugs, anio=anio, esp=esp)
        if rc:
            return rc
    if args.sync_sw or args.all:
        rc = cmd_sync_sw(version=args.version)
        if rc:
            return rc
    if args.package or args.all:
        rc = cmd_package(bnum, anio=anio, esp=esp)
        if rc:
            return rc
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
