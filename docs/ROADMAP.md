# ROADMAP — Resident Assist: de v0.19 a consultorio certificado NOM-024

> Documento rector aprobado por el médico el 7 dic 2026. Reemplaza al «Master Roadmap» externo (`resident_assist_master_roadmap_v0_19_a_v3_0_nom_024.md`), que estaba escrito sobre un estado viejo del repo. Decisiones: `docs/DECISIONES-MEDICO.md` filas 84–86. Autor y responsable clínico: Dr. Edgar Leonardo Garduño Martínez.

## Contexto
El médico compartió un «Master Roadmap» (v0.19 → v3.0 NOM-024) generado fuera de este repo y pidió una opinión y un plan bien estructurado para llegar a la meta. El documento tiene buena tesis de negocio, pero está escrito sobre un estado viejo del proyecto y choca con decisiones ya tomadas. Este plan lo corrige contra lo real (repo al 7 dic 2026) y ordena las fases con criterios de salida medibles.

**Decisiones del médico en esta sesión (7 dic 2026):**
1. Cobrar **cuando esté validado** (piloto con colegas y uso medido primero).
2. Consultorio en la nube con **cifrado de extremo a extremo** (el servidor no puede leer expedientes).
3. **Audio como en el documento** (escucha de consulta y pase). Revoca la fila 77 → requiere fila nueva y diseño de privacidad (ver Fase 1-C).
4. Puede dedicar **más de 5 h/semana** a revisar contenido.

## Qué me parece el documento
**Lo bueno (se conserva):** ciclo ENARM → residencia → consultorio; competir por valor clínico y no por agenda barata; frontera COFEPRIS como «apoyo documental con validación humana»; inmutabilidad de notas firmadas; ejecutar NOM-024 solo con flujo de caja.

**Desfasado respecto al repo real:**
- UCI y Derma, y las 15 apps clínicas, ya existen; Resident Study tiene **120/120 temas aprobados** (`v1.7`, `0 POR PRECISAR`); ENARM tiene **280 reactivos + 66 perlas del banco base aprobados** (`v1.13`) y **Volúmenes 1–5 (1,428 reactivos + 1,080 perlas) en borrador**; **USMLE `v1.5` y MIR `v1.2` aprobados (`0 POR PRECISAR`, fila 118)**. Escriba 1.1 está integrado en las 15 apps y el Worker v36 ya está desplegado.
- «1,436 temas»: hoy el cuello de botella clínico quedó superado en `Resident Study` (`120/120`), banco base `ENARM` (`v1.13`), `USMLE` (`v1.5`) y `MIR` (`v1.2`), quedando pendientes solo los Volúmenes 1–5 de ENARM (`1,428` reactivos).
- Hosting es GitHub Pages (no Cloudflare Pages).
- El Recetario **ya tiene expediente local** (fases 1–4: notas SOAP, HC, consentimiento, resultados cifrados): el «Consultorio Lite» no empieza de cero.

**Riesgos que el documento no cubre:**
- **Audio a la IA:** el audio no se puede anonimizar; la voz y los nombres dichos son datos sensibles. Escriba 1.1 transcribe con Whisper de Cloudflare y mantiene la transcripción fuera del redactor. El Worker v36 ya está desplegado, pero el uso con pacientes y el piloto siguen bloqueados hasta cerrar la revisión legal y las aprobaciones clínicas correspondientes.
- **Marco legal POR PRECISAR con abogado:** nueva LFPDPPP (publicada en 2025; el INAI desapareció y sus funciones pasaron a otra dependencia — verificar), clasificación COFEPRIS de software médico (las calculadoras de dosis podrían considerarse dispositivo médico), receta electrónica de controlados, seguro de responsabilidad civil.
- **Medición:** la app es offline y no mide uso; sin métricas no se puede declarar «validado».
- **Gobernanza:** hoy varias sesiones/herramientas publican en `main` en paralelo (pasó el 7 dic); con usuarios reales hace falta un canal de prueba antes de producción.
- **Un solo aprobador clínico** para 15 especialidades.

## Fases (cada una cierra con criterio de salida medible)

