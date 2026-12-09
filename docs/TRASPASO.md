> **Regla de publicación (desde el 7 dic 2026, `docs/ROADMAP.md` Fase 1-A y `docs/GOBERNANZA-RELEASE.md`):** una sola sesión o herramienta publica en `main` a la vez. Antes de empezar: `git pull` y revisar `git log`; si otra sesión está publicando, esperar o coordinar por este archivo. Rumbo del proyecto: `docs/ROADMAP.md`.

> **Fase 4 en rama (`fase4-fhir-r4`):** Recetario `v1.33` exporta localmente notas emitidas como FHIR R4 `Bundle/document`; presión arterial como panel compuesto LOINC. El validador oficial HL7 informó **0 errores** para un Bundle sintético, sin PHI; esto no declara conformidad DGIS ni certificación NOM-024. Resident Study dispone de corpus local de 120 documentos/1,045 fragmentos aprobados y buscador léxico offline con citas, punteros, hash fijado y abstención; no usa embeddings, modelos ni envía la consulta. Verificación en esta rama: **216/216** unitarias, **216/216** E2E, **88/88** visual; Study estricto: 120 temas, 0 errores y 69 avisos editoriales opcionales. Siguientes puertas: revisión humana de relevancia y generación clínica controlada con calculadoras auditadas; perfil DGIS y consulta a entidad certificadora. Stripe Checkout sigue desactivado; no se leyeron ni registraron secretos.

> **Estado actual (9 dic 2026 — Despliegue vivo Fase 2 + Fase 3 completa en `main` [Hub `v0.23`], `residentassist-cloud v1.1.0` y `residentassist-mobile`, fila 117):**
> 1. **Nube desplegada en Cloudflare (`C:\Users\52445\residentassist-cloud` → GitHub privado `edgargm331/residentassist-cloud`, `v1.1.0`, `11/11` pruebas):** Worker activo en **`https://residentassist-cloud.edgargm331.workers.dev`** (`14091e08-a2f3-4123-b1c5-5806ca86c6e7`) conectado a D1 **`residentassist-cloud-db`** (`d3030070-83fa-482b-b82d-a47397fbf3c2`, migraciones `0001_init.sql` y `0002_fase3_clinica_arco.sql`) y secreto `SESSION_SIGNING_KEY`. Almacenamiento E2EE zero-knowledge activo sobre tabla `vault_blobs` de D1 (transición automática cuando se active R2 en Cloudflare Dashboard, hoy `código 10042`); `STRIPE_MODE`, `EMAIL_MODE`, `WHATSAPP_MODE` y `PAC_MODE` permanecen fail-closed en `disabled`. Incluye Resident ID, Sync E2EE `If-Match`/`409`, Consultorio Lite sin PII, Stripe MX, **Clínica E2EE (`src/clinic.js`)**, **ARCO (`src/arco.js`)** y **CFDI 4.0 (`src/cfdi.js`)**.
> 2. **PWA en `main` (`C:\Users\52445\residentassist` — Hub `v0.23`, caché `resident-assist-hub-v0.23`, `patch_hub_v0.23.py`):**
>    - **Núcleos ES5:** `core/ra-e2ee-1.0.js`, `core/ra-cloud-1.0.js`, `core/ra-sync-1.0.js`, **`core/ra-clinic-1.0.js`** (llaves compartidas ECDH P-256 + HKDF-AES256GCM con bloqueo criptográfico para `recepcion`) y **`core/ra-dgis-1.0.js`** (catálogos 100 % offline `CIE-9-MC`, `CLUES` y `CNIS`).
>    - **UI:** `#modal-cloud` pestaña 4 *Clínica, ARCO y CFDI*, botón `#btn-cl-use-official` bajo clic explícito (`0` red y `0` escrituras al cargar), modal offline `#modal-dgis`, **`citas/index.html`** conectado a la nube oficial y **`Recetario v1.31`** (`138/138`).
> 3. **Wrapper móvil nativo separado (`C:\Users\52445\residentassist-mobile` → GitHub privado `edgargm331/residentassist-mobile`, `3/3` pruebas):** scaffold Capacitor iOS/Android, puente ES5 `src/native-bridge.js` (`RANative 1.0.0` para biometría, notificaciones operativas sin PII LFPDPPP y audio en segundo plano con consentimiento obligatorio) y `scripts/sync_web_assets.mjs` (`562` activos verificados en `--dry-run`).
> 4. **Puertas externas/clínicas abiertas (sin tocar producción sin llaves/aprobación):** habilitar R2 en Cloudflare Dashboard y cargar Secrets `EMAIL_API_KEY`, `STRIPE_SECRET_KEY`/`STRIPE_WEBHOOK_SECRET` y `PAC_API_KEY`; compilar iOS/Android con Xcode/Android Studio; `tyoassist-v29` (`v36` desplegado, `GEMINI_ACTIVO = no`, `130/130`) intacto; Volúmenes 1–5 de ENARM (`1,428` reactivos), `USMLE`/`MIR` y puntos `#6`–`#14` de `DOSIS-CANONICAS.md`.
> 5. **Verificación integral:** `residentassist-cloud` (**11/11**), `residentassist-mobile` (**3/3**), `node --test pruebas/*.test.cjs herramientas/hc/ra-hc.test.cjs`, `e2e_fase2.cjs` (**11/11**), `e2e_fase3.cjs` (**6/6**), `e2e_ra.cjs`, `visual_all_apps.cjs` (**88/88**), `validate-enarm.mjs --check-sw` (`0` errores), `validate-study.mjs --check-sw` (`120` temas, `0` errores), `tyoassist-v29` (**130/130**), `GET .../v1/health` en vivo (`200`) y escaneo UTF-8 (`0` errores).

> **Estado anterior (9 dic 2026 — Hub `v0.21`: publicación legal Fase 1-D y cierre de Fase 1 hacia Fase 2, fila 115):**
> 1. **Hub `v0.21` (`resident-assist-hub-v0.21`, [`patch_hub_v0.21.py`](../herramientas/parches/patch_hub_v0.21.py)):** publicados en modal offline (`#modal-legal`, accesible desde `#foot-open-legal` en el pie y `#btn-open-legal` en Ajustes) el **Aviso de privacidad**, los **Términos de uso** y el **Aviso para pacientes del Escriba** aprobados por el médico en `docs/LEGAL-BORRADOR.md`, con responsable `Dr. Edgar Leonardo Garduño Martínez`, domicilio `Calle Álvaro Obregón 366, Moroleón, Guanajuato, México`, teléfono `442 506 2370`, correo ARCO `edgargm331@gmail.com` y jurisdicción en Moroleón, Guanajuato, México (LFPDPPP vigente DOF 20-03-2025 / reforma 14-11-2025; `0` marcas `POR PRECISAR`, `0` llamadas de red, `0` escrituras en `localStorage` y `0 px` de desbordamiento en `390×844` y `1440×900` oscuro/claro).
> 2. **Cierre de Fase 1 (fila 115):** por autorización expresa del médico, se omitió el piloto cerrado de 4 semanas (**Fase 1-E**, conservando `core/ra-metrics-1.0.js` Modo A opcional en Ajustes) y quedaron cerradas las puertas de Fase 1 en `docs/ROADMAP.md`, `docs/GOBERNANZA-RELEASE.md`, `docs/ARQUITECTURA-FASE2-E2E.md`, `docs/DECISIONES-MEDICO.md`, `CLAUDE.md`, `README.md` y `docs/Resident-Assist-plan.md`.
> 3. **Puertas pendientes para arrancar Fase 2 (`docs/ARQUITECTURA-FASE2-E2E.md`):** definiciones del médico sobre proveedor backend (`Cloudflare Workers + D1 + R2` vs. `Supabase`), pasarela de cobro (`Stripe México` vs. `Mercado Pago`) + planes MXN, canal de recordatorios de Consultorio Lite (enlace público + correo/ICS vs. `Meta WhatsApp Cloud API`) y luz verde para **Hito 2.1** (`core/ra-e2ee-1.0.js` en rama separada). Siguen intactos `tyoassist-v29` (`v36` al 100 % en Cloudflare, `GEMINI_ACTIVO = no`), los Volúmenes 1–5 de `ENARM`, `USMLE`/`MIR` y puntos `#6`–`#14` de `DOSIS-CANONICAS.md`.
> 4. **Verificación integral:** `node --test pruebas/*.test.cjs herramientas/hc/ra-hc.test.cjs` (**201/201**), `e2e_ra.cjs` (**213/213** con verificación offline del modal legal), `visual_all_apps.cjs` (**88/88**), comprobación `#modal-legal` 4/4 (`390×844` y `1440×900`, oscuro y claro, `0 px` overflow / `0` red) y escaneo UTF-8/U+FFFD (`0` errores).

