# Plan del arquitecto · Copiloto clínico sin identificadores (Plan Consultorio, paso 5)

> 14 dic 2026. Requisito de `docs/PLAN-CONSULTORIO.md` («Copiloto sin identificadores: requiere puente; plan del arquitecto antes»)
> y de `CLAUDE.md` (contrato con el puente y reglas de privacidad). Una versión = un cambio.

## Qué es
Una hoja **«Copiloto clínico»** en el Hub para preguntas clínicas **generales** («criterios de referencia de pielonefritis en
embarazo», «interacción warfarina–TMP/SMX»). No conoce al paciente y no se le deben dar datos que lo identifiquen.

## Dónde vive
- **Hub `v0.35`**: opción «Preguntar al Copiloto» en la hoja (+) «¿Qué quieres hacer?» (grupo *Consultar*) y botón en «Más»
  (herramientas). Abre `#modal-copiloto`.
- **No** vive en el Recetario: la bóveda cifrada sigue sin IA (decisión vigente).

## Flujo (siempre con vista previa, sin paso directo)
1. **Pregunta**: texto libre, máximo 2,000 caracteres.
2. **Limpieza local** con `RACore 1.2 pii.prepareForAi` (perfil estricto aprobado el 3 dic 2026, el mismo del Escriba):
   oculta o bloquea nombre etiquetado, CURP, NSS, RFC, teléfono, correo, expediente/folio, domicilio y fecha de nacimiento.
3. **«Esto es exactamente lo que va a la IA»**: pantalla obligatoria con el texto limpio y cuántos datos se ocultaron.
4. **Respuesta** marcada «Borrador de IA · verifica antes de usarlo», con «Copiar» y «Nueva pregunta».
   No se guarda: ni `localStorage`, ni IndexedDB, ni historial, ni respaldo. Al cerrar la hoja se borra de la pantalla.

## Puente (sin cambios al Worker)
- El puente v36 acepta `{ specialty, task: "copiloto", prompt, systemInstruction }`: con `specialty` usa su indicación de
  especialidad, una tarea desconocida no agrega pista extra, y responde `ok`, `text`, `specialty` y `candidates[0]…`.
  Con `GEMINI_ACTIVO = no` contesta Cloudflare Workers AI (Gemma 4 / Llama 4).
- `specialty: "mg"` (pregunta general). Mismos `ra_v1_proxy_url` y `ra_v1_proxy_token` del Hub (cabecera `X-RA-Token`).
- `AbortController` de 45 s. Sin imágenes ni audio en el cuerpo.
- CSP del Hub: `connect-src` ya permite `https://*.workers.dev` y `localhost` (pruebas).

## Reglas clínicas en la instrucción del sistema
1. Guías vigentes citadas con nombre y año (GPC de CENETEC/IMSS, NOM, OMS o sociedades internacionales).
2. Si no hay certeza o guía: escribir «POR PRECISAR» y decir qué falta.
3. Dosis solo con dosis máxima y ajuste renal o pediátrico cuando aplique; si no hay certeza, no dar la dosis.
4. Las dosis y criterios aprobados en las apps (`docs/DECISIONES-MEDICO.md`) mandan sobre la respuesta de la IA.
5. Breve (viñetas, ≤ 12 renglones), español de México, sin pedir ni repetir datos del paciente; respetar marcas como `[NOMBRE]`.
6. Cerrar siempre con «Verifica con tu juicio clínico y los protocolos de tu unidad.»

## Técnica
- Núcleo nuevo `core/ra-copiloto-1.0.js` (ES5, sin almacenamiento, sin `innerHTML`, sin URLs): `systemInstruction`,
  `prepare`, `isClean`, `buildRequest` (rechaza texto sin limpiar), `parseResponse`.
- El Hub carga `core/ra-core-1.2.js` y el núcleo **solo al abrir el Copiloto** (el arranque del Hub no cambia) y su `sw.js`
  los guarda sin conexión.
- Pruebas: `pruebas/ra-copiloto-1.0.test.cjs` (limpieza, forma del cuerpo, instrucción, respuesta) y `e2e_hub_v029.cjs`
  (vista previa obligatoria, el cuerpo que sale no lleva el CURP ni el nombre, respuesta del puente local, cero claves nuevas).

## Riesgos y mitigación
- **La IA se equivoca** → borrador marcado, guías citadas, «POR PRECISAR» y el médico decide.
- **Un dato raro no detectado** → la vista previa es obligatoria y el aviso pide no escribir datos del paciente.
- **Legal** → el aviso de privacidad ya menciona el puente de IA; la revisión del abogado (fila 123) también cubre esto.

## Fuera de alcance
- Preguntas sobre un paciente del expediente, adjuntar estudios o fotos, historial de conversaciones: fase posterior y con
  decisión del médico.
