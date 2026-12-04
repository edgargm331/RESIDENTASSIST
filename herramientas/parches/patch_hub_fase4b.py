#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fase 4b: actualiza Hub (index.html), README.md, CLAUDE.md, docs/Resident-Assist-plan.md,
docs/PLAN-NUCLEO.md y pruebas/e2e_ra.cjs tras migrar las 7 apps de Plantilla A a RACore 1.0.
Uso: patch_hub_fase4b.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")


class Doc:
    def __init__(self, rel):
        self.p = root / rel
        with open(self.p, encoding="utf-8", newline="") as f:
            self.t = f.read()
        CR, LF = chr(13), chr(10)
        self.crlf = (CR + LF) in self.t
        self.t = self.t.replace(CR + LF, LF)
        self.rel = rel

    def rep(self, old, new, count=1):
        c = self.t.count(old)
        assert c == count, f"{self.rel}: se esperaban {count} y hay {c}: {old[:90]!r}"
        self.t = self.t.replace(old, new)

    def save(self):
        with open(self.p, "w", encoding="utf-8", newline="") as f:
            f.write(self.t.replace(chr(10), chr(13) + chr(10)) if self.crlf else self.t)


# ---------------------------------------------------------------- index.html (Hub)
h = Doc("index.html")
h.rep('appName: "Cx Assist",\n          version: "v1.5",', 'appName: "Cx Assist",\n          version: "v1.6",')
h.rep('"ERAS · ATLS", "42 pruebas"', '"ERAS · ATLS", "44 pruebas"')
h.rep('appName: "GyO Assist",\n          version: "v1.4",', 'appName: "GyO Assist",\n          version: "v1.5",')
h.rep('"Candado 3T", "43 pruebas"', '"Candado 3T", "45 pruebas"')
h.rep('appName: "MI Assist",\n          version: "v1.4",', 'appName: "MI Assist",\n          version: "v1.5",')
h.rep('"CAD / Insulina", "45 pruebas"', '"CAD / Insulina", "47 pruebas"')
h.rep('appName: "Pedi Assist",\n          version: "v1.4",', 'appName: "Pedi Assist",\n          version: "v1.5",')
h.rep('"Crup / Asma", "47 pruebas"', '"Crup / Asma", "49 pruebas"')
h.rep('appName: "ORL Assist",\n          version: "v1.0",', 'appName: "ORL Assist",\n          version: "v1.1",')
h.rep('"Bell · House-Brackmann", "61 pruebas"', '"Bell · House-Brackmann", "63 pruebas"')
h.rep('appName: "Oftalmo Assist",\n          version: "v1.0",', 'appName: "Oftalmo Assist",\n          version: "v1.1",')
h.rep('"Ojo rojo", "59 pruebas"', '"Ojo rojo", "61 pruebas"')
h.rep('appName: "Radio Assist",\n          version: "v1.0",', 'appName: "Radio Assist",\n          version: "v1.1",')
h.rep('"Contraste · Premedicación", "47 pruebas"', '"Contraste · Premedicación", "49 pruebas"')
h.save()

# ---------------------------------------------------------------- README.md
r = Doc("README.md")
r.rep("cx/    Cx Assist v1.5    (42 pruebas)", "cx/    Cx Assist v1.6    (44 pruebas)")
r.rep("gyo/   GyO Assist v1.4   (43 pruebas)", "gyo/   GyO Assist v1.5   (45 pruebas)")
r.rep("mi/    MI Assist v1.4    (45 pruebas)", "mi/    MI Assist v1.5    (47 pruebas)")
r.rep("pedi/  Pedi Assist v1.4  (47 pruebas)", "pedi/  Pedi Assist v1.5  (49 pruebas)")
r.rep("orl/   ORL Assist v1.0   (61 pruebas)", "orl/   ORL Assist v1.1   (63 pruebas)")
r.rep("oftalmo/ Oftalmo Assist v1.0 (59 pruebas)", "oftalmo/ Oftalmo Assist v1.1 (61 pruebas)")
r.rep("radio/ Radio Assist v1.0 (47 pruebas)", "radio/ Radio Assist v1.1 (49 pruebas)")
r.save()

