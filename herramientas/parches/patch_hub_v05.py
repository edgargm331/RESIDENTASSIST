# Hub v0.4 -> v0.5 (raiz: index.html + sw.js) · 2 dic 2026
# Decision del medico: sus datos de TyO ya quedaron restaurados en
# residentassist.app/apps/tyo/. Este script:
#   1. TyO: cambia su tarjeta de SPECIALTIES a href "./apps/tyo/" y quita el
#      campo "external" (unico marcador de "direccion propia" en el Hub; la
#      insignia y su caso especial en el render de tarjetas vivian del mismo
#      campo, asi que al quitarlo las tarjetas live vuelven todas a la
#      insignia normal "Activa - Offline"). El Hub nunca abria TyO en pestana
#      nueva (no habia target=_blank ni rel= ligados a esta tarjeta): el unico
#      caso especial era "external"/la insignia. El bloque que escribe
#      perfil/tema/puente en tyo_* (función que sincroniza "Ajustes Globales")
#      no depende de s.href ni de s.external: sigue corriendo igual.
#   2. 390 px: la etiqueta de version (.ver-pill) se encimaba con #btn-theme
#      porque el <h1> usaba white-space:nowrap sin limite de ancho propio.
#      Se envuelve "Resident Assist" en un span que si puede truncarse con
#      ellipsis y se deja el pill con flex:none; a <=420px el pill usa menos
#      relleno/letra y el boton "Ajustes" se vuelve solo-icono para dejarle
#      espacio al tema.
#   3. Contraste (axe-core, instalado solo en ra-tools): los 10-12 fallos de
#      color-contrast vivian unicamente dentro de .spec-card.is-soon (las
#      tarjetas "En roadmap", con opacity:0.78 sobre el texto ya al limite).
#      Se agrega un bloque ".spec-card.is-soon { --muted; --warn-ink }" que
#      sube el contraste solo ahi (las tarjetas activas no cambian).
#   4. Version visible v0.4 -> v0.5 en los 3 lugares de index.html + pill +
#      footer; CACHE_NAME de sw.js a resident-assist-hub-v0.5 (su limpieza ya
#      filtraba solo por su propio prefijo "resident-assist-hub-", sin tocar
#      cachés de /apps/). El Hub no tenia autodiagnostico propio: no se agrega
#      (no hay boton/salida de selftest en index.html del Hub).
import sys, pathlib

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")


def patch(rel, pairs):
    p = ROOT / rel
    s = p.read_text(encoding="utf-8")
    for old, new, n in pairs:
        c = s.count(old)
        if c != n:
            sys.exit(f"{rel}: se esperaban {n} de {old[:90]!r} y hay {c}")
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8")
    print("ok", rel)


# ---------------------------------------------------------------------------
# 1. TyO ya no es "direccion propia": href a ./apps/tyo/, se quita "external".
# ---------------------------------------------------------------------------
TYO_OLD = '''          href: "https://tyoassistx.edgargm331.workers.dev/",
          icon: "./img/tyo.svg",
          external: true,'''

TYO_NEW = '''          href: "./apps/tyo/",
          icon: "./img/tyo.svg",'''

patch("index.html", [(TYO_OLD, TYO_NEW, 1)])

# Caso especial en el render de tarjetas: ya ningun elemento de SPECIALTIES
# trae "external", asi que se quita la rama muerta y la insignia "dirección
# propia" (tenía su propio color warn.badge, ahora solo usado por "En
# roadmap" dentro de .is-soon).
BADGE_OLD = ('''              (live ? (s.external ? '<span class="badge warn" title="Todavía en su propia dirección: aún no comparte perfil, puente ni rol con las demás">Activa · dirección propia</span>' : '<span class="badge ok">Activa · Offline</span>') : '<span class="badge warn">En roadmap</span>') +''')
BADGE_NEW = ('''              (live ? '<span class="badge ok">Activa · Offline</span>' : '<span class="badge warn">En roadmap</span>') +''')

