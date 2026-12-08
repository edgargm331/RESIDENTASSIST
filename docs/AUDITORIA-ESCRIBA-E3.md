# Auditoría técnica y clínica de Escriba E3 (14 especialidades)

> **Fecha:** 7 dic 2026  
> **Alcance:** Inspección estática y funcional de Escriba clínico (`core/ra-scribe-1.0.js` / `core/ra-scribe-1.0.css`, sin audio; audio permanece en pausa hasta aprobación médica en `docs/PROPUESTA-ESCRIBA-AUDIO.md`) en las 14 apps clínicas con módulo de notas: `cx`, `gyo`, `mi`, `pedi`, `orl`, `oftalmo`, `radio`, `derma`, `uci`, `psiq`, `urg`, `geri`, `anest` y `tyo`.  
> **Regla clínica:** Todo hallazgo o sugerencia clínica listada en la sección 3 queda marcada como **pendiente de decisión médica** (no se modificaron dosis, topes, reglas ni `evalRecetaAlerts`).

---

## 1. Resumen ejecutivo

- **Apps conformes (7):** `gyo`, `mi`, `orl`, `oftalmo`, `radio`, `derma`, `uci`. Cumplen el contrato de `core/ra-scribe-1.0.js`: `adapter.specialty` coincide con `APP_META.specialty`, `adapter.notas` es arreglo de cadenas, `writeField` respeta `modo !== "reemplazar"` (por lo que `"insertar"` nunca pisa valores previos en signos vitales), `addPendientes` acota elementos, `purge()` está enlazado al cambio de paciente, `known` lee la ficha activa y el envío a IA cuenta con límite de 45 s (`Promise.race`).
- **Apps con corrección técnica/privacidad en este lote (7):** `cx` (`v1.18 → v1.19`), `pedi` (`v1.21 → v1.22`), `psiq` (`v1.14 → v1.15`), `urg` (`v1.13 → v1.14`), `geri` (`v1.16 → v1.17`), `anest` (`v1.17 → v1.18`) y `tyo` (`v72 → v73`).
- **Hallazgo transversal de Service Worker (4 apps):** `apps/psiq/sw.js`, `apps/urg/sw.js`, `apps/geri/sw.js` y `apps/anest/sw.js` acumulaban objetos `Response` sin drenar (`coreEntries.push([asset, resp])`) antes de abrir el caché en `install`, replicando el bug de contrapresión de flujo de Chromium corregido en `apps/receta/sw.js`. Se corrige drenando con `await resp.arrayBuffer()` y reconstruyendo `new Response(buf, ...)`.

---

## 2. Matriz por especialidad (14 apps E3)

