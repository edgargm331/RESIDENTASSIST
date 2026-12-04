# Núcleo compartido `RACore`: plan aprobado (3 dic 2026)

**Aprobado por el médico** con sus 3 decisiones:
1. **Alcance:**
   - Núcleo completo en la plantilla A (mg, cx, gyo, mi, pedi, orl, oftalmo, radio).
   - En psiq, urg, geri y anest solo van `crypto`, `backup.formats`, `bridge.text` y `rol`.
2. **Anonimizado estricto común:** va en una **versión aparte** después de la fase 4, con auditor clínico. En la v1.0 el núcleo es equivalente bit a bit a lo que ya existe.
3. **Si el núcleo no carga, modo seguro:**
   - Lo clínico funciona.
   - La IA y el respaldo avisan «Recarga con internet».
   - No hay copia inline de respaldo.

TyO y Ritmo no se tocan.

## Inventario verificado (sha1 del cuerpo, sin `\r`)
### Plantilla A (8 apps)
- **Idénticas:** `raIsShared`, `raIsOwn`, `raBackupTarget`, `raBridgeText`, `raRolRead`, `raRolMerge` y `raMigrateLegacy` (mg:1614-1656), y las constantes `RA_SHARED`, `RA_LEGACY_OWN` y `RA_BK_ITER(_LEGACY)`.
- **`deriveAesKey`:** dos variantes de estilo con el mismo comportamiento.
- **Respaldo:** `#btn-bk-crear` / `#bk-file` (mg:4315-4347). El sobre es `{app:"resident-assist-backup", v:2, iter, salt, iv, ct}`.
- **`stripForAi`:**
  - mg/cx/gyo/mi/pedi: iguales.
  - oftalmo: además quita las líneas `Unidad…:` y `Céd.`.
  - orl: versión vieja más débil (perfil `orl-legacy`).
  - radio: no la tiene; solo manda imagen y pide confirmación.
- **`detectPii`:** es un aviso con `appConfirm`. Variantes:
  - mg y orl: iguales.
  - cx/gyo/mi/pedi: cambian las etiquetas.
  - oftalmo: además detecta la fecha de nacimiento.
- **`callAiBridge`:** no es idéntica. mg/cx/gyo/mi/pedi mandan `specialty` literal; orl/oftalmo/radio usan `buildBridgeBody`/`bridgeHeaders`.

### Psiq (B)
- **Rol:** `raRolPsiq` lee `pattern` antes que `cada`. Por defecto da 3 y hoy.
- **Respaldo:** sobre `format:"resident-assist-backup-v1"` con `iterations` y `data`; el payload es semántico (5120-5168).
- **`detectPII`:** bloquea el envío.
- **Puente:** cabeceras `X-RA-Token`, `X-TyO-Token` y `X-RA-Specialty`. Lee `candidates` antes que `text`.

### Urg (C)
- **No es ES5:** usa `async`, `Object.assign` y `Number.isFinite`.
- **Respaldo:** sobre `format:"ra-aes-gcm-256-v1"` con AAD `"resident-assist-urg-v1"`. Si falta `iter`, usa 600k (5183-5229).
- **Anonimizado:** `detectPiiPure` y `scrubPiiPure` redactan.
- **`RA_MED_MAP`:** guarda `inst` en `med_unidad`. Se conserva así.

### Geri (D)
- **Respaldo:** sobre `format:"ra_v1_aes_gcm_256"`. Si falta `iter`, usa 120k (5066-5149).
- **`GERI.detectPII`:** bloquea el envío.
- **Rol:** `raRolGeri` devuelve null si no hay inicio. Su merge escribe 4 alias.

### Anest (E)
- **Respaldo:** sobre `{app, version, ts, salt, iv, ct}` con AAD `"anest-assist"` y 600k fijo (2230-2275). Solo respalda `anest_*`.
- **Anonimizado:** `detectAndRedactPII` redacta.
- **Puente:** solo `X-TyO-Token`. Lee `parts[0]`.