patch("index.html", [(BADGE_OLD, BADGE_NEW, 1)])

# ---------------------------------------------------------------------------
# 2. 390 px: .ver-pill se encimaba con #btn-theme. "Resident Assist" pasa a un
#    span truncable (min-width:0 + ellipsis) y el pill no se achica (flex:
#    none); a <=420px el pill usa menos relleno/letra y "Ajustes" se vuelve
#    solo-icono para dejar espacio al boton de tema. Look Base44 intacto.
# ---------------------------------------------------------------------------
HEADER_CSS_OLD = '''    .app-header h1 { font-size: 19px; font-weight: 800; letter-spacing: -0.015em; display: flex; align-items: center; gap: 8px; white-space: nowrap; }
    .ver-pill { font-size: 10.5px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; padding: 2px 8px; border-radius: 999px; background: var(--gold-soft); border: 1px solid var(--gold-line); color: var(--gold-text); }
    .header-actions { display: flex; align-items: center; gap: 8px; flex: none; }'''

HEADER_CSS_NEW = '''    .app-header h1 { font-size: 19px; font-weight: 800; letter-spacing: -0.015em; display: flex; align-items: center; gap: 8px; min-width: 0; }
    .brand-name { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; min-width: 0; }
    .ver-pill { font-size: 10.5px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; padding: 2px 8px; border-radius: 999px; background: var(--gold-soft); border: 1px solid var(--gold-line); color: var(--gold-text); flex: none; white-space: nowrap; }
    .header-actions { display: flex; align-items: center; gap: 8px; flex: none; }
    @media (max-width: 420px) {
      .ver-pill { font-size: 9px; padding: 2px 6px; }
      .hbtn#btn-settings span { display: none; }
      .hbtn#btn-settings { padding: 0; width: 40px; }
    }'''

patch("index.html", [(HEADER_CSS_OLD, HEADER_CSS_NEW, 1)])

HEADER_HTML_OLD = '''          <h1>Resident Assist <span class="ver-pill">v0.4 Beta</span></h1>'''
HEADER_HTML_NEW = '''          <h1><span class="brand-name">Resident Assist</span> <span class="ver-pill">v0.5 Beta</span></h1>'''

patch("index.html", [(HEADER_HTML_OLD, HEADER_HTML_NEW, 1)])

# ---------------------------------------------------------------------------
# 3. Contraste (axe-core color-contrast, instalado solo en ra-tools): los
#    fallos vivian todos dentro de .spec-card.is-soon (tarjetas "En roadmap"
#    con opacity:0.78 sobre --muted/--warn-ink, ya al limite sin esa capa).
#    Se sube el contraste solo ahi (variables propias, mismo fondo, mismo
#    acento dorado, mismo layout). Las tarjetas activas no cambian.
# ---------------------------------------------------------------------------
CONTRAST_OLD = '''    .spec-card.is-soon { opacity: 0.78; background: var(--bg-alt); }'''
CONTRAST_NEW = '''    .spec-card.is-soon { opacity: 0.78; background: var(--bg-alt); --muted: #a8a29a; }
    body:not(.dark) .spec-card.is-soon { --muted: #453e34; --warn-ink: #603a00; }'''

patch("index.html", [(CONTRAST_OLD, CONTRAST_NEW, 1)])

# ---------------------------------------------------------------------------
# 4. Version visible v0.4 -> v0.5 (quedan 11 activas: no se agrega tarjeta,
#    solo se corrige la de TyO) + CACHE_NAME de sw.js. La limpieza de sw.js ya
#    filtraba solo por su propio prefijo "resident-assist-hub-": sin cambios.
#    El Hub no tiene autodiagnostico propio (no hay boton/salida de selftest
#    en index.html): no se agrega prueba aqui, queda en pruebas/e2e_ra.cjs.
# ---------------------------------------------------------------------------
patch("index.html", [
    ('       Resident Assist v0.4 · Tema Base44 (residentassist.app)',
     '       Resident Assist v0.5 · Tema Base44 (residentassist.app)', 1),
    ('<strong>Resident Assist · residentassist.app</strong> (Versión Preliminar v0.4)<br/>',
     '<strong>Resident Assist · residentassist.app</strong> (Versión Preliminar v0.5)<br/>', 1),
])

