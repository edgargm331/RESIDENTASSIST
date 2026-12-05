# Recetario de Resident Assist: plan v1.0 (arquitecto, 3 dic 2026)

**Decisiones ya tomadas por el médico:**
- Es una app nueva, `apps/receta/`.
- Los pacientes se guardan cifrados solo en el teléfono y se abren con una frase.
- La firma se dibuja una vez y se guarda cifrada en el teléfono.
- La v1 incluye solo la receta y los pacientes.
- No usa IA.

Está inspirado en una app comercial de recetas que usa el médico.

## Qué se reutiliza
- **MG:**
  - `validateReceta` (dosis máxima, AINE con TFG, alergia y embarazo).
  - `buildRecetaText` (texto RIS; los controlados van aparte).
  - `numeroEnLetras`.
  - La paleta Base44.
- **TyO, solo como lógica copiada (no se edita):**
  - El PDF: `buildRecetaPdfDoc`, `drawRecetaFrame`, `paginateRecetaBlocks`, `buildRecetaMedBlocks`, `shareRecetaPdf` y `procesarLogoReceta`.
  - Su catálogo `rxCatalog`.
- **Anest:** `RX_CATALOG` (grupos COFEPRIS) y `validateRxSelection`.
- **PDF con jsPDF local** (4.2.1, MIT), copiado de `apps/anest/jspdf.umd.min.js` con su licencia y precacheado. `window.print` queda solo como respaldo.
- **Perfil:** usa el `ra_v1_med_*` existente.
  - Agrega 2 claves compartidas nuevas: `ra_v1_med_especialidad` y `ra_v1_med_cedula_esp`.
  - Las imágenes nunca van con prefijo `med_`.
- **Núcleo 1.1:** `crypto.deriveKey`, `b64` y `unb64`, `encryptJson`, `keys.isSecret` y `backup.formats["a-v2"]`.

## Datos (claves nuevas `ra_v1_receta_*`)
- **Claves:**
  - `boveda`: sal, DEK envuelta con la frase (PBKDF2 600k) y con el código de recuperación.
  - `pacientes`, `recetas`, `firma` e `imgs`: cifradas con AES-GCM. El AAD lleva el id de la bóveda.
  - `membrete` (color) y `pref`: sin cifrar y sin datos personales.
- **Bloqueo:**
  - A los 5 minutos sin uso, o a los 60 s en segundo plano.
  - La DEK vive solo en memoria y no es extraíble.
  - La frase debe tener 10 caracteres o más.
- **Paciente `ra-paciente` 1.0.0:**
  - Lleva el subconjunto `identificacion` del esquema ra-hc.
  - Además: nombres, apellidos, teléfono, alergias por clase y la fecha del aviso de privacidad.
- **Receta `ra-receta` 1.0.0:**
  - Folio consecutivo `R-000001`, y copias del paciente y del médico tal como estaban al emitirla.
  - Diagnóstico con CIE-10, embarazo, lactancia y signos.
  - Cada medicamento: genérico, presentación, dosis, vía, frecuencia, duración, cantidad en número y letra, indicaciones y grupo.
  - `notaMedico` nunca se imprime.
  - Una receta emitida no se edita: se duplica o se anula.
- **Respaldo:** formato `a-v2` con `app:"receta"`. Solo incluye `ra_v1_receta_*`.
- **Espacio:**
  - Firma de 40 KB como máximo; logo y sello de 60 KB.
  - Se guardan las 300 recetas más recientes.
  - Si no hay espacio (`QuotaExceededError`), no se cambia nada.

## Cumplimiento (lo no confirmado va como POR PRECISAR)
- **RIS art. 29–30:** si falta un dato obligatorio, la app bloquea el PDF y dice cuál.
- **Grupo I:** la app no lo emite. Remite al recetario especial COFEPRIS con código de barras.
- **Grupos II y III:** hoja aparte, con la cantidad en número y letra.
- **Antibióticos:** aviso de que la farmacia retiene la receta.
- **Cédula:** botón a la consulta pública de la SEP y la nota «Revisé mi cédula el …». El PDF nunca dice «verificada».
- **LFPDPPP:** aviso de privacidad simplificado para el paciente.