> **Estado anterior (9 dic 2026 — Cierre Fase 1-B: Resident Study 120/120, ENARM base aprobado y Dosis Canónicas unificadas, filas 111–114):**
> 1. **Resident Study `v1.6` (`study-v1.6`, 120/120 temas aprobados, `study = 0` `POR PRECISAR`, filas 111–112):** resueltas todas las `213` marcas `POR PRECISAR` pendientes en los `100` temas de troncales (`MI`, `Cx`, `GyO`, `Pedi` en `v1.5`, `4962392`) y especialidades restantes (`anest`, `mg`, `urg`, `derma`, `geri`, `oftalmo`, `orl`, `psiq`, `radio`, `uci` en `v1.6`, `c8e00e0`), verificando años de NOMs (`NOM-006-SSA3-2011` DOF `2012`, `NOM-253-SSA1-2012` `2012`, `NOM-004-SSA3-2012` `2012`, `AAO PPP Conjunctivitis` `2024`), armonizando ASRA 5.ª ed. `2025`, acetazolamida (fila 42), prednisona ACG `≤ 60 mg` (fila 35) y aprobando los 120 temas (`64/64` oscuro/claro, `validate-study.mjs --check-sw`: 120 temas, 0 errores, 0 advertencias).
> 2. **ENARM Assist `v1.13` (`enarm-v1.13`, 6 bancos base aprobados / Vol. 1–5 en borrador, fila 113, `01c9e95`):** resueltas las `106` marcas (`104` cadenas) `POR PRECISAR` exclusivamente en los **6 bancos base** (`280` reactivos en `94` casos + `66` perlas SRS, `aprobado: "2026-12-09"`, `0` `POR PRECISAR`), conservando **Volúmenes 1–5** y `srs-perlas-vol1-5.json` en `estado: "borrador"` (`aprobado: null`) y sin alterar conteos (`547` casos / `1,708` reactivos / `118` inglés / `1,146` perlas / `F-M-D 506/903/299` / `A-B-C-D 441/459/424/384`).
> 3. **Unificación `docs/DOSIS-CANONICAS.md` (`#2`, `#3`, `#4`, `#5`, `#10`, fila 114, `e5cc955`):** aplicadas secuencialmente en **`MG v1.13`** (`c035ac1`, `149/149`, rosuvastatina TFG < 30 FDA/UE), **`Pedi v1.26`** (`b5f4150`, `88/88`, `amoxiclav_oma` 14:1 `2,000/4,000 mg`), **`ORL v1.17`** (`8e0942a`, `94/94`, `amoxiclav_susp` 14:1 `2,000/4,000 mg`) y **`Recetario v1.30`** (`93fa0a9`, `135/135`, paracetamol pediátrico `< 18 a` `min(4,000, peso × 75)`, `amoxiclav` `4,000/3,000 mg`, aviso amarillo renal en amoxicilina/amoxiclav TFG `< 30` y Beers en metocarbamol `≥ 65 a`). Inventario `docs/INDICE-POR-PRECISAR.md`: **522** marcas (`apps: 498`, `study: 0`, `bancos: 24` [USMLE `17` + MIR `7`]).
> 4. **Puertas humanas vigentes (sin cambios):** dictamen jurídico escrito para `docs/LEGAL-BORRADOR.md`; decisión médica sobre Volúmenes 1–5 de ENARM, `USMLE`/`MIR` y puntos restantes `#6`–`#14` de `DOSIS-CANONICAS.md`; e inicio del piloto humano Fase 1-E de 4 semanas con 10–20 colegas. El Worker `tyoassist-v29` `v36` permanece desplegado al 100 % en Cloudflare (`808f48f3-314f-4262-a989-30da0f0a3367`, `GEMINI_ACTIVO = no`).
> 5. **Verificación integral:** `validate-enarm.mjs --check-sw` (`0` errores, `6` avisos esperados de Vol. 1–5 en borrador), `validate-study.mjs --check-sw` (`120` temas, `0` errores, `0` advertencias), `node --test pruebas/*.test.cjs herramientas/hc/ra-hc.test.cjs` (**201/201**), `e2e_ra.cjs` (**212/212**), `visual_all_apps.cjs` (**88/88**) y escaneo UTF-8/U+FFFD (**0 errores**). En `tyoassist-v29`, `puente.test.js` permanece en `130/130` sin cambios.

> **Estado anterior (9 dic 2026 — preparación técnica/operativa de Fase 1 y aprobación de TyO completadas, fila 110):**
> 1. **Cobertura móvil integral `390×844` (22/22 apps limpias):** tras `UCI v1.10` (`66468f6`), se verificaron también Hub `v0.20` y las 6 apps no clínicas (`receta`, `ritmo`, `study`, `enarm`, `usmle`, `mir`) con `Non-clinical + Hub 390px scan: []` (**0 px de desbordamiento horizontal en toda la plataforma**).
> 2. **Kit operativo del piloto cerrado (Fase 1-E):** creada la guía para colegas y coordinador [`docs/GUIA-PILOTO.md`](GUIA-PILOTO.md) (instalación PWA iOS/Android, reglas LFPDPPP, entrega semanal Modo A en Hub `v0.20`, plantilla de incidentes sin PII) y el consolidador offline [`herramientas/piloto/consolidar_piloto.mjs`](herramientas/piloto/consolidar_piloto.mjs) (validación anti-PII y cálculo de racha de ≥ 4 semanas ISO consecutivas).
> 3. **Herramientas determinísticas de revisión clínica (Fase 1-B):** creada la CLI segura [`herramientas/aprobar_contenido.mjs`](herramientas/aprobar_contenido.mjs) (*dry-run* por defecto, exige `--autor`, `--fecha`, `--fila` y bloquea `POR PRECISAR` salvo `--permitir-por-precisar`) y el auditor [`herramientas/auditar_por_precisar.mjs`](herramientas/auditar_por_precisar.mjs) con el inventario [`docs/INDICE-POR-PRECISAR.md`](INDICE-POR-PRECISAR.md): **842** marcas actuales (**499** en 16 apps, **213** en Study y **130** en bancos). Se identificó la GPC nacional SS-160-22 para cetoacidosis; se añadió su referencia oficial y se mantuvo el tema en borrador para revisar sus diferencias clínicas con el consenso 2024.
> 4. **Revisión clínica de Study:** TyO quedó en **20/20 temas aprobados** (decisiones registradas en `docs/DECISIONES-MEDICO.md`; tablero actualizado). Permanecen 100 temas de otras especialidades en borrador y ENARM con 1,708 reactivos en borrador; el siguiente bloque sugerido son MI, Cx, GyO y Pedi.
> 5. **Puertas pendientes:** dictamen jurídico escrito para `docs/LEGAL-BORRADOR.md` (actualizado con referencias oficiales a la LFPDPPP vigente, aún sin visto bueno del abogado); aprobación clínica de los módulos que se incluirán; y piloto humano de 4 semanas con 10–20 colegas después de esas revisiones. El Worker `tyoassist-v29` v34–v36 ya está desplegado en Cloudflare: 130/130 pruebas, *dry-run* correcto y versión activa `808f48f3-314f-4262-a989-30da0f0a3367` al 100 %; se confirmó binding `AI`, modelo Whisper y presencia de los nombres de Secrets requeridos (sin leer valores). `GEMINI_ACTIVO` sigue en `no`.
> 6. **Verificación integral registrada:** `validate-enarm.mjs --check-sw` (`0` errores, 12 avisos de borrador, 547 casos / 1,708 reactivos), `validate-study.mjs --check-sw` (120 temas, 0 errores, 0 advertencias), `node --test pruebas/*.test.cjs herramientas/hc/ra-hc.test.cjs` (198/198), `e2e_ra.cjs` (212/212) y `visual_all_apps.cjs` (88/88). En `tyoassist-v29`, `node --test puente.test.js` pasó 130/130.

