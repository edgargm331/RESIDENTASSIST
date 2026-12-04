# Recetar desde las especialidades: plan (arquitecto, 4 dic 2026)

**Qué es:** cada especialidad gana un botón «Emitir en Recetario». Ese botón manda la receta que la app ya armó al Recetario (`apps/receta/`). Ahí el médico la revisa con su paciente de la bóveda y la emite con folio `R-000001`, PDF con firma, logo y sello, y las reglas del art. 226 de la LGS.

No usa IA y no cambia ninguna dosis.

## Decisiones (defaults aplicados el 4 dic 2026 con la autorización general del médico; se pueden cambiar)
1. **Datos del paciente que viajan:**
   - Viajan: nombre, edad, sexo, peso, talla, TFG, embarazo o lactancia, hepatopatía y alergias.
   - **Nunca viajan:** expediente o folio, fecha de nacimiento, CURP, NSS, RFC, teléfono, correo, creatinina ni la nota clínica.
2. **Casilla única «alergia a betalactámicos»:** en el Recetario se marca como penicilinas **y** cefalosporinas. Es lo más conservador e igual a lo que hacen hoy las apps.
3. **Radio:** queda fuera de esta fase, porque no tiene receta.

## 1. Mecanismo de traspaso
- **Dónde viaja la receta:** en `sessionStorage["ra_v1_receta_inbox"]`, y la app navega en la misma pestaña a `../receta/#importar`. El hash solo avisa: no lleva datos.
- **Qué no toca:** no crea claves en `localStorage`, no entra a ningún respaldo y ninguna otra pestaña la ve.
- **Por qué no las otras opciones:**
  - `location.hash`: deja el nombre en el historial del navegador.
  - `BroadcastChannel`: necesita que las dos páginas estén abiertas.
  - `localStorage`: se guarda en disco y entraría a los respaldos.
- **Vida del borrador:**
  - Caduca a los 10 minutos.
  - Se borra al importarlo, antes de emitir.
  - También se borra al descartarlo, al bloquear la bóveda o al caducar (lo revisa el `setInterval` de 15 s que ya existe).
- **Si la bóveda está bloqueada:** el Recetario muestra el aviso «Abre tu bóveda para revisarla». Al abrirla aparece la hoja de importar.
- **Tiempo en claro:** 10 minutos como máximo y solo en esa pestaña. La app de origen ya guarda esa ficha en claro en `ra_v1_<app>_fichas`.
- **Si falla en iPhone:** la PWA podría separar `/apps/mg/` de `/apps/receta/`. En ese caso se usa la misma clave en `localStorage` con caducidad de 10 minutos, excluida del respaldo del Hub y del `a-v2`.

## 2. Formato `ra-receta-borrador` 1.0.0
```json
{ "formato": "ra-receta-borrador", "version": "1.0.0", "id": "b_XXXXXXXX", "creado": "ISO", "expira": "ISO (+10 min)",
  "origen": { "app": "mg", "nombre": "MG Assist", "version": "1.5.6", "protocolo": "faringo" },
  "paciente": { "nombre": "", "edad": 34, "edadMeses": null, "sexo": "F|M|", "pesoKg": 70, "tallaCm": 165, "tfg": 90,
    "embarazo": false, "lactancia": false, "hepatopatia": false, "alergias": { "clases": ["betalactamico_penicilina"], "texto": "" } },
  "diagnostico": { "texto": "", "cie10": "" }, "signos": { "ta": "", "fc": "", "temp": "" },
  "items": [{ "origenKey": "amoxicilina", "catId": "amoxicilina", "gen": "Amoxicilina", "pres": "cápsulas de 500 mg", "via": "oral",
    "dosis": "1 cápsula (500 mg)", "mgToma": 500, "freqH": 12, "dias": 10, "cant": 20, "unidad": "cápsulas", "ind": "", "sig": "texto original", "grupoOrigen": "" }],
  "indicaciones": "", "alertasOrigen": ["..."] }
```

**Reglas para la app de origen:**
- Transporta exactamente lo que ya muestra (`formatRxItem` y `buildRecetaText`), sin recalcular dosis.
- Lo que no tenga en número va en 0, y el texto completo va en `sig`.
- El botón queda deshabilitado si la receta está bloqueada o vacía.

**`validateBorrador` en el Recetario:**
- Formato exacto, versión `1.x` y que no haya caducado.
- Tamaño máximo de 32 KB.
- Entre 1 y 20 medicamentos.
- Números finitos y ≥ 0.
- Textos recortados a 300 caracteres (2,000 en indicaciones) y sin caracteres de control.
- **Lista blanca:** lo demás se descarta.
- Todo se pinta con `esc()`.

**`mapBorradorItem`, mapeo al catálogo (en este orden):**
1. `catId` exacto y compatible con el genérico y la vía.
2. Tabla `RX_ALIAS` (`"<app>:<key>"` → id del catálogo; ver la lista abajo).
3. Nombre normalizado con `foldGen`, aceptado solo si hay una coincidencia única.
4. Si nada coincide, queda como medicamento libre «sin verificación de alertas».

