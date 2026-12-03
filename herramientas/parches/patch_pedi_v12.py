#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pedi Assist v1.2: privacidad de la foto que se envia a Vision IA (mismo cambio aprobado en MG v1.2).
Recorte en hoja modal propia (sin alert/confirm nativo), re-codificacion JPEG solo del area recortada
(lado <= 1600 px, sin EXIF/GPS), #vision-pii-confirm como candado que se desmarca tras cada envio,
imagen solo en memoria, contrato con el puente y prompts intactos. Pruebas 44 -> 45.
Uso: patch_pedi_v12.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
p = root / "apps" / "pedi" / "index.html"
h = p.read_text(encoding="utf-8")


def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"pedi v1.2: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)


# 1) Version visible y contador
rep('Pedi Assist v1.1 · Tema "Base44"', 'Pedi Assist v1.2 · Tema "Base44"')
rep('<span class="spec-pill">PEDI · v1.1</span>', '<span class="spec-pill">PEDI · v1.2</span>')
rep('<strong>Pedi Assist v1.1</strong> · Base Resident Assist', '<strong>Pedi Assist v1.2</strong> · Base Resident Assist')
rep('Ajustes · Pedi Assist v1.1', 'Ajustes · Pedi Assist v1.2')
rep('specialty: "pediatria", version: "1.1"', 'specialty: "pediatria", version: "1.2"')
rep('Autodiagnóstico determinístico (44 pruebas)', 'Autodiagnóstico determinístico (45 pruebas)')
rep('Ejecutar pruebas (44)', 'Ejecutar pruebas (45)')
rep('& 44 PRUEBAS', '& 45 PRUEBAS')
rep('// 44 Pruebas Determin', '// 45 Pruebas Determin')

# 2) Vision IA: recorte + privacidad (bloques compartidos)
ANCLA_MODAL = '  <div class="modal-backdrop" id="modal-confirm">'
NOMBRE_PRUEBA = "v1.2:"
exec((pathlib.Path(__file__).parent / "_vision_crop_a.py").read_text(encoding="utf-8"), globals())

p.write_text(h, encoding="utf-8")


def edit(rel, pairs):
    f = root / rel
    t = f.read_text(encoding="utf-8")
    for old, new in pairs:
        assert t.count(old) == 1, f"pedi v1.2 {rel}: {old[:80]!r} -> {t.count(old)}"
        t = t.replace(old, new)
    f.write_text(t, encoding="utf-8")


# 3) sw.js
edit("apps/pedi/sw.js", [('Pedi Assist v1.1', 'Pedi Assist v1.2'), ('const CACHE_NAME = "pedi-assist-v1.1";', 'const CACHE_NAME = "pedi-assist-v1.2";')])

# 4) Hub: tarjeta de la especialidad
hub = (root / "index.html").read_text(encoding="utf-8")
i = hub.index('id: "pedi",')
j = hub.index('\n        {', i)
card = hub[i:j]
assert card.count('version: "v1.1"') == 1 and card.count('"44 pruebas"') == 1, "pedi: tarjeta del Hub"
card = card.replace('version: "v1.1"', 'version: "v1.2"').replace('"44 pruebas"', '"45 pruebas"')
(root / "index.html").write_text(hub[:i] + card + hub[j:], encoding="utf-8")

# 5) Documentos
edit("README.md", [("Pedi Assist v1.1  (44 pruebas)", "Pedi Assist v1.2  (45 pruebas)")])
edit("CLAUDE.md", [("| pedi | Pedi Assist | v1.1 | 44 | A |", "| pedi | Pedi Assist | v1.2 | 45 | A |")])
edit("docs/Resident-Assist-plan.md", [("| Pedi | `residentassist.app/apps/pedi/` | v1.1 (44 pruebas) |", "| Pedi | `residentassist.app/apps/pedi/` | v1.2 (45 pruebas, Vision IA con recorte) |"), ("Pedi 44/44", "Pedi 45/45 (v1.2, Vision IA con recorte)")])
print("pedi v1.2: parche completo")
