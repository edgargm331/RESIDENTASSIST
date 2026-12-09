# Guía operativa del piloto cerrado · Resident Assist (Fase 1-E)

> **Documento operativo para cohorte de 10–20 colegas durante 4 semanas consecutivas.**  
> **Marco normativo:** `docs/ROADMAP.md` (Fase 1-E) y `docs/PROPUESTA-METRICAS-PILOTO.md` (Modo A sin red, `core/ra-metrics-1.0.js`, Hub `v0.20`).  
> **Responsable clínico:** Dr. Edgar Leonardo Garduño Martínez.

---

> [!IMPORTANT]
> **Puertas previas obligatorias (no invitar colegas externos sin completar estas 3 puertas):**
> 1. **Puente de IA (`tyoassist-v29` `v36`):** desplegado y verificado en Cloudflare si el piloto incluye dictado por audio en Escriba 1.1 (`task: "transcribir"`, solo Whisper).
> 2. **Revisión legal (`docs/LEGAL-BORRADOR.md`):** dictamen por escrito de abogado sobre LFPDPPP 2025, frontera COFEPRIS y audio, con avisos visibles publicados en el Hub (Fase 1-D).
> 3. **Aprobación clínica (`docs/TABLERO-CONTENIDO.md` / `docs/INDICE-POR-PRECISAR.md`):** visto bueno explícito del Dr. Garduño en los módulos activos del piloto (mínimo troncales y lotes de Study/ENARM aprobados).

---

## 1. Qué es y qué NO es (frontera COFEPRIS)

- **Qué SÍ es:** herramienta de apoyo documental, calculadoras clínicas determinísticas y repaso académico que opera en el navegador de tu teléfono sin internet.
- **Qué NO es:** no es expediente electrónico certificado NOM-024, no sustituye el juicio médico, no emite recetas electrónicas oficiales para controlados ni envía decisiones sin tu validación expresa.
- **Responsabilidad clínica:** toda dosis, nota, referencia o diagnóstico generado en pantalla debe verificarse antes de trasladarse al expediente institucional o receta física. Los elementos pendientes de cita o validación aparecen marcados como **`POR PRECISAR`**.

---

## 2. Instalación como app (PWA) y trabajo sin señal

Para usar Resident Assist como aplicación instalada y con caché sin conexión:

1. **iPhone / iPad (Safari):**
   - Abre `residentassist.app` en **Safari**.
   - Toca el botón **Compartir** (cuadro con flecha hacia arriba) → **«Agregar a pantalla de inicio»**.
2. **Android (Chrome o Edge):**
   - Abre `residentassist.app` → menú **`⋮`** → **«Instalar app»** (o **«Agregar a pantalla principal»**).
3. **Verificación rápida offline:** entra una vez al Hub y a los módulos que usarás en guardia con internet para poblar su caché (`Service Worker`); después funcionarán sin señal para cálculos, historial local y estudio.
4. **Nota para audio en Escriba 1.1:** en PWA el teléfono usa *Wake Lock*, pero **debe permanecer con la pantalla encendida y desbloqueada** mientras graba (la grabación con pantalla bloqueada corresponde a la app nativa de Fase 3).

---

## 3. Reglas de privacidad y seguridad clínica (LFPDPPP)

- **Cero datos identificables hacia la IA:** nunca captures ni envíes en la consulta de IA nombres completos, iniciales identificables, CURP, NSS, RFC, teléfonos ni números de cama. Revisa siempre la vista previa antes de enviar cualquier petición.
- **Escriba 1.1 con audio:**
  - Antes de grabar debes marcar el **consentimiento verbal previo del paciente** (o de madre/padre/tutor en **Pediatría**; en **Psiquiatría** la grabación inicia apagada por defecto).
  - La grabación temporal vive únicamente en IndexedDB local del navegador (`ra_v1_scribe_audio`, borrado automático a las **24 h**) y **nunca** se guarda en `localStorage`, respaldos cifrados ni se envía al modelo de redacción clínica (solo pasa texto transcrito por Whisper y filtrado localmente).