| App | Versión base → parche | `APP_META.specialty` vs `adapter.specialty` | `adapter.notas` | Protección `writeField` (`modo !== "reemplazar"`) | Timeout 45 s en `send` | Filtro PII `known` en Escriba | Estado E3 |
|---|---|---|---|---|---|---|---|
| **Cx** | `v1.18 → v1.19` | `"cirugia"` vs `"cx"` (**corregido a `"cirugia"`**) | `string[]` (8) | Conforme | Conforme (`Promise.race` 45 s) | Conforme (`aiKnown`) | Corregida |
| **GyO** | `v1.19` | `"gine"` / `"gine"` | `string[]` | Conforme | Conforme | Conforme | Conforme |
| **MI** | `v1.19` | `"mi"` / `"mi"` | `string[]` | Conforme | Conforme | Conforme | Conforme |
| **Pedi** | `v1.21 → v1.22` | `"pediatria"` vs `"pedi"` (**corregido a `"pediatria"`**) | `string[]` (8) | Conforme | Conforme | Conforme (`aiKnown`) | Corregida |
| **ORL** | `v1.13` | `"otorrinolaringologia"` / `"otorrinolaringologia"` | `string[]` | Conforme | Conforme | Conforme | Conforme |
| **Oftalmo** | `v1.13` | `"oftalmologia"` / `"oftalmologia"` | `string[]` | Conforme | Conforme | Conforme | Conforme |
| **Radio** | `v1.10` | `"radiologia"` / `"radiologia"` | `string[]` | Conforme | Conforme | Conforme | Conforme |
| **Derma** | `v1.6` | `"dermatologia"` / `"dermatologia"` | `string[]` | Conforme | Conforme | Conforme | Conforme |
| **UCI** | `v1.6` | `"medicina_critica"` / `"medicina_critica"` | `string[]` | Conforme | Conforme | Conforme | Conforme |
| **Psiq** | `v1.14 → v1.15` | `"psiquiatria"` / `"psiquiatria"` | `{id,label}[]` → **`string[]` (4)** | `modo === "agregar"` → **`!== "reemplazar"`** | Sin `Promise.race` → **45 s** | `aiKnown()` | Corregida + SW |
| **Urg** | `v1.13 → v1.14` | `"urgencias"` / `"urgencias"` | `{id,label}[]` → **`string[]` (4)** | `modo === "agregar"` → **`!== "reemplazar"`** (vitales y `#note-prog`) | Sin `Promise.race` → **45 s ES5** | `aiKnown()` | Corregida + SW |
| **Geri** | `v1.16 → v1.17` | `"geriatria"` / `"geriatria"` | `{id,label}[]` → **`string[]` (4)** | `modo === "agregar"` → **`!== "reemplazar"`** | Sin `Promise.race` → **45 s** | Solo `#rx-px-nombre` → **`raScribeKnown` (+`cama`, `cuidador`, `ini`)** | Corregida + SW |
| **Anest** | `v1.17 → v1.18` | `"anest"` / `"anest"` | `{id,label}[]` → **`string[]` (4)** | `modo === "agregar"` → **`!== "reemplazar"`** | `AbortController` 45 s + **`Promise.race` 45 s** | Solo `#rx-px-name` → **`raScribeKnown` (+`sala`, `ini` no-demo)** | Corregida + SW |
| **TyO** | `v72 → v73` | `"tyo"` / `"tyo"` | `{id,label}[]` → **`string[]` (4)** | `modo === "agregar"` → **`!== "reemplazar"`** | Sin `Promise.race` → **45 s** | Conforme (`raScribeKnown`) | Corregida |

---

## 3. Hallazgos detallados por perspectiva de revisión

### 3.1 Arquitecto Plantilla A (`cx`, `gyo`, `mi`, `pedi`, `orl`, `oftalmo`, `radio`, `derma`, `uci`)
1. **Desfase de `adapter.specialty` en `Cx` y `Pedi`:**
   - En `apps/cx/index.html` (`APP_META.specialty = "cirugia"`), `RAScribe.mount` enviaba `adapter.specialty = "cx"`.
   - En `apps/pedi/index.html` (`APP_META.specialty = "pediatria"`), `RAScribe.mount` enviaba `adapter.specialty = "pedi"`.
   - `GyO`, `MI`, `ORL`, `Oftalmo`, `Radio`, `Derma` y `UCI` ya alineaban `adapter.specialty` con `APP_META.specialty`. Se corrige en `Cx v1.19` y `Pedi v1.22` para unificar telemetría/cabeceras del puente y pruebas determinísticas.
2. **Contrato de `notas` y protección de vitales en Plantilla A:** Todos los módulos Plantilla A pasan arreglos de cadenas y verifican `modo !== "reemplazar"`, sin regresiones detectadas.

### 3.2 Arquitecto B–E y TyO (`psiq`, `urg`, `geri`, `anest`, `tyo`)
1. **Bug crítico de UI e instrucción de sistema (`[object Object]` en `notas`):**
   - `core/ra-scribe-1.0.js` convierte cada elemento de `adapter.notas` con `str(...)` tanto al armar `systemInstruction` como al poblar el `<select>` de tipo de nota en `mount()`.
   - En `Psiq`, `Urg`, `Geri`, `Anest` y `TyO`, `*_SCRIBE_ADAPTER.notas` usaba objetos `{ id, label }`, lo que renderizaba `"[object Object]"` en las 4 opciones del selector de Escriba y en el prompt enviado a la IA.
   - **Corrección:** convertir `notas` a arreglos planos de cadenas (`string[]`) conservando las etiquetas clínicas en español en las 5 apps, y agregar aserción E2E anti-`[object Object]`.
