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
- [x] Paso 1 · [x] Paso 2 · [x] Paso 3 · [x] Paso 4 · [x] Paso 5 · [x] Paso 6 (fase 1)

### Hecho (14 dic 2026)
- **Pasos 1 y 2 · Hub `v0.33` + Recetario `v1.36` + Escriba `1.2` con `#dictar`** (`patch_hub_v0.33.py`, `patch_receta_v1.36.py`, `patch_scribe_1.2.py`):
  - Decisión por defecto aplicada: **modo elegible**. Clave nueva `ra_v1_hub_modo` (`guardia` | `consultorio`); sin clave = guardia y nada se escribe al abrir. Selector en «Más» (y sección «Modo de inicio» en computadora).
  - Modo Consultorio en teléfono: barra **Agenda · Pacientes · (+) · Guardia · Más** (`#ra-tabbar-cons`, botones `data-ra-tab-cons`). Agenda = semana en tira + agenda cifrada, nueva cita, citas en línea y Ritmo. Pacientes = accesos al Recetario. Guardia = las 21 apps con CIE-10 a la mano. Más = Estudio, modo y ajustes.
  - Botón (+) → hoja «¿Qué quieres hacer?» (`#modal-accion`): Orden de estudios, Nueva receta, Grabar consulta, Nueva cita, Nueva nota, Nuevo informe y Nuevo paciente.
  - Cada opción abre la función que ya existe: Recetario `#accion=<id>` (lista cerrada de 12, sin datos en la URL, corre después del PIN o Face ID) y Escriba `#dictar` en la especialidad elegida (clave nueva `ra_v1_hub_escriba_app`; por defecto la primera favorita o MG). El Hub no ve ni guarda datos de pacientes.
  - Pruebas: Hub `33/33` (`e2e_hub_v029.cjs`, 8 nuevas), Recetario `142/142`, Escriba `11/11`, `e2e_ra.cjs` `216/216`, `e2e_inicio_acceso_planes.cjs` `19/19`, `node --test` `252/252`.
- **Paso 3 · Recetario `v1.37`** (`patch_receta_v1.37.py`): el resumen del expediente muestra arriba **Alergias** (chips en rojo) y **Medicamentos activos** (`medsActivosPx`: renglones de recetas emitidas, no anuladas, cuyo tratamiento sigue en curso: fecha + días ≥ hoy; dice «Según la duración de las recetas emitidas aquí»). Debajo: Condiciones (diagnósticos de la HC y recientes), Estudios (resultados y solicitudes, «Ver»), Consentimientos («Ver» y «Solicitar firma») y Consultas («Ver» filtra notas). Se corrigió que el resumen saliera vacío al abrir el expediente. Recetario `143/143` oscuro y claro, `e2e_ra.cjs` `216/216`.
- **Paso 4 · Hub `v0.34`** (`patch_hub_v0.34.py`): la bienvenida (`#modal-welcome`) pasa a **3 pantallas cortas**: (1) ¿Cómo te llamas? y ¿Cómo usarás Resident Assist? (Guardia | Consultorio → `ra_v1_hub_modo`); (2) tu especialidad en 17 botones (el `<select id="w-med-esp">` sigue como respaldo); (3) cédula, teléfono (opcional) y hospital o consultorio, con la vista **«Así te verán tus pacientes»** y **«Después, cuando quieras»** (segunda cédula/título/domicilio en Ajustes, firma y sello en el Recetario, horarios y citas en línea). Mismas claves de perfil (`ra_v1_med_*` y espejos `tyo_*`); nada se escribe hasta «Guardar y empezar» o «Saltar por ahora». Elegir Consultorio cambia la barra y abre Agenda. Hub `35/35`, `e2e_ra.cjs` `216/216`, inicio/acceso `19/19`, `node --test` `252/252`.
  - **Pendiente de este paso:** la verificación de la cédula ante la SEP necesita internet y un servicio intermedio (la SEP no permite consultarla directo desde el navegador). Queda para cuando se decida dónde vive (nube `residentassist-cloud` o puente); la app sigue funcionando sin ella.
- **Paso 5 · Hub `v0.35` + `core/ra-copiloto-1.0.js`** (`patch_hub_v0.35.py`, plan del arquitecto en `docs/PLAN-COPILOTO.md`): hoja **«Copiloto clínico»** (`#modal-copiloto`) desde el (+) (grupo Consultar) y desde «Más». Pregunta → limpieza local con `RACore 1.2 pii.prepareForAi` (la del Escriba) → **«Esto es exactamente lo que va a la IA»** obligatoria → respuesta «Borrador de IA · verifica». Puente de siempre sin cambios al Worker (`task:"copiloto"`, `specialty:"mg"`), 45 s, nada se guarda. RACore 1.2 y el núcleo se cargan solo al abrir. Núcleo `7/7` (`pruebas/ra-copiloto-1.0.test.cjs`), Hub `39/39` (el cuerpo que sale no lleva nombre, CURP ni teléfono; cero claves nuevas), `node --test` `259/259`.
- **Paso 6, fase 1 · Recetario `v1.38`** (`patch_receta_v1.38.py`; autorizado por el médico el 14 dic 2026, «tienen todo autorizado»): **Caja del consultorio** cifrada en la bóveda (clave nueva `ra_v1_receta_caja`, AAD de sección): registrar cobro (monto, forma de pago, concepto, detalle corto y paciente opcional con iniciales), total del día por forma de pago (tarjeta «Caja de hoy» en Inicio y hoja `#modal-caja` por día), precio de consulta propuesto, **anular sin borrar** y CSV del mes **solo con iniciales**; acceso `#accion=caja`. Arreglos de paso: la acción directa espera a que se anote el código de recuperación al crear la cuenta, la confirmación propia queda encima de las hojas y una cuenta nueva arranca con «resultados» y «caja» vacíos. **Fuera de alcance:** facturación CFDI 4.0 (proveedor PAC + revisión legal) y cobros en línea. Recetario `145/145` oscuro y claro (también con datos), `e2e_ra.cjs` en verde hasta la prueba de Study de Astra.
- **Paso 6, accesos · Hub `v0.36`** (`patch_hub_v0.36.py`): «Caja del día» en la vista Agenda del modo Consultorio y «Registrar cobro» en el (+) (grupo Administrar), ambos hacia `./apps/receta/#accion=caja`. Hub `39/39`, inicio/acceso `19/19`.
