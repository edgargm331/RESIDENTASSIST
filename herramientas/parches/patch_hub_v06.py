#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Hub v0.6: integra ORL v1.0, Oftalmo v1.0 y Radio v1.0 (aprobado por escrito por el medico, 3 dic 2026).
- SPECIALTIES: la tarjeta «soon» con id "oftalmo" (Oftalmologia & ORL & Derma) choca con la app nueva; pasa a
  ser una tarjeta «soon» de Dermatologia con id "derma". Se agregan 3 tarjetas «live» (orl, oftalmo, radio).
- Sube la version visible, CACHE_NAME del sw.js, los contadores estaticos (11 -> 14 activas), e2e, README,
  CLAUDE.md y docs/Resident-Assist-plan.md. No toca apps/orl, apps/oftalmo ni apps/radio.
Uso: patch_hub_v06.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
h = (root / "index.html").read_text(encoding="utf-8")


def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"hub v0.6: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)


# 1) Version visible y contadores (11 -> 14 activas)
rep("Resident Assist v0.5 · Tema Base44", "Resident Assist v0.6 · Tema Base44")
rep('<span class="ver-pill">v0.5 Beta</span>', '<span class="ver-pill">v0.6 Beta</span>')
rep("(Versión Preliminar v0.5)", "(Versión Preliminar v0.6)")
rep('<b id="stat-live">11</b>', '<b id="stat-live">14</b>')
rep('id="pill-live">Activas (11)</button>', 'id="pill-live">Activas (14)</button>')

# 2) Tarjetas: orl, oftalmo y radio «live»; la «soon» de Oftalmologia pasa a Dermatologia
rep('''        {
          id: "uci",''', '''        {
          id: "orl",
          name: "Otorrinolaringología",
          appName: "ORL Assist",
          version: "v1.0",
          status: "live",
          group: "spec",
          href: "./apps/orl/",
          icon: "./apps/orl/icon.svg",
          desc: "Guardia de ORL: HINTS en vértigo agudo, hipoacusia súbita, epistaxis, parálisis de Bell (House-Brackmann), Centor/McIsaac, absceso periamigdalino y audiometría rápida.",
          tags: ["HINTS · Vértigo", "Epistaxis", "Bell · House-Brackmann", "61 pruebas"],
          keywords: ["orl", "otorrinolaringologia", "otorrino", "hints", "vertigo", "epistaxis", "hipoacusia", "bell", "house-brackmann", "centor", "absceso periamigdalino", "audiometria", "oido", "nariz", "garganta"]
        },
        {
          id: "oftalmo",
          name: "Oftalmología",
          appName: "Oftalmo Assist",
          version: "v1.0",
          status: "live",
          group: "spec",
          href: "./apps/oftalmo/",
          icon: "./apps/oftalmo/icon.svg",
          desc: "Urgencias oculares: agudeza visual, ojo rojo con banderas rojas, glaucoma agudo, Ocular Trauma Score, quemadura química, conjuntivitis, pérdida visual súbita y arteritis de células gigantes.",
          tags: ["Glaucoma agudo", "OTS · Trauma", "Ojo rojo", "59 pruebas"],
          keywords: ["oftalmologia", "oftalmo", "ojo", "glaucoma", "conjuntivitis", "trauma ocular", "ots", "quemadura quimica", "ojo rojo", "arteritis", "agudeza visual", "perdida visual"]
        },
        {
          id: "radio",
          name: "Radiología e Imagen",
          appName: "Radio Assist",
          version: "v1.0",
          status: "live",
          group: "spec",
          href: "./apps/radio/",
          icon: "./apps/radio/icon.svg",
          desc: "Imagen e informes: BI-RADS, TI-RADS, Lung-RADS, PI-RADS, LI-RADS, O-RADS, Bosniak, Fleischner, contraste yodado y gadolinio, premedicación, embarazo y radiación, y lectura orientativa con Vision IA.",
          tags: ["BI-RADS · TI-RADS", "Lung-RADS · PI-RADS", "Contraste · Premedicación", "47 pruebas"],
          keywords: ["radiologia", "radio", "imagen", "imagenologia", "birads", "tirads", "lung-rads", "pirads", "lirads", "orads", "bosniak", "fleischner", "contraste", "gadolinio", "premedicacion", "rx"]
        },
        {
          id: "uci",''')
