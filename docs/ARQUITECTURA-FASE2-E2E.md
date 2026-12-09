# Arquitectura Fase 2 — Resident ID, Sincronización Cifrada E2E y Consultorio Lite

> **ARQUITECTURA LISTA PARA ARRANCAR TRAS CIERRE DE FASE 1 (fila 115, 9 dic 2026) — SIN IMPLEMENTAR NI ACTIVAR COBRO HASTA CONFIRMAR INFRAESTRUCTURA.**
> **Rumbo:** `docs/ROADMAP.md` (Fase 2 · Consultorio Lite + primer cobro) y `docs/DECISIONES-MEDICO.md` (filas 85, 86 y 115: cifrado de extremo a extremo obligatorio; Fase 1 cerrada y piloto omitido por el médico).
> **Base técnica existente:** `core/ra-core-1.2.js` (AES-GCM 256 + PBKDF2-SHA256 600,000 iteraciones con soporte de `AAD`) y el Expediente cifrado local de `apps/receta/` (`ra_v1_receta_*`).

---

## 1. Puertas de entrada desde Fase 1 (estado al cierre, 9 dic 2026)
Estado de los 4 criterios de Fase 1 (`docs/ROADMAP.md`, fila 115):
1. **Piloto cerrado:** ⏭️ **omitido por autorización explícita del médico** (9 dic 2026, fila 115); `core/ra-metrics-1.0.js` Modo A permanece disponible opcionalmente en Ajustes del Hub `v0.21`.
2. **Calidad clínica:** ✅ `Resident Study v1.6` con `120/120` temas aprobados (`0 POR PRECISAR`, filas 107–112), banco base `ENARM v1.13` con `280` reactivos + `66` perlas aprobados (fila 113) y puntos `#2`, `#3`, `#4`, `#5`, `#10` de `docs/DOSIS-CANONICAS.md` unificados (fila 114).
3. **Marco legal publicado (Fase 1-D):** ✅ aviso de privacidad, términos de uso y aviso para pacientes aprobados por el médico y publicados offline en Hub `v0.21` ([`docs/LEGAL-BORRADOR.md`](LEGAL-BORRADOR.md), fila 115). Consultas evolutivas de Fase 2/Fase 4 permanecen documentadas en §5.
4. **Infraestructura de prueba y definiciones pendientes:** construir Fase 2 en rama separada conforme a [`docs/GOBERNANZA-RELEASE.md`](GOBERNANZA-RELEASE.md) antes de promover a `main`, y confirmar las definiciones operativas del médico (proveedor backend E2EE, pasarela de cobro y canal de recordatorios).

---

## 2. Resident ID (Identidad, sesiones y cero acceso a datos clínicos)
- **Propósito:** autenticar al médico usuario entre dispositivos y validar suscripciones (`ENARM` / `Plan Residente` / `Consultorio Lite`) **sin recibir ni almacenar llaves clínicas ni frases de bóveda**.
- **Autenticación recomendada:**
  - **Primaria:** Passkey / WebAuthn (FIDO2 resistente a phishing en iOS/Android/escritorio).
  - **Respaldo:** correo verificado + OTP / TOTP (MFA obligatorio si no hay passkey).
  - **Tokens de sesión:** acceso corto (15 min) + rotación de refresh token `HttpOnly` / vinculado a dispositivo; nunca en texto plano dentro de `localStorage` clínico ni en los sobres cifrados.
- **Separación estricta de secretos:** la sesión de `Resident ID` autoriza lecturas/escrituras de blobs opacos contra el almacenamiento en la nube, pero **no puede descifrar** ningún registro clínico ni de receta.

---

## 3. Sincronización cifrada de extremo a extremo (Zero-Knowledge E2EE)

### 3.1 Reutilización del núcleo auditado (`core/ra-core-1.2.js`)
La plataforma ya valida en `pruebas/ra-core-1.2.test.cjs` el sobre criptográfico `AES-GCM 256` con derivación `PBKDF2-SHA256` a `ITER = 600,000` (y lectura heredada `ITER_LEGACY = 120,000`) más `additionalData` (`AAD`) por contexto. Fase 2 extiende ese modelo a sincronización multi-dispositivo mediante jerarquía de dos capas:
1. **`DEK` (Data Encryption Key, AES-GCM 256 aleatoria por usuario/bóveda):** cifra localmente cada registro/colección antes de salir del navegador.
2. **`KEK` (Key Encryption Key, derivada con `PBKDF2-SHA256` 600,000 iteraciones de la frase maestra del médico):** envuelve únicamente la `DEK`. Cambiar contraseña o regenerar recuperación solo re-envuelve la `DEK` sin re-cifrar todo el historial ni enviar la frase maestra al servidor.

### 3.2 Recuperación de clave (obligatoria antes de construir)
- Siguiendo el modelo de bóveda de `apps/receta/`, al activar sincronización se genera un **código de recuperación de 24 caracteres** (alta entropía) que envuelve una copia adicional de la `DEK`.
- **Advertencia clínica/operativa explícita:** bajo modelo zero-knowledge puro, si el médico pierde simultáneamente su frase maestra y su código de recuperación de 24 caracteres, **ni el equipo de Resident Assist ni el servidor pueden descifrar sus expedientes** (solo es posible restablecer cuenta vacía nueva).