- **Turnos y dispositivos compartidos:** usa **«Fin de guardia»** al terminar tu turno para purgar borradores temporales y cerrar la sesión clínica activa.

---

## 4. Entrega semanal de métricas (Modo A en Hub `v0.20`, cero envíos automáticos)

Durante la Fase 1 el piloto funciona **100 % en Modo A (sin telemetría de red)**: tú decides activar el contador local y revisas el JSON completo antes de compartirlo.

1. Abre el **Hub** → pulsa **Configuración** y baja a la sección **«Piloto cerrado · Métricas locales (sin datos de pacientes)»**.
2. Activa la casilla **«Activar contador local del piloto (solo en este dispositivo)»**.
   - *Criterio de usuario activo semanal:* **≥ 2 días distintos** o **≥ 3 acciones** en la misma semana ISO.
   - *Qué cuenta:* únicamente contadores numéricos por módulo, uso de Escriba (texto vs Whisper vs inserciones), Recetario y Estudio. Nunca guarda nombres, audio, vitales ni texto clínico.
3. Al final de cada semana ISO (durante las **4 semanas consecutivas** del piloto), abre la misma sección en Configuración y registra tu autoevaluación voluntaria:
   - **Tiempo ahorrado (min)**
   - **Notas sin error**
   - **Incidentes**
   - Pulsa **«Guardar semana»**.
4. Pulsa **«Ver vista previa del resumen»** y confirma visualmente que el JSON (`formato: "ra-piloto-resumen"`) solo contiene semanas ISO, conteos numéricos y claves de módulos.
5. Pulsa **«Copiar resumen»** o **«Descargar JSON»** y envíalo al coordinador del piloto por el canal acordado.
6. En cualquier momento puedes pulsar **«Reiniciar mis contadores»** (borra únicamente la clave numérica `ra_v1_metrics_v1`; nunca toca pacientes ni notas clínicas).

---

## 5. Plantilla para reportar errores o incidentes

> **Regla bloqueante:** cualquier error clínico abierto (dosis, umbral, candado rojo o texto de guía) bloquea el paso a Fase 2 hasta corregirse y quedar verificado en pruebas. **Nunca adjuntes capturas de pantalla con datos de pacientes reales.**

Copia y llena esta ficha al reportar cualquier incidente:

```text
Módulo y versión:        (ej. MG v1.12 — visible en la píldora superior o pie de la app)
Pestaña / calculadora:   (ej. Materno-infantil · Control prenatal)
Dispositivo y navegador: (ej. iPhone 14 · iOS 18 · Safari / Android Chrome)
Severidad:               [ ] Crítico (dosis / candado)   [ ] Alto (criterio / guía)   [ ] Medio (interfaz / flujo)
Pasos para reproducir:   1. ...  2. ...  3. ...
Resultado observado:     ...
Resultado esperado:      ...
Referencia clínica:      (opcional: guía, año y sección si aplica)
```

---

## 6. Cierre del piloto (consolidación para el Dr. Garduño)

1. Reúne los archivos `.json` recibidos de los colegas en una carpeta local fuera del repositorio (por ejemplo `C:\piloto-semana4\`).
2. Ejecuta el consolidador offline para validar ausencia de PII y verificar retención semanal ISO:
   ```powershell
   node herramientas/piloto/consolidar_piloto.mjs C:\piloto-semana4 --out resumen-piloto.md
   ```
3. Verifica los 4 criterios de salida de Fase 1 (`docs/ROADMAP.md`):
   - **Retención:** `≥ 10` usuarios activos durante **4 semanas ISO consecutivas** (`cumple_retencion === true`).
   - **Seguridad clínica:** `0` errores clínicos abiertos.
   - **Contenido:** módulos troncales de Study + 1 simulacro ENARM aprobados (`herramientas/aprobar_contenido.mjs` con fila en `docs/DECISIONES-MEDICO.md`).
   - **Legal:** opinión jurídica por escrito sobre `docs/LEGAL-BORRADOR.md`.
4. Registra el cierre del piloto en `docs/Resident-Assist-plan.md` y `docs/DECISIONES-MEDICO.md` antes de iniciar la Fase 2.
