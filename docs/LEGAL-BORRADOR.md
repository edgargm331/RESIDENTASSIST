# Borrador legal — aviso de privacidad, términos de uso y aviso para pacientes

> **BORRADOR PARA REVISIÓN DE ABOGADO. No publicar en el Hub hasta tener su visto bueno.** 9 dic 2026. Rumbo: `docs/ROADMAP.md` Fase 1-D.
> **Base legal identificada:** la nueva LFPDPPP se publicó en el DOF el 20-03-2025; el texto vigente de la Cámara de Diputados indica última reforma DOF 14-11-2025. Su artículo 2, fracción XV, define «Secretaría» como la Secretaría Anticorrupción y Buen Gobierno. El abogado debe confirmar la aplicación de esos artículos al responsable, las apps, la atención médica y la transcripción de audio, así como verificar si existe reforma posterior.
> Todo lo marcado **POR PRECISAR** depende de la opinión legal. La base normativa es una referencia de trabajo, no un dictamen ni autorización para publicar.
> Autor y responsable clínico: Dr. Edgar Leonardo Garduño Martínez.

## Lo que hace hoy la plataforma con los datos (base del aviso; verificado en el código)
- **Todo vive en el teléfono** (`localStorage` del navegador, un solo origen `residentassist.app`). No hay servidor de Resident Assist que guarde expedientes ni cuentas.
- **Respaldos:** los genera el usuario, cifrados (AES-GCM 256, PBKDF2-SHA256 600,000) y sin tokens ni claves de IA.
- **IA (opcional):** si el médico la configura, el texto de la nota viaja al puente de IA **después** de quitar nombre, CURP, NSS, RFC, teléfono, correo, expediente, fecha de nacimiento y cama (`RACore.pii.prepareForAi`) y de mostrárselo al médico. El puente es un Worker de Cloudflare operado por el responsable; reenvía a Google Gemini o a Cloudflare Workers AI.
- **Escriba con audio:** Escriba 1.1 está integrado en las 15 apps clínicas. Su despliegue depende del Worker v36, que transcribe exclusivamente con Whisper de Cloudflare; el audio temporal se procesa en el puente y no se envía al modelo redactor. La función no debe usarse hasta completar el despliegue y la revisión jurídica de este aviso. El audio temporal se conserva en IndexedDB local con borrado automático a las 24 horas y no se incluye en respaldos.
- **POR PRECISAR:** qué registra el puente (Cloudflare y Google) y por cuánto tiempo; el puente no debe guardar texto clínico, pero los proveedores tienen sus propias políticas.

## 1. Aviso de privacidad para usuarios (médicos y estudiantes) — borrador
**Responsable:** Dr. Edgar Leonardo Garduño Martínez (POR PRECISAR: domicilio para oír notificaciones y medio de contacto ARCO).

**Datos que se tratan:**
- Del usuario: nombre, cédula profesional, especialidad, unidad, domicilio y teléfono del consultorio que él captura para sus recetas. **Se guardan solo en su teléfono.**
- De sus pacientes: los que el médico captura en sus fichas, notas y recetas. **Se guardan solo en su teléfono**, cifrados donde la app lo indica. Resident Assist no los recibe.
- Texto enviado a la IA: ya sin datos identificables, solo para redactar o mejorar la nota; **no se guarda** en el puente (POR PRECISAR con el abogado cómo se redacta respecto a los proveedores).

**Finalidades:** primarias: funcionamiento de calculadoras, notas, recetas, estudio y respaldo. Secundarias: ninguna (no hay publicidad ni venta de datos).

**Transferencias:** ninguna de datos identificables. El texto ya limpio se envía a proveedores de IA (Google, Cloudflare) como encargados (POR PRECISAR la figura correcta).

**Derechos ARCO:** como los datos están en el teléfono del usuario, puede consultarlos, corregirlos y borrarlos desde la app («Fin de guardia», borrar fichas, borrar respaldo). Para dudas: (POR PRECISAR contacto).

**Cambios al aviso:** se publican en residentassist.app con fecha.

## 2. Términos de uso — borrador
1. **Herramienta de apoyo:** Resident Assist es apoyo documental, educativo y de consulta. **No sustituye el juicio clínico**, no diagnostica ni prescribe por sí sola y no es un dispositivo médico (POR PRECISAR clasificación ante COFEPRIS, sobre todo de las calculadoras de dosis).
2. **Responsabilidad del médico:** quien usa la app revisa y firma sus notas y recetas (NOM-004-SSA3-2012) y responde por ellas.
3. **Contenido:** cada dosis y criterio cita su guía; lo no verificado dice «POR PRECISAR». El contenido de estudio marcado «borrador» no está aprobado.
4. **IA:** el borrador de la IA puede tener errores; la app marca cifras que no estaban en el dictado, pero la revisión es del médico.
5. **Sin garantía de disponibilidad** mientras sea gratuita; funciona sin red salvo la IA.
6. **Estudio:** ENARM, USMLE y MIR Assist no pertenecen a la CIFRHS, la NBME ni el Ministerio de Sanidad.
7. **Ley aplicable:** México (POR PRECISAR jurisdicción).

## 3. Aviso para pacientes (cuando el médico use el Escriba) — borrador
> «Su médico usa una herramienta que le ayuda a redactar su nota clínica. Antes de usar inteligencia artificial, la herramienta intenta quitar los datos identificables del texto. Usted puede pedir que no se use. [Si se activa el audio y tras la autorización que indique el aviso aplicable:] la voz se envía al servicio de transcripción de Cloudflare para convertirla en texto; el audio se conserva temporalmente en el dispositivo y se elimina al purgarlo o al vencer el plazo de 24 horas. El texto transcrito se revisa y limpia antes de enviarse al servicio de redacción. La herramienta no guarda el audio en sus propios servidores.»
- **POR PRECISAR:** la LFPDPPP, art. 8, exige consentimiento expreso y por escrito para tratar datos personales sensibles, con las excepciones previstas en la ley. El abogado debe confirmar cómo aplica a voz y datos de salud en el flujo de audio, si existe una excepción pertinente, el mecanismo válido para recabarlo y cómo documentarlo.

## Preguntas para el abogado
1. Confirmar la última reforma aplicable y cómo citar la LFPDPPP vigente, incluidos los artículos 2, 8–9, 12–15 y 35–39, junto con las disposiciones de salud que correspondan.
2. Si el responsable de los datos de pacientes es el médico usuario (lo más probable, porque los datos viven en su teléfono) y qué papel tiene Resident Assist.
3. Figura de Google y Cloudflare frente al texto ya anonimizado.
4. Consentimiento para grabar la consulta: verbal anotado o escrito.
5. Clasificación COFEPRIS de las calculadoras de dosis y del Escriba.
6. Requisitos para cobrar (persona física vs. moral) y seguro de responsabilidad civil.

## Fuentes normativas para la revisión
- [LFPDPPP — texto vigente de la Cámara de Diputados](https://www.diputados.gob.mx/LeyesBiblio/pdf/LFPDPPP.pdf) (nueva ley DOF 20-03-2025; el PDF consultado señala última reforma DOF 14-11-2025).
- [Decreto de expedición publicado en el DOF el 20-03-2025](https://www.dof.gob.mx/nota_detalle.php?codigo=5752569&fecha=20/03/2025).
