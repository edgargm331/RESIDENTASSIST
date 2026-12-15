# Plan «Consultorio primero» (14 dic 2026)

> Para cualquier agente (Claude, Antigravity, Codex) que trabaje desde T3 Code.
> Lee también `CLAUDE.md` (reglas que no se rompen) y `docs/Resident-Assist-plan.md` (historia).
> Una versión = un cambio. Parche por script `herramientas/parches/patch_<id>_vX.Y.py` con `rep(viejo, nuevo, veces)`.
> Pruebas en verde (autodiagnóstico oscuro/claro, `pruebas/e2e_ra.cjs`, 390 px), revisión del diff, commit y push a `main`.

## Qué pidió el médico
Que Resident Assist funcione de forma muy parecida a una app de consultorio que encontró (referencia: video de «trece»,
app mexicana para médicos), **agregando todo lo que ya tenemos**: guardia, ENARM/Study, Escriba, nota segura,
offline-first y estética Base44 (negro `#0b0b0c` / dorado `#d6a540`, papel `#f6f3ee`).

**No copiar** nombre, textos, logotipo ni diseño visual de la referencia: solo la forma de trabajar.

## Lo que hace la referencia (resumen del video)
- Barra inferior: **Agenda · Pacientes · (+) · Admin · Copiloto**.
- Botón central **+** abre una hoja «¿Qué quieres hacer?»:
  - Ordenar: orden de laboratorio/imagen, nueva receta.
  - Atender: grabar consulta (transcribe y redacta la nota), nueva cita.
  - Documentar: nueva nota, nuevo informe.
  - Pacientes: nuevo paciente.
- Ficha del paciente: alergias, condiciones, medicamentos activos (chips), estudios (último), consentimientos
  («Solicitar firma»), consultas, línea de tiempo por estudio (p. ej. glucosa en ayuno por año).
- Agenda: día/semana, tira de días, «Configura tu horario de atención», «Sin citas → Bloquear horario».
- Alta del médico en ~2 min: especialidad en chips, cédula, WhatsApp opcional, vista «cómo te verán tus pacientes»,
  «después, cuando quieras» (consultorio, 2.ª cédula, horarios y precios).
- Admin/Caja: cobros del día, movimientos, facturas, ajustes de cobro (con plan de pago).

## Qué ya tenemos (reusar, no rehacer)
- Expediente por paciente, línea de tiempo, gráficas TA/IMC/glucosa, notas SOAP NOM-004 con adenda, HC `RAHC 1.0`,
  consentimiento §10.1, resultados `LAB-000001`, agenda y receta: **`apps/receta/`** (Recetario v1.35).
- Escriba 1.1 (grabar consulta → nota): `core/ra-scribe-1.1.js` en 15 apps.
- Agenda pública: `citas/index.html`. Rol y calendario: `core/ra-ritmo-1.0.js`, `apps/ritmo/`.
- Hojas modales cómodas en iPhone: `core/ra-sheet-1.0.js`.
- Perfil del médico: claves compartidas `ra_v1_med_*` (ver `CLAUDE.md`).

## Diseño acordado (propuesta aceptada para trabajar)
1. **Barra inferior nueva del Hub:** Agenda · Pacientes · **(+)** · Guardia · Más.
   - Guardia = las 15 especialidades, CIE-10 y calculadoras (lo que hoy es «Apps» + «CIE-10»).
   - Más = Estudio (ENARM, Study, USMLE, MIR), Admin, ajustes.
   - **Pendiente de confirmar con el médico:** si el consultorio es la pantalla principal para todos
     o un modo elegible (la guardia sigue primero para residentes). Por defecto: modo elegible, recordado en clave nueva.
2. **Botón (+) → hoja «¿Qué quieres hacer?»** con: Orden de estudios, Receta, Grabar consulta (Escriba), Cita, Nota,
   Informe, Paciente. Cada opción abre la función que ya existe, con el paciente elegido.
3. **Ficha del paciente** (la del Recetario, reordenada): arriba alergias y medicamentos activos; luego condiciones,
   estudios con línea de tiempo, consentimientos y consultas.
4. **Alta del médico en pantallas cortas:** especialidad en chips, cédula; lo demás «después, cuando quieras».
5. **Admin/Caja:** fase posterior (cobros y facturación requieren decisión del médico y revisión legal).

## Reglas especiales de este plan
- **Copiloto clínico:** solo valores clínicos sin identificadores (nada de nombre, expediente, CURP, NSS, RFC,
  fecha de nacimiento, teléfono, correo) — regla de `CLAUDE.md`. Mostrar antes de enviar («Esto es lo que va a la IA»).
- **Verificación de cédula ante la SEP:** requiere red; la app sigue funcionando sin conexión y verifica después.
- **Nunca** borrar ni renombrar claves `ra_v1_*`; lo nuevo va en claves nuevas (p. ej. `ra_v1_hub_modo`).
- Sin frameworks ni CDN. Cero `alert`/`confirm`.

## Orden de trabajo (una versión por paso)
1. Hub: barra Agenda · Pacientes · (+) · Guardia · Más + selector de modo (consultorio/guardia).
2. Hub: hoja (+) «¿Qué quieres hacer?» enlazando a Recetario/Escriba/agenda existentes.
3. Recetario: ficha del paciente reordenada (alergias y medicamentos arriba).
4. Hub/acceso: alta del médico en pantallas cortas.
5. Copiloto sin identificadores (requiere puente; plan del arquitecto antes).
6. Admin/Caja (requiere aprobación del médico).

Al terminar cada paso: actualizar este archivo (marcar hecho), `docs/Resident-Assist-plan.md` y la tabla de `CLAUDE.md`.

## Estado
- [ ] Paso 1 · [ ] Paso 2 · [ ] Paso 3 · [ ] Paso 4 · [ ] Paso 5 · [ ] Paso 6