# ---------------------------------------------------------------- CLAUDE.md
c = Doc("CLAUDE.md")
c.rep("| gyo | GyO Assist | v1.4 | 43 | A |", "| gyo | GyO Assist | v1.5 | 45 | A |")
c.rep("| mi | MI Assist | v1.4 | 45 | A |", "| mi | MI Assist | v1.5 | 47 | A |")
c.rep("| pedi | Pedi Assist | v1.4 | 47 | A |", "| pedi | Pedi Assist | v1.5 | 49 | A |")
c.rep("| cx | Cx Assist | v1.5 | 42 | A |", "| cx | Cx Assist | v1.6 | 44 | A |")
c.rep("| orl | ORL Assist | v1.0 | 61 | A (derivada de MG) |", "| orl | ORL Assist | v1.1 | 63 | A (derivada de MG) |")
c.rep("| oftalmo | Oftalmo Assist | v1.0 | 59 | A (derivada de MG) |", "| oftalmo | Oftalmo Assist | v1.1 | 61 | A (derivada de MG) |")
c.rep("| radio | Radio Assist | v1.0 | 47 | A (derivada de MG) |", "| radio | Radio Assist | v1.1 | 49 | A (derivada de MG) |")
c.save()

# ---------------------------------------------------------------- docs/Resident-Assist-plan.md
p = Doc("docs/Resident-Assist-plan.md")
p.rep("v1.4 (43 pruebas, sin folio ni «Elabora» hacia la IA)", "v1.5 (45 pruebas, núcleo RACore 1.0 y modo seguro offline)")
p.rep("v1.4 (45 pruebas, sin folio ni «Elabora» hacia la IA)", "v1.5 (47 pruebas, núcleo RACore 1.0 y modo seguro offline)")
p.rep("v1.4 (47 pruebas, sin folio ni «Elabora» hacia la IA)", "v1.5 (49 pruebas, núcleo RACore 1.0 y modo seguro offline)")
p.rep("v1.5 (42 pruebas, sin folio ni «Elabora» hacia la IA)", "v1.6 (44 pruebas, núcleo RACore 1.0 y modo seguro offline)")
p.rep("v1.0 (61 pruebas), derivada de MG; aprobada por escrito por el médico para publicar (3 dic 2026)",
      "v1.1 (63 pruebas, núcleo RACore 1.0 y modo seguro offline), derivada de MG")
p.rep("v1.0 (59 pruebas), derivada de MG; aprobada por escrito para publicar (3 dic 2026)",
      "v1.1 (61 pruebas, núcleo RACore 1.0 y modo seguro offline), derivada de MG")
p.rep("v1.0 (47 pruebas), derivada de MG; aprobada por escrito para publicar (3 dic 2026)",
      "v1.1 (49 pruebas, núcleo RACore 1.0 y modo seguro offline), derivada de MG")
p.rep("Cx 42/42 (v1.5, privacidad hacia la IA), GyO 43/43 (v1.4, privacidad hacia la IA), MI 45/45 (v1.4, privacidad hacia la IA), Pedi 47/47 (v1.4, privacidad hacia la IA)",
      "Cx 44/44 (v1.6, RACore 1.0), GyO 45/45 (v1.5, RACore 1.0), MI 47/47 (v1.5, RACore 1.0), Pedi 49/49 (v1.5, RACore 1.0), ORL 63/63 (v1.1, RACore 1.0), Oftalmo 61/61 (v1.1, RACore 1.0), Radio 49/49 (v1.1, RACore 1.0)")
p.save()

