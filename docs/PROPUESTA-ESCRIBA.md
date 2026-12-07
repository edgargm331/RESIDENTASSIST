# Propuesta: Escriba clínico (Resident Scribe) — versión que respeta las reglas

> Estado: **fase E1 construida** (núcleo `core/ra-scribe-1.0.js` + `.css`, 12 pruebas internas y 14 en `pruebas/ra-scribe.test.cjs`); el médico aprobó las 3 decisiones por defecto (filas 77–79). **E2 publicada:** piloto en MG v1.6.13 (secciones se agregan a la nota con su etiqueta; vitales y pronóstico con confirmación; pendientes en la ficha activa y en la Entrega de guardia, se borran con Fin de guardia o a las 24 h). Siguiente: E3, una app por versión. 7 dic 2026, Claude Code.
> Reemplaza al prompt externo `gemini-code-1796667211388.md`, que no debe ejecutarse tal cual (revisión del 7 dic 2026: mandaba el audio del paciente a la IA, ponía el Worker en este repo, recreaba ENARM v1.0 sobre la v1.5 publicada y estaba cortado).
> Autor y responsable clínico: Dr. Edgar Leonardo Garduño Martínez.

## Qué hace (en una frase)
El médico dicta o pega lo que vio (consulta, pase de visita, procedimiento); la app limpia los datos del paciente **en el teléfono**, pide a la IA un borrador estructurado (nota NOM-004, SOAP, pendientes de entrega de guardia) y el médico revisa e inserta campo por campo. Nada se guarda ni se sobrescribe sin que él lo acepte.

## Qué se conserva del prompt externo
- Regla dura: la IA **nunca** inventa vitales, peso, alergias, dosis ni exploración «normal» no dicha. Todo campo ausente sale como `[No referido — verificar]`.
- Modos: `consulta`, `pase`, `procedimiento`, `resumen`, `dictado_texto`.
- Contrato JSON de salida (ver abajo), con `pendientes_guardia`, `alertas_verificacion` y `campos_faltantes`.
- Adaptadores por especialidad con un solo objeto de configuración.
- Cero `alert`/`confirm`/`prompt`; hojas modales Base44; botones ≥ 44 px; offline-first.

## Qué cambia y por qué
| Prompt externo | Esta propuesta | Regla de CLAUDE.md |
|---|---|---|
| Graba la consulta y manda el **audio** a Gemini | **No sale audio del teléfono.** Solo texto, después de limpiarlo con `RACore.pii.prepareForAi` (perfil estricto, con el nombre conocido de la ficha) y de mostrarlo en la vista previa | «Ningún dato que identifique al paciente viaja a la IA»; LFPDPPP (la voz es dato sensible) |
| Endpoint nuevo `POST /scribe` en el Worker, editado aquí | **Fase 1 sin tocar el puente:** usa el envío actual (`RACore.bridge`) con `specialty` y una instrucción que pide JSON dentro de `text`. Si algún día hace falta un endpoint, se planea aparte en `tyoassist-v29` | Regla 1 (archivos del puente nunca aquí) y «Contrato con el puente (no se cambia)» |
| Carpeta `/shared/` | `core/ra-scribe-1.0.js` y `core/ra-scribe-1.0.css`, como `ra-cie10` y `ra-ritmo` | Mapa del repo |
| Las 14 apps y el puente en un solo paso | Piloto en **una** app, luego una app por versión | «Una versión = un cambio» |
| ENARM Assist v1.0 nuevo | **Fuera.** ENARM ya está en v1.5 (64 pruebas); mejoras a ENARM, en pedido aparte | No romper lo publicado |
| Cola offline de audio en IndexedDB `ra_scribe_audio_v1` | Sin audio guardado. Si no hay red, el **texto ya limpio** espera en `sessionStorage` y se descarta al cerrar o con «Fin de guardia» | Prefijos `ra_v1_`; nada clínico persistente sin cifrar |
| Cloudflare Pages | GitHub Pages (residentassist.app) | Mapa del repo |

## Cómo entra el texto (sin grabar al paciente)
1. **Dictado del teclado del iPhone** (el micrófono del teclado) dentro del cuadro de texto del Escriba. Es lo más simple y no requiere permisos nuevos.
2. **Botón de dictado** que ya existe en 14 apps (`SpeechRecognition` / `webkitSpeechRecognition`, p. ej. `toggleDictation` en Urg, Anest y Psiq), reutilizado.
3. **Pegar texto** (modo `dictado_texto`).

**POR PRECISAR:** si el reconocimiento de voz del iPhone (teclado y Safari) procesa en el propio teléfono o en servidores de Apple depende del modelo y la versión de iOS. En Chrome, el reconocimiento va a servidores de Google. Por eso el uso recomendado es que **el médico dicte su resumen después** de ver al paciente, no grabar la conversación con el paciente.

## Flujo en la app (5 pasos)
1. Botón discreto «✍️ Escriba» en Notas y en Entrega de guardia.
2. Hoja modal: elegir modo y tipo de nota; cuadro de texto con dictado.
3. «Revisar antes de enviar»: se muestra el texto **ya limpio** (`prepareForAi`), con lo que se ocultó resaltado. Si la limpieza falla, **no se envía** (igual que hoy en las apps con IA).
4. La IA devuelve el JSON. La app lo valida; si no es JSON válido, muestra el texto tal cual y no llena nada.
5. Vista campo por campo: «Insertar» o «Reemplazar» por cada campo. Si el campo del formulario ya tiene texto, la app pide confirmar en su propia hoja (nunca `confirm`). Los pendientes se agregan a la Entrega de guardia que ya existe en cada app.