**Grupo:**
- Manda el del catálogo. Si el de la app de origen es más restrictivo (I > II > III > IV > V), gana ese.
- Un Grupo I **no se importa**: se lista como «No importado: Grupo I, recetario especial COFEPRIS».

**Campos en 0:** el medicamento se marca «Por completar» y se abre en `openCatEditor` con precarga. `validateRisArt29` ya bloquea la emisión mientras falten.

**Paciente:**
- Si hay una sola coincidencia por nombre en la bóveda, se propone y el médico confirma. Si no, elige o crea al paciente con precarga. Nunca se guarda solo.
- Alertas con la **unión** de datos de la bóveda y del borrador: alergias, embarazo, lactancia, hepatopatía y la TFG menor.
- Si hay diferencias, aviso «Actualizar paciente».
- `alertasOrigen` se muestra en ámbar.

**Registro:** `buildRecetaRecord` agrega `origen: {app, borradorId}` y sube su versión a 1.1.0. Después de emitir aparece el botón «Volver a <app>».

**`RX_ALIAS` medidos:**

| App | Alias → id del catálogo |
|---|---|
| mg | `paracetamol_ped`→`paracetamol` |
| gyo | `hierro`→`sulfato_ferroso`, `aas`→`acido_acetilsalicilico`, `alfametildopa`→`metildopa`, `clotrimazol_ov`→`clotrimazol_vaginal` |
| mi | `aas`→`acido_acetilsalicilico` |
| orl | `paracetamol_ped`→`paracetamol`, `amoxicilina_susp`→`amoxicilina`, `amoxiclav_susp`→`amoxiclav`, `penicilina_benz`→`bencilpenicilina_benzatinica`, `mometasona`→`mometasona_nasal` |
| oftalmo | `moxi_oft`→`moxifloxacino_oftalmico`, `timolol`→`timolol_oftalmico`, `metilpred`→`metilprednisolona`, `moxi_sis`→`moxifloxacino` |
| psiq | `valproato`→`acido_valproico` |
| anest | `morfina_vo`→`morfina` (Grupo I: no se importa) |
| geri | `peg`→`polietilenglicol` |
| pedi | Lo inventaría el programador |

- **Quedan libres a propósito:** `orl:ciprodex`, `oftalmo:lagrimas`, `oftalmo:abx_topico`, `proparacaina`, `irrigacion`, `manitol`, `toxoide`, `geri:calciovitd` y `geri:melatonina`.
- Antes de usar cualquier id, confírmalo en `catalogo.js`.

## 3. Versiones (en orden)
| Orden | App | Versión | Nota |
|---|---|---|---|
| 1 | Recetario | v1.5 | Importar, revisar y emitir |
| 2 | MG | v1.5.6 | Emisor de referencia |
| 3 (paralelo) | Cx · GyO · MI | v1.9 · v1.8 · v1.8 | — |
| 4 (paralelo) | ORL · Oftalmo · Pedi | v1.4 · v1.4 · v1.8 | Pedi manda edad en meses y peso, con aviso «El Recetario no valida mg/kg» |
| 5 (paralelo) | Psiq · Urg · Geri · Anest | v1.8 · v1.5 · v1.6 · v1.7 | Urg es ES5 |

**Recetario v1.5:**
- Funciones nuevas: `readInbox`, `clearInbox`, `validateBorrador`, `foldGen`, `mapBorradorItem`, `matchPacienteBorrador`, `importBorrador` y `rxImportCtx`.
- Hoja `modal-importar` y avisos en Inicio y en Receta.
- Cambios en funciones existentes: `lockVault` borra el borrador, y `selfTestGuard` toma instantánea de `sessionStorage` y del borrador.
- Unas 8 pruebas nuevas: rechazos, lista blanca, mapeo y alias, libre, grupo más restrictivo y Grupo I, unión de alergias, borrado del borrador, y nada en claro en `localStorage`.

**Cada app emisora:**
- Funciones `raBuildBorrador()` y `raSendToRecetario()`.
- Hoja «Esto es lo que va al Recetario» y botón «Emitir en Recetario».
- 2 pruebas:
  - Lista blanca: sin folio ni fecha de nacimiento.
  - Medicamentos iguales a lo que imprime la app.

**e2e por app, en la misma página:** ficha → emitir → llega a `#importar` → importar → emitir. Comprueba:
- Que la receta quedó cifrada.
- Que no hay claves nuevas en `localStorage`.
- Que el nombre no aparece en claro fuera de las fichas de la app de origen.
- Que el borrador desapareció.

## 4. Riesgos
1. **PWA en iPhone:** prueba del médico. Si falla, se usa el respaldo con `localStorage`.
2. **Se pierden validaciones propias** (mg/kg en Pedi, Beers en Geri, interacciones en Psiq): se cubren con `alertasOrigen`, más las alertas del Recetario y la unión de datos.
3. **Topes distintos entre apps:** el Recetario muestra su alerta. Las diferencias siguen en la lista de decisiones del médico.
4. **El puente no se toca:** el borrador nunca entra al flujo de IA.
