---
paths:
  - "apps/**"
---

# Al tocar una app de apps/

- Cada `index.html` es autocontenido y grande: busca con Grep (con número de línea) y lee por fragmentos.
- Dónde vive cada cosa según la plantilla:
  - **A (mg, cx, gyo, mi, pedi):** `APP_META` (id, version, prefix), `K()` = compartido, `KA()` = propio (`ra_v1_<id>_…`), helpers `raIsShared`, `raBackupTarget`, `raBridgeText`, `raRolRead`/`raRolMerge`, `raMigrateLegacy`; pruebas en el arreglo `tests` antes de `let ok = 0; const fails = [];`.
  - **B (psiq):** `STORAGE_KEYS`, objeto `LS`, `raDoctorGet/Set`, `raBridgeGet/Set`, `raRolPsiq`; pruebas en `runDeterministicTests()` (arreglo `[nombre, fn]`).
  - **C (urg):** `KEYS`, `lsGet/lsSet`, `raDoctorGet/Set`, `getAiConfig`, `raRolUrg`; pruebas con `check("NN. …")` en `runDeterministicTests()`.
  - **D (geri):** `KEYS`, `getDocProfile`, `raAiGet`, `raRolGeri`; pruebas en `runSelfTests()`.
  - **E (anest):** `ANEST_CFG`, `lsGet/lsSet` con `RA_SHARED_MAP`; pruebas `t("NN. …")`, expuestas en `window.ANEST_SELF_TEST`.
  - **ritmo:** varios archivos: `motor.js` (lógica pura), `app.js` (estado, Hoy, Rutinas, Enfoque), `vistas.js` (lo demás), `selftest.js` (`window.RITMO_PRUEBAS`, con `aislado(datos, fn)` para no tocar lo del médico). `RITMO_CFG`; al subir versión cambia también el `?v=` en `index.html` y en `sw.js`. Lo que se ve en otras apps (qué toca cada día, rol, avisos, `.ics`) vive en `core/ra-ritmo-1.0.js`.
  - **tyo:** la fuente vigente es `apps/tyo/` y se cambia aquí con su parche (`herramientas/parches/patch_tyo_vNN.py`, o el del lote si el cambio toca varias apps), como las demás; la TyO original (`tyoassistx.edgargm331.workers.dev`) queda solo como respaldo del médico. `TYO_CFG`, claves `tyo_*` para siempre (`tyo_fichas_v2`; el puente en `tyo_proxy_url` y `tyo_proxy_token`); sus peticiones de texto van sin especialidad, idénticas al v31, y el Escriba manda `specialty: "tyo"`; pruebas con `addTest(nombre, ok, detalle)` en `selftest.js`.
- **Sin internet:** Cloudflare redirige `…/index.html` a la carpeta; en `sw.js` la página obligatoria es `"./"` y sin red se cae en `cache.match("./")`, nunca en `"./index.html"`. Lo vigila `pruebas/sw-sin-internet.test.cjs` (corre en GitHub) y, en navegador, `pruebas/e2e_sin_internet.cjs`; con `BASE=https://residentassist.app` revisa lo publicado.
- **receta:** al subir versión cambian también `V` y las huellas en `sw.js`, y los cinco `?v=` de `index.html` (catálogo, plantillas, pruebas, `principal.js` y `principal.css`). Cualquier cambio en esos archivos obliga a subir versión: con la misma, el teléfono ya no los vuelve a pedir.
- **Página principal** (`docs/PLAN-PAGINA-PRINCIPAL.md`): el Recetario abre las 15 especialidades en marcos y toca sus botones (`[data-qact]`, `[data-calc]`…), sus pestañas (`.nav-btn[data-tab]`, `.tab-panel`) y su campo de nota. Si cambias uno de esos nombres, ajusta `ES` o `CAMPO_NOTA` en `apps/receta/principal.js`; lo vigila `pruebas/principal.test.cjs`. No pongas `frame-ancestors` ni código que impida abrir una app dentro de otra página del sitio.
- Al subir versión: textos visibles, configuración de la app, `CACHE_NAME` en `sw.js`, contador de pruebas (título, botón y comentarios) y la tarjeta de `SPECIALTIES` en el `index.html` de la raíz.
- La paleta Base44 se toma de `apps/mg/index.html` (variables de `body` claro y `body.dark`).
