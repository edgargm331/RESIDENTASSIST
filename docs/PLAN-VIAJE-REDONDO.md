# Viaje redondo Especialidad ↔ Expediente (Bloque 5, fila 124)

**Qué pidió el médico (Plan de Pulido Final, 14 dic 2026):** «botón **Atender en [Especialidad]** (o *Traer del Expediente* pasando por Face ID / PIN) que precarga al paciente con su `pacienteId`, y al cerrar el Paso 4 en la especialidad, botón **Guardar consulta completa en Expediente** que envía juntos Ficha + Historia Clínica + Nota + Receta + Vitales al mismo expediente».

La bóveda única es el Recetario (cifrado AES-GCM con PIN). Las especialidades guardan fichas locales de 24 h. El viaje redondo conecta las dos sin servidor: todo pasa por `sessionStorage` del mismo origen (residentassist.app), en el mismo teléfono, con caducidad de 10 minutos y borrado al leer.

## 1. Ida: «Atender en …» (Recetario → especialidad)

- **Botón:** en la cabecera del Expediente (`#modal-expediente`, junto a «Nueva consulta»): `#btn-exp-atender`, «Atender en MG». Solo se ofrecen las apps de `ATENDER_APPS`, que ya entienden `#atender`. Cada app se agrega a esa lista cuando se publica su versión con el receptor.
- **Clave:** `sessionStorage["ra_v1_receta_atender"]`, que es del Recetario. La especialidad la lee una vez y la borra.
- **Hash:** `../<app>/#atender`. El hash solo avisa: no lleva datos.
- **Contrato `ra-atender 1.0.0`** (JSON de ≤ 8 KB):

```json
{
  "formato": "ra-atender", "version": "1.0.0", "id": "at_xxxxxxxxxx",
  "creado": "ISO", "expira": "ISO (creado + 10 min)",
  "destino": "mg",
  "paciente": {
    "pacienteId": "px_…",
    "nombre": "Nombres Apellidos",
    "edad": 34, "sexo": "F", "pesoKg": 62, "tallaCm": 158,
    "alergias": { "clases": ["betalactamico_penicilina"], "texto": "Penicilina (urticaria)" },
    "embarazo": false, "lactancia": false, "hepatopatia": false, "tfg": null
  },
  "contexto": { "diagnosticos": ["Diabetes tipo 2", "…"] }
}
```

- **Nunca viaja:** folio, CURP, NSS, RFC, fecha de nacimiento, teléfono, correo, notas privadas ni el contenido de otros documentos.
- **Receptor (especialidad):**
  1. Valida formato, versión, `destino`, caducidad y tamaños.
  2. Busca una ficha con el mismo `rxPacienteId`, o con el mismo nombre normalizado. Si no hay, crea una ficha nueva con nombre, edad, sexo, peso, talla, alergias (betalactámicos → `alergiaBL`), embarazo o lactancia, hepatopatía y el último diagnóstico.
  3. Guarda `rxPacienteId` en la ficha.
  4. La deja activa y lo avisa.
  5. Antes de cambiar de paciente, aplica la regla de «nota segura»: limpia la nota y el Escriba del paciente anterior.

## 2. Vuelta: «Guardar consulta completa en Expediente» (especialidad → Recetario)

- **Nota y receta de siempre:** `ra-nota-borrador` y `ra-receta-borrador` agregan `paciente.pacienteId`, que es opcional. Es el `rxPacienteId` de la ficha activa. El Recetario lo prefiere sobre el nombre: si existe ese paciente, lo elige solo y avisa «Es el mismo paciente del Expediente».
- **Consulta completa** (botón `#btn-consulta-expediente` en Notas):
  1. Escribe juntos el borrador de nota (obligatorio) y el de receta, si hay una lista.
  2. Abre `../receta/#importar-nota`.
  3. Al guardar la nota, si la misma especialidad dejó una receta pendiente, el Recetario abre de inmediato su importación para ese paciente.
  4. Al emitir la receta aparece «Volver a MG».
  5. Nada se emite solo: el médico confirma cada documento, como hoy.
