# -*- coding: utf-8 -*-
"""Funciones JS de recorte/re-codificacion de Vision IA (mismo codigo que MG v1.2), extraidas de
_vision_crop_a.py y adaptadas a otra app: ids propios y acceso al DOM tolerante a nodos ausentes
(Anest redibuja su vista de Vision IA). Uso: funciones(pii=..., prev=..., wrap=..., archivo=..., run=...)."""
import pathlib


def funciones(pii, prev, wrap, archivo, run, sangria=4):
    src = (pathlib.Path(__file__).parent / "_vision_crop_a.py").read_text(encoding="utf-8")
    ini = src.index('let visionCleanNote = "";')
    fin_txt = "function cropPointerUp() { visionDrag = null; }"
    fin = src.index(fin_txt) + len(fin_txt)
    js = src[ini:fin].replace('let visionCleanNote = "";\n      ', "")
    js = "\n".join(l[6:] if l.startswith("      ") else l for l in js.splitlines())

    def sub(old, new):
        nonlocal js
        assert js.count(old) == 1, f"_vision_crop_js: {old[:70]!r} -> {js.count(old)}"
        js = js.replace(old, new)

    sub('$("btn-vision-run").disabled = !(visionCropImg && visionCropRect && $("vision-pii-confirm").checked);',
        f'const b = $("{run}"), c = $("{pii}"); if (b) b.disabled = !(visionCropImg && visionCropRect && c && c.checked);')
    sub('$("vision-pii-confirm").checked = false;\n', f'{{ const c = $("{pii}"); if (c) c.checked = false; }}\n')
    sub('$("vision-preview").removeAttribute("src");\n', f'{{ const i = $("{prev}"); if (i) i.removeAttribute("src"); }}\n')
    sub('$("vision-preview-wrap").classList.add("hidden");\n', f'{{ const w = $("{wrap}"); if (w) w.classList.add("hidden"); }}\n')
    sub('$("vision-file").value = "";\n', f'{{ const f = $("{archivo}"); if (f) f.value = ""; }}\n')
    js = js.replace("/* v1.2 · la foto", "/* la foto")
    assert "vision-pii-confirm" not in js and '"vision-file"' not in js and '"vision-preview' not in js and "btn-vision-run" not in js
    pad = " " * sangria
    return "\n".join((pad + l if l.strip() else l) for l in js.splitlines()).lstrip()