> **Estado anterior (8 dic 2026 — `UCI Assist v1.10` `0 px` móvil 15/15, hojas de revisión completas Fase 1-B y arquitectura Fase 2, fila 105):**
> 1. **`UCI Assist v1.10` (`66468f6`, `96/96` oscuro/claro, caché `uci-assist-v1.10`):** corrigió el desbordamiento de `27 px` en `.tag-badge` dentro de `#tab-notas`, logrando **cero desbordamiento horizontal en todas las pestañas de las 15/15 apps clínicas a `390×844`**.
> 2. **Hojas de revisión clínica completas Fase 1-B (`111dcf9`):** generadas en modo solo lectura las **10** especialidades restantes de `Resident Study` (`anest`, `mg`, `urg`, `derma`, `geri`, `oftalmo`, `orl`, `psiq`, `radio`, `uci` → **15/15 completas**) + [`herramientas/bancos/revision_usmle_mir.cjs`](herramientas/bancos/revision_usmle_mir.cjs) para **`USMLE`** (`73` casos / `80` preguntas / `50` perlas / `17` `POR PRECISAR`) y **`MIR`** (`30` casos / `31` preguntas / `24` perlas / `7` `POR PRECISAR`), regenerado `docs/TABLERO-CONTENIDO.md` (18 carpetas) y ampliado `pruebas/enarm-editorial.test.cjs`. Todo el contenido sigue en `borrador` / `en_revision` sin aprobación automática.
> 3. **Arquitectura Fase 2 (solo diseño):** redactado [`docs/ARQUITECTURA-FASE2-E2E.md`](ARQUITECTURA-FASE2-E2E.md) para Resident ID (Passkey/MFA), sincronización E2EE (`AES-GCM 256` + `PBKDF2 600,000` sobre `core/ra-core-1.2.js` con `DEK/KEK` y recuperación de 24 caracteres), Consultorio Lite sobre `apps/receta/` y consultas `POR PRECISAR` (NOM-024, LFPDPPP/COFEPRIS, PFAE). Sin backend ni cobro activo hasta cerrar Fase 1.
> 4. **Verificación integral:** `validate-enarm.mjs --check-sw` (`0` errores, `12` avisos borrador, `547` casos / `1,708` reactivos), `validate-study.mjs --check-sw` (`120` temas, `0` errores, `0` advertencias), `node --test pruebas/*.test.cjs herramientas/hc/ra-hc.test.cjs` (**194/194**), `e2e_ra.cjs` (**212/212**) y `visual_all_apps.cjs` (**88/88**). Puertas humanas vigentes: despliegue Cloudflare Worker `v34–v36` (`tyoassist-v29`), aprobación clínica del médico (`docs/TABLERO-CONTENIDO.md`), revisión legal (`docs/LEGAL-BORRADOR.md`) y arranque del piloto Fase 1-E.
>
> **Estado anterior (8 dic 2026 — Historia Clínica NOM-004 completa en 15/15 especialidades clínicas, fila 104):**
> 1. **Núcleo `core/ra-hc-ui-1.0.js` (`0686270`, `8/8` pruebas en `pruebas/ra-hc-ui.test.cjs`):** añadidos los 4 perfiles de Tanda 3 en ES5 estricto (`mi`, `cx`, `derma`, `uci` → `13` perfiles totales en `RAHCUi`, manteniendo `selfTest` `10/10`), con mapeo a `app.texto` / `exploracion.torax` / `abdomen` / `piel` / `neurologico` y escape XSS en `buildPrintHtml`.
> 2. **4 apps conectadas (1 app = 1 parche = 1 commit):** **`MI v1.22`** (`4b00dd6`, `86/86` oscuro/claro, `mi-assist-v1.22`, `ra_v1_mi_hc`), **`Cx v1.22`** (`e7a4e9e`, `79/79` oscuro/claro, `cx-assist-v1.22`, `ra_v1_cx_hc`), **`Derma v1.9`** (`fe2ad9b`, `96/96` oscuro/claro, `derma-assist-v1.9`, `ra_v1_derma_hc`) y **`UCI v1.9`** (`ab8b835`, `95/95` oscuro/claro, `uci-assist-v1.9`, `ra_v1_uci_hc`), más regresión `GyO v1.22` (`85/85`). Con `MG v1.12` y `TyO v75` (HC nativas) + `13` vía `RAHCUi 1.0` quedan **15/15 apps clínicas con Historia Clínica NOM-004**.
> 3. **Verificación integral:** `validate-enarm.mjs --check-sw` (`0` errores, `12` avisos borrador, `547` casos / `1,708` reactivos), `validate-study.mjs --check-sw` (`120` temas, `0` errores, `0` advertencias), `node --test pruebas/*.test.cjs herramientas/hc/ra-hc.test.cjs` (**194/194**), `e2e_ra.cjs` (**212/212**), `visual_all_apps.cjs` (**88/88**) y revisión móvil `390×844` / escritorio `1440×900` con `0 px` de desbordamiento en `#ra-hc-modal`/`#ra-hc-host` (`0 px` total en `MI`/`Cx`/`Derma`; nota: `.tag-badge` preexistente de `UCI` `#tab-notas` mide `417 px` a `390 px`). Siguen pendientes las puertas humanas: despliegue Cloudflare Worker `v34–v36` (`tyoassist-v29`), revisión legal (`docs/LEGAL-BORRADOR.md`) y aprobación clínica de borradores/`POR PRECISAR`.
>
> **Estado anterior (8 dic 2026 — `MG Assist v1.10`–`v1.12` completo en primer nivel, fila 103):**
> 1. **`MG Assist v1.10` (`2342b7c`, `139/139` oscuro y claro, caché `mg-assist-v1.10`):** `#matinf-subnav` con **Control prenatal** (`NOM-007-SSA2-2016`: FUM/SDG/FPP, consultas esperadas, AAS `150 mg/noche` sem 12–36, Rh− anti-D y candados rojos por TA ≥ 160/110, Coombs+, sangrado o alarma fetal) y **Niño sano** (`NOM-031-SSA2-1999`, CENSIA MX por edad en meses, hitos del desarrollo y candado rojo por miel en `< 12 meses`).
> 2. **`MG Assist v1.11` (`6df54b5`, `143/143` oscuro y claro, caché `mg-assist-v1.11`):** `#docs-subnav` (`#calc-docclin`) con **Certificado médico** (candado obligatorio de exploración física y signos vitales presenciales), **Constancia médica**, **Propuesta de incapacidad temporal** (cláusula legal IMSS/ISSSTE explícita) y **Hoja de referencia y contrarreferencia** (`NOM-004-SSA3-2012 §9`), integrados con Ficha activa, `RACIE10`, impresión, historial y nota clínica.
> 3. **`MG Assist v1.12` (`2ce9309`, `148/148` oscuro y claro, caché `mg-assist-v1.12`):** `#amb-subnav` con **Obesidad y síndrome metabólico** (`NOM-008`, ajuste estatura baja `< 1.50 m` M / `< 1.60 m` H, cintura IDF y farmacoterapia `POR PRECISAR`), **Adulto mayor** (caídas STEADI, polifarmacia, Beers 2023 y candados `Triple Whammy`, `nitrato+PDE5` y `doble anticoagulación`) y **Respiratorio ambulatorio** (IRA/Influenza/Asma/EPOC con candado `SpO2 < 92 %` [EPOC `< 88 %`], `FR ≥ 30 rpm` y abasto `POR PRECISAR`).
> 4. **Verificación integral:** `validate-enarm.mjs --check-sw` (`0` errores, `12` avisos borrador, `547` casos / `1,708` reactivos), `validate-study.mjs --check-sw` (`120` temas, `0` errores, `0` advertencias), `node --test pruebas/*.test.cjs herramientas/hc/ra-hc.test.cjs` (**193/193**), revisión responsiva `MG v1.10`–`v1.12` (`24/24` sin desbordamiento en `390×844` y `1440×900` oscuro/claro), `pruebas/e2e_ra.cjs` (**211/211**) y `pruebas/visual_all_apps.cjs` (**88/88**). Siguen pendientes puertas humanas: despliegue Cloudflare Worker `v34–v36` (`tyoassist-v29`), revisión legal (`docs/LEGAL-BORRADOR.md`) y aprobación clínica de borradores/`POR PRECISAR`.
>
> **Estado anterior (8 dic 2026 — `ENARM Assist v1.12` con Volúmenes 1–5 en borrador, fila 102):**
> 1. **Integración de Volúmenes 1–5 (`53c2271`):** a solicitud del médico («quiero añadir estos bancos de preguntas»), se conservaron intactos los 6 bancos base (`94` casos / `280` reactivos / `66` perlas) y se añadieron los 90 bloques del paquete maestro en 6 archivos nuevos compatibles con `enarm-schema-1.1.js` (`vol1-enarm.json`..`vol5-enarm.json` y `srs-perlas-vol1-5.json`), todos en **`estado: "borrador"`**, **`aprobado: null`**. Total: **`547` casos seriados**, **`1,708` reactivos** (`118` en inglés, F/M/D `506/903/299`, correctas A/B/C/D `441/459/424/384`) y **`1,146` perlas SRS** en los 6 mazos oficiales (`herramientas/enarm/importar_volumenes_v1_v5.mjs` + `patch_enarm_v1.12.py`).
> 2. **Armonización clínica y UI v1.12:** se limpiaron 387 negritas Markdown `**`, enlaces a sub-apps, `enfoque`, y se armonizaron las 5 reglas con `docs/DOSIS-CANONICAS.md` (CAD `K ≥ 3.5 mEq/L` filas 36–37, AAS preeclampsia `150 mg` sem 12–36 filas 46–47, Plan B `50–100 mL/kg` fila 44, gluconato `30 mL IV en 10 min` fila 71 y Kawasaki `GPC IMSS-395-10` fila 45). En `#tab-casos`: buscador `#f-q`, filtro `#f-vol`, paginación de 60 casos, precaché paralelo `enarm-v1.12` (12 JSON) y `74` pruebas + integridad (`75/75`).
> 3. **Puertas pendientes / siguientes bloques:** igual que abajo — despliegue Cloudflare Worker `v34–v36` (`tyoassist-v29`), revisión legal (`docs/LEGAL-BORRADOR.md`) y aprobación clínica de borradores/`POR PRECISAR` en `docs/TABLERO-CONTENIDO.md` y `docs/revision-enarm/LEEME.md`.
>
> **Estado anterior (8 dic 2026 — Fase 5: «Estudiar este tema» (`RAStudyLink 1.0`) completo en 15/15 especialidades clínicas hacia `Resident Study v1.0`, fila 101, `208/208` E2E):**
> 1. **11 especialidades restantes conectadas a `Resident Study v1.0` (1 app = 1 parche = 1 commit):** Plantilla A (`_study_link_a.py` + script por app): **`GyO v1.22`** (`cafa6b6`, `85/85`), **`Pedi v1.25`** (`253dd37`, `87/87`), **`ORL v1.16`** (`3d5c6df`, `93/93`), **`Oftalmo v1.16`** (`f6ca35c`, `91/91`), **`Radio v1.13`** (`7e62d1d`, `74/74`), **`Derma v1.8`** (`579aacd`, `93/93`), **`UCI v1.8`** (`a29bf1a`, `92/92`); y Plantillas B/D/E/C: **`Psiq v1.18`** (`8a2bcfa`, `74/74`), **`Geri v1.20`** (`840d34f`, `79/79`), **`Anest v1.21`** (`a0f18c1`, `90/90`) y **`Urg v1.17`** (`3307eb9`, `81/81` en ES5 estricto). Con las 4 troncales previas (`TyO v75`, `MG v1.9`, `MI v1.21`, `Cx v1.21`) quedan **15/15 apps clínicas conectadas** (caché SW atómica de `core/ra-study-link-1.0.js` + `.css`, modal `#ra-study-modal` sin red/`localStorage`, verificado oscuro/claro y móvil `375×812` / escritorio `1280×800`).
> 2. **Verificación integral (8 dic 2026):** `apps/enarm/scripts/validate-enarm.mjs --check-sw` (`0` errores, `6` avisos borrador), `apps/study/scripts/validate-study.mjs apps/study/contenido --check-sw` (`120` temas, `0` errores, `0` advertencias), `node --test pruebas/*.test.cjs herramientas/hc/ra-hc.test.cjs` **193/193** (`0` fallas), `e2e_ra.cjs` **208/208** (`0` fallas) y `visual_all_apps.cjs` **88/88** (`0` fallas en Hub + 21 apps).
> 3. **Puente `tyoassist-v29` (`cbf2ae6` en `origin/main`):** sin cambios en este lote (`130/130` pruebas). Sigue pendiente el despliegue manual de `v34–v36` en Cloudflare por el Dr. Garduño (`v33` confirmado en producción).
> 4. **Puertas pendientes / siguientes bloques:** puertas humanas pendientes (despliegue Cloudflare Worker `v34–v36`, revisión legal de `docs/LEGAL-BORRADOR.md` y aprobación clínica de `POR PRECISAR` / borradores en `docs/TABLERO-CONTENIDO.md`), además de siguientes bloques clínicos por definir (`MG v1.9`+ Materno-infantil, estudio/aprobación de `TyO U1` y reactivos `ENARM`).
>
> **Estado anterior (8 dic 2026 — `Resident Study v1.0` + `RAStudyLink 1.0` en 4 troncales prioritarias, fila 100, `207/207` E2E):** **`Resident Study v1.0`** (`d41693f`, `64/64` oscuro/claro, caché `study-v1.0` con audio offline `speechSynthesis` y deep-link `#mod=<id>&tema=<slug>` con «Volver a `<corto>`»), núcleo **`RAStudyLink 1.0`** (`56bfb8f`), **`TyO v75`** (`18cea0c`, `103/103`), **`MG v1.9`** (`47c7303`, `134/134`), **`MI v1.21`** (`1ab5b5d`, `83/83`), **`Cx v1.21`** (`3ffebe9`, `76/76`) y `659afac` (`Hub`/`E2E`/`docs`).
>
> **Estado anterior (8 dic 2026 — HC NOM-004 extensible completa 9/9 especialidades; Tanda 2 en `Psiq v1.17`, `Geri v1.19`, `Anest v1.20` y `Urg v1.16`, fila 99, `205/205` E2E):** `RAHCUi 1.0` extendido (`0335cb4`) con perfiles `psiq` (candado anti-invención suicida), `geri`, `anest` y `urg`, conectado en **`Psiq v1.17`** (`9ad156b`, `71/71`), **`Geri v1.19`** (`dcc4fa1`, `76/76`), **`Anest v1.20`** (`4fa9cf8`, `87/87`, clave `anest_hc`) y **`Urg v1.16`** (`30792a4`, `78/78` ES5), con `189/189` unitarias, `205/205` E2E y `88/88` visual (`2aca686`).
>
> **Estado anterior (8 dic 2026 — Tanda 1 Plantilla A HC NOM-004 en 5 especialidades, fila 98, `203/203` E2E):** `RAHCUi 1.0` (`fd61176`, `5a18474`), `GyO v1.21` (`a3160bd`, `82/82`), `Pedi v1.24` (`25adb33`, `84/84`), `ORL v1.15` (`cc206e7`, `90/90`), `Oftalmo v1.15` (`7d0721a`, `88/88`), `Radio v1.12` (`aa3a83c`, `71/71`) y `3f44836` (`Hub`/`E2E`/`docs`).
>
> **Estado anterior (8 dic 2026 — `Recetario v1.29` alertas R1/PDE5/anticoagulantes + `MG Assist v1.8` Prevención del adulto, filas 96–97, `201/201` E2E):** `Recetario v1.29` (`1bd00d4`, `131/131`), `MG v1.8` (`acd1bce`, `131/131`), `docs/E2E` (`7d584e1`, `183/183` unitarias, `201/201` E2E, `88/88` visual), `Hub v0.20` + `MG v1.7` (`4476d83`, filas 94–95), hojas de revisión clínica Fase 1-B (`f6adb16`) y Escriba 1.1 completo en 15/15 especialidades.
>
> **Estado anterior (8 dic 2026 — 10/10 Plantilla A con Escriba 1.1, ENARM v1.8 [160 reactivos], fila 91):** `ORL v1.14` (`0ff2783`), `Oftalmo v1.14` (`b32edae`), `Radio v1.11` (`93b5319`), `Derma v1.7` (`0c3629d`), `UCI v1.7` (`cb6610f`), `ENARM v1.8` (`4925b78`, 52 casos / 160 reactivos en borrador F/M/D `48/80/32`, A/B/C/D `40/40/40/40`, 69 pruebas + integridad) y docs/Hub (`ff3d7bd`, E2E `195/195`, visual `76/76`).
>
> **Estado anterior (8 dic 2026 — ENARM v1.7, Escriba 1.1 en 5 troncales, propuestas Fase 1-E y MG v1.7):** `tyoassist-v29` (`cbf2ae6`), `herramientas/study/revision.cjs` (`17c0167`, 20 temas TyO / 123 «POR PRECISAR»), `ENARM v1.7` (`4b13acf`, 120 reactivos), `Cx v1.20` (`5960708`), `GyO v1.20` (`c0edba9`), `MI v1.20` (`bf45ff1`), `Pedi v1.23` (`04a0b4a`), `docs/PROPUESTA-METRICAS-PILOTO.md`, `docs/PROPUESTA-MG-v1.7-SALUD-MENTAL.md` y fila 90 en `DECISIONES-MEDICO.md` (`7c0f3d6`).