- **Historia clínica y vitales:** los vitales ya viajan en la nota (`nota.signos`). La HC NOM-004 de la especialidad (`RAHCUi`) se integra en una fase posterior (contrato `ra-hc-borrador`), porque su esquema difiere por especialidad.

## 3. Fases

| Fase | Versiones | Qué |
|---|---|---|
| A + B (piloto) | Recetario `v1.48` + MG `v1.20` | Ida y vuelta con `pacienteId`, consulta completa (nota + receta) y «Volver a MG». |
| C (1/3, hecho) | ORL `v1.24`, Derma `v1.16`, Oftalmo `v1.23` + Recetario `v1.49` (selector «Atender en …») | Mismo cambio que MG con `patch_viaje_redondo_a.py`. |
| C (2/3, hecho) | GyO `v1.29`, MI `v1.29`, Pedi `v1.33`, Cx `v1.29` + Recetario `v1.50` | `patch_viaje_redondo_b.py`: ficha nueva con los campos de cada app. |
| C (3/3, parte 1, hecho) | UCI `v1.17`, Radio `v1.19` + Recetario `v1.51` | `patch_viaje_redondo_c.py`: solo ida y nota/informe de vuelta (no hacen receta). |
| C (3/3, parte 2) | Psiq `v1.25` + Recetario `v1.52` y Urg `v1.24` + Recetario `v1.53` (hecho; a Psiq y Urg solo iniciales, búsqueda por `pacienteId`). Geri `v1.26` + Recetario `v1.54` y Anest `v1.27` + Recetario `v1.55` (hecho, solo iniciales). TyO `v79` + Recetario `v1.56` (hecho, §5). **Fase C completa: 15 de 15** | Receptor `#atender`, `rxPacienteId` en la ficha, `pacienteId` en los borradores y el botón de consulta completa. Orden sugerido por plantilla: A (gyo, mi, pedi, cx, orl, oftalmo, derma, uci, radio), B (psiq), C (urg, ES5), D (geri), E (anest) y TyO. Al publicar cada una se agrega a `ATENDER_APPS` del Recetario. |
| D (hecho) | Recetario `v1.57` + MG `v1.22`; tanda 1 con `core/ra-hc-envio-1.0.js`: ORL, Derma, Oftalmo, GyO, MI, Pedi, Cx, UCI y Radio; tanda 2 solo con iniciales: Psiq, Urg, Geri y Anest | `ra-hc-borrador`: HC NOM-004 de la especialidad hacia `ra_v1_receta_hc` (detalle en §6). |

## 5. TyO (hecho en `v79`; se dejan los cuidados como referencia)

TyO guarda **nombre completo** (como MG), así que se le manda el nombre. Pero su modelo es distinto y hay que cuidar cuatro puntos antes de parcharla:

1. **Dónde guardar `rxPacienteId`:** `tyo_fichas_v2 = { v: 2, activeId, items: [{ id, savedAt, ttlHours, data, snap }] }`. `normalizeFicha()` hace lista blanca de los campos de `data`, así que `rxPacienteId` se perdería ahí. Debe ir **en el item** (`it.rxPacienteId`). `migrateFichaStore` y `saveFicha` conservan los campos del item.
2. **Leerlo para la nota:** `raBuildNotaInboxPayload()` (≈ línea 15240) usa `loadFicha()`, que devuelve la vista `fichaRecordView` sin campos extra. Hay que leer el item con `loadFichaStore().items.find((x) => x.id === fiRec.id)` para tomar `rxPacienteId`.
3. **Cambio de paciente:** usar `switchFichaPatient(id)`, que guarda en `snap` la nota y los laboratorios del paciente anterior. Tiene un `confirm()` **nativo** cuando hay trabajo en pantalla sin paciente; eso rompe la regla «cero `confirm`». Al recibir `#atender` conviene cambiarlo por la hoja de confirmación propia de TyO o, si no hay trabajo, no preguntar.
4. **Ficha nueva:** crear el item con `fichaNewId()`, `savedAt`, `ttlHours: 24` y `data` con los campos de `normalizeFicha`: `nombre`, `edad` + `edadUnidad: "a"`, `sexo`, `peso`, `talla`, `dx`, `alergiaEstado` («si» con texto o vacío, **nunca «niega» si el Expediente no lo dice**), etc. Antes de escribir, respetar `FICHA_MAX_PATIENTS` (20).