### Fase 1 · Validar (dic 2026 – mar 2027) — sin cobrar
**A. Calidad y gobernanza** *(auditoría técnica y gobernanza completadas el 7 dic 2026; pendiente puerta de piloto humano)*
- ✅ Revisar el Escriba ya publicado en las 14 apps (arquitecto Plantilla A, arquitecto B–E/TyO y auditor clínico) → `docs/AUDITORIA-ESCRIBA-E3.md`; correcciones aplicadas una app por versión (`Cx v1.19`, `Pedi v1.22`, `Psiq v1.15`, `Urg v1.14`, `Geri v1.17`, `Anest v1.18`, `TyO v73`) y drenado `resp.arrayBuffer()` en `sw.js`.
- ✅ Gobernanza de liberación y canal de pruebas (`docs/GOBERNANZA-RELEASE.md`: piloto antes de `main`, publicador único, checklist de pruebas y rollback); reemplazar el roadmap externo por `docs/ROADMAP.md`.

**B. Contenido (el cuello de botella)** — con >5 h/semana:
- ✅ Proceso y guía para revisores externos (`docs/GUIA-REVISORES.md`) alineado con `docs/PLAN-MAESTRO.md` b) (aprobación final exclusiva del médico en `docs/DECISIONES-MEDICO.md`), **18 carpetas de revisión** generadas (`docs/TABLERO-CONTENIDO.md`), inventario [`docs/INDICE-POR-PRECISAR.md`](INDICE-POR-PRECISAR.md) (`herramientas/auditar_por_precisar.mjs`) y CLI segura [`herramientas/aprobar_contenido.mjs`](../herramientas/aprobar_contenido.mjs) (*dry-run* por defecto).
- ✅ **120/120 temas de `Resident Study v1.6` aprobados** (`study = 0 POR PRECISAR`): 20 temas `TyO` (filas 107–110), 48 temas troncales `MI`/`Cx`/`GyO`/`Pedi` (`v1.5`, fila 111) y 52 temas restantes en `anest`/`mg`/`urg`/`derma`/`geri`/`oftalmo`/`orl`/`psiq`/`radio`/`uci` (`v1.6`, fila 112).
- ✅ Banco ENARM (`v1.15`): **100 % aprobado** tras completar la validación clínica de los **Volúmenes 1–5** (`547` casos / `1,708` reactivos + `1,146` perlas SRS en `estado: "aprobado"`, filas 113, 120 y 122, `0 POR PRECISAR` y `0` avisos en `validate-enarm.mjs`); arranca unificado (`S.fV = "todos"`) con sincronización en `inicio/index.html` (`v0.28`) y `diagnostico/index.html`.
- ✅ **`USMLE v1.5` y `MIR v1.2` aprobados (9 dic 2026, fila 118):** resueltas las 24 marcas `POR PRECISAR` (`17` en USMLE + `7` en MIR → `0 POR PRECISAR` en bancos USMLE/MIR).
- ✅ Puntos `#2`, `#3`, `#4`, `#5` y `#10` de `docs/DOSIS-CANONICAS.md` unificados en `MG v1.13`, `Pedi v1.26`, `ORL v1.17` y `Recetario v1.30` (fila 114).

