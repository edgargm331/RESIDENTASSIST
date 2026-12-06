# e2e: Study v0.9, ENARM v1.4 y USMLE v1.2 (RA_FLOW 1.0): cachés, autodiagnósticos y «Estudiar ahora» con pantalla enfocada.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ra_flow import ROOT, rd, wr, rep
P = os.path.join(ROOT, "pruebas", "e2e_ra.cjs")
s = rd(P)
s = rep(s, "caches.open('study-v0.8')", "caches.open('study-v0.9')")
s = rep(s, "ok('Study: caché study-v0.8 contiene", "ok('Study: caché study-v0.9 contiene")
s = rep(s, "caches.open('enarm-v1.3')", "caches.open('enarm-v1.4')")
s = rep(s, "ok('ENARM: caché enarm-v1.3 con", "ok('ENARM: caché enarm-v1.4 con")
s = rep(s, "caches.open('usmle-v1.1')", "caches.open('usmle-v1.2')")
s = rep(s, "ok('USMLE: caché usmle-v1.1 con", "ok('USMLE: caché usmle-v1.2 con")
s = rep(s, "ok('ENARM: autodiagnóstico 57/57 + integridad', enSelf === '58/58', String(enSelf));", "ok('ENARM: autodiagnóstico 63/63 + integridad', enSelf === '64/64', String(enSelf));")
s = rep(s, "ok('USMLE: autodiagnóstico 60/60 + integridad', usSelf === '61/61', String(usSelf));", "ok('USMLE: autodiagnóstico 66/66 + integridad', usSelf === '67/67', String(usSelf));")
FOCO = """    const %(v)sFoco = await %(p)s.evaluate(async () => {
      document.querySelector('.nav-btn[data-tab="%(home)s"]').click(); await new Promise((r) => setTimeout(r, 300));
      document.getElementById('btn-estudiar').click(); await new Promise((r) => setTimeout(r, 400));
      const r = { foco: document.body.classList.contains('ra-foco'), nav: getComputedStyle(document.querySelector('.bottom-nav')).display, sesion: !!localStorage.getItem('ra_v1_%(app)s_sesion'), x: !!document.querySelector('.tab-panel.active [data-ra-x]') };
      document.querySelector('.tab-panel.active [data-ra-x]').click(); await new Promise((r) => setTimeout(r, 300));
      document.querySelector('.nav-btn[data-tab="%(home)s"]').click(); await new Promise((r) => setTimeout(r, 300));
      r.vuelve = !document.body.classList.contains('ra-foco') && !!document.querySelector('[%(cont)s]');
      return r;
    });
    ok('%(nom)s: «Estudiar ahora» abre la pantalla enfocada (sin pestañas), guarda ra_v1_%(app)s_sesion y ofrece «Continuar»', %(v)sFoco.foco && %(v)sFoco.nav === 'none' && %(v)sFoco.sesion && %(v)sFoco.x && %(v)sFoco.vuelve, JSON.stringify(%(v)sFoco));
"""
s = rep(s, "    ok('Study v0.8: pestaña Plan sincroniza 14 días con Ritmo y enlace directo', stSynced);\n",
        "    ok('Study v0.8: pestaña Plan sincroniza 14 días con Ritmo y enlace directo', stSynced);\n" + FOCO % dict(v="st", p="stPage", home="inicio", app="study", cont="data-reanudar", nom="Study v0.9"))
s = rep(s, "    ok('ENARM: autodiagnóstico 63/63 + integridad', enSelf === '64/64', String(enSelf));\n",
        "    ok('ENARM: autodiagnóstico 63/63 + integridad', enSelf === '64/64', String(enSelf));\n" + FOCO % dict(v="en", p="enPage", home="hoy", app="enarm", cont="data-continuar", nom="ENARM v1.4"))
s = rep(s, "    ok('USMLE: autodiagnóstico 66/66 + integridad', usSelf === '67/67', String(usSelf));\n",
        "    ok('USMLE: autodiagnóstico 66/66 + integridad', usSelf === '67/67', String(usSelf));\n" + FOCO % dict(v="us", p="usPage", home="hoy", app="usmle", cont="data-continuar", nom="USMLE v1.2"))
wr(P, s)
print("ok e2e")