## Contrato JSON (dentro de `candidates[0].content.parts[0].text`)
```json
{
  "schema_version": "1.0",
  "especialidad": "mg",
  "modo": "pase",
  "tipo_nota_sugerido": "evolucion",
  "campos_nom004": {
    "resumen_clinico": "", "subjetivo": "", "objetivo": "",
    "signos_vitales": { "ta": "", "fc": "", "fr": "", "temp": "", "spo2": "", "peso_kg": "" },
    "estudios_labs": "", "analisis_diagnostico": "", "plan_manejo": "", "pronostico": ""
  },
  "campos_especialidad": {},
  "pendientes_guardia": [{ "texto": "", "prioridad": "alta | media | baja", "categoria": "estudio | laboratorio | interconsulta | medicamento | procedimiento | tramite" }],
  "alertas_verificacion": [],
  "campos_faltantes": []
}
```
- Se quitó `confianza_audio` (ya no hay audio).
- `resumen_paciente` queda para una fase posterior (lo lee el paciente; requiere revisión clínica aparte).
- Valores ausentes: exactamente `"[No referido — verificar]"`.

## Candados clínicos
- La IA **no propone dosis nuevas ni criterios**: solo ordena lo que el médico dijo. Si el dictado menciona una dosis, se copia tal cual y se agrega a `alertas_verificacion`.
- **Psiq:** la IA no califica el riesgo suicida; si el dictado no menciona la evaluación de riesgo, sale en `campos_faltantes`.
- **Pedi y GyO:** si falta peso, edad o SDG, va a `campos_faltantes`.
- Todo adaptador con contenido clínico pasa por `auditor-clinico`; lo que cambie criterios necesita fila en `DECISIONES-MEDICO.md`.
- Aviso visible: herramienta de apoyo documental; no sustituye el juicio clínico; el médico firma y responde por la nota (NOM-004).

## Datos en el teléfono
- Sin claves nuevas en `localStorage` en la fase 1. El borrador vive en memoria y, sin red, en `sessionStorage["ra_v1_<app>_scribe_pend"]` (texto ya limpio), que se borra al enviarse, al cerrar la pestaña o con «Fin de guardia».
- Nunca se renombran ni borran claves existentes.

## Fases
| Fase | Qué | Dónde | Pruebas mínimas |
|---|---|---|---|
| E0 | El médico decide los 3 puntos de abajo | `DECISIONES-MEDICO.md` | — |
| E1 | Núcleo `core/ra-scribe-1.0.js`: hoja modal, limpieza con `prepareForAi`, armado del pedido, validador del JSON, vista campo por campo, autodiagnóstico propio | `core/` | JSON inválido no llena nada; texto con nombre/CURP/teléfono no sale; campo con texto previo pide confirmación |
| E2 | Piloto en **MG** (plantilla A, notas y entrega de guardia ya hechas): adaptador `mg` y botón | `apps/mg` | autodiagnóstico 100 % oscuro/claro, e2e, 390 px |
| E3 | Una app por versión con su adaptador (MI v1.17, Cx v1.16, Pedi v1.19, GyO v1.17, ORL v1.11, Oftalmo v1.11, Derma v1.4, UCI v1.4, Radio v1.8, Urg v1.12 ES5, Geri v1.15, Psiq v1.13 con candado suicida, Anest v1.16, TyO v71 contrato v31) — **COMPLETADA** | `apps/<id>` | 4 pruebas determinísticas por app + `e2e_ra.cjs` |
| E4 | Solo si el médico lo pide: endpoint propio en el puente | `tyoassist-v29`, fuera de este repo | sin cambiar el comportamiento de TyO (v31) |

## Decisiones para el médico (con valor por defecto)
1. **¿Se graba la conversación con el paciente?** Por defecto **no**: solo dictado del médico o texto pegado.
2. **¿Piloto en MG?** Por defecto **sí** (es la plantilla base de ORL, Oftalmo, Radio, Derma y UCI).
3. **¿El Escriba guarda borradores cifrados entre sesiones?** Por defecto **no** en la fase 1 (menos riesgo; se puede agregar después con respaldo AES-GCM).

## Prompt corregido para una sesión futura
> Lee `CLAUDE.md`, `docs/PROPUESTA-ESCRIBA.md` y `docs/DECISIONES-MEDICO.md`. Construye solo la **fase E1** (núcleo `core/ra-scribe-1.0.js` y `.css`) siguiendo esta propuesta: sin audio, sin tocar el puente, limpieza con `RACore.pii.prepareForAi` antes de cualquier envío, envío por `RACore.bridge` con `specialty`, validación del JSON, inserción campo por campo con hoja propia, cero `alert`/`confirm`. Agrega autodiagnóstico del núcleo y pruebas en `pruebas/`. No toques ninguna app todavía. Corre `node --test pruebas/` y la e2e; commit y push a `main`.