rep('''          id: "oftalmo",
          name: "Oftalmología & ORL & Derma",
          appName: "Especialidades de Consulta",
          version: "Roadmap",
          status: "soon",
          group: "spec",
          desc: "Módulos futuros enchufables para Oftalmología (OTS/glaucoma), ORL (HINTS/epistaxis), Dermatología (FTU/PASI/SCORTEN) e Imagenología (RADS).",
          tags: ["Oftalmo · ORL", "Derma · Radio", "Fase 2"],
          keywords: ["oftalmologia", "orl", "dermatologia", "imagenologia", "radiologia", "birads"]''', '''          id: "derma",
          name: "Dermatología",
          appName: "Derma Assist",
          version: "Roadmap",
          status: "soon",
          group: "spec",
          desc: "Módulo futuro de Dermatología: regla de la palma y unidades de la punta del dedo (FTU), PASI y SCORTEN.",
          tags: ["FTU", "PASI", "SCORTEN", "Fase 2"],
          keywords: ["dermatologia", "derma", "piel", "ftu", "pasi", "scorten", "psoriasis"]''')
(root / "index.html").write_text(h, encoding="utf-8")


def edit(rel, pairs):
    f = root / rel
    t = f.read_text(encoding="utf-8")
    for old, new in pairs:
        assert t.count(old) == 1, f"hub v0.6 {rel}: {old[:80]!r} -> {t.count(old)}"
        t = t.replace(old, new)
    f.write_text(t, encoding="utf-8")


# 3) sw.js del Hub
edit("sw.js", [('const CACHE_NAME = "resident-assist-hub-v0.5";', 'const CACHE_NAME = "resident-assist-hub-v0.6";')])

# 4) e2e: cache del Hub v0.6, 14 activas, tarjetas nuevas y apertura de las 3 apps sin errores JS
edit("pruebas/e2e_ra.cjs", [
    ("// Resident Assist v0.5: Hub + 11 apps en un solo origen", "// Resident Assist v0.6: Hub + 14 apps en un solo origen"),
    ("ok('Hub v0.5 con 11 activas', info.live === '11' && /v0\\.5/.test(info.ver), info.live + ' ' + info.ver);",
     "ok('Hub v0.6 con 14 activas', info.live === '14' && /v0\\.6/.test(info.ver), info.live + ' ' + info.ver);"),
    ("for (const id of ['mg', 'cx', 'gyo', 'mi', 'pedi', 'psiq', 'urg', 'anest', 'geri', 'ritmo', 'tyo']) ok('Hub enlaza",
     "for (const id of ['mg', 'cx', 'gyo', 'mi', 'pedi', 'psiq', 'urg', 'anest', 'geri', 'ritmo', 'orl', 'oftalmo', 'radio', 'tyo']) ok('Hub enlaza"),
    ("['resident-assist-hub-v0.5', 'mg-assist-v1.4',", "['resident-assist-hub-v0.6', 'mg-assist-v1.4',"),
    ("  ok('Sin errores de JavaScript', errs.length === 0, errs.join(' ; '));",
     """  // ORL, Oftalmo y Radio v1.0: tarjetas del Hub, apertura sin errores de JS y claves propias con prefijo
  const nuevas = await hub.evaluate(() => document.body.innerText);
  ok('Hub muestra las tarjetas de ORL, Oftalmo y Radio (y Derma como próxima)', /Otorrinolaringolog/.test(nuevas) && /Oftalmolog/.test(nuevas) && /Radiolog/.test(nuevas) && /Dermatolog/.test(nuevas));
  for (const [id, cache, titulo] of [['orl', 'orl-assist-v1.0', /ORL Assist/], ['oftalmo', 'oftalmo-assist-v1.0', /Oftalmo Assist/], ['radio', 'radio-assist-v1.0', /Radio Assist/]]) {
    const n = await page('/apps/' + id + '/');
    const t = await n.evaluate(() => document.title);
    ok(id + ' v1.0 abre en apps/' + id + '/ (' + t + ')', titulo.test(t));
    const sw = await n.evaluate(async () => (await fetch('./sw.js')).text());
    ok(id + ' declara su propio CACHE_NAME ' + cache, sw.includes('"' + cache + '"'));
    const sucias = Object.keys(await ls(n)).filter((k) => /^ra_v1_(fichas|history|modules|active_ficha)$/.test(k));
    ok(id + ' no escribe claves clínicas sin su prefijo', sucias.length === 0, sucias.join(', '));
  }
  ok('Sin errores de JavaScript', errs.length === 0, errs.join(' ; '));"""),
])