### Falla latente
En 9 apps, `btoa(String.fromCharCode(...arr))` puede lanzar `RangeError` con respaldos grandes. `RACore.crypto.b64` convierte por bloques y da los mismos bytes.

## API de `RACore`
Archivo `core/ra-core-1.0.js`. Es un IIFE con sintaxis ES5 y `Promise`. No toca el DOM ni `localStorage` al cargar. Define `window.RACore` y `window.RA_CORE_VERSION = "1.0.0"`.

- **`keys`:**
  - `PREFIX`, `SHARED`.
  - `isShared(k)`, `isOwn(k, appKey)`, `isSecret(k)` (incluye `token`/`apikey`).
  - `backupTarget(k, srcApp, {appKey, appId, legacyOwn})`.
  - `migrateLegacy(pairs, pathname, storage)`: no hace nada si la ruta contiene `/apps/`.
- **`crypto`:**
  - `ITER = 600000`, `ITER_LEGACY = 120000`.
  - `b64(bytes)` (por bloques) y `unb64(s)`.
  - `deriveKey(pass, salt, iter)`.
  - `encryptJson(obj, pass, {iter, aad})` → `{salt, iv, ct}`.
  - `decryptJson({salt, iv, ct}, pass, {iter, aad})`.
- **`backup.formats`:** `"a-v2"`, `"psiq-v1"`, `"urg-v1"`, `"geri-v1"` y `"anest-v1"`, cada uno con `pack(parts, meta)` y `unpack(env)` → `{salt, iv, ct, iter, aad}`. Cada formato conserva su iteración por defecto (A/B/D 120k; C/E 600k) y su AAD. El payload lo arma la app.
- **`bridge`:**
  - `text(data, {order:"text"|"candidates", parts:"all"|"first"})`. Su valor por defecto es `raBridgeText`.
  - `headers(token, {tokenHeaders, specialty, specialtyHeader, bearer})`.
  - `normalizeUrl(u)`.
  - `body(specialty, fields)`: lanza un error si no hay `specialty`, así nunca imita a TyO.
- **`rol`:**
  - `read(r, {def, today, requireInicio, order})` → `{cada, inicio}`.
  - `merge(prev, canon, {aliases, extra})`.
- **`pii`:**
  - `stripForAi(text, folios, {dropLines})`.
  - `detect(text, profile)` y `scrub(text, profile)`. Perfiles: `mg`, `a4`, `oftalmo`, `orl-legacy`, `psiq`, `urg`, `geri` y `anest`, con sus regex y etiquetas exactas.
- **Autodiagnóstico:** `selfTest()` devuelve `[{name, pass}]` y `selfTestAsync()` hace la ida y vuelta del cifrado. En total, al menos 20 casos.

**Uso en las apps:** envolturas delgadas que conservan el nombre local (`function raIsShared(k){return RAC.keys.isShared(k);}`). Los llamadores no cambian.

## Carga sin internet
- **Inclusión:** `<script src="../../core/ra-core-1.0.js"></script>`, síncrono, antes del script principal. El anti-destello sigue inline.
- **Versionado:** la versión va en la ruta, nunca en un `?v=`, porque `ignoreSearch` serviría una copia vieja. Cada `core/ra-core-X.Y.js` es **inmutable** y nunca se borra; una prueba fija su sha256.
- **`sw.js` de la app:** `"../../core/ra-core-1.0.js"` va en `CORE_ASSETS`, cuya instalación es atómica. Psiq, Geri, Urg y Anest usan un bucle de instalación: hay que comprobar que fallan igual si falta el núcleo.
- **Detección del núcleo:**

  ```js
  const RAC = window.RACore && /^1\./.test(RACore.version) ? RACore : null;
  ```

  - Las envolturas que corren al iniciar no lanzan errores.
  - La IA, el respaldo y el rol usan el `showToast` que ya existe.
  - **Las calculadoras nunca dependen del núcleo.**