## Contenido clínico mínimo (auditor clínico y aprobación escrita del médico)
- **Catálogo:** 402 genéricos (pedido del médico, 3 dic 2026), en 5 capítulos en `docs/recetario-catalogo/` (`README.md` + `01`–`05`), con base en el Compendio Nacional de Insumos para la Salud y lo que ya tienen MG, TyO y Anest. Sin dosis sugeridas; el máximo diario solo sirve de tope para la alerta. Se puede escribir un medicamento libre, que queda «sin verificación de alertas».
- **Alergias:**
  - Coincidencia por clase: alerta roja; para continuar hay que escribir el motivo.
  - Coincidencia en texto libre: aviso amarillo.
- **Embarazo y lactancia:** cada medicamento queda en «evitar», «precaución» o «compatible». Si no hay dato, se muestra «Sin dato verificado: POR PRECISAR».
- **Discrepancia:** resuelta en `docs/recetario-catalogo/README.md` (`tramadol` y `tramadol_paracetamol` en III conforme Art. 245 fr. III LGS / COFEPRIS 14 jul 2026; benzodiacepinas como `diazepam` y `clonazepam` en II; `buprenorfina` en II con `POR PRECISAR` sobre presentaciones hospitalarias). Sujeto a aprobación escrita del médico.

## Pantallas
- **Pestañas:** Inicio, Pacientes, Receta, Historial y Perfil.
- **Base44:** el color del membrete solo se usa en el PDF.

## Integración
- **sw.js:** `receta-assist-v1.0`, con el núcleo 1.1 y jsPDF en `CORE_ASSETS`.
- **Hub v0.7:** agrega la tarjeta del Recetario; las apps activas pasan de 14 a 15.
- **e2e:**
  - No hay nombre de paciente ni `data:image` en claro.
  - Las claves solo son `ra_v1_receta_*` o `ra_v1_med_*`.
  - Lee el perfil que guardó el Hub.
  - No llama al puente.
- **Autodiagnóstico:** 30 pruebas o más.