> **Estado anterior (7 dic 2026 — Fase 1-C completa en código: `Escriba 1.1` + piloto `MG v1.6.15` + `Puente v36` Whisper):** Aprobados por el médico los 4 valores por defecto de `docs/PROPUESTA-ESCRIBA-AUDIO.md` (`docs/DECISIONES-MEDICO.md` fila 89):
> 1. **Núcleo `core/ra-scribe-1.1.js` + `.css` (ES5 puro, sin tocar `1.0`):** consentimiento previo explícito (sin botón de grabar antes; `Pedi` nombra madre/padre/tutor; `Psiq` apagado por defecto), captura `MediaRecorder` + Wake Lock hacia IndexedDB temporal (`ra_v1_scribe_audio`, TTL 24 h, cero `localStorage`/respaldos), candado Whisper (`validateTranscribeResponse` descarta Gemini), limpieza `prepareForAi` antes del LLM redactor (`buildRequest` sin audio), `writeField` booleano y `AbortController` 45 s (`purge()` aborta en curso y limpia temporal).
> 2. **Piloto en MG v1.6.15 (120 pruebas):** conecta `ra-scribe-1.1.js`/`.css`, `raScribeTranscribe` (solo vía Puente Cloudflare, nunca API directa Gemini), `signal` en `callAiBridge`, retorno booleano en `raScribeWrite` y pruebas `117–120`.
> 3. **Puente v36 en `tyoassist-v29` (commit `560534f`, `130/130` pruebas):** `handleTranscribe` para `task:"transcribir"` exclusivamente en Whisper de Cloudflare (`MODEL_AUDIO`/`MODEL_AUDIO_BACKUP`), nunca Gemini ni logs de audio/texto, fallo cerrado 503 sin AI o con modelo distinto.
> 4. **Puertas humanas pendientes:** desplegar Worker v34–v36 en Cloudflare (`tyoassist-v29`), revisión legal (`docs/LEGAL-BORRADOR.md`) y aprobación clínica de Study/ENARM.