**C. Escriba con audio (decisión 3 / filas 89–92)** *(núcleo 1.1 completo en las **15/15 apps clínicas**: `MG v1.6.15`, `Cx v1.20`, `GyO v1.20`, `MI v1.20`, `Pedi v1.23`, `ORL v1.14`, `Oftalmo v1.14`, `Radio v1.11`, `Derma v1.7`, `UCI v1.7`, `Anest v1.19`, `Psiq v1.16` con audio apagado por defecto, `Geri v1.18`, `Urg v1.15` y `TyO v74`; Worker v36 desplegado en Cloudflare el 9 dic 2026)* — diseño que respeta privacidad:
- ✅ Filas 89–92 aprobadas en `DECISIONES-MEDICO.md` (4 valores por defecto de `docs/PROPUESTA-ESCRIBA-AUDIO.md` y despliegue completo de Escriba 1.1 en las 15 apps clínicas).
- ✅ Núcleo nuevo `core/ra-scribe-1.1.js` + `.css` (la `1.0` sigue inmutable) conectado en las **15/15 apps clínicas** (`MG v1.6.15`, `Cx v1.20`, `GyO v1.20`, `MI v1.20`, `Pedi v1.23`, `ORL v1.14`, `Oftalmo v1.14`, `Radio v1.11`, `Derma v1.7`, `UCI v1.7`, `Anest v1.19`, `Psiq v1.16`, `Geri v1.18`, `Urg v1.15` y `TyO v74` preservando contrato v31): **consentimiento previo** obligatorio antes de grabar, `MediaRecorder` + Wake Lock + IndexedDB temporal (`ra_v1_scribe_audio`, TTL 24 h, cero audio en `localStorage`/respaldos), `writeField` booleano y `AbortController` de 45 s en envíos/transcripción.
- ✅ Candado estricto: `validateTranscribeResponse` exige Whisper (descarta Gemini o modelo vacío), limpieza local con `prepareForAi` y revisión clínica antes de armar `buildRequest` (cero audio hacia el LLM redactor). Audio en `Psiq v1.16` apagado por defecto (`allowPsiq: false`); `Pedi v1.23` nombra madre/padre/tutor.
- ✅ **Puente v36 (`tyoassist-v29`, `560534f` + `cbf2ae6`, `130/130`) desplegado en Cloudflare:** `task: "transcribir"` usa únicamente Whisper (`handleTranscribe`, fallo cerrado sin enlace AI o con `MODEL_AUDIO` no Whisper, cero llamadas a Gemini y cero logs de audio/texto). Despliegue activo al 100 %: versión `808f48f3-314f-4262-a989-30da0f0a3367`; *dry-run* de `63.44 KiB` (`20.34 KiB` gzip), binding `AI` y modelos Whisper confirmados. Se verificaron los nombres de los Secrets requeridos sin leer sus valores; `GEMINI_ACTIVO` sigue en `no`. ✅ Legal aprobado y publicado en Hub `v0.21` (fila 115); piloto omitido por decisión del médico.
- En PWA solo con pantalla abierta (Wake Lock); grabación con pantalla bloqueada queda para la app nativa (Fase 3).

**D. Legal mínimo:** ✅ aviso de privacidad, términos de uso y aviso para pacientes (Escriba) aprobados por el médico y publicados en Hub `v0.21` (`#modal-legal`, 100 % offline, LFPDPPP vigente DOF 20-03-2025 / reforma 14-11-2025, `Calle Álvaro Obregón 366, Moroleón, Guanajuato, México`, `edgargm331@gmail.com`, Tel. `442 506 2370`, [`docs/LEGAL-BORRADOR.md`](LEGAL-BORRADOR.md), fila 115). Consultas evolutivas de Fase 2/Fase 4 (subencargados en nube, COFEPRIS/NOM-024, PFAE vs. persona moral) quedan documentadas para su fase.

**E. Piloto cerrado:** ⏭️ **omitido por autorización explícita del médico** (9 dic 2026, fila 115) para avanzar directo a Fase 2. El módulo local opcional `core/ra-metrics-1.0.js` (Modo A sin red ni datos de pacientes, fila 94) permanece disponible en Ajustes del Hub `v0.21`, junto con [`docs/GUIA-PILOTO.md`](GUIA-PILOTO.md) y [`herramientas/piloto/consolidar_piloto.mjs`](../herramientas/piloto/consolidar_piloto.mjs).

**Criterio de salida:** ✅ **Fase 1 cerrada (9 dic 2026, fila 115):** troncales (`120/120` temas) y banco base ENARM (`280` reactivos + `66` perlas) aprobados, Worker `v36` desplegado en Cloudflare, aviso legal aprobado y publicado en Hub `v0.21`, y piloto humano de 4 semanas omitido por decisión del médico. Luz verde para arrancar Fase 2 tras definir infraestructura y cobro (`docs/ARQUITECTURA-FASE2-E2E.md`).

