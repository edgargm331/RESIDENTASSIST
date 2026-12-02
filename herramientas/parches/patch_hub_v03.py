#!/usr/bin/env python3
"""Hub de Resident Assist v0.3: 10 especialidades activas.
- Urg, Anest y Geri ya en apps/<id>/ (v1.1); Psiq v1.2.
- TyO sigue abriéndose en su dirección actual hasta mudar sus datos (apps/tyo/ ya está lista).
Uso: patch_hub_v03.py <index.html v0.2> <sw.js v0.2> <salida>
"""
import pathlib, sys, json

src_i, src_s, dst = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3])
h = src_i.read_text(encoding="utf-8")

def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"hub: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)

def spec_block(sid):
    i = h.index(f'          id: "{sid}",')
    a = h.rindex("        {\n", 0, i)
    b = h.index("\n        }", i) + len("\n        }")
    return h[a:b]

def set_fields(sid, drop=(), **fields):
    global h
    old = spec_block(sid); new = old
    for k in drop:
        line = f"          {k}: "
        if line in new:
            j = new.index(line); e = new.index("\n", j) + 1
            new = new[:j] + new[e:]
    for k, v in fields.items():
        line = f"          {k}: "; val = json.dumps(v, ensure_ascii=False)
        if line in new:
            j = new.index(line); e = new.index("\n", j)
            new = new[:j] + line + val + ("," if new[e - 1] == "," else "") + new[e:]
        else:
            j = new.index("          desc: ")
            new = new[:j] + line + val + ",\n" + new[j:]
    assert h.count(old) == 1
    h = h.replace(old, new)

def set_tag(sid, old_tag, new_tag):
    global h
    old = spec_block(sid)
    assert old.count(f'"{old_tag}"') == 1, (sid, old_tag)
    h = h.replace(old, old.replace(f'"{old_tag}"', f'"{new_tag}"'))

set_fields("urg", drop=("external",), version="v1.1", href="./apps/urg/", icon="./apps/urg/icon.svg")
set_tag("urg", "Nivel 1", "47 pruebas")
set_fields("anest", drop=("external",), version="v1.1", href="./apps/anest/", icon="./apps/anest/icon.svg")
set_tag("anest", "Nivel 1", "46 pruebas")
set_fields("psiq", version="v1.2")
set_fields("geri", version="v1.1", status="live", href="./apps/geri/", icon="./apps/geri/icon.svg")
set_tag("geri", "Nivel 2", "41 pruebas")

rep('<div class="stat"><b id="stat-live">9</b><span>Especialidades activas</span></div>',
    '<div class="stat"><b id="stat-live">10</b><span>Especialidades activas</span></div>')
rep('<button type="button" class="pill" data-filter="live" id="pill-live">Activas (9)</button>',
    '<button type="button" class="pill" data-filter="live" id="pill-live">Activas (10)</button>')
rep("Resident Assist v0.2 · Tema Base44", "Resident Assist v0.3 · Tema Base44")
rep('<span class="ver-pill">v0.2 Beta</span>', '<span class="ver-pill">v0.3 Beta</span>')
rep("(Versión Preliminar v0.2)", "(Versión Preliminar v0.3)")
dst.mkdir(parents=True, exist_ok=True)
(dst / "index.html").write_text(h, encoding="utf-8")

s = src_s.read_text(encoding="utf-8")
assert s.count('const CACHE_NAME = "resident-assist-hub-v0.2";') == 1
(dst / "sw.js").write_text(s.replace('const CACHE_NAME = "resident-assist-hub-v0.2";', 'const CACHE_NAME = "resident-assist-hub-v0.3";'), encoding="utf-8")
print("hub: v0.3 ok (10 activas)")
