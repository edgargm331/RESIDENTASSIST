#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cx Assist v1.3: privacidad de la foto que se envia a Vision IA (mismo cambio aprobado en MG v1.2).
Recorte en hoja modal propia (sin alert/confirm nativo), re-codificacion JPEG solo del area recortada
(lado <= 1600 px, sin EXIF/GPS), #vision-pii-confirm como candado que se desmarca tras cada envio,
imagen solo en memoria, contrato con el puente y prompts intactos. Pruebas 39 -> 40.
Uso: patch_cx_v13.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
p = root / "apps" / "cx" / "index.html"
h = p.read_text(encoding="utf-8")


def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"cx v1.3: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)


# 1) Version visible y contador
rep('Cx Assist v1.2 · Tema "Base44"', 'Cx Assist v1.3 · Tema "Base44"')
rep('<span class="spec-pill">CX · v1.2</span>', '<span class="spec-pill">CX · v1.3</span>')
rep('<strong>Cx Assist v1.2</strong> · Base Resident Assist', '<strong>Cx Assist v1.3</strong> · Base Resident Assist')
rep('Ajustes · Cx Assist v1.2', 'Ajustes · Cx Assist v1.3')
rep('specialty: "cirugia", version: "1.2"', 'specialty: "cirugia", version: "1.3"')
rep('Autodiagnóstico determinístico (39 pruebas)', 'Autodiagnóstico determinístico (40 pruebas)')
rep('Ejecutar pruebas (39)', 'Ejecutar pruebas (40)')
rep('& 39 PRUEBAS', '& 40 PRUEBAS')
rep('// 39 Pruebas Determin', '// 40 Pruebas Determin')

# 2) Vision IA: recorte + privacidad (bloques compartidos)
ANCLA_MODAL = '  <!-- MODAL CONFIRMACIÓN PROPIO -->'
NOMBRE_PRUEBA = "v1.3:"
exec((pathlib.Path(__file__).parent / "_vision_crop_a.py").read_text(encoding="utf-8"), globals())

p.write_text(h, encoding="utf-8")


def edit(rel, pairs):
    f = root / rel
    t = f.read_text(encoding="utf-8")
    for old, new in pairs:
        assert t.count(old) == 1, f"cx v1.3 {rel}: {old[:80]!r} -> {t.count(old)}"
        t = t.replace(old, new)
    f.write_text(t, encoding="utf-8")


# 3) sw.js
edit("apps/cx/sw.js", [('Cx Assist v1.2', 'Cx Assist v1.3'), ('const CACHE_NAME = "cx-assist-v1.2";', 'const CACHE_NAME = "cx-assist-v1.3";')])

# 4) Hub: tarjeta de la especialidad
hub = (root / "index.html").read_text(encoding="utf-8")
i = hub.index('id: "cx",')
j = hub.index('\n        {', i)
card = hub[i:j]
assert card.count('version: "v1.2"') == 1 and card.count('"39 pruebas"') == 1, "cx: tarjeta del Hub"
card = card.replace('version: "v1.2"', 'version: "v1.3"').replace('"39 pruebas"', '"40 pruebas"')
(root / "index.html").write_text(hub[:i] + card + hub[j:], encoding="utf-8")

# 5) Documentos
edit("README.md", [("Cx Assist v1.2    (39 pruebas)", "Cx Assist v1.3    (40 pruebas)")])
edit("CLAUDE.md", [("| cx | Cx Assist | v1.2 | 39 | A |", "| cx | Cx Assist | v1.3 | 40 | A |")])
edit("docs/Resident-Assist-plan.md", [("| Cx | `apps/cx/` | v1.2 (39 pruebas) |", "| Cx | `apps/cx/` | v1.3 (40 pruebas, Vision IA con recorte) |"), ("Cx 39/39 (v1.2, 2 dic)", "Cx 40/40 (v1.3, Vision IA con recorte)")])
print("cx v1.3: parche completo")
