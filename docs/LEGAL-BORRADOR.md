# Aviso de privacidad, términos de uso y aviso para pacientes (aprobado)

> **APROBADO POR EL MÉDICO Y PUBLICADO EN HUB `v0.21` (9 dic 2026).** Registro: `docs/DECISIONES-MEDICO.md` fila 115. Rumbo: `docs/ROADMAP.md` Fase 1-D.
> **Base legal identificada:** la nueva LFPDPPP se publicó en el DOF el 20-03-2025; el texto vigente de la Cámara de Diputados indica última reforma DOF 14-11-2025. Su artículo 2, fracción XV, define «Secretaría» como la Secretaría Anticorrupción y Buen Gobierno.
> **Autor y responsable:** Dr. Edgar Leonardo Garduño Martínez (`Calle Álvaro Obregón 366, Moroleón, Guanajuato, México` · Tel. `442 506 2370` · Correo `edgargm331@gmail.com`).

## Lo que hace hoy la plataforma con los datos (base del aviso; verificado en el código)
- **Todo vive en el teléfono** (`localStorage` del navegador, un solo origen `residentassist.app`). No hay servidor de Resident Assist que guarde expedientes ni cuentas.
- **Respaldos:** los genera el usuario, cifrados (AES-GCM 256, PBKDF2-SHA256 600,000) y sin tokens ni claves de IA.
- **Telemetría agregada opcional (piloto Resident ID):** el modo offline nunca transmite telemetría. Quien conecte una cuenta Resident ID y active expresamente las métricas agregadas en Ajustes transmite únicamente eventos técnicos sin PII (módulo abierto, enfoque inicial, puntaje numérico de mini-diagnóstico y errores de cuota), sin datos de pacientes ni texto libre, eliminables en cualquier momento mediante cancelación ARCO.
- **IA (opcional):** si el médico la configura, el texto de la nota viaja al puente de IA **después** de quitar nombre, CURP, NSS, RFC, teléfono, correo, expediente, fecha de nacimiento y cama (`RACore.pii.prepareForAi`) y de mostrárselo al médico. El puente es un Worker de Cloudflare operado por el responsable (`tyoassist-v29`); reenvía a Google Gemini o a Cloudflare Workers AI y no guarda texto clínico en el puente.
- **Escriba con audio:** Escriba 1.1 está integrado en las 15 apps clínicas y respaldado por el Worker `v36` desplegado en Cloudflare (9 dic 2026), que transcribe exclusivamente con Whisper de Cloudflare; el audio temporal se procesa en el puente y no se envía al modelo redactor. El audio temporal se conserva en IndexedDB local con borrado automático a las 24 horas y no se incluye en respaldos.

## 1. Aviso de privacidad para usuarios (médicos y estudiantes)
**Responsable:** Dr. Edgar Leonardo Garduño Martínez, con domicilio para oír y recibir notificaciones en Calle Álvaro Obregón 366, Moroleón, Guanajuato, México, teléfono 442 506 2370 y correo electrónico `edgargm331@gmail.com`.

**Datos que se tratan:**
- **Del usuario:** nombre, cédula profesional, especialidad, unidad, domicilio y teléfono del consultorio que él captura para sus recetas. **Se guardan solo en su teléfono.**
- **De sus pacientes:** los que el médico captura en sus fichas, notas y recetas. **Se guardan solo en su teléfono**, cifrados donde la app lo indica. Resident Assist no los recibe.
- **Texto o audio enviados opcionalmente a la IA:** ya sin datos identificables en el caso de texto, solo para redactar o mejorar la nota; **no se guarda** en el puente propio. Cloudflare y Google tratan las solicitudes transitorias conforme a sus respectivas políticas vigentes.

**Finalidades:** primarias: funcionamiento de calculadoras, notas, recetas, estudio y respaldo. Secundarias: ninguna (no hay publicidad ni venta de datos).

**Transferencias:** ninguna de datos identificables. El texto ya limpio se envía a proveedores de IA (Google, Cloudflare) exclusivamente para la redacción o transcripción solicitada por el médico.

**Derechos ARCO:** como los datos están en el teléfono del usuario, puede consultarlos, corregirlos y borrarlos desde la app («Fin de guardia», borrar fichas, borrar respaldo). Para dudas o ejercicio de derechos ARCO: correo `edgargm331@gmail.com`, teléfono `442 506 2370` o domicilio en `Calle Álvaro Obregón 366, Moroleón, Guanajuato, México`.

**Cambios al aviso:** se publican en `residentassist.app` con fecha.

## 2. Términos de uso
1. **Herramienta de apoyo:** Resident Assist es apoyo documental, educativo y de consulta. **No sustituye el juicio clínico**, no diagnostica ni prescribe por sí sola y no es un dispositivo médico.
2. **Responsabilidad del médico:** quien usa la app revisa y firma sus notas y recetas (NOM-004-SSA3-2012) y responde por ellas.
3. **Contenido:** cada dosis y criterio cita su guía; el contenido aún marcado como pendiente de verificación o «borrador» no está aprobado.
4. **IA:** el borrador de la IA puede tener errores; la app marca cifras que no estaban en el dictado, pero la revisión es del médico.
5. **Sin garantía de disponibilidad** mientras sea gratuita; funciona sin red salvo la IA.
6. **Estudio:** ENARM, USMLE y MIR Assist no pertenecen a la CIFRHS, la NBME ni el Ministerio de Sanidad.
7. **Ley aplicable y jurisdicción:** Estados Unidos Mexicanos (LFPDPPP vigente publicada en el DOF el 20-03-2025, reforma DOF 14-11-2025; Secretaría Anticorrupción y Buen Gobierno) y jurisdicción en `Moroleón, Guanajuato, México`.