### Fase 2 · Consultorio Lite + primer cobro (`residentassist-cloud` + rama `fase2-e2ee`, fila 116)
- ✅ **Resident ID (`src/auth.js` + `core/ra-cloud-1.0.js`):** cuenta por correo + OTP de 6 dígitos, TOTP 2FA (RFC 6238), Passkeys WebAuthn (ES256/RS256) y sesiones JWT 15 min + refresh rotatorio `HttpOnly`.
- ✅ **Sincronización con cifrado de extremo a extremo (`core/ra-e2ee-1.0.js` + `core/ra-sync-1.0.js` + `src/sync.js`):** `DEK`/`KEK` AES-GCM 256 + PBKDF2 600,000, código de recuperación de 24 caracteres, sobres opacos en R2, control optimista `If-Match` / `409 Conflict` con fusión sin pérdida y bitácora sin texto clínico en D1 (`audit_log`).
- ✅ **Consultorio Lite sobre Recetario `v1.31` + [`citas/index.html`](../citas/index.html):** agenda pública sin PII clínica (candado LFPDPPP + consentimiento explícito), `.ics` RFC 5545, adaptadores Resend/WhatsApp listos tras Secret, e importación cifrada hacia `ra_v1_receta_agenda` con `citaRef` opaco.
- ✅ **Cobro Stripe México (`src/billing.js` + Hub `v0.22` `#modal-cloud`):** catálogo MXN (`free`, `enarm` $199, `residente` $299, `consultorio` $499/mes), fallo cerrado `503` sin Secrets y webhook HMAC-SHA256 idempotente.
- ✅ **Despliegue Fase 2 en Cloudflare + fusión a `main` (9 dic 2026, fila 117):** Worker `residentassist-cloud v1.1.0` activo en `https://residentassist-cloud.edgargm331.workers.dev` (`14091e08-a2f3-4123-b1c5-5806ca86c6e7`), D1 `residentassist-cloud-db` (`d3030070-83fa-482b-b82d-a47397fbf3c2`) con migraciones `0001`–`0002`, secreto `SESSION_SIGNING_KEY` y almacenamiento E2EE opaco en D1 `vault_blobs` mientras se habilita R2 en Dashboard (`código 10042`). Meta comercial vigente tras cargar `STRIPE_SECRET_KEY`/`EMAIL_API_KEY`: alcanzar 8–15 suscriptores pagando 3 meses seguidos.

### Fase 3 · Clínica multiusuario + app nativa (base completa en código e infraestructura, fila 117)
- ✅ **Roles con llaves compartidas por clínica (`core/ra-clinic-1.0.js` + `src/clinic.js`):** roles `titular`, `asociado` y `recepcion` sobre ECDH P-256 + HKDF-AES256GCM; candado criptográfico `403` para que **recepción nunca reciba la clave clínica E2EE** ni acceda a `/sync/`.
- ✅ **Módulo ARCO (`src/arco.js`), bitácora NOM-024 y catálogos DGIS offline (`core/ra-dgis-1.0.js` + Hub `v0.23`):** exportación ARCO JSON, folio LFPDPPP (20 días hábiles), borrado criptográfico total en D1/R2 y consulta 100 % offline de `CIE-9-MC`, validador `CLUES` y `CNIS` orientativo (CIE-10 ya en `core/ra-cie10-1.0.js`).
- ✅ **Capacitor (`C:\Users\52445\residentassist-mobile` → `edgargm331/residentassist-mobile`):** scaffold iOS/Android con puente ES5 `RANative` (Face ID/biometría, notificaciones operativas sin PII LFPDPPP, audio en segundo plano con consentimiento obligatorio) y `sync_web_assets.mjs`. Pendiente compilación nativa en Xcode / Android Studio.
- ✅ **CFDI 4.0 (`src/cfdi.js` + Hub `v0.23`):** perfil fiscal SAT, vista previa exenta de IVA Art. 15-XIV LIVA (`ObjetoImp = "01"`, cero CIE-10/diagnósticos) y timbrado fail-closed `503` listo para conectar PAC autorizado (`PAC_MODE` + `PAC_API_KEY`).