## Pruebas
- **`pruebas/ra-core.test.cjs` (`node --test`):**
  - Sintaxis ES5.
  - No escribe en `localStorage` al cargar.
  - sha256 de cada archivo publicado.
  - Equivalencia con las funciones viejas, extraídas de `git show 4f497a8:apps/<id>/index.html`, con fixtures.
  - Respaldos: `pruebas/fixtures/` tiene un respaldo sintético por formato a 120k y 600k, con AAD. El núcleo descifra lo que hizo el código viejo y el código viejo descifra lo que hace el núcleo.
  - `b64` de 300 KB.
- **Por app:** +1 prueba «Usa el núcleo RACore 1.0».
- **`e2e_ra.cjs`:**
  - El caché de la app contiene el núcleo.
  - Sin red: la app abre con `RACore`.
  - Con `/core/**` bloqueado: la app abre sin errores de JS y las calculadoras funcionan.

## Fases
- **Fase 3:** núcleo v1.0 y sus pruebas. Ninguna app cambia.
- **Fase 4a:** piloto MG (v1.5.2). Se prueba sin red, con el núcleo bloqueado, a 390 px y restaurando un respaldo de la v1.5.1.
- ~~**Fase 4b:**~~ hecha (3 dic 2026): cx v1.6, gyo v1.5, mi v1.5, pedi v1.5, orl v1.1, oftalmo v1.1 y radio v1.1 usan `RACore 1.0` con modo seguro sin núcleo; tarjetas del Hub actualizadas.
- ~~**Fase 5:**~~ hecha (3 dic 2026): Psiq v1.4 (44), Urg v1.3 (51), Geri v1.3 (44) y Anest v1.4 (50) usan `RACore 1.0` (alcance reducido: crypto, backup.formats, bridge, rol y migrateLegacy), modo seguro sin núcleo e instalación atómica de `/core/ra-core-1.0.js` en cada `sw.js`.
- ~~**Fase 6a (Plantilla A):**~~ hecha (4 dic 2026): MG v1.5.4, Cx v1.7, GyO v1.6, MI v1.6, Pedi v1.6, ORL v1.2, Oftalmo v1.2 y Radio v1.2 usan `RACore 1.1.0` (`ra-estricto`, vista previa «Esto es lo que va a la IA» y falla cerrada).
- ~~**Fase 6b:**~~ hecha (4 dic 2026): Psiq v1.5 (48), Urg v1.4 (55), Geri v1.4 (48) y Anest v1.5 (54) usan `RACore 1.1.0` (`ra-estricto`, vista previa «Esto es lo que va a la IA» y falla cerrada) — **12/12 especialidades clínicas protegidas**. `herramientas/hc/ra-hc-core.js` pasa a `core/ra-hc-1.0.0.js` cuando lo use una segunda app.

## Auditoría del anonimizado (3 dic 2026): insumo para la versión «ra-estricto»
- **Equivalencia:** `RACore.pii` 1.0 conserva exactamente la protección de cada app; ningún perfil quedó más débil.
- **Reglas para la integración:**
  - Las envolturas **fallan cerradas**: sin núcleo, o si el núcleo da error, no hay envío y el indicador dice «No se pudo verificar».
  - Siempre se pasa el perfil explícito: oftalmo `{profile:"oftalmo"}`; orl `{profile:"orl-legacy"}`.
- **Lo que hoy se escapa:**
  - **Plantilla A:** solo avisa y deja enviar si el médico confirma «falso positivo». No detecta nombre ni fecha de nacimiento (Oftalmo sí la detecta, pero solo con algunas etiquetas), ni teléfono con separadores, NSS con guiones o domicilio.
  - **Psiq y Geri:** bloquean, pero no detectan nombre, expediente ni fecha de nacimiento. A Psiq además se le escapa el RFC.
  - **Urg:** no detecta fecha de nacimiento ni domicilio, y los nombres con partículas o con ü se escapan.
  - **Anest:** no detecta RFC; la CURP solo en mayúsculas; «Exp. 12345» y casi todas las formas de fecha de nacimiento se escapan.