# ---------------------------------------------------------------- docs/PLAN-NUCLEO.md
pn = Doc("docs/PLAN-NUCLEO.md")
pn.rep("- **Fase 4b:** cx, gyo, mi, pedi, orl, oftalmo y radio en paralelo. Las tarjetas del Hub se actualizan en un solo script al final.",
       "- ~~**Fase 4b:**~~ hecha (3 dic 2026): cx v1.6, gyo v1.5, mi v1.5, pedi v1.5, orl v1.1, oftalmo v1.1 y radio v1.1 usan `RACore 1.0` con modo seguro sin núcleo; tarjetas del Hub actualizadas.")
pn.save()

# ---------------------------------------------------------------- pruebas/e2e_ra.cjs
e = Doc("pruebas/e2e_ra.cjs")
e.rep("['orl', 'orl-assist-v1.0', /ORL Assist/], ['oftalmo', 'oftalmo-assist-v1.0', /Oftalmo Assist/], ['radio', 'radio-assist-v1.0', /Radio Assist/]",
      "['orl', 'orl-assist-v1.1', /ORL Assist/], ['oftalmo', 'oftalmo-assist-v1.1', /Oftalmo Assist/], ['radio', 'radio-assist-v1.1', /Radio Assist/]")
e.rep("  await ctxB.close();\n  ok('Sin errores de JavaScript', errs.length === 0, errs.join(' ; '));", """  await ctxB.close();
  // Fase 4b: las 7 apps restantes de Plantilla A cargan RACore 1.0, lo cachean en sw.js y abren sin red ni errores con /core/** bloqueado
  const extraA = [
    ['cx', 'cx-assist-v1.6', /Cx Assist/],
    ['gyo', 'gyo-assist-v1.5', /GyO Assist/],
    ['mi', 'mi-assist-v1.5', /MI Assist/],
    ['pedi', 'pedi-assist-v1.5', /Pedi Assist/],
    ['orl', 'orl-assist-v1.1', /ORL Assist/],
    ['oftalmo', 'oftalmo-assist-v1.1', /Oftalmo Assist/],
    ['radio', 'radio-assist-v1.1', /Radio Assist/]
  ];
  const pagesA = {};
  for (const [id, cache, tit] of extraA) {
    pagesA[id] = await page('/apps/' + id + '/');
    await pagesA[id].waitForTimeout(400);
    await pagesA[id].reload();
    await pagesA[id].waitForTimeout(500);
    const hasCoreCache = await hub.evaluate(async (cn) => {
      try { return (await (await caches.open(cn)).keys()).map((q) => new URL(q.url).pathname).includes('/core/ra-core-1.0.js'); } catch (_) { return false; }
    }, cache);
    ok(id + ': la caché ' + cache + ' contiene /core/ra-core-1.0.js', hasCoreCache);
  }
  await ctx.setOffline(true);
  for (const [id, , tit] of extraA) {
    let st = 'sin datos';
    try { await pagesA[id].reload(); await pagesA[id].waitForTimeout(600); st = await pagesA[id].evaluate(() => typeof window.RACore + ' ' + (window.RACore && window.RACore.version) + ' ' + document.title); } catch (x) { st = 'error: ' + x.message; }
    ok(id + ' sin red: recarga con window.RACore definido', /^object 1\\./.test(st) && tit.test(st), st);
  }
  await ctx.setOffline(false);
  const ctxB4b = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
  for (const [id, , tit] of extraA) {
    const p4 = await ctxB4b.newPage();
    p4.on('pageerror', (x) => errs.push(id + '-sin-nucleo: ' + x.message));
    await p4.route('**/core/**', (q) => q.abort());
    await p4.goto(BASE + '/apps/' + id + '/'); await p4.waitForTimeout(600);
    const sinRac = await p4.evaluate((reSrc) => typeof window.RACore === 'undefined' && new RegExp(reSrc).test(document.title), tit.source);
    ok(id + ' con /core/** bloqueado: abre sin RACore ni errores de JS', sinRac);
    await p4.close();
  }
  await ctxB4b.close();
  ok('Sin errores de JavaScript', errs.length === 0, errs.join(' ; '));""")
e.save()
print("hub/docs/e2e fase 4b aplicado")