### Fase 4 · Base técnica lista y conectada en Hub `v0.24` (`residentassist-cloud v1.2.0`, fila 118)
- ✅ **Interoperabilidad HL7 FHIR R4 local (`core/ra-fhir-r4-1.0.js` + `Recetario v1.33` + Hub `v0.24` `#modal-fase4`):** exporta notas emitidas como `Bundle/document` (`Composition`, `Patient`, `Practitioner`, `Encounter`, `Condition` CIE-10 y `Observation` LOINC incluyendo panel TA compuesto `85354-9`) sin envío al backend. Validado con **0 errores** contra el validador oficial HL7 FHIR R4 sobre Bundle sintético. **Nota regulatoria:** esto NO declara conformidad con perfiles nacionales DGIS ni certificación NOM-024 mientras no exista perfil publicado ni evaluación ante entidad certificadora acreditada.
- ✅ **Inmutabilidad SHA-256 / NOM-151 (`core/ra-nom151-1.0.js` + `core/ra-cloud-1.0.js` + `src/nom151.js` `v1.2.0`):** sello canónico SHA-256 local, cadena append-only con adendas no destructivas, firma ECDSA P-256, anclaje cloud por hashes únicamente (`/v1/nom151/{anchor,anchors}` en D1 `nom151_anchors`) y modo fail-closed `503` en `/v1/nom151/stamp` mientras `PSC_MODE = "disabled"` (no equivale por sí solo a constancia oficial NOM-151-SCFI-2016 ni e.firma SAT hasta conectar PSC acreditado y evaluación NOM-024).
- ✅ **RAG sobre contenido aprobado + calculadoras determinísticas (`core/ra-rag-search-1.0.js` `v1.0.1` + `core/ra-rag-calc-1.0.js` + `Study v1.7` + Hub `v0.24`):** corpus SHA-256 fijado (`120` temas / `1,045` fragmentos aprobados, `docs/ARQUITECTURA-RAG-1.0.md`), deduplicación por documento, abstención explícita, **9** calculadoras determinísticas auditadas (`paracetamol_ped`, `amoxi_oma_ped`, `adrenalina_anafilaxia`, `cad_potasio_gate`, `ckd_epi_2021`, `imc`, `pam`, `anion_gap`, `osmolaridad`) + redacción anti-PII (`la IA cita; el código calcula`). Puerta futura: evaluación humana de relevancia en caso de conectar LLM redactor.
- ✅ **Fase 3 Técnica + Cierre Clínico 100 % ENARM (`core/ra-vault-idb-1.0.js`, CSP cerrada en 21 apps, `ENARM v1.15`, `inicio/index.html v0.28` y `Hub v0.28`, fila 122):** bóveda local cifrada en **IndexedDB** (`RAVaultIDB 1.0.0`, AES-GCM-256 granular con AAD, migración de progreso/notas desde `localStorage` sin almacenar secretos y envoltorio biométrico **WebAuthn PRF**), cierre de todo `connect-src https:` abierto en las **26 páginas HTML** (verificado con `pruebas/csp-apps.test.cjs`), aprobación clínica 100 % de **ENARM Vol. 1–5** (`547` casos / `1,708` reactivos / `1,146` perlas, `0` avisos) e integración en `#cl-panel-vault` de `Hub v0.28`. Continuación de Fase 2 (`inicio/index.html` + `diagnostico/index.html` + `acceso/index.html` + `citas/index.html` + `core/ra-plans-1.0.js` + `Anest v1.22` + `cloud v1.3.0`, filas 119–121) operativa para el piloto médico.
- Pendientes de certificación externa: persona moral / políticas de continuidad, entidad certificadora NOM-024 y PSC acreditado NOM-151.

## Qué hago primero (activación de terceros, apps nativas y contenido en paralelo)
1. Seguir [`docs/GUIA-ACTIVACION-PILOTO.md`](GUIA-ACTIVACION-PILOTO.md) en Cloudflare Dashboard (`residentassist-cloud v1.3.0`): no se requiere R2 para arrancar (D1 `vault_blobs` ya guarda los sobres E2EE); basta cargar `EMAIL_API_KEY`, `STRIPE_SECRET_KEY` y `STRIPE_WEBHOOK_SECRET` y activar `EMAIL_MODE`/`STRIPE_MODE` en `wrangler.toml` para abrir piloto real con Pase Temporada `$899`. R2 (`10042`), `PAC_API_KEY` y `PSC_API_KEY` quedan para después de validar la compuerta del Día 45 (`≥ 30 %` retención W4, `10–15 %` conversión).
2. En `C:\Users\52445\residentassist-mobile`: ejecutar `npm install && npm run sync:web && npx cap add ios && npx cap add android` al preparar builds firmados en Mac / Android Studio.
3. Cuando el médico lo solicite, continuar la revisión clínica de Volúmenes 1–5 de ENARM (`1,428` reactivos) y puntos `#6`–`#14` de `docs/DOSIS-CANONICAS.md`.

## Verificación
- Cada versión: autodiagnóstico 100 % oscuro/claro, `pruebas/e2e_ra.cjs` en verde, `node --test pruebas/`, 390 px, revisión de arquitecto (y auditor clínico si hay contenido).
- Escriba con audio: prueba con grabación sintética (sin pacientes reales) que confirme que el modelo de redacción recibe solo texto limpio y que el audio se borra.
- Fases: el criterio de salida de cada una se mide con las métricas del piloto y se anota en `docs/Resident-Assist-plan.md` antes de pasar a la siguiente.