patch("sw.js", [
    ('const CACHE_NAME = "resident-assist-hub-v0.4";',
     'const CACHE_NAME = "resident-assist-hub-v0.5";', 1),
])

# ---------------------------------------------------------------------------
# 5. pruebas/e2e_ra.cjs: Hub v0.5, cache resident-assist-hub-v0.5, TyO ya no es
#    "direccion propia" (ahora se verifica que ninguna tarjeta enlace fuera
#    del origen, TyO incluido) y se agrega su link ./apps/tyo/ al for() que ya
#    revisaba los demas ids.
# ---------------------------------------------------------------------------
patch("pruebas/e2e_ra.cjs", [
    ("// Resident Assist v0.4: Hub + 11 apps en un solo origen + puente local (pruebas/puente_local.mjs). Uso: node pruebas/e2e_ra.cjs",
     "// Resident Assist v0.5: Hub + 11 apps en un solo origen + puente local (pruebas/puente_local.mjs). Uso: node pruebas/e2e_ra.cjs", 1),
    ("  const info = await hub.evaluate(() => ({ live: document.getElementById('stat-live').textContent, links: [...document.querySelectorAll('[data-launch]')].map((a) => a.getAttribute('href')), propia: [...document.querySelectorAll('.badge')].filter((x) => /dirección propia/.test(x.textContent)).length, ver: document.querySelector('.ver-pill').textContent }));\n"
     "  ok('Hub v0.4 con 11 activas', info.live === '11' && /v0\\.4/.test(info.ver), info.live + ' ' + info.ver);\n"
     "  for (const id of ['mg', 'cx', 'gyo', 'mi', 'pedi', 'psiq', 'urg', 'anest', 'geri', 'ritmo']) ok('Hub enlaza ./apps/' + id + '/', info.links.includes('./apps/' + id + '/'));\n"
     "  ok('TyO sigue en su dirección (única con «dirección propia»)', info.links.includes('https://tyoassistx.edgargm331.workers.dev/') && info.propia === 1, 'avisos: ' + info.propia);",
     "  const info = await hub.evaluate(() => ({ live: document.getElementById('stat-live').textContent, links: [...document.querySelectorAll('[data-launch]')].map((a) => a.getAttribute('href')), ver: document.querySelector('.ver-pill').textContent }));\n"
     "  ok('Hub v0.5 con 11 activas', info.live === '11' && /v0\\.5/.test(info.ver), info.live + ' ' + info.ver);\n"
     "  for (const id of ['mg', 'cx', 'gyo', 'mi', 'pedi', 'psiq', 'urg', 'anest', 'geri', 'ritmo', 'tyo']) ok('Hub enlaza ./apps/' + id + '/', info.links.includes('./apps/' + id + '/'));\n"
     "  ok('Ninguna tarjeta del Hub enlaza fuera del origen', info.links.every((h) => h.startsWith('./') || h.startsWith('/')), info.links.join(', '));",
     1),
    ("  await hub.reload(); await mg.reload(); await urg.reload(); await geri.reload(); await anest.reload(); await tyo.reload(); await ritmo.reload(); await hub.waitForTimeout(3000);\n"
     "  const keys = await hub.evaluate(() => caches.keys());\n"
     "  ok('Cachés separados (Hub, MG, Urg, Geri, Anest, TyO, Ritmo)', ['resident-assist-hub-v0.4', 'mg-assist-v1.1', 'urg-assist-v1.1', 'geri-assist-v1.1', 'anest-assist-v1.2', 'tyo-assist-v65', 'ritmo-v1.0'].every((k) => keys.includes(k)), keys.join(', '));",
     "  await hub.reload(); await mg.reload(); await urg.reload(); await geri.reload(); await anest.reload(); await tyo.reload(); await ritmo.reload(); await hub.waitForTimeout(3000);\n"
     "  const keys = await hub.evaluate(() => caches.keys());\n"
     "  ok('Cachés separados (Hub, MG, Urg, Geri, Anest, TyO, Ritmo)', ['resident-assist-hub-v0.5', 'mg-assist-v1.1', 'urg-assist-v1.1', 'geri-assist-v1.1', 'anest-assist-v1.2', 'tyo-assist-v65', 'ritmo-v1.0'].every((k) => keys.includes(k)), keys.join(', '));",
     1),
])