## Fases
- **Fase 0:** ~~hecha~~ (402 genéricos en 5 capítulos en `docs/recetario-catalogo/` + `pruebas/recetario-catalogo.test.cjs` + `apps/receta/catalogo.js`, aprobado el 4 dic 2026).
- **v1.0:** ~~hecha~~ (`apps/receta/`: bóveda cifrada por frase + código de recuperación 24 chars, firma cifrada <= 40 KB, 402 genéricos, alertas RIS/COFEPRIS/alergias/TFG/embarazo/lactancia, PDF `jsPDF`, respaldo `a-v2`, 34 pruebas, Hub v0.7 y `e2e_ra.cjs`).
- **v1.1:** ~~hecha~~ (4 dic 2026: logo, sello y marca de agua cifrados en `ra_v1_receta_imgs` <= 60 KB c/u, renderizados en PDF `jsPDF` y copia impresa, `receta-assist-v1.1`, 39 pruebas).
- **v1.2:** ~~hecha~~ (4 dic 2026: corrección regulatoria de controlados conforme a la LGS: Grupo I art. 234 (metilfenidato, buprenorfina), Grupo II art. 245 fr. III/251 (tramadol, benzodiacepinas), Grupo III art. 245 fr. IV/252 (fenobarbital); `receta-assist-v1.2`, 41 pruebas).
- **v1.3:** ~~hecha~~ (4 dic 2026: solicitud de estudios `E-000001` y hoja de referencia `REF-000001` (NOM-004-SSA3-2012, 7.3) dentro de la bóveda, claves cifradas `ra_v1_receta_estudios` y `ra_v1_receta_referencias`, catálogo de 28 estudios (solo nombres), PDF con membrete/firma/sello, Historial por tipo; `receta-assist-v1.3`, 48 pruebas).
- **v1.3.1:** ~~hecha~~ (4 dic 2026: el autodiagnóstico ya no altera los datos reales del médico: toma una instantánea de la memoria y de todas las claves `ra_v1_*` y la restaura al terminar, pase lo que pase; las pruebas 32 y 37 restauran todo lo que borran; nueva prueba 49; `receta-assist-v1.3.1`, 49 pruebas).
- **v1.4:** ~~hecha~~ (4 dic 2026: agenda de citas cifrada en `ra_v1_receta_agenda` (misma DEK y AAD por sección, máximo 1000), tarjeta «Agenda de hoy» en Inicio, hoja de Agenda por día y semana, hoja de acciones (atendida, no acudió, cancelar, abrir receta, editar, comprobante), aviso amarillo de empalme que no bloquea, botón «Citas» por paciente y comprobante de cita en PDF sin la nota privada; `receta-assist-v1.4`, 57 pruebas).
- **v1.5:** ~~hecha~~ (4 dic 2026: recibe recetas de las especialidades. El borrador `ra-receta-borrador` 1.0.0 llega por `sessionStorage["ra_v1_receta_inbox"]` (10 min; nada en `localStorage` ni en respaldos) y el hash `#importar` solo avisa. Hoja «Importar» con paciente propuesto o creado con precarga (nunca se guarda solo), medicamentos mapeados al catálogo (`catId`, tabla `RX_ALIAS`, nombre único o libre «sin verificación de alertas»), grupo más restrictivo (el Grupo I no se importa), ítems «Por completar», alertas con la unión de datos bóveda + borrador, `alertasOrigen` en ámbar, registro de receta 1.1.0 con `origen` y botón «Volver a <app>»; `receta-assist-v1.5`, 66 pruebas).
- **v1.6:** ~~hecha~~ (4 dic 2026, pedido del médico «más fluido, con recetas ya hechas por padecimiento, estilo Huli+»: tarjeta «Plantillas por padecimiento» arriba de la receta con búsqueda y píldoras Todas/Integradas/Mis plantillas; 16 plantillas integradas de adulto copiadas literalmente de los protocolos de MG, ORL y GyO (faringo, faringo con alergia, rinosinusitis, OMA del adulto (POR PRECISAR, extrapolada), otitis externa, NAC, cistitis con nitrofurantoína o fosfomicina, GEPI, celulitis, absceso, vaginosis, candidosis, lumbalgia, HTA, Bell), cada una con población, CIE-10 y guía citada; hoja de vista previa con alertas del paciente activo, «Usar», «Reemplazar» o «Agregar»; «Guardar como plantilla» y «Mis plantillas» cifradas en `ra_v1_receta_plantillas` (misma DEK, AAD por sección, respaldo `a-v2`); el Grupo I nunca se carga; `receta-assist-v1.6`, 73 pruebas).
  - **Resueltas en v1.11 y MG v1.5.8** (eran para decidir el médico; auditoría clínica del 4 dic 2026): 1) Faringo: MG da antibiótico con Centor ≥ 4 e IDSA 2012/ORL pide prueba positiva (la plantilla dice prueba positiva). 2) OMA del adulto: MG usa amoxicilina-clavulanato 875/125 c/12 h y ORL amoxicilina 500 mg c/8 h (la plantilla copia MG, marcada POR PRECISAR). 3) Bell: la plantilla carga valaciclovir siempre (opcional en ORL); se quita con un toque. 4) Lumbalgia: ACP 2017 no respalda paracetamol ni omeprazol profiláctico; metocarbamol 500 mg c/8 h por debajo de lo habitual. 5) MG `apps/mg/index.html:892` cita «ACC/AHA & ESC 2024»: no existe guía ACC/AHA 2024 (corregir en una versión de MG).
