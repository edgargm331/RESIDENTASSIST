# Gobernanza de publicación y liberaciones (Release Governance)

> **Alcance:** Reglas operativas obligatorias para promover cambios en Resident Assist (`main` / GitHub Pages / puente IA en Cloudflare Workers).  
> **Documento padre:** `docs/PLAN-MAESTRO.md` (sección c) y `docs/ROADMAP.md` (Fase 1-B).

---

## 1. Regla de publicador único y control de concurrencia

1. **Una sola sesión escribe a la vez.** Antes de modificar archivos se ejecuta `git status` y `git pull --rebase`. Si existen cambios sin commit de otra sesión (p. ej. scripts auxiliares sin registrar), **no se tocan** ni se mezclan en un commit distinto.
2. **Prohibido mezclar versiones:** cada versión de app (`App vX.Y`) se empaqueta con su script `herramientas/parches/patch_<id>_vX.Y.py` (`rep()` con verificación de conteo) y genera **un commit propio**.
3. **Documentación y tablero en su propio commit:** los cambios transversales de documentación, `docs/TABLERO-CONTENIDO.md`, `index.html` (Hub) y `pruebas/e2e_ra.cjs` se publican en commits separados de los parches clínicos.

---

## 2. Canal piloto / vista previa antes de `main`

1. **Rama de trabajo / piloto para cambios mayores:** antes de llevar cambios clínicos nuevos, módulos de UI mayores o alteraciones de reglas de negocio a `main`, se validan en rama piloto (`/beta/` o despliegue previo en GitHub Pages) con el médico responsable.
2. **Promoción a `main`:** solo tras aprobar toda la batería de pruebas determinísticas, visuales y E2E, más la confirmación escrita en `docs/DECISIONES-MEDICO.md` cuando el cambio involucre contenido clínico, reglas legales o decisiones de producto.
3. **Bloqueos activos que no entran a `main` sin puerta humana:**
   - Escriba 1.1 (`core/ra-scribe-1.1.js` + puente `v36`, Fase 1-C): decisiones aprobadas en `DECISIONES-MEDICO.md` filas 89–92; código en 15/15 apps clínicas y Worker `v34–v36` desplegado en Cloudflare el 9 dic 2026. Fase 1 cerrada el 9 dic 2026 (Study `120/120` y ENARM base `280+66` aprobados, piloto externo Fase 1-E omitido por decisión del médico en **fila 115**).
   - Avisos legales en Hub (`docs/LEGAL-BORRADOR.md`, Fase 1-D): aprobados por el médico y publicados en Hub `v0.21` (**fila 115**). Cambios mayores de Fase 2 (backend, sincronización E2EE y cobro) deben validarse primero en rama de trabajo / canal piloto antes de promoverse a `main`.
   - Paso de contenido de `"borrador"` / `"en revisión"` a `"aprobado"`: reservado exclusivamente al Dr. Garduño.

---

## 3. Lista de verificación pre-publicación (Pre-Release Checklist)

Todo lote antes de `git push origin main` debe verificar **cero fallos** en:

1. **Pruebas unitarias y utilidades:** `node --test pruebas/*.test.cjs herramientas/hc/ra-hc.test.cjs`.
2. **Esquema ENARM y caché:** `node apps/enarm/scripts/validate-enarm.mjs --check-sw` (y `--strict` si se modifica contenido ENARM).
3. **Autodiagnósticos en navegador (oscuro y claro, 0 errores JS):**
   - `driver.cjs selftest receta --theme dark` y `--theme light`
   - `driver.cjs selftest` para cada app modificada en `--theme dark` y `--theme light`.
4. **Inspección visual móvil y escritorio (`390×844` y `1440×900`, oscuro y claro):** sin desbordamiento horizontal ni elementos superpuestos en las apps modificadas; `node pruebas/visual_all_apps.cjs` sin fallos (`88/88` en Hub + 21 apps).
5. **E2E integral y offline PWA:** `node pruebas/e2e_ra.cjs` con `0 con falla` (incluyendo instalación atómica de Service Workers y recarga sin red).
6. **Candados de privacidad y contenido:**
   - Ningún nombre completo, CURP, teléfono ni folio real sale en solicitudes IA (`RAC.pii.prepareForAi` perfil `ra-estricto`).
   - Los scripts de `core/ra-scribe-1.0.js`, `core/ra-scribe-1.0.css` y `apps/enarm/enarm-schema-1.0.js` mantienen integridad de versiones congeladas salvo autorización explícita.