# ---------------------------------------------------------------------------
# 6. Docs: CLAUDE.md (la dirección vieja de TyO queda solo como respaldo del
#    médico; Hub v0.5), README.md (árbol, tabla de claves y texto de mudanza),
#    docs/Resident-Assist-plan.md (tabla publicada, TyO migrado, pendiente
#    "Mudar TyO" resuelto, 390 px y contraste resueltos, chip de paciente
#    sigue pendiente porque vive en las apps) y docs/TRASPASO.md igual.
# ---------------------------------------------------------------------------
patch("CLAUDE.md", [
    ('- **TyO original:** `tyoassistx.edgargm331.workers.dev`.',
     '- **TyO original:** `tyoassistx.edgargm331.workers.dev`, se conserva solo como respaldo propio del médico (sus datos ya se migraron a `apps/tyo/`; el Hub abre `./apps/tyo/`).', 1),
    ('- **Hub v0.3 (raíz):** `index.html`, `sw.js`, `manifest.json`, `404.html`, `CNAME`, `.nojekyll` e `img/`.',
     '- **Hub v0.5 (raíz):** `index.html`, `sw.js`, `manifest.json`, `404.html`, `CNAME`, `.nojekyll` e `img/`.', 1),
])

patch("README.md", [
    ('# Resident Assist (`residentassist.app`) — v0.3',
     '# Resident Assist (`residentassist.app`) — v0.5', 1),
    ('    └── tyo/   TyO Assist v65    (80 pruebas; lista para la mudanza)',
     '    └── tyo/   TyO Assist v65    (80 pruebas)', 1),
    ('TyO ya está copiada en `apps/tyo/`, pero el Hub la sigue abriendo en `tyoassistx.edgargm331.workers.dev` (etiqueta «dirección propia») hasta que pases tus datos con el respaldo cifrado. Después se cambia la tarjeta a `./apps/tyo/`.',
     'TyO ya vive en `apps/tyo/` y el Hub abre su tarjeta ahí (`./apps/tyo/`); sus datos se migraron el 2 dic 2026. `tyoassistx.edgargm331.workers.dev` se conserva solo como respaldo propio del médico.', 1),
    ('- TyO conserva sus claves `tyo_` para siempre. El Hub ya escribe el perfil y el puente también en `tyo_*`, para cuando TyO se mude aquí.',
     '- TyO conserva sus claves `tyo_` para siempre. El Hub escribe el perfil y el puente también en `tyo_*`.', 1),
    ('## Mudar TyO (cuando quieras)\n\n'
     '1. En `tyoassistx.edgargm331.workers.dev` → Ajustes → Respaldo cifrado → crea el respaldo.\n'
     '2. Abre `residentassist.app/apps/tyo/` → Ajustes → Respaldo cifrado → recupéralo con la misma contraseña.\n'
     '3. Revisa que estén tu perfil, la receta, el rol y los pacientes. Avísale a Claude para cambiar la tarjeta del Hub; la dirección vieja sigue funcionando.',
     '## TyO ya migrada\n\n'
     'Sus datos se recuperaron en `residentassist.app/apps/tyo/` (respaldo cifrado hecho el 2 dic 2026); perfil, receta, rol y pacientes revisados por el médico. `tyoassistx.edgargm331.workers.dev` sigue respondiendo, pero solo como copia de respaldo: ya no es la dirección que usa el Hub.', 1),
])

