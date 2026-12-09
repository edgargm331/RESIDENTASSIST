# Propuesta: Escriba con audio (Escriba 1.1)

> Estado: **aprobada e implementada en código (4 valores por defecto, `DECISIONES-MEDICO.md` fila 89 · 7 dic 2026).** Núcleo `core/ra-scribe-1.1.js`, piloto en **MG v1.6.15** y **Puente v36** (`tyoassist-v29` commit `560534f`, `task:"transcribir"` solo Whisper) construidos y verificados; falta desplegar v36 en Cloudflare. Rumbo: `docs/ROADMAP.md` Fase 1-C.
> Autor y responsable clínico: Dr. Edgar Leonardo Garduño Martínez. La puerta de aprobación para construir ya está cerrada; el uso operativo sigue pendiente del despliegue autenticado del Worker y de la revisión jurídica.

## Qué hace (en una frase)
El médico pide permiso al paciente, toca «Escuchar», la app graba la consulta o el pase, **convierte el audio en texto**, quita los datos del paciente de ese texto **en el teléfono**, se lo muestra al médico y solo entonces pide el borrador a la IA, igual que el Escriba de hoy.

## La regla que se conserva
**El modelo que redacta la nota nunca recibe audio ni datos identificables.** El audio solo lo procesa un transcriptor (Whisper) que no guarda nada; lo que llega al modelo de redacción es el texto limpio que el médico ya vio.

## Hallazgo en el puente (7 dic 2026, `tyoassist-v29/index.js`, solo lectura)
- El puente ya transcribe con **Whisper de Cloudflare** (`@cf/openai/whisper-large-v3-turbo`, respaldo `@cf/openai/whisper`) y tiene un modo «dictado» que devuelve **la transcripción literal sin pasarla por otro modelo**.
- **Pero** si Gemini está activo, el audio se manda **directo a Gemini** (no a Whisper). Eso rompería la regla.
- **Cambio necesario en el puente (v36, fuera de este repo):** una tarea `task: "transcribir"` que **siempre** use Whisper de Cloudflare, nunca Gemini, devuelva solo el texto y no registre audio ni texto en `console.log`. Lo demás del contrato no cambia (TyO sigue igual que v31).

## Flujo (7 pasos)
1. **Consentimiento:** hoja propia «¿El paciente acepta que se grabe para redactar la nota?» con el texto del aviso de privacidad. Sin «Sí, acepta» no se graba. La nota lleva la línea «Consentimiento verbal para grabación con fines de documentación: sí (fecha y hora)». *(POR PRECISAR con abogado: si basta el consentimiento verbal anotado o se requiere por escrito.)*
2. **Grabar:** `MediaRecorder` con el formato que acepte el teléfono (`audio/mp4` en iPhone; `audio/webm;codecs=opus` en Chrome), voz mono 24–32 kbps, pantalla encendida con Wake Lock, cronómetro, pausa y medidor de nivel. En la PWA **solo con la pantalla abierta**; con pantalla bloqueada queda para la app nativa (Fase 3).
3. **Guardar temporal:** trozos cada 10 s en IndexedDB (`ra_v1_scribe_audio`, base propia). **Nunca** en respaldo ni en `localStorage`. Se borra al terminar la transcripción, al descartar, con «Fin de guardia», al cambiar de paciente y, por si acaso, al abrir la app si tiene más de 24 h.
4. **Transcribir:** trozos de ≤ 6 MB (≈ 10 min) a `task:"transcribir"` del puente; la app une los textos. Sin red: el audio espera en IndexedDB con aviso visible y se transcribe al volver la red.
5. **Limpiar:** la transcripción pasa por `RACore.pii.prepareForAi` con `known()` del paciente activo (igual que hoy). Si la limpieza bloquea, no sigue.
6. **Revisar:** el médico ve el texto limpio exacto y lo puede corregir.
7. **Redactar:** sigue el Escriba de hoy (`buildRequest` → borrador → inserción campo por campo).

## Núcleo nuevo: `core/ra-scribe-1.1.js`
- La 1.0 es inmutable (sha256 fijado). La 1.1 agrega la grabación y la transcripción, y corrige lo anotado:
  - `writeField` devuelve si escribió (hoy el botón dice «✓ Insertado» aunque la app se niegue).
  - Corte real a 45 s con `AbortController` (requiere que cada app acepte `signal` en `callAiBridge`).
- Las apps pasan de 1.0 a 1.1 una por versión, empezando por MG.

## Candados
- Sin consentimiento, no hay botón de grabar.
- Psiq: grabación **apagada por defecto** (tema sensible); se activa solo si el médico lo decide aparte.
- Pedi: el consentimiento lo da la madre, el padre o el tutor; la hoja lo dice.
- Ningún audio en respaldo, en exportación ni en la Entrega de guardia.
- Si el puente responde con otro modelo que no sea Whisper en la transcripción, la app descarta la respuesta.

## Decisiones para el médico (con valor por defecto)
1. ¿Consentimiento verbal anotado en la nota es suficiente para empezar el piloto? **Por defecto: sí, y se revisa con abogado antes de abrir a más colegas.**
2. ¿Psiq con grabación apagada por defecto? **Por defecto: sí.**
3. ¿Piloto de audio solo en MG primero? **Por defecto: sí.**
4. ¿Autoriza el cambio del puente (v36, `task:"transcribir"` solo con Whisper)? **Por defecto: sí; usted lo despliega en Cloudflare.**

## Pruebas mínimas
- Grabación sintética (voz de prueba sin pacientes reales) → la petición al modelo de redacción contiene solo texto limpio; ningún `inlineData` de audio.
- El audio desaparece de IndexedDB al terminar, al descartar, con Fin de guardia y al cambiar de paciente.
- Sin consentimiento no se puede grabar.
- iPhone (Safari) y Chrome: formato correcto y recuperación si la pantalla se apaga.
