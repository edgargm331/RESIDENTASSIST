#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MI Assist v1.2: privacidad de la foto que se envia a Vision IA (mismo cambio aprobado en MG v1.2).
Recorte en hoja modal propia (sin alert/confirm nativo), re-codificacion JPEG solo del area recortada
(lado <= 1600 px, sin EXIF/GPS), #vision-pii-confirm como candado que se desmarca tras cada envio,
imagen solo en memoria, contrato con el puente y prompts intactos. Pruebas 42 -> 43.
Uso: patch_mi_v12.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
p = root / "apps" / "mi" / "index.html"
h = p.read_text(encoding="utf-8")


def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"mi v1.2: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)


# 1) Version visible y contador
rep('MI Assist v1.1 · Tema "Base44"', 'MI Assist v1.2 · Tema "Base44"')
rep('<span class="spec-pill">MI · v1.1</span>', '<span class="spec-pill">MI · v1.2</span>')
rep('<strong>MI Assist v1.1</strong> · Base Resident Assist', '<strong>MI Assist v1.2</strong> · Base Resident Assist')
rep('Ajustes · MI Assist v1.1', 'Ajustes · MI Assist v1.2')
rep('specialty: "mi", version: "1.1"', 'specialty: "mi", version: "1.2"')
rep('Autodiagnóstico determinístico (42 pruebas)', 'Autodiagnóstico determinístico (43 pruebas)')
rep('Ejecutar pruebas (42)', 'Ejecutar pruebas (43)')
rep('& 42 PRUEBAS', '& 43 PRUEBAS')
rep('// 42 Pruebas Determin', '// 43 Pruebas Determin')

# 2) Vision IA: recorte + privacidad (bloques compartidos)
ANCLA_MODAL = '  <div class="modal-backdrop" id="modal-confirm">'
NOMBRE_PRUEBA = "v1.2:"
exec((pathlib.Path(__file__).parent / "_vision_crop_a.py").read_text(encoding="utf-8"), globals())

p.write_text(h, encoding="utf-8")


def edit(rel, pairs):
    f = root / rel
    t = f.read_text(encoding="utf-8")
    for old, new in pairs:
        assert t.count(old) == 1, f"mi v1.2 {rel}: {old[:80]!r} -> {t.count(old)}"
        t = t.replace(old, new)
    f.write_text(t, encoding="utf-8")


# 3) sw.js
edit("apps/mi/sw.js", [('MI Assist v1.1', 'MI Assist v1.2'), ('const CACHE_NAME = "mi-assist-v1.1";', 'const CACHE_NAME = "mi-assist-v1.2";')])

# 4) Hub: tarjeta de la especialidad
hub = (root / "index.html").read_text(encoding="utf-8")
i = hub.index('id: "mi",')
j = hub.index('\n        {', i)
card = hub[i:j]
assert card.count('version: "v1.1"') == 1 and card.count('"42 pruebas"') == 1, "mi: tarjeta del Hub"
card = card.replace('version: "v1.1"', 'version: "v1.2"').replace('"42 pruebas"', '"43 pruebas"')
(root / "index.html").write_text(hub[:i] + card + hub[j:], encoding="utf-8")

# 5) Documentos
edit("README.md", [("MI Assist v1.1    (42 pruebas)", "MI Assist v1.2    (43 pruebas)")])
edit("CLAUDE.md", [("| mi · pedi | MI, Pedi Assist | v1.1 | 42 · 44 | A |", "| mi | MI Assist | v1.2 | 43 | A |\n| pedi | Pedi Assist | v1.1 | 44 | A |")])
edit("docs/Resident-Assist-plan.md", [("| MI, Pedi | `residentassist.app/apps/<id>/` | v1.1 (42 y 44 pruebas) |", "| MI | `residentassist.app/apps/mi/` | v1.2 (43 pruebas, Vision IA con recorte) |\n| Pedi | `residentassist.app/apps/pedi/` | v1.1 (44 pruebas) |"), ("MI 42/42", "MI 43/43 (v1.2, Vision IA con recorte)")])
print("mi v1.2: parche completo")