patch("docs/Resident-Assist-plan.md", [
    ('| Hub | repo `edgargm331/residentassist` (GitHub Pages) → `https://residentassist.app/` | v0.4, 11 especialidades activas |',
     '| Hub | repo `edgargm331/residentassist` (GitHub Pages) → `https://residentassist.app/` | v0.5, 11 especialidades activas |', 1),
    ('| TyO | `apps/tyo/` (copia de la v65, lista para la mudanza) · el Hub sigue abriendo `tyoassistx.edgargm331.workers.dev` | v65 |',
     '| TyO | `apps/tyo/`, el Hub abre `./apps/tyo/`; datos migrados el 2 dic 2026 por el médico desde `tyoassistx.edgargm331.workers.dev` (se conserva solo como respaldo propio) | v65 |', 1),
    ('2. **Mudar TyO:**\n'
     '   1. Respaldo cifrado en `tyoassistx`.\n'
     '   2. Recuperarlo en `residentassist.app/apps/tyo/`.\n'
     '   3. Revisar que estén perfil, receta, rol y pacientes.\n'
     '   4. Cambiar la tarjeta del Hub a `./apps/tyo/`.',
     '2. ~~**Mudar TyO**~~ hecha (2 dic 2026): respaldo recuperado en `residentassist.app/apps/tyo/`, perfil/receta/rol/pacientes revisados por el médico, tarjeta del Hub en `./apps/tyo/`.', 1),
    ('5. **Ya venían así:**\n'
     '   - Con 390 px, la etiqueta de versión del Hub se encima con el botón de tema.\n'
     '   - El chip de paciente de las apps v1.x no se actualiza al abrirlas.\n'
     '   - El Hub tiene contrastes bajos según axe.',
     '5. ~~**390 px del Hub**~~ y ~~**contrastes bajos del Hub (axe)**~~ hechas en Hub v0.5 (2 dic 2026).\n'
     '6. **Ya venía así:** el chip de paciente de las apps v1.x no se actualiza al abrirlas (vive en cada app, no en el Hub).', 1),
])

patch("docs/TRASPASO.md", [
    ('4. **Mudar TyO:** respaldo cifrado en tyoassistx.edgargm331.workers.dev → recuperarlo en residentassist.app/apps/tyo/ → revisar perfil, receta, rol y pacientes → cambiar la tarjeta del Hub a `./apps/tyo/`.\n'
     '5. **Hub v0.5:** a 390 px la etiqueta de versión se encima con el botón de tema; contrastes bajos según axe; el chip de paciente de las apps v1.x no se actualiza al abrirlas. (Ritmo v1.0 ya se agregó en Hub v0.4.)',
     '4. ~~**Mudar TyO**~~ hecha (2 dic 2026): respaldo recuperado en `residentassist.app/apps/tyo/`, perfil/receta/rol/pacientes revisados por el médico, tarjeta del Hub en `./apps/tyo/`.\n'
     '5. ~~**390 px del Hub**~~ y ~~**contrastes bajos del Hub (axe)**~~ hechas en Hub v0.5 (2 dic 2026).\n'
     '6. **Ya venía así:** el chip de paciente de las apps v1.x no se actualiza al abrirlas (vive en cada app, no en el Hub).', 1),
])

print("hub: v0.4 -> v0.5 ok (TyO en ./apps/tyo/, 390 px, contraste de .is-soon, CACHE_NAME, e2e_ra.cjs y docs actualizados)")