- **v1.7:** ~~hecha~~ (4 dic 2026: captura fluida sin cambiar dosis ni reglas: «Usados recientemente» a 1 toque con tu último esquema (sin anuladas, libres ni Grupo I), píldoras de presentación (sin inyectables), dosis («1 tableta», «2 cápsulas», «½ tableta»), intervalo y días; cantidad a surtir calculada solo en formas contables (gotas y mL quedan al médico) y editable; Enter abre el resultado; tras agregar, la búsqueda queda lista para el siguiente; barra fija «Emitir PDF» mientras los botones no se ven; `receta-assist-v1.7`, 76 pruebas).
- **v1.7.1:** ~~hecha~~ (4 dic 2026, solo presentación: la lista de Pacientes muestra las alergias con su nombre legible, sin códigos internos ni duplicados; `receta-assist-v1.7.1`, 77 pruebas).
- **v1.8:** ~~hecha~~ (4 dic 2026: al importar de una especialidad reconoce el genérico aunque el nombre traiga dosis y forma («Ciprofloxacino 500 mg tabletas», «Amoxicilina / Ácido clavulánico 875/125 mg», «(Vida Suero Oral) sobres»); solo coincidencia única, desempate por la forma escrita (clindamicina en cápsulas → sistémica); si no, queda libre como antes. Resuelve el pendiente de Urg; `receta-assist-v1.8`, 78 pruebas).
- **v1.9:** ~~hecha~~ (4 dic 2026: «Repetir su última receta» con el paciente activo: un toque carga su última receta emitida (no anulada) como borrador editable con medicamentos, diagnóstico, CIE-10 e indicaciones; la emitida no se toca; Grupo I nunca se carga; e2e lo prueba tras emitir; `receta-assist-v1.9`, 79 pruebas).
- **v1.10:** ~~hecha~~ (4 dic 2026: búsqueda única: con 3+ letras el buscador del catálogo también sugiere hasta 3 plantillas (propias primero) por padecimiento o fármaco; un toque abre su vista previa; `receta-assist-v1.10`, 80 pruebas).
- **v1.11:** ~~hecha~~ (4 dic 2026: decisiones clínicas del médico, respuesta por escrito del 4 dic 2026, aplicadas a las plantillas: 1) faringo y faringo con alergia: antibiótico con Centor/McIsaac ≥ 4 o prueba positiva; 2) OMA del adulto: amoxicilina-clavulanato aprobada (sin POR PRECISAR); 3) Bell: valaciclovir opcional, no se carga (casilla «Opcional» en la vista previa); 4) lumbalgia ajustada a ACP 2017: naproxeno + metocarbamol, sin paracetamol, omeprazol opcional solo con riesgo gastrointestinal (dosis de metocarbamol sigue POR PRECISAR). Nuevo campo `opc` en plantillas (opcionales desmarcados); `receta-assist-v1.11`, 81 pruebas). La decisión 5 (cita de HTA) se corrigió en MG v1.5.8.
- **v1.12:** ~~hecha~~ (4 dic 2026: plantillas pediátricas por peso, arreglo aparte `RX_PLANTILLAS_PED` (9: faringo, faringo con alergia, OMA, rinosinusitis, fiebre, GEPI con VSO, IVU, piel, asma), píldora «Pediatría» y etiqueta «Por peso». Esquemas copiados de `PEDI_MEDS` de Pedi, con decisiones escritas del médico: paracetamol 15 mg/kg c/6 h (tope 1,000/toma; 2,000/día si < 50 kg; gotas si < 10 kg), amoxicilina faringo 50 mg/kg/día c/12 h, OMA 85 mg/kg/día (500 mg/5 mL), azitromicina 12 mg/kg/día × 5 (tope 500). Peso y edad en meses obligatorios en la hoja (no se guardan en el paciente); bloqueo < 28 días y edad mínima por plantilla (OMA e IVU 6 m, fiebre 3 m, rinosinusitis 12 m) con aviso de valorar en hospital; redondeo 0.1 mL hacia abajo cuando aplica tope; gotas con mL; surtir en mL; aviso «el Recetario no valida mg/kg si editas a mano». Auditoría clínica con correcciones aplicadas; `receta-assist-v1.12`, 85 pruebas).
  - **Pendientes de la auditoría v1.12: resueltos en v1.13.**
