#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""GyO Assist v1.2: privacidad de la foto que se envia a Vision IA (mismo cambio aprobado en MG v1.2).
Recorte en hoja modal propia (sin alert/confirm nativo), re-codificacion JPEG solo del area recortada
(lado <= 1600 px, sin EXIF/GPS), #vision-pii-confirm como candado que se desmarca tras cada envio,
imagen solo en memoria, contrato con el puente y prompts intactos. Pruebas 40 -> 41.
Uso: patch_gyo_v12.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
p = root / "apps" / "gyo" / "index.html"
h = p.read_text(encoding="utf-8")


def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"gyo v1.2: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)


# 1) Version visible y contador
rep('GyO Assist v1.1 · Tema "Base44"', 'GyO Assist v1.2 · Tema "Base44"')
rep('<span class="spec-pill">GyO · v1.1</span>', '<span class="spec-pill">GyO · v1.2</span>')
rep('<strong>GyO Assist v1.1</strong> · Base Resident Assist', '<strong>GyO Assist v1.2</strong> · Base Resident Assist')
rep('Ajustes · GyO Assist v1.1', 'Ajustes · GyO Assist v1.2')
rep('specialty: "gine", version: "1.1"', 'specialty: "gine", version: "1.2"')
rep('Autodiagnóstico determinístico (40 pruebas)', 'Autodiagnóstico determinístico (41 pruebas)')
rep('Ejecutar pruebas (40)', 'Ejecutar pruebas (41)')
rep('& 40 PRUEBAS', '& 41 PRUEBAS')
rep('// 40 Pruebas Determin', '// 41 Pruebas Determin')

# 2) Vision IA: recorte + privacidad (bloques compartidos)
ANCLA_MODAL = '  <!-- MODAL CONFIRMACIÓN PROPIO -->'
NOMBRE_PRUEBA = "v1.2:"
exec((pathlib.Path(__file__).parent / "_vision_crop_a.py").read_text(encoding="utf-8"), globals())

p.write_text(h, encoding="utf-8")


def edit(rel, pairs):
    f = root / rel
    t = f.read_text(encoding="utf-8")
    for old, new in pairs:
        assert t.count(old) == 1, f"gyo v1.2 {rel}: {old[:80]!r} -> {t.count(old)}"
        t = t.replace(old, new)
    f.write_text(t, encoding="utf-8")


# 3) sw.js
edit("apps/gyo/sw.js", [('GyO Assist v1.1', 'GyO Assist v1.2'), ('const CACHE_NAME = "gyo-assist-v1.1";', 'const CACHE_NAME = "gyo-assist-v1.2";')])

# 4) Hub: tarjeta de la especialidad
hub = (root / "index.html").read_text(encoding="utf-8")
i = hub.index('id: "gyo",')
j = hub.index('\n        {', i)
card = hub[i:j]
assert card.count('version: "v1.1"') == 1 and card.count('"40 pruebas"') == 1, "gyo: tarjeta del Hub"
card = card.replace('version: "v1.1"', 'version: "v1.2"').replace('"40 pruebas"', '"41 pruebas"')
(root / "index.html").write_text(hub[:i] + card + hub[j:], encoding="utf-8")

# 5) Documentos
edit("README.md", [("GyO Assist v1.1   (40 pruebas)", "GyO Assist v1.2   (41 pruebas)")])
edit("CLAUDE.md", [("| gyo · mi · pedi | GyO, MI, Pedi Assist | v1.1 | 40 · 42 · 44 | A |", "| gyo | GyO Assist | v1.2 | 41 | A |\n| mi · pedi | MI, Pedi Assist | v1.1 | 42 · 44 | A |")])
edit("docs/Resident-Assist-plan.md", [("| GyO, MI, Pedi | `residentassist.app/apps/<id>/` | v1.1 (40, 42 y 44 pruebas) |", "| GyO | `residentassist.app/apps/gyo/` | v1.2 (41 pruebas, Vision IA con recorte) |\n| MI, Pedi | `residentassist.app/apps/<id>/` | v1.1 (42 y 44 pruebas) |"), ("GyO 40/40", "GyO 41/41 (v1.2, Vision IA con recorte)")])
print("gyo v1.2: parche completo")