# 5) Documentos
edit("README.md", [
    ("# Resident Assist (`residentassist.app`) — v0.5", "# Resident Assist (`residentassist.app`) — v0.6"),
    ("    ├── geri/  Geri Assist v1.2  (42 pruebas)\n",
     "    ├── geri/  Geri Assist v1.2  (42 pruebas)\n    ├── orl/   ORL Assist v1.0   (61 pruebas)\n    ├── oftalmo/ Oftalmo Assist v1.0 (59 pruebas)\n    ├── radio/ Radio Assist v1.0 (47 pruebas)\n"),
])
edit("CLAUDE.md", [
    ("- **Hub v0.5 (raíz):**", "- **Hub v0.6 (raíz):**"),
    ("| geri | Geri Assist | v1.2 | 42 | D (`KEYS`, `GERI.*`) |",
     "| geri | Geri Assist | v1.2 | 42 | D (`KEYS`, `GERI.*`) |\n| orl | ORL Assist | v1.0 | 61 | A (derivada de MG) |\n| oftalmo | Oftalmo Assist | v1.0 | 59 | A (derivada de MG) |\n| radio | Radio Assist | v1.0 | 47 | A (derivada de MG) |"),
    ("El v33 está en `main` de `tyoassist-v29` y desplegado en Cloudflare (el médico lo confirmó el 3 dic 2026).",
     "El v33 está desplegado en Cloudflare (el médico lo confirmó el 3 dic 2026). **v34 en `main` de `tyoassist-v29` (commit 7d09044) con ORL, Oftalmología y Radiología; falta confirmar despliegue en Cloudflare.**"),
    ("(mg, cx, gyo, mi, pedi, psiq, urg, geri, ritmo con `ra_v1_ritmo_*`)", "(mg, cx, gyo, mi, pedi, psiq, urg, geri, orl, oftalmo, radio, ritmo con `ra_v1_ritmo_*`)"),
])
edit("docs/Resident-Assist-plan.md", [
    ("| v0.5, 11 especialidades activas |", "| v0.6, 14 especialidades activas |"),
    ("| Ritmo | `apps/ritmo/` |",
     "| ORL | `apps/orl/` | v1.0 (61 pruebas), derivada de MG; aprobada por escrito por el médico para publicar (3 dic 2026) |\n| Oftalmo | `apps/oftalmo/` | v1.0 (59 pruebas), derivada de MG; aprobada por escrito para publicar (3 dic 2026) |\n| Radio | `apps/radio/` | v1.0 (47 pruebas), derivada de MG; aprobada por escrito para publicar (3 dic 2026) |\n| Ritmo | `apps/ritmo/` |"),
    ("| Puente | repo `tyoassist-v29` | **v33 desplegado** (commit ae09d06; confirmado en Cloudflare el 3 dic 2026) |",
     "| Puente | repo `tyoassist-v29` | **v33 desplegado** (commit ae09d06; confirmado en Cloudflare el 3 dic 2026). **v34 en `main` (commit 7d09044) con ORL, Oftalmología y Radiología; falta confirmar despliegue en Cloudflare** |"),
    ("\n\n## Pruebas (1 dic, v0.3)", """
7. **Confirmar el despliegue del puente v34** en Cloudflare (ORL, Oftalmología y Radiología; hasta entonces la IA de esas 3 apps no tiene su prompt por especialidad).
8. **Pendientes clínicos del médico (POR PRECISAR):**
   - **ORL:** reducción de prednisona en hipoacusia súbita; esteroide en parálisis de Bell en menores de 16 años.
   - **Oftalmo:** tope de acetazolamida en el día 2; dosis inicial de manitol; tope de prednisona en arteritis de células gigantes (60 u 80 mg); antibiótico del Cuadro Básico para conjuntivitis.
   - **Radio:** premedicación IV pediátrica.
   - **ORL, Oftalmo y Radio:** citar la GPC CENETEC que corresponda en cada protocolo.

## Pruebas (1 dic, v0.3)"""),
])
print("hub v0.6: parche completo")
