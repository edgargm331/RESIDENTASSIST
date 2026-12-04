# core/ — núcleo compartido de Resident Assist

`ra-core-1.0.js` define `window.RACore` (versión `1.0.0`) y `window.RA_CORE_VERSION`. Reúne lo que hoy está repetido en las apps: claves de `localStorage` compartidas y propias, cifrado de respaldos (PBKDF2 + AES-GCM), formatos de respaldo, respuesta y cabeceras del puente de IA, lectura y mezcla del rol y filtros de datos personales. La v1.0 es equivalente bit a bit al código que ya existe. Plan: `docs/PLAN-NUCLEO.md`.

- **ES5 + Promise**, sin dependencias. No toca el DOM ni `localStorage` al cargar: las funciones reciben `storage` como parámetro.
- **Regla de inmutabilidad:** cada versión nueva es un archivo nuevo (`ra-core-1.1.js`, `ra-core-2.0.js`…). Un archivo publicado nunca se edita ni se borra. Una prueba (`pruebas/ra-core.test.cjs`) fija su sha256.
- **Cómo se incluye** (síncrono, antes del script principal):
  `<script src="../../core/ra-core-1.0.js"></script>`.
  La versión va en la ruta, nunca en `?v=`.
- **Precaché:** `"../../core/ra-core-1.0.js"` va en `CORE_ASSETS` del `sw.js` de cada app (instalación atómica).
- **Detección en la app:** `const RAC = window.RACore && /^1\./.test(RACore.version) ? RACore : null;`. Si no carga, las calculadoras siguen y la IA y el respaldo avisan «Recarga con internet».
- **Pruebas:** `node --test pruebas/ra-core.test.cjs`; en navegador, `pruebas/ra-core-selftest.html`.
