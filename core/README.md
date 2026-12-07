# core/ — núcleo compartido de Resident Assist

## Versiones
- **`ra-core-1.0.js` (1.0.0):** la base. Inmutable; las apps de las fases 4 y 5 la usan hoy.
- **`ra-core-1.1.js` (1.1.0):** = 1.0 idéntica + `RACore.pii.prepareForAi(input, opts)` (anonimizado estricto, perfil `ra-estricto`, aprobado por el médico el 3 dic 2026). Ninguna app la usa todavía: el piloto va en MG. Pruebas: `node --test pruebas/ra-core-1.1.test.cjs`; en navegador, `pruebas/ra-core-1.1-selftest.html`.
- **`ra-core-1.2.js` (1.2.0, 6 dic 2026):** = 1.1 idéntica + en `prepareForAi` el número de cama se oculta («cama 12», «Cama: 5», «cama No. 12-B» → `cama [CAMA]`); no toca «reposo en cama 24 horas», «cabecera de cama 30°» ni «cama exp» (que ya es `[EXP]`). PLAN-MAESTRO Fase 4. La usan las 14 apps que mandan notas a la IA (MG v1.6.11, Cx/GyO/MI v1.12, Pedi v1.14, ORL/Oftalmo v1.10, Radio v1.7, Derma/UCI v1.3, Psiq v1.12, Geri v1.10, Urg v1.11, Anest v1.10). Recetario, Study, ENARM y USMLE siguen en la 1.1 (no mandan notas de pacientes a la IA). Pruebas: `node --test pruebas/ra-core-1.2.test.cjs` (sha256 en `pruebas/ra-core-1.2.sha256`).
  - `input`: cadena o arreglo de cadenas (todo el texto que va al puente). `opts = {known:{nombre, apellidos[], folio[], fnac, telefono[], curp, extra[]}, profile:"ra-estricto"}`.
  - Devuelve `{ok, text, redactions:[{tipo, marca, count}], blocked, blockReasons[], warnings[{tipo, muestra}]}`. **Falla cerrado:** cualquier error → `{ok:false, blocked:true, blockReasons:["error"], text vacío}`. Si tras redactar queda algo fuerte, también bloquea y devuelve el texto vacío (misma forma que la entrada).
  - Redacta CURP, RFC, NSS, teléfono MX, correo, expediente/folio/afiliación, fecha de nacimiento (solo con etiqueta), INE y domicilio; el nombre etiquetado y los valores conocidos pasan a iniciales. Quita las líneas `Elabora`, `Céd.`/`Cédula` y `Unidad`. Avisa (sin bloquear) de nombre propio sin etiqueta y de edad ≥ 90.
  - La vista previa del texto exacto la hace cada app.

`ra-core-1.0.js` define `window.RACore` (versión `1.0.0`) y `window.RA_CORE_VERSION`. Reúne lo que hoy está repetido en las apps: claves de `localStorage` compartidas y propias, cifrado de respaldos (PBKDF2 + AES-GCM), formatos de respaldo, respuesta y cabeceras del puente de IA, lectura y mezcla del rol y filtros de datos personales. La v1.0 es equivalente bit a bit al código que ya existe. Plan: `docs/PLAN-NUCLEO.md`.

- **ES5 + Promise**, sin dependencias. No toca el DOM ni `localStorage` al cargar: las funciones reciben `storage` como parámetro.
- **Regla de inmutabilidad:** cada versión nueva es un archivo nuevo (`ra-core-1.1.js`, `ra-core-2.0.js`…). Un archivo publicado nunca se edita ni se borra. Una prueba fija el sha256 de cada versión (`pruebas/ra-core.test.cjs` la 1.0; `pruebas/ra-core-1.1.test.cjs` la 1.1).
- **Cómo se incluye** (síncrono, antes del script principal):
  `<script src="../../core/ra-core-1.0.js"></script>` (o `ra-core-1.1.js` cuando la app use el anonimizado estricto).
  La versión va en la ruta, nunca en `?v=`.
- **Precaché:** `"../../core/ra-core-1.0.js"` va en `CORE_ASSETS` del `sw.js` de cada app (instalación atómica).
- **Detección en la app:** `const RAC = window.RACore && /^1\./.test(RACore.version) ? RACore : null;`. Si no carga, las calculadoras siguen y la IA y el respaldo avisan «Recarga con internet».
- **Pruebas:** `node --test pruebas/ra-core.test.cjs` (1.0) y `node --test pruebas/ra-core-1.1.test.cjs` (1.1); en navegador, `pruebas/ra-core-selftest.html` y `pruebas/ra-core-1.1-selftest.html`.

## Biblioteca CIE-10 (`ra-cie10-1.0.js`)
- **Catálogo offline CIE-10 OMS en español (14,259 códigos, 22 capítulos I–XXII, Cap. XXII COVID-19/RAM y K35 actualizado):** define `window.RACIE10` (ES5 puro, cero DOM/red al cargar; regenerable con `herramientas/cie10/build_cie10.py`).
- **API:** `count()`, `chapters`, `chapterOf(code)`, `get(code)`, `search(query, { limit, chapter })` (insensible a acentos/mayúsculas, códigos con o sin punto, ~65 abreviaturas clínicas frecuentes como HTA/DM2/IVU/EPOC, y expansión `fx`→`fractura`), y `attach({ diagInput, codeInput, textInput, mode, limit, onSelect })` para autocompletado flotante Base44.
- **Pruebas:** `node --test pruebas/ra-cie10.test.cjs`.

## Escriba clínico (`ra-scribe-1.0.js` + `ra-scribe-1.0.css`, 7 dic 2026)
- **Qué es:** `window.RAScribe` (ES5 + Promise). El médico dicta o pega su resumen; el núcleo lo limpia con `RACore.pii.prepareForAi` (necesita RACore 1.2), muestra el texto exacto que saldrá, arma el cuerpo con `RACore.bridge.body(specialty, {task:"scribe"})` y lee el JSON de la IA. Propuesta y fases: `docs/PROPUESTA-ESCRIBA.md`; decisiones: `DECISIONES-MEDICO.md` filas 77–79.
- **Candados:** sin audio (no usa micrófono ni `MediaRecorder`); `buildRequest` se niega si el texto no está limpio; campos ausentes = `[No referido — verificar]`; signos vitales cuya cifra no está en el dictado se quitan y se avisan; dosis que no estaban en el dictado generan alerta; inserción campo por campo con hoja propia para reemplazar; cero `alert`/`confirm` y cero `innerHTML`.
- **Almacenamiento:** nada en `localStorage`. Sin red, el texto ya limpio espera en `sessionStorage["ra_v1_<app>_scribe_pend"]`; `mount().purge()` lo borra («Fin de guardia»).
- **API:** `register(id, cfg)`, `prepare`, `isClean`, `buildRequest`, `parseResponse(text, {adapter, source})`, `plan(data, fieldMap, current)`, `handoffLines`, `noteText`, `queue`, `mount(opts)` y `selfTest(core)` (12 pruebas). La app pone el envío (`opts.send`) con su propio token; el núcleo nunca lo toca.
- **Uso:** ninguna app todavía (fase E2 = piloto MG). `mount` exige `known()` (nombre, apellidos y folio del paciente activo). Pruebas: `node --test pruebas/ra-scribe.test.cjs`; sha256 fijado en `pruebas/ra-scribe-1.0.sha256` (inmutable: un cambio = `ra-scribe-1.1`).
