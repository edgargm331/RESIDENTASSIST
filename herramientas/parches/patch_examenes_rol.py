# -*- coding: utf-8 -*-
"""ENARM v1.23, USMLE v1.12 y MIR v1.7 · El plan de estudio respeta tu rol completo.

Las tres ya aligeraban los días de guardia y posguardia con `RARitmo.guardiaState`, pero su service worker sirve el núcleo desde la
caché sin refrescarlo: seguirían con RARitmo 1.0.0, que no lee el rol de TyO, las vacaciones ni los cambios de un día. Un solo
cambio: caché nueva para que tomen el núcleo 1.0.1 (patch_ritmo_core_rol.py, va antes). Sin cambios en bancos, perlas ni reglas.
+1 prueba por app (83, 83 y 79), que falla con el núcleo 1.0.0. Study lo toma con su siguiente versión (la lleva otra sesión).

Uso:  python herramientas/parches/patch_examenes_rol.py
"""
import io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, ROOT

PRUEBA = '''        await t("%(n)d. El plan de estudio lee tu rol completo: el de TyO, con vacaciones y cambios de un día (RARitmo 1.0.1)", () => {
          store.removeItem(K("rol"));
          store.setItem("tyo_rol_v60", JSON.stringify({ v: 1, guardias: [{ id: "g1", nombre: "Guardia A-D", n: 4, inicio: "2026-12-22", ent: "07:00", sal: "07:00" }], vacaciones: [{ id: "v1", desde: "2026-12-30", hasta: "2026-12-31", nota: "" }], cambios: [{ id: "c1", fecha: "2026-12-26", gid: "g1", tipo: "quitar" }] }));
          try {
            const p = %(gen)s(DT, { %(foco)s, hora: "20:00", remindMin: 15, simDia: 6, respetarRol: true }, "2026-12-22");
            const dia = (d) => (p.find((x) => x.date === d) || {}).guardia;
            return p.length === 14 && dia("2026-12-22") === "guardia" && dia("2026-12-23") === "posguardia" && dia("2026-12-26") === "libre" && dia("2026-12-27") === "libre" && dia("2026-12-30") === "libre" && dia("2027-01-03") === "guardia";
          } finally { store.removeItem("tyo_rol_v60"); }
        });
'''
APPS = [("enarm", "ENARM", "1.22", "1.23", 82, "generarPlanEnarm", "minutos: 60"),
        ("usmle", "USMLE", "1.11", "1.12", 82, "generarPlanUsmle", "bloques: 2"),
        ("mir", "MIR", "1.6", "1.7", 78, "generarPlanMir", "minutos: 60")]

hub, claude, readme, e2e = Doc("index.html"), Doc("CLAUDE.md"), Doc("README.md"), Doc("pruebas/e2e_ra.cjs")
for app, nom, old, new, n, gen, foco in APPS:
    d = Doc("apps/%s/index.html" % app)
    d.rep('id: "%s", version: "%s", cacheName: "%s-v%s",' % (app, old, app, old), 'id: "%s", version: "%s", cacheName: "%s-v%s",' % (app, new, app, new), 1)
    d.rep("tests: %d," % n, "tests: %d," % (n + 1), 1)
    d.rep("Autodiagnóstico (%d pruebas)" % n, "Autodiagnóstico (%d pruebas)" % (n + 1), 1)
    d.rep("Ejecutar pruebas (%d)" % n, "Ejecutar pruebas (%d)" % (n + 1), 1)
    d.rep('<span id="about-ver">v%s</span>' % old, '<span id="about-ver">v%s</span>' % new, 1)
    d.rep('<div class="app-foot">%s Assist v%s ·' % (nom, old), '<div class="app-foot">%s Assist v%s ·' % (nom, new), 1)
    if app != "enarm":
        d.rep('id="ver-pill">v%s</span>' % old, 'id="ver-pill">v%s</span>' % new, 1)
    d.save()

    s = Doc("apps/%s/selftest.js" % app)
    if app == "enarm":  # su prueba del pie fija la versión
        s.rep("return /v1\\.22/.test(pie)", "return /v1\\.23/.test(pie)", 1)
    ult = '        await t("%d. Sin diálogos nativos y contador' % n
    s.rep(ult, PRUEBA % {"n": n, "gen": gen, "foco": foco} + ult.replace('"%d.' % n, '"%d.' % (n + 1)), 1)
    s.save()

    w = Doc("apps/%s/sw.js" % app)
    w.rep('const CACHE_NAME = "%s-v%s";' % (app, old), 'const CACHE_NAME = "%s-v%s";' % (app, new), 1)
    w.save()

    i = hub.txt.index('          id: "%s",\n' % app)
    j = hub.txt.index("\n        }", i)
    b = hub.txt[i:j]
    nb = b.replace('version: "v%s"' % old, 'version: "v%s"' % new, 1).replace('"%d pruebas"' % n, '"%d pruebas"' % (n + 1), 1)
    assert 'version: "v%s"' % new in nb and '"%d pruebas"' % (n + 1) in nb, app
    hub.txt = hub.txt[:i] + nb + hub.txt[j:]

    i = claude.txt.index("| %s | %s Assist | v%s | %d |" % (app, nom, old, n))
    j = claude.txt.index("\n", i)
    fila = claude.txt[i:j].replace("| v%s | %d |" % (old, n), "| v%s | %d |" % (new, n + 1), 1)
    assert fila.endswith(" |")
    claude.txt = claude.txt[:i] + fila[:-2].rstrip(".") + ". El plan de estudio lee el rol completo, también el de TyO, con vacaciones y cambios [RARitmo 1.0.1] (v%s). |" % new + claude.txt[j:]
    readme.rep("%s Assist v%s (%d pruebas," % (nom, old, n), "%s Assist v%s (%d pruebas," % (nom, new, n + 1), 1)
    e2e.rep("caches.open('%s-v%s')" % (app, old), "caches.open('%s-v%s')" % (app, new), 1)
    e2e.rep("caché %s-v%s con" % (app, old), "caché %s-v%s con" % (app, new), 1)