2. **Desajuste de contrato en `raScribeWrite` (`"agregar"` vs `"insertar"`):**
   - `core/ra-scribe-1.0.js` invoca `writeField(destino, valor, "insertar")` o `"reemplazar"` — nunca pasa `"agregar"`.
   - `Psiq`, `Urg` (signos vitales `#note-vitals` y pronóstico `#note-prog`), `Geri`, `Anest` y `TyO` protegían valores previos solo cuando `modo === "agregar"`, permitiendo que `"insertar"` sobrescribiera signos vitales existentes o el pronóstico en Urgencias.
   - **Corrección:** cambiar la guarda a `modo !== "reemplazar"` en las 5 apps, manteniendo estricta compatibilidad ES5 en `Urg`.
3. **Ausencia de timeout duro en promesa `send` (45 s):**
   - `Psiq` (`callAiBridge`), `Urg` (`raScribeSend`), `Geri` (`callWorkerAI`) y `TyO` (`callGemini`) no envolvían la llamada en `Promise.race` a 45 s; en `Anest` (`callBridgeAI`) existía `AbortController` a 45 s pero `send` no compartía el wrapper uniforme con `Promise.race`.
   - **Corrección:** añadir `Promise.race` con rechazo explícito `"Tiempo de espera agotado (45 s)."` en las 5 apps.
4. **Cobertura de `known` para filtro PII en `Geri` y `Anest`:**
   - En `Geri`, `aiKnown()` leía únicamente `#rx-px-nombre`, dejando fuera `cama`, `cuidador` e iniciales (`ini`) de `getActivePx()`. Se añade `raScribeKnown()` sin alterar `aiKnown()`.
   - En `Anest`, `aiKnown()` leía únicamente `#rx-px-name`, dejando fuera `sala` e iniciales (`ini`) de `getActivePatient()` cuando no es ficha demo. Se añade `raScribeKnown()`.
   - Nota de observación sobre `Psiq` y `Urg`: sus fichas usan solo iniciales (`ini`/`initials`), cama (`Urg`) o campos anónimos y `aiPrepare` aplica perfil `ra-estricto` de `RACore 1.2`; cualquier ampliación adicional de diccionario conocido queda documentada como sugerencia operativa.
5. **Bug de contrapresión en `sw.js` (`psiq`, `urg`, `geri`, `anest`):**
   - Al igual que `apps/receta/sw.js`, los 4 Service Workers guardaban `resp` sin leer el cuerpo dentro de `coreEntries` antes de `caches.open(CACHE_NAME)`, provocando bloqueo de instalación en Chromium cuando crecieron los activos. Se drena con `await resp.arrayBuffer()` en `psiq v1.15`, `urg v1.14`, `geri v1.17` y `anest v1.18`.

### 3.3 Auditor Clínico (observaciones — todas pendientes de decisión médica)

> **Estado:** Solo informativo. Ninguna de estas observaciones cambia reglas clínicas sin fila firmada en `docs/DECISIONES-MEDICO.md`.

1. **Uniformidad de candados por especialidad (sin cambios automáticos):**
   - `Psiq` mantiene candado explícito de no inferir ausencia de riesgo suicida (`[No referido — verificar]`); `Geri` mantiene candado de Parkinson/Lewy vs antipsicóticos típicos; `Pedi` prohíbe calcular mg/kg no dictados; `Anest` y `TyO` exigen `[No referido — verificar]` para vía aérea/ayuno y exploración neurovascular/lateralidad respectivamente.
   - **Sugerencia para revisión médica:** evaluar en revisión clínica futura si conviene añadir en `Urg` (NOM-004 / Triage) la regla explícita de marcar `[No referido — verificar]` cuando no se dicte hora de inicio de síntomas o alergias, alineado con `Anest` y `TyO`.
2. **Alineación NOM-004 del campo `nota-pronostico` en `Psiq` y `Urg`:**
   - **Sugerencia para revisión médica:** confirmar con el médico responsable si `raScribeWrite` de `Urg` (`#note-prog`) debe aceptar texto libre dictado además del mapeo a las 4 categorías fijas (`Bueno...`, `Delicado...`, `Grave...`, `Reservado a evolución`).
3. **Escriba con captura de audio (`core/ra-scribe-1.1.js`):**
   - Permanece en pausa conforme a `docs/ROADMAP.md` (Fase 1-C) hasta decisión médica sobre los 4 puntos por defecto en `docs/PROPUESTA-ESCRIBA-AUDIO.md`.