## 3. Aviso para pacientes (cuando el médico use el Escriba)
> «Su médico usa una herramienta que le ayuda a redactar su nota clínica. Antes de usar inteligencia artificial, la herramienta intenta quitar los datos identificables del texto. Usted puede pedir que no se use. Si se activa el dictado con audio tras su autorización previa, la voz se envía al servicio de transcripción de Cloudflare para convertirla en texto; el audio se conserva temporalmente en el dispositivo y se elimina al purgarlo o al vencer el plazo de 24 horas. El texto transcrito se revisa y limpia antes de enviarse al servicio de redacción. La herramienta no guarda el audio en sus propios servidores.»

## Notas para revisión futura (Fase 2 / Fase 4)
Antes de activar cuentas en la nube, agenda pública con recordatorios o cobro comercial en Fase 2 y certificación en Fase 4, conviene documentar con asesoría especializada:
1. Figura contractual de subencargados en la nube (almacenamiento de blobs E2EE y envío de recordatorios) y aviso de privacidad específico para reservas/recordatorios.
2. Mecanismo documental del consentimiento para grabación de voz (verbal anotado vs. escrito conforme al art. 8 de la LFPDPPP) en uso con pacientes reales.
3. Clasificación COFEPRIS de software médico y compatibilidad de almacenamiento zero-knowledge E2EE con auditorías NOM-024 (consulta previa en Fase 2).
4. Régimen fiscal para cobro comercial (Persona Física con Actividad Empresarial al arranque vs. Persona Moral + CFDI en Fase 3–4) y seguro de responsabilidad civil.

## 4. BORRADOR pendiente de aprobación — agenda en línea y cuenta Resident ID (19 dic 2026)
> **No publicado.** Requiere la aprobación escrita del médico (`docs/DECISIONES-MEDICO.md`) y la revisión del abogado (punto 1 de las notas de arriba) **antes de activar el correo de la nube o anunciar la agenda en línea**.
> **Por qué hace falta:** el aviso publicado (punto 1) dice que los datos de pacientes se guardan solo en el teléfono. Es cierto para fichas, notas y recetas. Pero la agenda en línea (`/citas/`) guarda en el servidor de Resident Assist (Cloudflare) el **nombre o alias y el medio de contacto** que escribe el paciente, y la página de citas no enlaza ningún aviso. Verificado en el código: `residentassist-cloud/src/consultorio.js` (tabla `public_bookings`) y `citas/index.html`.

### 4.1 Cambio propuesto al punto 1 («Datos que se tratan»)
Agregar después de «De sus pacientes»:
- **Agenda en línea (solo si el médico la activa):** para pedir una cita, el paciente escribe su nombre o un alias y un correo o teléfono. Esos datos se guardan en el servidor de Resident Assist (Cloudflare) únicamente para confirmar y recordar la cita, y el médico puede borrarlos desde el Recetario. **Nunca se piden ni se aceptan datos clínicos** (el servidor rechaza diagnósticos, síntomas, medicamentos, CURP o NSS).
- **Cuenta Resident ID (solo si el usuario la crea):** correo, sesiones activas y, si sincroniza, sobres cifrados que el servidor **no puede leer** (la llave nunca sale de sus dispositivos). Puede borrar la cuenta completa desde la app; si tiene una suscripción, primero se cancela el cobro.

Y en «Transferencias»: Cloudflare (alojamiento y base de datos) y, solo si el médico los activa, Resend (correo de recordatorio) y Meta WhatsApp, como proveedores que tratan los datos por cuenta del responsable.

### 4.2 Aviso de privacidad simplificado para la página de citas (`/citas/`)
> «**Aviso de privacidad simplificado.** [Nombre del médico titular del consultorio] es responsable de los datos que escribes aquí; Resident Assist los guarda por su cuenta en servidores de Cloudflare. Solo pedimos tu nombre o un alias y un correo o teléfono, y solo los usamos para confirmar y recordarte esta cita; no los usamos para publicidad ni los vendemos. No escribas diagnósticos, síntomas ni medicamentos. Puedes pedir que se corrijan o se borren escribiendo a [correo del consultorio]. Aviso completo: residentassist.app (Más → Aviso legal).»

**POR PRECISAR con el abogado:**
1. Quién es el responsable de los datos de la agenda: ¿cada médico que publica su agenda (y Resident Assist como encargado) o Resident Assist directamente? El texto de arriba supone lo primero.
2. Plazo de conservación. Hoy cada cita queda marcada para borrado 7 días después de su fecha, pero el borrado lo hace el médico desde el Recetario («Purgar»). Se propone borrado automático a los 7 días en una versión de la nube.
3. Si el consentimiento con casilla («Autorizo el tratamiento operativo mínimo…») es suficiente para datos que no son sensibles, o si conviene firma o confirmación por correo.

## Fuentes normativas de referencia
- [LFPDPPP — texto vigente de la Cámara de Diputados](https://www.diputados.gob.mx/LeyesBiblio/pdf/LFPDPPP.pdf) (nueva ley DOF 20-03-2025; el PDF consultado señala última reforma DOF 14-11-2025).
- [Decreto de expedición publicado en el DOF el 20-03-2025](https://www.dof.gob.mx/nota_detalle.php?codigo=5752569&fecha=20/03/2025).