hub.save(); claude.save(); readme.save()

e2e.rep("// ENARM Assist v1.22,", "// ENARM Assist v1.23,", 1)
e2e.rep("ok('ENARM v1.22: autodiagnóstico 82/82 + integridad, chips #f-dif/#f-vol y buscador #f-q', enSelf === '83/83'", "ok('ENARM v1.23: autodiagnóstico 83/83 + integridad, chips #f-dif/#f-vol y buscador #f-q', enSelf === '84/84'", 1)
e2e.rep("ok('ENARM v1.22: caché", "ok('ENARM v1.23: caché", 1)
e2e.rep("// USMLE Assist v1.11,", "// USMLE Assist v1.12,", 1)
e2e.rep("ok('USMLE v1.11 · autodiagnóstico 82/82 + integridad', usSelf === '83/83'", "ok('USMLE v1.12 · autodiagnóstico 83/83 + integridad', usSelf === '84/84'", 1)
e2e.rep("// MIR Assist v1.6, tarjeta en Hub, autodiagnóstico y caché mir-v1.6", "// MIR Assist v1.7, tarjeta en Hub, autodiagnóstico y caché mir-v1.7", 1)
e2e.rep("ok('MIR v1.6 abre en apps/mir/'", "ok('MIR v1.7 abre en apps/mir/'", 1)
e2e.rep("ok('MIR v1.6 · autodiagnóstico 78/78 + integridad', mirSelf === '79/79'", "ok('MIR v1.7 · autodiagnóstico 79/79 + integridad', mirSelf === '80/80'", 1)
e2e.save()

i = Doc("pruebas/e2e_inicio_acceso_planes.cjs")
i.rep("// 5D. ENARM Assist v1.22,", "// 5D. ENARM Assist v1.23,", 1)
i.rep('"ENARM v1.22 mantiene 547 casos', '"ENARM v1.23 mantiene 547 casos', 1)
i.save()

# El plan tiene renglones con saltos distintos: se edita por bytes
f = os.path.join(ROOT, "docs/Resident-Assist-plan.md")
b = io.open(f, "rb").read()
for v, x in [("| v1.22 (82 pruebas, caché `enarm-v1.22`).", "| v1.23 (83 pruebas, caché `enarm-v1.23`)."),
             ("| v1.11 (82 pruebas más integridad, caché `usmle-v1.11`).", "| v1.12 (83 pruebas más integridad, caché `usmle-v1.12`)."),
             ("| v1.6 (78 pruebas más integridad, caché `mir-v1.6`).", "| v1.7 (79 pruebas más integridad, caché `mir-v1.7`).")]:
    assert b.count(v.encode("utf-8")) == 1, v
    b = b.replace(v.encode("utf-8"), x.encode("utf-8"))
io.open(f, "wb").write(b)
print("ok docs/Resident-Assist-plan.md")