> **Estado anterior (7 dic 2026 — Auditoría Escriba E3, saneamiento técnico/SW y Fase 1-A/1-B de `docs/ROADMAP.md`):** Completado y verificado sin activar audio (Fase 1-C en espera), avisos legales (Fase 1-D en espera) ni aprobar contenido clínico (`docs/DECISIONES-MEDICO.md` fila 88):
> 1. **Auditoría Escriba E3 (`docs/AUDITORIA-ESCRIBA-E3.md`):** revisión estática de las 14 especialidades (7 conformes: `GyO`, `MI`, `ORL`, `Oftalmo`, `Radio`, `Derma`, `UCI`; 7 corregidas una app por commit): `Cx v1.19` (69 pruebas, `adapter.specialty: "cirugia"`), `Pedi v1.22` (77, `adapter.specialty: "pediatria"`), `Psiq v1.15` (64), `Urg v1.14` (71, ES5), `Geri v1.17` (69), `Anest v1.18` (80) y `TyO v73` (96). En las 5 últimas: `notas` migrado de objetos `{id,label}` a `string[]` (sin `[object Object]`), guarda `modo !== "reemplazar"`, timeout `Promise.race` 45 s en `send`, `raScribeKnown` ampliado con ficha activa en `Geri` y `Anest`, y drenado `resp.arrayBuffer()` en `apps/psiq/sw.js`, `apps/urg/sw.js`, `apps/geri/sw.js` y `apps/anest/sw.js` (igual que `apps/receta/sw.js`).
> 2. **Gobernanza y revisores (Fase 1-A/1-B):** creados `docs/GOBERNANZA-RELEASE.md` y `docs/GUIA-REVISORES.md`; regenerado `docs/TABLERO-CONTENIDO.md`; actualizados `index.html`, `pruebas/e2e_ra.cjs` (cachés, `navigator.serviceWorker.ready` y verificación E2E anti-`[object Object]`), `docs/ROADMAP.md`, `CLAUDE.md`, `README.md` y `docs/Resident-Assist-plan.md`.
> 3. **Puertas humanas pendientes:** decisiones de audio (`docs/PROPUESTA-ESCRIBA-AUDIO.md`), opinión de abogado (`docs/LEGAL-BORRADOR.md`), aprobación clínica de temas TyO/ENARM y despliegue Cloudflare del puente v34/v35.

> **Estado anterior (7 dic 2026 — Puente universal de Notas al Expediente en 15 especialidades):** Completado (`docs/DECISIONES-MEDICO.md` fila 87): `Recetario v1.28` (127 pruebas, `NOTA_APPS` en 15 especialidades, `#modal-nota-import` + drenado `arrayBuffer()` en `apps/receta/sw.js`) y `#btn-nota-expediente` en `GyO v1.19` (75), `MI v1.19` (76), `ORL v1.13` (83), `Oftalmo v1.13` (81), `Derma v1.6` (86), `UCI v1.6` (85, sin puente de recetas), `Radio v1.10` (64), más las 7 apps hoy actualizadas por E3 (`Cx`, `Pedi`, `Psiq`, `Urg`, `Geri`, `Anest`, `TyO`) y `MG v1.6.14` (116).
>
> **Estado anterior (7 dic 2026, Escriba E3 completo):** Fase E3 completada y verificada en las 14 apps clínicas restantes (una versión y un commit por app sobre `main`, además del piloto MG v1.6.13 de E2): MI v1.17 (73 pruebas), Cx v1.16 (65), Pedi v1.19 (73), GyO v1.17 (72), ORL v1.11 (80), Oftalmo v1.11 (78), Derma v1.4 (83), UCI v1.4 (82), Radio v1.8 (61, con sección Informe radiológico), Urg v1.12 (67, ES5 puro), Geri v1.15 (65), Psiq v1.13 (60, con candado explícito anti-invención de riesgo suicida), Anest v1.16 (76) y TyO v71 (92, preservando el contrato `callGemini` del puente v31). `core/ra-scribe-1.0.js` y `.css` permanecen congelados sin cambios (`pruebas/ra-scribe.test.cjs`). Siguiente (opcional si el médico lo solicita): fase E4 en `tyoassist-v29`. Pendientes clínicos previos sin cambios (GINA 2026 en Pedi, ASRA 2025 original fila 61, gluconato con digoxina, cita D10 neonatal POR PRECISAR, confirmación de puente v34/v35).
>
> **Estado anterior (7 dic 2026, cierre):** filas 63–76 aplicadas y publicadas: Cx v1.15, Anest v1.15, Geri v1.14, TyO v70, MI v1.16 (TEP sPESI 0 + VD + troponina = intermedio-alto; gluconato 30 mL en 10 min solo con cambios en ECG), Pedi v1.18 (D10 por edad, muestra peso y edad usados) y GyO v1.16 (definición HPP OMS/FIGO/ICM 2025). Pendientes: revisar GINA 2026 (prednisolona/ipratropio en Pedi); verificar ASRA 2025 en el original (fila 61); velocidad del gluconato con digoxina y cita del D10 neonatal (POR PRECISAR); pendientes de prioridad baja de la auditoría; confirmar despliegue del puente v34/v35. **Escriba clínico (7 dic 2026):** el prompt externo de Gemini se rechazó (audio del paciente a la IA, Worker en este repo, ENARM v1.0 sobre v1.5); propuesta corregida en `docs/PROPUESTA-ESCRIBA.md`, filas 77–79 aprobadas y fase E1 publicada (`core/ra-scribe-1.0.js` + `.css`, commit d7019d1). E2 publicada: MG v1.6.13 (114 pruebas) con el Escriba: secciones se agregan a la nota con etiqueta, vitales/pronóstico nunca se pisan sin «Reemplazar», pendientes en la ficha activa (`pendientes`, nueva propiedad en `ra_v1_mg_fichas`) y en la Entrega, `purge()` al cambiar de paciente/restaurar respaldo/Fin de guardia, corte a 45 s con Promise.race. Siguiente: E3 (una app por versión) tras la prueba del médico en guardia. Para ra-scribe-1.1: que `writeField` devuelva si escribió (hoy el botón dice «✓ Insertado» aunque la app se niegue) y AbortController en `callAiBridge`. Decisión abierta: ¿exigir casilla «no es dato del paciente» cuando hay nombre sin etiqueta?

# TRASPASO ACTUAL — Resident Assist (5 dic 2026, Claude Code)

> Lee «Estado actual» primero. Las tandas de abajo son historia.

## Regla con Antigravity
Una herramienta a la vez: `git pull` al empezar, commit y push a `main` al terminar. Nunca dejes trabajo sin commit al cambiar de herramienta.

## Al empezar cualquier sesión (desde el 5 dic 2026)
1. `git pull` y `git status`. Si hay cambios sin commit de otra sesión, **no se tocan**: se pregunta al médico.
2. Leer «Estado actual», `docs/DECISIONES-MEDICO.md` y `docs/PLAN-MAESTRO.md` (fases, definición de terminado y plantillas de agentes).
3. Al cerrar: commit + push y reescribir esta sección «Estado actual».

## Apps de estudio más fáciles (6 dic 2026, Claude Code)
- **Pedido del médico:** «las 3 apps de estudio están un poco complicadas de manejar». Publicado: Study v0.9 (59 pruebas), ENARM v1.4 (63) y USMLE v1.2 (66). Sin cambios de contenido clínico ni de dosis.
- **Capa común RA_FLOW 1.0** (`herramientas/parches/_ra_flow.py`, copiada dentro de cada app; `window.RAFlow`): pantalla enfocada al estudiar (sin pestañas, barra de avance y botón ×), botón principal fijo abajo, aviso de correcta/incorrecta con scroll y vibración, lector de pantalla (`#ra-sr`), teclado (1–5/A–E, Enter, flechas, Esc), tarjeta: tocar voltea y deslizar ±70 px califica; mínimos de 44 px y 13 px; `prefers-reduced-motion`.
- **Study v0.9:** pestañas Inicio · Temario · Practicar · Plan · Más; «Estudiar ahora», meta del día (20) y racha; «Continuar donde me quedé» (`ra_v1_study_sesion`, caduca en 3 días; `ra_v1_study_diario`); «Repasar mis errores» al final del quiz. Script: `patch_study_v0.9.py`.
- **ENARM v1.4 y USMLE v1.2:** pestañas Hoy · Practicar · Simulacro · Plan · Progreso; «Estudiar ahora» (perlas vencidas o bloque de 10), «Continuar donde me quedé» (`ra_v1_enarm_sesion` / `ra_v1_usmle_sesion`), «Mis errores». El simulacro no cambia. Scripts: `_estudio_en.py`, `patch_enarm_v1.4.py`, `patch_usmle_v1.2.py`.
- **ENARM v1.5 y USMLE v1.3 (mismo día):** versión de escritorio. Enlazan `core/ra-ds-1.0.css` (barra lateral desde 1080 px) y lo precachean con sus fuentes; en la pantalla enfocada se quita el margen de la barra y el contenido se centra (860 px). Scripts: `_escritorio_en.py`, `patch_enarm_v1.5.py`, `patch_usmle_v1.3.py`, `patch_e2e_escritorio.py`. Autodiagnóstico ENARM 64/64 y USMLE 67/67 en oscuro y claro, a 1280 y 390 px.
- **La dificultad de ENARM pasa a v1.6** y el banco a v1.7+ (PLAN-MAESTRO).
- **MIR Assist:** pedido por el médico el 6 dic 2026; se pasó a la sesión «Planear apps MIR y USMLE», que publicó MIR v1.0 (1e24a69). MIR v1.1 recibe el mismo ajuste de escritorio (pantalla enfocada centrada; ya enlazaba `ra-ds-1.0.css`). Pendiente: «mir» no está en `APP_CATALOG` de `core/ra-ritmo-1.0.js`.
- **Verificado:** autodiagnóstico Study 59/59, ENARM 63/63, USMLE 66/66 en oscuro y claro; E2E 177/177; `node --test` 122/122; validadores sin errores; recorridos a 390 px.
- **Sin commit, de otra sesión:** MG v1.6.11 con `core/ra-core-1.2.js` (archivos de MG, `core/`, y sus líneas en Hub/CLAUDE/README/plan/e2e). No se tocó.