TyO no arma `ra-receta-borrador`; por eso la vuelta es solo la nota con `pacienteId`.

## 4. Privacidad (LFPDPPP)

- Mismo dispositivo y mismo origen. Va por `sessionStorage` (por pestaña), caduca en 10 minutos y se borra al leer. No pasa por la nube ni por la IA.
- La especialidad ya guardaba en su ficha local nombre, edad, sexo, peso y alergias. El viaje solo evita volver a escribirlos.
- El `pacienteId` es un identificador interno opaco del Recetario (`px_…`). No identifica a nadie fuera de este teléfono.

## 6. Fase D: la Historia clínica NOM-004 de la especialidad al Expediente (`ra-hc-borrador`)

**Por qué:** la HC que el médico llena en la especialidad (MG con su HC propia; las otras 12 con `RAHCUi 1.0`) vive 24 h en el teléfono y se pierde con la ficha. El Expediente del Recetario guarda **una HC cifrada por paciente** (`ra_v1_receta_hc`, folio `HC-000001`, esquema `RAHC 1.0`, el mismo de las especialidades).

**Contrato `ra-hc-borrador 1.0.0`** en `sessionStorage["ra_v1_receta_hc_inbox"]` (clave del Recetario; ≤ 64 KB; caduca en 10 minutos; se borra al leer):

```json
{
  "formato": "ra-hc-borrador", "version": "1.0.0", "id": "hcb_xxxxxxxxxx",
  "creado": "ISO", "expira": "ISO (creado + 10 min)",
  "origen": { "app": "mg", "nombre": "MG Assist", "version": "1.22" },
  "paciente": { "pacienteId": "px_… (opcional)", "nombre": "solo en apps que guardan nombre", "iniciales": "J.P.", "edad": 34, "sexo": "F" },
  "hc": { "…documento RAHC 1.0 normalizado; identificacion.extendida = null; sin firma (la pone el Recetario al guardar)…" }
}
```

- **Salida (especialidad):** en «Guardar consulta completa en Expediente» aparece «Incluir la Historia clínica NOM-004 (n de 11 apartados)» solo si el paciente activo tiene HC guardada (marcada; el médico la puede quitar). En UCI, Radio y Anest, que no tienen consulta completa, va en «Enviar nota al Expediente». TyO no tiene HC NOM-004.
- **Entrada (Recetario, `#modal-hc-import`):** después de la nota (y de la receta, si venía), el Recetario abre la HC pendiente de la misma especialidad. Busca al paciente por `pacienteId`; si no, por nombre (apps con nombre); en las apps de solo iniciales hay que elegirlo. Muestra qué apartados trae.
  - **El paciente no tiene HC en el Expediente:** «Guardar como Historia clínica».
  - **Ya tiene HC:** «Completar solo lo que falta» (predeterminado: llena los apartados vacíos o «no interrogado» y agrega la extensión de la especialidad, sin tocar lo que ya estaba) o «Reemplazar la del Expediente» (pide confirmar en una hoja propia, sin `confirm` nativo).
  - Se guarda con `saveHcRecord` (cifrado, misma firma del médico del Perfil). Nada se guarda sin que el médico toque el botón.
  - **Editar después en el Recetario** (Recetario `v1.58`): «Historia clínica» conserva lo que su formulario no muestra (extensión de la especialidad, listas estructuradas, estados por sistema, `extra.integradoDesde`); del formulario solo entra lo que el médico cambió.
  - **Se ve completa** (Recetario `v1.60`): el PDF de la HC agrega el apartado propio de cada especialidad (`extensiones[app]`, con las etiquetas de `RAHCUi`) y la línea de tiempo dice «Desde <App>» y «Con el apartado de <App>».
  - **Y al abrirla en el Recetario** (Recetario `v1.61`): «Historia clínica» muestra al final «13. De la especialidad (solo lectura)» con esas mismas filas; se corrige en la especialidad y se vuelve a mandar.
