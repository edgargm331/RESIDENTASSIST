#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""E2E del Hub v0.16: 19 activas y caso basico de ENARM Assist v1.0 (caché enarm-v1.0, sin red, solo ra_v1_enarm_*).
Uso: patch_e2e_v0.16_enarm.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
p = root / "pruebas" / "e2e_ra.cjs"
t = p.read_text(encoding="utf-8")


def rep(old, new, count=1):
    global t
    c = t.count(old)
    assert c == count, f"e2e v0.16: se esperaban {count} y hay {c}: {old[:90]!r}"
    t = t.replace(old, new)


rep("// Resident Assist v0.15: Hub + 18 apps", "// Resident Assist v0.16: Hub + 19 apps")
rep("ok('Hub v0.15 con 18 activas', info.live === '18' && /v0.15/.test(info.ver)",
    "ok('Hub v0.16 con 19 activas', info.live === '19' && /v0.16/.test(info.ver)")
rep("'receta', 'tyo', 'study']) ok('Hub enlaza", "'receta', 'tyo', 'study', 'enarm']) ok('Hub enlaza")
rep("'resident-assist-hub-v0.15'", "'resident-assist-hub-v0.16'", 2)
rep("ok('Hub: la caché v0.15 contiene", "ok('Hub: la caché v0.16 contiene")
rep("""  // MG v1.5.2: núcleo RACore 1.0 (caché, sin red y con el núcleo bloqueado)""",
    """  // ENARM Assist v1.0: tarjeta en Hub, abre sin errores, autodiagnóstico 49/49, caché enarm-v1.0 (index, esquema, núcleo y 7 JSON), sin red y solo ra_v1_enarm_*
  ok('Hub muestra la tarjeta de ENARM Assist', /ENARM Assist/i.test(nuevas) && /Preparación ENARM/i.test(nuevas));
  {
    const enPage = await page('/apps/enarm/');
    await enPage.waitForSelector('.nav-btn[data-tab="hoy"]', { timeout: 6000 });
    const enInfo = await enPage.evaluate(() => ({ title: document.title }));
    ok('ENARM v1.0 abre en apps/enarm/', /ENARM Assist/.test(enInfo.title), JSON.stringify(enInfo));
    const enSelf = await enPage.evaluate(async () => { try { const r = await window.ENARM_SELF_TEST_RUN(); return r && (r.filter((x) => x.pass).length + '/' + r.length); } catch (x) { return 'error: ' + x.message; } });
    ok('ENARM: autodiagnóstico 49/49 + integridad', enSelf === '50/50', String(enSelf));
    await enPage.reload(); await enPage.waitForTimeout(800);
    await enPage.evaluate(() => navigator.serviceWorker.ready);
    await enPage.waitForTimeout(600);
    const enCache = await enPage.evaluate(async () => { try { return (await (await caches.open('enarm-v1.0')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
    ok('ENARM: caché enarm-v1.0 con index, esquema, núcleo y bancos', ['/apps/enarm/', '/apps/enarm/enarm-schema-1.0.js', '/core/ra-core-1.1.js', '/apps/enarm/data/manifest-index.json', '/apps/enarm/data/srs-perlas-mx.json', '/apps/enarm/data/ingles-medico.json'].every((x) => enCache.includes(x) || enCache.includes(x + 'index.html')), enCache.join(', '));
    await ctx.setOffline(true);
    let enOff = 'sin datos';
    try { await enPage.reload(); await enPage.waitForTimeout(800); enOff = await enPage.evaluate(() => document.title); } catch (x) { enOff = 'error: ' + x.message; }
    await ctx.setOffline(false);
    ok('ENARM sin red: recarga desde la caché', /ENARM Assist/.test(enOff), enOff);
    const enSucias = await enPage.evaluate(() => Object.keys(localStorage).filter((k) => /enarm/.test(k) && !k.startsWith('ra_v1_enarm_')));
    ok('ENARM no escribe claves fuera de ra_v1_enarm_*', enSucias.length === 0, enSucias.join(', '));
  }
  // MG v1.5.2: núcleo RACore 1.0 (caché, sin red y con el núcleo bloqueado)""")
p.write_text(t, encoding="utf-8")
print("E2E v0.16 aplicado")