## Revisión del 6 dic 2026 (Claude Code, después de Antigravity)
- **Publicado por Antigravity y otras sesiones:** Study v0.6 (063cf79: 10 temas de TyO U1 en revisión, fila 48), Study v0.7 (ba19dd8: MI, Cx, GyO y Pedi a 12 temas; 120 temas), TyO v68 y v69 (esquemas SVG) e integración Ritmo (3e73cd1): Ritmo v1.1, núcleo `core/ra-ritmo-1.0.js`, Plan de estudio en Study v0.8, ENARM v1.3 y USMLE v1.1, botón de Ritmo en el encabezado de las 16 apps clínicas y Hub v0.18.
- **Verificado:** autodiagnóstico de las 20 apps al 100 % en oscuro y claro; E2E 174/174; `node --test` 122/122; validadores de Study y ENARM sin errores. `ra-ritmo-1.0.js` solo escribe `ra_v1_ritmo_*`, escapa el texto, no usa red ni `alert`/`confirm`.
- **Pendientes de esa integración:**
  - **TyO:** la línea del script de Ritmo se agregó solo en `apps/tyo/` de este repo; `tyoassist` no la tiene. Al sincronizar TyO, volver a correr `herramientas/parches/patch_assist_ritmo.py` (es idempotente) o llevar la línea a `tyoassist`.
  - ~~**Encabezado a 390 px:** el botón nuevo recorta la píldora de versión en MG, GyO y el Recetario (sin desbordar la pantalla).~~ Hecho el 6 dic 2026 en `core/ra-ritmo-1.0.js` (`herramientas/parches/patch_ritmo_core_header.py`). En pantallas de 430 px o menos, la fila del botón de Ritmo usa botones redondos de 32 px y separaciones más cortas: MG vuelve a los 142 px de nombre que tenía antes de Ritmo. Psiq v1.11, Radio v1.6, Pedi v1.13 y Geri v1.9 (mismo día) muestran en teléfono solo la versión en la etiqueta («v1.11»; el prefijo va en `.pill-pre`), y ya no se corta.
  - Las 16 apps clínicas cambiaron sin subir su versión visible ni `CACHE_NAME` (solo `OPTIONAL_ASSETS`); se corrige en la siguiente versión de cada una.
- **Espera al médico:** aprobar los 10 temas de TyO U1 (con atención a: enoxaparina 40 mg en pelvis, «y antes si hay síntomas» en la transfusión de cadera, título de la NOM-036, citas Vallier 2013, Luo 2010 y NICE NG89).
- **Siguiente:** Study (aprobación de TyO U1) y ENARM v1.4 con dificultad etiquetada (esquema 1.1).

## Estado actual (5 dic 2026, después de la Fase 1 del plan maestro)
- **En vivo:** Hub v0.16 con 19 módulos. E2E 164/164; `node --test` 107/107 + 1 pendiente declarado.
- **Fase 0 (hecha):** bitácora `docs/DECISIONES-MEDICO.md`, documentos al día y `.gitattributes` (ccc5f8f, 38e941e).
- **Fase 1 (hecha):** dosis canónicas en `docs/DOSIS-CANONICAS.md` y `pruebas/dosis-cruzadas.test.cjs`.
  - Versiones: Pedi v1.10 (36ea471), ORL v1.6 (2249f4d), Recetario v1.21 (10e26c2), MG v1.6.5 (f5da639), TyO v66 (f2f0ae8; también en `tyoassist` d3f7158).
  - Hub y docs: 4439af7.
  - Decisiones: filas 25–30.
- **A medias:** `herramientas/parches/patch_study_v0.2.py` sigue sin commit. Lo publica la sesión que lo creó.
- **Espera al médico:**
  - confirmar el puente v34 y v35 en Cloudflare;
  - los pendientes nuevos de `DOSIS-CANONICAS.md` (rosuvastatina con TFG < 30, paracetamol entre 44.5 y 50 kg, amoxicilina-clavulanato pediátrica, etc.).
- **Urg v1.8 (hecha):** tramadol en Grupo II (fila 31).
- **Pedi v1.11 (hecha):** adrenalina IM en anafilaxia en la hoja PALS (fila 14, igual que Urg).
- **MG v1.6.6 y v1.6.7 (hechas):** «Etapa 1/2 (AHA/ACC 2025)» (fila 32) y HTA en embarazo sin amlodipino, labetalol primero y nifedipino LP como alternativa (fila 33). **MG v1.6.8 (hecha):** dosis de labetalol y nifedipino LP (fila 34, ACOG PB 203) y precarga de labetalol 100 mg c/12 h en embarazo.
- **Oftalmo v1.6 (hecha):** prednisona en arteritis de células gigantes 1 mg/kg/día, máx. 60 mg (fila 35; EULAR 2018 da 40–60 mg/día).
- **ENARM v1.1 (hecha):** el caso de CAD enseña K ≥ 3.5 mEq/L para iniciar insulina (fila 36).
- **MI v1.10 y Urg v1.9 (hechas):** candado de potasio para insulina en CAD en 3.5 mEq/L (fila 37).
- **Radio v1.5 (hecha):** premedicación IV acelerada pediátrica: hidrocortisona 2 mg/kg (máx. 200) 5 h y 1 h antes y difenhidramina 1 mg/kg IV (máx. 50); sin metilprednisolona en < 18 años (fila 38).
- **Sesiones paralelas (5 dic 2026):** «Rediseño de Recetas» e «Historia clínica más ágil» trabajan en otras sesiones; hacer `git pull` antes de cada commit.
- **UCI v1.2 (hecha):** calculadora SOFA-2 (JAMA 2025) junto al SOFA original, y claves GPC IMSS-084-08 e IMSS-818-17 (fila 39). SDRA y sedación sin GPC IMSS (POR PRECISAR).
- **MG v1.6.9 (hecha, 0ed0b97):** alta de paciente nuevo en pocos toques (pedido del médico: «clunky»). Ficha con lo esencial a la vista (nombre, edad, sexo M/F, peso, cama, embarazo con sexo F, dx, alergias con «Niega» y betalactámicos); lo demás en «Más datos»; teclado numérico y Enter que avanza; botón fijo «Guardar e ir a la nota» (decisión del médico, 5 dic 2026). La historia clínica abre en la sección que toca y trae «Ir a la nota». Antes 11 toques + desplazar; ahora 4 toques + teclado. Sin cambios clínicos ni de claves. Inventario y recorrido en las notas de la sesión «Historia clínica más ágil».
  - **Sigue:** la misma ficha en Cx, GyO, MI, Pedi, ORL, Oftalmo, Derma, UCI y Radio (mismos ids `ficha-*`), una versión por app, cuando la sesión «Rediseño de Recetas» publique sus cambios en esas apps. Psiq, Urg, Geri y Anest tienen fichas propias: propuesta aparte.