- **Privacidad:** igual que la nota: mismo teléfono y origen, `sessionStorage`, 10 minutos, se borra al leer, sin nube ni IA. En Psiq, Urg, Geri y Anest la HC lleva solo iniciales en la identificación.
- **Orden:** Recetario `v1.57` (receptor) + MG `v1.22` (emisor piloto); después las apps con `RAHCUi` por tandas (plantilla A; luego Psiq, Urg, Geri y Anest). El emisor de las 12 apps con `RAHCUi` es el núcleo compartido `core/ra-hc-envio-1.0.js` (RAHCEnvio 1.0: `borrador`, `casilla`, `guardar`, `apartados`; `soloIniciales` en Psiq, Urg, Geri y Anest); MG conserva su emisor propio.

## 7. Propuesta (pendiente de decisión del médico): Fase E — la HC del Expediente precarga la de la especialidad

**Para qué:** hoy, al tocar «Atender en …», la especialidad recibe solo los datos mínimos del paciente (`ra-atender 1.0.0`). Si el paciente ya tiene Historia clínica en el Expediente, el médico la vuelve a llenar en la especialidad. Con la fase E, la HC del Expediente llegaría como punto de partida y, al terminar, la fase D la regresaría actualizada.

- **Contrato propuesto:** `sessionStorage["ra_v1_receta_hc_atender"]` con el mismo formato `ra-hc-borrador 1.0.0` (origen `receta`, 10 min, ≤ 64 KB, se borra al leer), escrito junto con `ra_v1_receta_atender` y con el mismo `pacienteId`. Hacia Psiq, Urg, Geri y Anest, sin nombre (solo iniciales), igual que hoy.
- **En la especialidad:** al procesar `#atender`, si la ficha no tiene HC, se guarda la del Expediente en su `RAHCUi` (normalizada, con la caducidad de la ficha y, si existía, el apartado de esa especialidad) y se avisa «Historia clínica del Expediente cargada (n de 11 apartados)». Si la ficha ya tenía HC, no se toca.
- **Al volver (fase D):** el Recetario reconocería que esa HC salió de la suya (`extra.desdeExpediente = { folio, actualizada }`) y propondría «Actualizar la del Expediente» (reemplazar, con confirmación propia) en lugar de «Completar solo lo que falta», para que los cambios hechos en la especialidad no se pierdan.
- **Tamaño:** Recetario + 13 apps, con el núcleo compartido (`RAHCEnvio` 1.1 con `recibir`) y por tandas, igual que la fase D.
- **Riesgo encontrado (15 dic, antes de construir):** el formulario de `RAHCUi 1.0` en las especialidades guarda «aplanado»: al guardar, `readFormDoc` reescribe desde campos simples `diagnosticos` (solo el principal), `app.alergias` (un agente, sin reacción ni gravedad), `resultadosPrevios` (un solo texto, sin fecha), `pronostico` (solo «vida») e `identificacion.fecha`. Hoy no pierde nada porque la HC nace en ese mismo formulario; pero en la fase E la HC del Expediente (con varios diagnósticos o resultados) llegaría completa y, si el médico la guarda en la especialidad, regresaría aplanada: «Actualizar» borraría diagnósticos y resultados del Expediente. **Requisito previo:** `RAHCUi 1.1` que guarde sin aplanar (solo cambia lo que el médico tocó, como `hcMezclarEdicion` del Recetario `v1.58`) en las 13 apps. Además, a la especialidad nunca debe ir `extensiones.contacto` (teléfono, domicilio, CURP, contacto) ni `identificacion.fnac`.
- **Decisión que falta (una sola):** ¿quieres que la HC del Expediente se precargue en la especialidad al «Atender en …» (fase E), o prefieres que la Historia clínica se edite solo en el Expediente?