### 3.3 Colecciones sincronizadas y control de conflictos
- Colecciones opacas separadas (un blob cifrado por registro o lote firmado con versión):
  - `fichas` (fichas rápidas por app `ra_v1_<app>_fichas` + `tyo_fichas_v2`),
  - `hc` (documentos `ra-hc 1.0.0` bajo `ra_v1_<app>_hc` / `anest_hc`),
  - `expediente_receta` (notas SOAP, recetas, solicitudes de estudio, referencias y resultados `LAB-*`),
  - `estudio_progreso` (tarjetas SM-2 e historial sin PII — opcionalmente cifrado o ligado al usuario),
  - `agenda_privada` (detalles clínicos de la consulta, aparte de los metadatos de recordatorio).
- **Resolución de conflictos sin descifrar:** cada sobre incluye `{ id, collection, rev, updatedAtMs, deletedAtMs, deviceId, aad, salt, iv, ct }`. El servidor aplica control optimista por `rev` (`If-Match` / `ETag`) y el cliente resuelve colisiones localmente con el esquema ya probado en `bkMergeKeys` (`mayor timestamp / fusión sin pérdida` + historial de conflicto conservado).
- **Exclusión perpetua (`isSecret` de `RACore`):** nunca salen a la nube ni al respaldo claves `proxy_token`, `apikey`, ni caché temporal de audio (`ra_v1_scribe_audio` en IndexedDB, TTL 24 h).

---

## 4. Consultorio Lite sobre el Expediente de `apps/receta/`

El servidor se divide en **dos dominios aislados** conforme a la fila 85 de `docs/DECISIONES-MEDICO.md`:

| Dominio | Qué contiene | Visibilidad del servidor | Base legal / técnica |
|---|---|---|---|
| **A. Bóveda clínica (E2EE)** | Pacientes, antecedentes, notas SOAP, `ra-hc 1.0.0`, recetas ordinarias, resultados de laboratorio, motivos clínicos de cita | **100 % opaco** (`AES-GCM 256` + `AAD`) | `core/ra-core-1.2.js` + `core/ra-hc-1.0.js` |
| **B. Agenda operativa mínima** | Enlace público de disponibilidad (solo bloques libres/ocupados), fecha/hora de cita, nombre o alias proporcionado para el recordatorio y teléfono WhatsApp | **Legible solo si el médico/paciente activa recordatorios** | Consentimiento explícito revocable + purga automática tras vencer la ventana operativa |

- **Regla de no-mezcla:** la agenda operativa en servidor jamás almacena diagnóstico, CIE-10, motivo de consulta, alergias ni notas; solo referencia un `citaRef` opaco cuyo detalle clínico vive en la bóveda E2EE del médico.
- **Impresión / PDF y recetas controladas:** la emisión de recetas de controlados (Grupos II/III Art. 226 LGS) mantiene las alertas y bloqueos locales de `apps/receta/` (y prohibición total de Grupo I); cualquier evolución a firma electrónica o receta electrónica controlada queda sujeta a revisión legal y regulatoria (`POR PRECISAR`).

---

## 5. Consultas previas obligatorias (`POR PRECISAR` antes de programar Fase 2 / Fase 4)
1. **Entidad certificadora NOM-024 (consulta previa en Fase 2 para evitar rediseños en Fase 4):**
   - Confirmar si el almacenamiento zero-knowledge E2EE cumple con las auditorías de integridad y trazabilidad de la NOM-024 vigente cuando la bitácora del servidor solo ve metadatos de versión/acceso (`actorId`, `timestamp`, `docId`, `hashCt`) y los registros clínicos viven cifrados del lado cliente.
   - Definir alcance de inmutabilidad de notas firmadas vs adendas (`NOM-004`), firma electrónica avanzada (`e.firma` / PSC) y sellado de tiempo `NOM-151` en Fase 4.
2. **Abogado (LFPDPPP 2025 + COFEPRIS):**
   - Figura contractual de los subencargados de nube (almacenamiento de blobs cifrados y envío de recordatorios WhatsApp).
   - Redacción del aviso de privacidad específico para agenda pública y recordatorios a pacientes.
3. **Contador / Régimen fiscal:**
   - Arranque de suscripciones como Persona Física con Actividad Empresarial (PFAE) y definición del umbral para migrar a Persona Moral + emisión de CFDI (Fase 3 vía PAC).

---

## 6. Hoja de ruta técnica de Fase 2 (4 hitos secuenciales tras luz verde)
1. **Hito 2.1 — Resident ID + envoltorio `DEK/KEK`:** servicio mínimo de identidad (Passkey + TOTP), generación de código de 24 caracteres y pruebas unitarias determinísticas ES5 heredando invariantes de `RACore 1.2`.
2. **Hito 2.2 — Motor de sincronización por colección:** endpoints `GET/PUT` de sobres opacos con `ETag`/`rev`, cola offline en `IndexedDB` y pruebas de conflicto multi-dispositivo sin red.
3. **Hito 2.3 — Consultorio Lite (agenda pública y recordatorios):** enlace de reservas sin PII clínica, consentimiento del paciente para recordatorio y puente bidireccional seguro hacia `apps/receta/`.
4. **Hito 2.4 — Suscripciones y gating de plan:** activación comercial gradual (`ENARM` y `Plan Residente` primero, luego `Consultorio Lite`) con meta de salida de **8–15 suscriptores pagando 3 meses consecutivos**.