- **Rediseño de Recetas (5 dic 2026, pedido del médico: «se ve muy tosca»; diseño aprobado el mismo día):** solo presentación, sin cambios de dosis, textos clínicos ni claves.
  - La guía de protocolo ya no es texto de máquina de escribir: pasos en tarjetas con número o viñeta dorada, etiqueta en negritas, ⛔/BLOQUEADO/DETENER en rojo, «POR PRECISAR» como píldora ámbar, fuente y guía en chips, y en las dosis «Máx. / Pediátrico / Renal» en renglones aparte. Ayudante común `herramientas/parches/_rx_pv.py` (RA_PV 1.0): lee el texto original, que se queda oculto en el DOM, así que «Copiar guía» y «Enviar a Nota» copian lo mismo que antes. Al imprimir sale el texto original.
  - Versiones: Cx v1.11, GyO v1.10, MI v1.11, Pedi v1.12, ORL v1.7, Oftalmo v1.7, Derma v1.2, Psiq v1.10 y Geri v1.8 (RA_PV); Urg v1.10 (8 protocolos en 2 columnas y el cargado en dorado); Anest v1.9 (8 protocolos en acordeón, el primero abierto); Recetario v1.22 (hoja de plantilla: fármaco en tarjeta, dosis/vía/frecuencia/días/surtir en píldoras, indicaciones por renglón y «Acudir a Urgencias» en rojo).
  - MG v1.6.10 con la misma guía y **TyO v67** (6 dic 2026, «en todas las que tengan recetas»; `tyoassist` c29fb97, RA_PV 1.1 con encabezados «INDICACIONES — …», subviñetas y «Ver indicación completa» sobre la vista nueva). Son las 14 apps con receta; Radio y UCI no tienen recetas.
- **Idea del médico (5 dic 2026):** apps tipo ENARM para el MIR y el USMLE, reusando el motor de ENARM; falta planearlas.
- **ORL v1.8 y v1.9 (hechas):** reducción de prednisona en hipoacusia súbita (10 días a dosis plena y bajar 10 mg cada 2 días; fila 40) y Bell en menores de 16 años con casilla de decisión con los padres (1 mg/kg, máx. 50 mg × 10 días; fila 41).
- **Oftalmo v1.8 y v1.9 (hechas, 6 dic 2026):** acetazolamida sin «POR PRECISAR» (niños máx. 750 mg/día, embarazo: evitar en el 1.er trimestre; fila 42) y manitol 20 % a 1.5 g/kg en adulto, 1–2 g/kg en niños, ⛔ con sangrado intracraneal activo (fila 43). Autodiagnóstico 73/73.
- **ENARM v1.2 (hecha, 6 dic 2026):** Plan B 50–100 mL/kg (NOM-031, fila 44), AAS en Kawasaki 80–100 → 3–5 mg/kg/día (IMSS-395-10, fila 45) y AAS 150 mg semanas 12–36 en preeclampsia (IMSS-028-22, fila 46). Autodiagnóstico 51/51. **Fase 2 terminada.**
- **Study v0.5 (hecha, 6 dic 2026):** estado «en revisión» entre borrador y aprobado, en la app, en `validate-study.mjs` y en `ESQUEMA.md`; autodiagnóstico 45/45.
- **Siguiente (Fase 3):** el auditor clínico revisa los primeros 10 temas de TyO y los pasa a «en revisión»; el médico los aprueba uno por uno (Study v0.6, con su fecha y su fila en Notion). Después, ENARM v1.3 (esquema 1.1 con dificultad). GyO v1.11 ya alineó el AAS en preeclampsia a 150 mg (fila 47). Pendiente suelto: bajar de CENETEC los PDF de IMSS-395-10, SSA-156-08/SS-156-24 y GPC-IMSS-028-22. Pendiente en Oftalmo: confirmar en el BNFc original la dosis pediátrica de acetazolamida y si el frasco ámpula IV sigue en el Compendio.

## Tanda: Derma y UCI + Hub v0.11 (5 dic 2026)
- **Derma Assist v1.0** (`apps/derma/`, 75 pruebas) y **UCI Assist v1.0** (`apps/uci/`, 75 pruebas), plantilla A derivadas de ORL (UCI sin receta). Propuestas: `docs/PROPUESTA-DERMA-v1.0.md`, `docs/PROPUESTA-CRITICA-v1.0.md`.
- **Hub v0.11:** tarjetas en vivo, buscador, respaldo (`BK_APP_IDS`/`BK_LABELS`), 17 especialidades activas. Parche: `herramientas/parches/patch_hub_v0.11.py`. e2e ampliado a las dos apps (143 bien); `ra-core.test.cjs` no se amplía porque compara contra 4f497a8, donde derma y uci no existen; su equivalencia con RACore la cubre su autodiagnóstico.
- Publicado en tres commits: Derma v1.0, UCI v1.0 y Hub v0.11. Antes ya se publicaron MG v1.6 (DM2), MG v1.6.1 (lípidos ACC/AHA 2026 + PREVENT) y Recetario v1.17.
- **Pendientes del médico:** tope pediátrico de adrenalina 0.3 mg (Urg usa 0.5); potencia media del corticoide en dermatitis moderada (hoy baja); rangos de midazolam y fentanilo en UCI; regla renal de estatinas en MG; metas de glucosa del adulto mayor; **desplegar el puente v34 (ORL, Oftalmo, Radio) y v35 (Derma, UCI, commit c02eabc)** en Cloudflare.

## Tanda anterior: Recetario «fluido» estilo Huli+ (4 dic 2026, tarde, Claude Code)
Pedido del médico: «se ve bien pero lo siento clunky; quiero que sea fluido, con maquetas de recetas ya hechas por padecimiento».
- **v1.6 (ef599ee):** tarjeta «Plantillas por padecimiento» (búsqueda + Todas/Integradas/Mis plantillas). 16 plantillas de adulto copiadas de MG/ORL/GyO, sin dosis nuevas, con población, CIE-10 y guía; auditadas (`auditor-clinico`). «Guardar como plantilla» → `ra_v1_receta_plantillas` cifrada (misma DEK, AAD por sección, respaldo a-v2).
- **v1.7 (ee725db):** captura en pocos toques: usados recientemente con el último esquema, píldoras de presentación/dosis/intervalo/días, cantidad a surtir calculada (solo formas contables), Enter abre el resultado, barra fija «Emitir PDF».
- **v1.9:** «Repetir su última receta» del paciente activo. **v1.10:** búsqueda única (el buscador también sugiere plantillas).
- **v1.7.1:** alergias legibles en la lista de Pacientes. **v1.8:** importa por nombre aunque traiga dosis y forma (resuelve el pendiente de Urg; el antiguo v1.5.3 nunca se publicó).
- **Decisiones clínicas resueltas por el médico (4 dic 2026):** Recetario v1.11 (faringo con Centor ≥ 4 o prueba positiva; OMA adulto con amoxicilina-clavulanato; valaciclovir opcional en Bell; lumbalgia ACP 2017 sin paracetamol y omeprazol opcional) y MG v1.5.8 (cita de HTA corregida: AHA/ACC 2025, que sustituye a ACC/AHA 2017; ESC 2024). Queda POR PRECISAR la dosis de metocarbamol.
- **v1.12:** plantillas pediátricas por peso (9, copiadas de Pedi; peso y edad obligatorios; bloqueos por edad). Pendientes del médico en `docs/PLAN-RECETARIO.md` (v1.12).
- **v1.13:** pendientes clínicos resueltos (tope OMA 2 g, prednisolona GINA por edad, metocarbamol 1,500 mg c/6 h, citas IVU/piel).
- **v1.14:** «Surtir» con unidad. **v1.15:** inicio de sesión con PIN y Face ID/huella (WebAuthn PRF) en lugar de la «bóveda»; claves nuevas `ra_v1_receta_unlock_*_token`; falta probar Face ID en iPhone real.
- `herramientas/parches/bump_docs.py` ya acepta versiones con «v» (Hub v0.9, CLAUDE.md, e2e).

## Publicado hoy (en orden)
1. **Grupos de controlados conforme a la LGS** (art. 226, 234, 245, 251 y 252; reforma DOF 15 ene 2026 del tramadol, vigente 14 jul 2026):
   - Grupo I: metilfenidato y buprenorfina (estupefacientes del art. 234). El Recetario los bloquea.
   - Grupo II: tramadol y benzodiacepinas.
   - Grupo III: fenobarbital.
   - POR PRECISAR: zolpidem (se maneja como II) y el fundamento del tapentadol (bloqueado como I).
   - Versiones: Recetario v1.2, MG v1.5.5, Cx v1.8, GyO/MI/Pedi v1.7, Psiq v1.6, Geri v1.5 y Anest v1.6.
   - **Falta TyO** (repo `edgargm331/tyoassist`): el tramadol sigue en Grupo III.
2. **Recetario v1.3:** solicitud de estudios (E-000001) y hoja de referencia NOM-004 7.3 (REF-000001), cifradas y en PDF.
3. **Recetario v1.3.1:** el autodiagnóstico ya no altera los datos reales (`selfTestGuard`). Las demás apps se auditaron y son seguras.
4. **Hub v0.8:** hoja «Revisar antes de restaurar» antes de escribir cualquier respaldo, aviso si es de otra bóveda del Recetario, reversa atómica y botón Deshacer.
5. **ORL, Oftalmo y Radio v1.3:** citan la GPC mexicana o la NOM como «marco nacional» (`docs/AUDITORIA-GPC-ORL-OFT-RADIO.md`).
   - **No enlazar `cenetec-difusion.com`:** ya no es del CENETEC. Lo vigila `pruebas/dominios-prohibidos.test.cjs`.