7. **Trazabilidad documental:** actualización de `docs/TABLERO-CONTENIDO.md`, `docs/DECISIONES-MEDICO.md`, `docs/ROADMAP.md`, `docs/TRASPASO.md` y registro del hash final.
8. **Límites de publicación y librerías de terceros:** `node herramientas/limites_publicacion.cjs` sin `FALLA` (Cloudflare rechaza archivos de más de 25 MiB y despliegues de más de 20,000 archivos; los `AVISO` marcan lo que pasa del 80 %) y `node herramientas/auditar_dependencias.mjs` en verde. Antes de actualizar jsPDF o agregar código de terceros: declararlo en `herramientas/dependencias.json` y correr `--en-linea`.
9. **Safari, accesibilidad y velocidad (apps modificadas):** `RA_BROWSER=webkit node pruebas/st_apps.cjs …` al 100 %; `node pruebas/accesibilidad.cjs` y `node pruebas/rendimiento.cjs` sin empeorar contra su línea base, y `node pruebas/accesibilidad_tocar.cjs` con las apps modificadas (por ejemplo `mg,psiq`: separadas por coma y sin espacios) sin hallazgos (`pruebas/LEEME.md`).

---

## 4. Procedimiento de reversión (Rollback)

Si tras publicar en residentassist.app (Cloudflare publica directo desde `main`) aparece regresión en producción (falla de Service Worker, error de carga en móvil o bug funcional):

1. Identificar el último commit estable verificable en `main` (`git log -n 10 --oneline`).
2. Si la falla proviene de una app puntual, revertir su commit (`git revert <hash>`) generando una versión superior de `CACHE_NAME` en su `sw.js` (nunca reutilizar un `CACHE_NAME` previo, para forzar renovación automática en los clientes PWA).
3. Ejecutar la batería de verificación del punto 3 antes de empujar el revert a `origin/main` y documentar el incidente en `docs/TRASPASO.md`.

---

## 5. Pruebas automáticas en GitHub (Actions)

`.github/workflows/pruebas.yml` corre solo en cada push o PR a `main` (y cada lunes a las 7:00, hora del centro de México, la revisión de librerías):

1. **Pruebas unitarias sin navegador:** `node --test pruebas/*.test.cjs herramientas/hc/ra-hc.test.cjs` y el validador ENARM. El checkout baja el repo **sin** los videos de Study; las 3 pruebas de medios de Study (`study-galeria`, `study-biblioteca`, `study-offline`) y `rag-study-corpus` siguen en la lista de la PC (punto 3.1). `rag-study-corpus` queda fuera porque el corpus versionado guarda huellas de las fuentes calculadas con saltos de línea de Windows (CRLF) y en Linux no coinciden; se corrige al normalizar `herramientas/rag/build-study-corpus.mjs`, regenerar el corpus y actualizar `ragCorpusSha256` en una versión de Study.
2. **Límites de Cloudflare:** revisa tamaños con el árbol de la API de GitHub, sin bajar los 5 GB de videos.
3. **Librerías de terceros:** `herramientas/auditar_dependencias.mjs --en-linea` contra la base de avisos de seguridad de GitHub. Si aparece un aviso para la versión incluida, la corrida falla y GitHub manda correo.
4. **Nube (repo privado):** las pruebas 3 y 4 de `pruebas/ra-cloud-sync-1.0.test.cjs` corren en Actions solo si existe el secreto `CLOUD_REPO_TOKEN` (token de solo lectura de `residentassist-cloud`). Sin él se saltan; en la PC corren siempre. `residentassist-cloud` tiene su propio `npm test` en Actions.
5. Una corrida en rojo **no** detiene la publicación (Cloudflare publica `main` igual): se corrige con un commit nuevo, como indica el punto 4.