- **v1.13:** ~~hecha~~ (4 dic 2026, decisiones escritas del médico: OMA pediátrica con tope de amoxicilina 2,000 mg/toma y 4,000 mg/día (AAP 2013); prednisolona en asma con tope GINA por edad (20 mg/día < 2 años, 30 mg/día de 2 a 5, 40 mg/día desde 6; `maxPorEdad`); faringo en niños solo con prueba positiva (sin cambio); metocarbamol en lumbalgia del adulto 1,500 mg c/6 h × 3 días (justo en el tope de 6 g/día del catálogo); citas IVU «AAP 2011; GPC SS-027-08, actualización 2021 POR PRECISAR» y piel «IDSA 2014». Auditoría clínica OK; `receta-assist-v1.13`, 86 pruebas).
- **v1.14:** ~~hecha~~ (4 dic 2026, solo presentación: «Surtir» con unidad en el PDF, la copia impresa y el editor («150 mL (ciento cincuenta)», «36 tabletas (treinta y seis)»); la unidad sale de la presentación contable o del campo `unidad` (mL) de las plantillas pediátricas y se guarda en la receta emitida como `cantUnidad`; `receta-assist-v1.14`, 87 pruebas).
- **v1.15:** ~~hecha~~ (4 dic 2026, pedido del médico «quita la bóveda; mejor un inicio de sesión con Face ID, huella o PIN»: pantalla «Iniciar sesión» con PIN de 6 dígitos y botón «Entrar con Face ID / huella» (WebAuthn con PRF, opcional, solo si el dispositivo lo soporta); el PIN envuelve una copia de la DEK con una llave HMAC no extraíble atada al dispositivo (IndexedDB `ra_v1_receta_dispositivo`, `keyId` aleatorio) y PBKDF2 600k; intentos con espera creciente (5→30 s … 8–9→15 min) y desactivación al 10.º (solo frase o código); claves nuevas `ra_v1_receta_unlock_pin_token` y `ra_v1_receta_unlock_bio_token`, fuera de respaldos a-v2 y del Hub; frase y código de 24 caracteres siguen como respaldo (alta nueva: PIN + código obligatorio confirmando sus últimos 4 caracteres; frase opcional); usuarios con frase entran igual y ven «Activa tu PIN»; «Cerrar sesión» en lugar de «Bloquear»; sin «bóveda» en textos visibles; `navigator.storage.persist()`. Formato de `ra_v1_receta_boveda`, `aadFor` y claves existentes intactos. Revisión de seguridad del arquitecto con correcciones aplicadas; `receta-assist-v1.15`, 93 pruebas). **Por probar en iPhone real:** Face ID en la PWA instalada (PRF) y el botón «Confirmar Face ID / huella».
- **v1.16:** ~~hecha~~ (4 dic 2026, pedido del médico con dos imágenes de referencia: estilo «Suave» sin cambiar paleta ni fuentes: tarjetas de 26 px con relieve suave, controles y botones en píldora, filtro activo «levantado», números grandes en KPI, etiquetas en gris sin mayúsculas, hojas de 28 px con fondo desenfocado y barra inferior como cápsula oscura flotante. Solo CSS, en `herramientas/parches/estilo_suave.css` para reutilizarlo en las demás apps; `receta-assist-v1.16`, 94 pruebas).
- **v1.17:** ~~hecha~~ (5 dic 2026, acepta los borradores de receta de Derma Assist: `derma` en `BORR_APPS`; los 30 `catId` de Derma ya existen en el catálogo, sin dosis nuevas; `uci` no receta y se sigue rechazando; `receta-assist-v1.17`, 95 pruebas).
- **v1.18:** ~~hecha~~ (5 dic 2026, aprobado por escrito por el médico: agrega «mometasona furoato 0.1 % crema» al catálogo con id `mometasona` (tópica, fracción IV, corticoide de potencia media, capa fina c/24 h, desde los 2 años, cara y pliegues máx. 5–7 días, embarazo y lactancia con precaución POR PRECISAR; cita GPC IMSS-706-14 (2014) y ficha técnica; el catálogo pasa de 402 a 403 genéricos; `mometasona_topica` se conserva; `receta-assist-v1.18`, 96 pruebas).
- **Siguiente sugerido:** MG v1.5.9 ya usa metocarbamol 1,500 mg c/6 h × 3 días (tope diario 6,000 mg), igual que el Recetario.
- **Siguiente (histórico):** emisores en las especialidades (MG v1.5.6 primero; ver `docs/PLAN-RECETAR-DESDE-APPS.md`).

## Riesgos
1. ~~**Restaurar desde el Hub sobreescribe sin preguntar.**~~ Resuelto en Hub v0.8: hoja «Revisar antes de restaurar», aviso rojo si el respaldo trae otra bóveda, reversa si falla el guardado y «Deshacer» en memoria. El AAD por bóveda sigue detectando la mezcla.
2. **Pérdida de la frase:** se cubre con el código de recuperación.
3. **Cuota de almacenamiento.**
4. **Firma estampada frente a la firma autógrafa que pide el RIS:** se resuelve con la decisión 1.

## Decisiones del médico (aprobadas el 3 dic 2026: «Aprobadas, adelante»)
1. **Firma:** estampada solo en recetas ordinarias. Controlados II y III y antibióticos llevan línea para firmar a mano.
2. **Catálogo inicial:** sin dosis sugeridas; se aprueba después de la auditoría. El médico pidió ampliarlo de 35 a unos 400 genéricos (3 dic 2026).
3. **Código de recuperación:** 24 caracteres, para imprimir o anotar al crear la bóveda.