7. **Recetario v1.4:** agenda de citas cifrada (`ra_v1_receta_agenda`), 57 pruebas. Siguiente del plan: recetar desde las especialidades (requiere plan del arquitecto).
8. **Psiq v1.7:** chip del paciente homologado (`px-chip-lbl`, aria-label).
9. **Driver de pruebas:** espera hasta 15 s el autodiagnóstico, porque el del Recetario tarda por PBKDF2.

## Decisiones que esperan al médico
- **MG v1.6 Crónicos** (`docs/PROPUESTA-MG-v1.6-CRONICOS.md`): escala de riesgo cardiovascular, metas de LDL y TA, topes de metformina e insulina. Aprobada por el médico el 4 dic 2026 en el chat de Claude Code (respuestas a las preguntas de decisión: metas ADA 2026, estratos ADA del adulto mayor, metformina máx. 1,000 mg/día con TFG 30–44 y no iniciar, insulina basal 10 U o 0.1–0.2 U/kg con titulación +2 U c/3 días). Ajustes de la auditoría clínica del mismo día: ver PLAN/TRASPASO.
- **Diferencias GPC frente a guía internacional en ORL:** Bell, rinosinusitis, otitis externa y faringoamigdalitis.
- **Alertas del Recetario** propuestas por la auditoría (aún no aplicadas):
  - Alergia a penicilina: alerta roja solo con cefalosporina de cadena lateral R1 similar o antecedente de anafilaxia.
  - Topes: amoxicilina 4 g, azitromicina 2 g, metronidazol 4 g, TMP 640 mg.
  - Interacciones graves: nitrato con inhibidor de PDE5, y dos anticoagulantes juntos.
- **Topes discrepantes en otras apps:** MG amoxicilina 3 g; azitromicina 500 mg; GyO/Cx enoxaparina 80 mg; MI apixabán 10 mg.
- Confirmar el puente v34 y v35 en Cloudflare.

## Cómo probar
```
export PATH="/c/Program Files/nodejs:$PATH" NODE_PATH=/c/Users/52445/ra-tools/node_modules
node .claude/skills/run-residentassist/driver.cjs selftest mg cx gyo mi pedi orl oftalmo radio derma uci psiq urg geri anest receta ritmo tyo [--theme light]
python -m http.server 8111 &  ;  PUENTE_JS=file:///C:/Users/52445/tyoassist-v29/index.js node pruebas/puente_local.mjs &
node pruebas/e2e_ra.cjs        # 118 bien · 0 con falla (4 dic 2026)
node --test pruebas/           # 97/97
```

---

# RESUMEN DE TRASPASO — Resident Assist (2 dic 2026)

## Cómo arrancar la sesión nueva
1. Abrir Claude Code con el repo **edgargm331/residentassist** (y **edgargm331/tyoassist-v29** si se trabaja el puente).
2. Pegar `PROMPT-INICIAL.md` y cambiar la «Primera tarea».
3. Al abrir, Claude lee solo `CLAUDE.md`, las reglas de `.claude/rules/` y los 5 subagentes de `.claude/agents/`. Antes de proponer, lee `docs/Resident-Assist-plan.md` y este traspaso.

## Qué es
Apps de guardia offline-first (PWA, CSS/JS vanilla, sin CDN) para residentes en México, interfaz Base44. Autor y responsable clínico: Dr. Edgar Leonardo Garduño Martínez. Publicado en GitHub Pages desde `main` → https://residentassist.app (repo público; `.nojekyll` publica todo, incluido `CLAUDE.md` y `docs/`).

## Estado publicado (main de residentassist, commit f471f38)
| App | Versión | Pruebas |
|---|---|---|
| Hub (raíz) | v0.3 | — |
| MG · GyO · MI · Pedi | v1.1 | 34 · 40 · 42 · 44 |
| **Cx** | **v1.2** (hoy) | **39** |
| Psiq | v1.2 | 41 |
| Urg | v1.2 | 49 |
| Geri · Anest | v1.1 | 41 · 46 |
| TyO (copia en apps/tyo) | v65 | 80 |
Autodiagnóstico 2 dic: **las 10 apps al 100 %** en oscuro y claro, sin errores JS.

## Lo que se hizo hoy
1. **Cx v1.2 (commit e51bca1):** decisión clínica del médico: la clase ATLS sale de la tabla de signos (FC 128, PAS 85, FR 32, confuso = **clase III**). El índice de choque ≥ 1.4 ya no sube a clase IV; ahora da un aviso de transfusión masiva (Mutschler, Crit Care 2013). +1 prueba (39). `CACHE_NAME cx-assist-v1.2`, tarjeta del Hub y README actualizados. Parche: `herramientas/parches/patch_cx_v12.py`.
2. **Kit de Claude Code instalado (commit f471f38):** `CLAUDE.md`, `.claude/agents` (explorador y probador = Haiku, programador = Sonnet, arquitecto y auditor-clinico = Opus), `.claude/rules`, `.claude/settings.json`, `docs/Resident-Assist-plan.md`, `pruebas/` (st_apps.cjs, e2e_ra.cjs, puente_local.mjs) y `herramientas/parches/`.
3. **Nueva regla del médico: commit y push a `main` siempre**, después de pruebas en verde y revisión del diff (ya escrita en `CLAUDE.md` y `settings.json`).
4. **Puente:** el v33 ya está en `main` de `tyoassist-v29` (commit ae09d06, VERSION "33": Geriatría, lee `note`/`context` de Urg, `imageMimeType`, indicación por acción). Pruebas: **93/93**. Punta a punta con el v33: **28/28**. **Falta que el médico confirme en Cloudflare → Workers → tyoassist-v29 → Deployments que está en Success.**
5. Quedó en GitHub la rama `cx-v1.2-atls` (ya está en main; se puede borrar).

## Pendientes (en orden)
1. ~~**Confirmar el despliegue del puente v33**~~ confirmado (3 dic 2026). Falta probar la IA en guardia.
2. **Anest v1.2:** encabezado y barra inferior iguales a las demás apps (íconos de línea en lugar de emojis, sin logo «An» + SOS distinto). Sin tocar datos ni contenido clínico.
3. **Decisión clínica de Cx:** el índice de choque ≥ 1.0 todavía sube a clase III y ≥ 0.9 a clase II. Solo se aprobó quitarlo de la clase IV.
4. ~~**Mudar TyO**~~ hecha (2 dic 2026): respaldo recuperado en `residentassist.app/apps/tyo/`, perfil/receta/rol/pacientes revisados por el médico, tarjeta del Hub en `./apps/tyo/`.
5. ~~**390 px del Hub**~~ y ~~**contrastes bajos del Hub (axe)**~~ hechas en Hub v0.5 (2 dic 2026).
6. **Ya venía así:** el chip de paciente de las apps v1.x no se actualiza al abrirlas (vive en cada app, no en el Hub).
6. Detalles menores: comentario con contador viejo («45 pruebas» en Anest); corregir cuando suba de versión. (El de Urg, «40 pruebas», ya se corrigió en v1.2.)
7. Opcional: puente v34 con Claude como proveedor, **solo con una clave propia creada en platform.claude.com** y guardada como secreto `ANTHROPIC_API_KEY` en Cloudflare.

## Reglas clave (detalle en CLAUDE.md)
- Datos: compartido `ra_v1_*` (theme, med_*, puente, rol, hist_ttl); clínico con prefijo propio por app; nunca borrar ni renombrar claves; respaldo AES-GCM 256 + PBKDF2 600,000.
- Contrato del puente intacto (TyO sin especialidad = idéntico al v31). Ningún dato que identifique al paciente viaja a la IA.
- Archivos del puente nunca en este repo; tokens solo como secretos de Cloudflare.
- No cambiar dosis ni criterios sin aprobación escrita del médico.
- Cambios por script con conteos (`rep(viejo, nuevo, veces)`); cada versión sube versión visible, `CACHE_NAME`, contador de pruebas, +1 prueba y tarjeta del Hub.
- Antes del commit: autodiagnóstico 100 % oscuro y claro, e2e en verde, 390 px.

## Cómo correr las pruebas
```bash
cd residentassist && python3 -m http.server 8111 &
node pruebas/st_apps.cjs "http://localhost:8111/apps/{id}/" mg cx gyo mi pedi psiq urg geri anest tyo ritmo
PUENTE_JS=../tyoassist-v29/index.js node pruebas/puente_local.mjs &
node pruebas/e2e_ra.cjs
cd ../tyoassist-v29 && node --test puente.test.js
```

## Aviso de seguridad
No configurar ningún `ANTHROPIC_BASE_URL` ni token de revendedores o servicios de terceros (tipo «Sub2API») en el repo ni en la sesión: mandarían el repo, las notas y los datos a un tercero (riesgo LFPDPPP) y van contra los términos de Anthropic. Lo seguro es un plan Pro o Max en claude.ai, o crédito de API propio en platform.claude.com.

## Ahorro de tokens
Opus solo coordina. Las búsquedas y pruebas van a Haiku y los parches a Sonnet. Usar `/clear` al cambiar de tema; `/model opusplan` es más barato.