- **Propuesta del perfil `ra-estricto`** (requiere aprobación del médico):
  - Un solo paso, `pii.prepareForAi(payload, {known})`, que cubre todo el texto que va al puente y falla cerrado.
  - Busca los valores conocidos de la ficha y la HC sin distinguir mayúsculas ni acentos, y muestra una vista previa antes de enviar.
  - **Redacta:** CURP, RFC, NSS, teléfono MX, correo, expediente, folio y afiliación, fecha de nacimiento, nombre (pasa a iniciales), domicilio e INE.
  - **Bloquea** si después de redactar sigue habiendo algo fuerte.
  - **Avisa** (y se puede confirmar) con nombre propio sin etiqueta y con edad de 90 o más.
  - **Nunca envía** las líneas `Elabora:`, `Céd.` ni `Unidad…:`.
  - **Pruebas:** corpus positivo y negativo (`TA 120/80`, `FC 83`, `J18.9`, fechas de atención) y centinela en el cuerpo real del `fetch` de cada app.
- **Pendiente menor:** en los datos de prueba, usar correos `@ejemplo.invalid`, teléfonos evidentemente falsos y CURP con `XXX`.

## Anonimizado estricto: aprobado por el médico (3 dic 2026)
El médico aprobó por escrito («Aprobada, adelante») la propuesta `ra-estricto` de la sección anterior, sin cambios:
- Redacta solo los identificadores fuertes, y el nombre lo pasa a iniciales.
- Hay vista previa del texto exacto antes de enviar.
- Se elimina el «falso positivo» para identificadores fuertes.
- Bloquea si queda algo fuerte después de redactar.
- Solo avisa en los casos dudosos.
- Nunca envía `Elabora`, `Céd.` ni `Unidad`.
- Falla cerrado.

**Implementación:**
- `core/ra-core-1.1.js` es un archivo nuevo. El 1.0 queda inmutable.
- Después: piloto MG, el resto de la plantilla A, y luego psiq, urg, geri y anest, una por versión.
- El auditor clínico revisa cada fase.

## Correcciones antes de publicar la 1.1 (auditoría, 3 dic 2026)
**El médico aprobó por escrito** («Aprobadas, adelante») dos reglas:
1. **Valores conocidos:** el nombre completo y las combinaciones nombre + apellido siempre se cambian por iniciales. Una palabra sola de la ficha solo se cambia si en el original va con mayúscula y no es una palabra común: meses, días, anatomía, escalas (EVA, ANA…), colores, «campos», «cortes», «dolores», «delgado», «blanco». Si es común, solo genera un aviso.
2. **Folio conocido:** si tiene menos de 5 caracteres o es solo numérico, se quita únicamente cuando va después de una etiqueta (exp, folio o expediente).

**Se corrigen además, sin cambiar reglas:**
- **Fugas (A3–A11, M2, M3):**
  - CURP y RFC con guiones o espacios.
  - Teléfonos en agrupación mexicana y con palabras antes del número.
  - Espacios y guiones Unicode.
  - «Elaboró:».
  - «Ma.», «Fco.» y «Gpe.».
  - Expediente, folio y NSS con palabras intermedias o separadores.
  - Fechas con «MZO» o «dic.».
  - «Dirección:».
  - «Céd:».
  - Más etiquetas de paciente.
- **Falsos positivos clínicos (A1, A3):**
  - Siglas (DM2, HAS…) y notas en MAYÚSCULAS ya no se toman como nombre.
  - «col.» y «av.» solo cuentan como domicilio en un contexto de domicilio.
- **Datos de prueba (B1):** todos evidentemente ficticios.

**Para la 1.2:** M4, M5, M6 y B2–B9 de la auditoría.
