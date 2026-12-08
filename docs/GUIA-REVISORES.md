# Guía para revisores clínicos externos

> **Propósito:** Estandarizar cómo médicos especialistas invitados revisan temas de Resident Study, reactivos de ENARM, dosis y plantillas de Resident Assist sin perder trazabilidad ni rigor clínico.  
> **Criterios normativos:** `docs/PLAN-MAESTRO.md` (sección b, *Definición de terminado*) y `docs/DECISIONES-MEDICO.md`.

---

## 1. Roles y regla de aprobación final

1. **Revisor clínico externo (especialista invitado):** evalúa exactitud clínica, pertinencia en México, redacción, fuentes y sesgos; propone correcciones y deja su dictamen como **sugerencia documentada**.
2. **Aprobación final exclusiva:** solo el **Dr. Garduño** aprueba cambios en dosis, reglas clínicas y el paso de estado `"en revisión"` → `"aprobado (<fecha>)"`, registrándolo como fila explícita en `docs/DECISIONES-MEDICO.md`.
3. **Ningún agente de IA ni revisor externo** puede marcar por cuenta propia un tema, fármaco o reactivo como `"aprobado"`, ni modificar `evalRecetaAlerts` o `docs/DOSIS-CANONICAS.md` sin fila firmada.

---

## 2. Flujo de estados del contenido

```
borrador  ──(envío a revisión clínica)──▶  en revisión  ──(visto bueno Dr. Garduño)──▶  aprobado (YYYY-MM-DD)
```

- **borrador:** material redactado o importado con validador técnico (`validar_tema.py` / `validate-enarm.mjs --strict`), posiblemente con marcas visibles `POR PRECISAR`.
- **en revisión:** material asignado a un especialista para dictamen. Ninguna marca `POR PRECISAR` debe ocultarse antes de resolverla con fuente verificable.
- **aprobado (YYYY-MM-DD):** estado bloqueado tras verificación del Dr. Garduño y fila en `docs/DECISIONES-MEDICO.md`.

---

## 3. Lista de verificación clínica obligatoria

Para dar visto bueno técnico-clínico a **calculadoras, dosis, guías o notas**, verificar:

1. **Fuentes primarias verificables:** nombre de guía/organismo, año, sección/tabla y DOI o URL oficial vigente (nunca citar de memoria ni enlazar `cenetec-difusion.com`). Si falta fuente verificable, mantener explícito **`POR PRECISAR`**.
2. **Jerarquía de evidencia:** guía internacional vigente > GPC mexicana vigente (clave IMSS/SS/ISSSTE y año) > NOM vigente. Si difieren, se documentan ambas posturas para decisión del Dr. Garduño.
3. **Integridad de dosis (cuando aplique):**
   - Dosis por toma y por día + máximo absoluto.
   - Ajuste renal por TFG (`mL/min`) y ajuste pediátrico (`mg/kg` con tope adulto).
   - Embarazo y lactancia (`evitar`, `precaución`, `compatible` o `POR PRECISAR`).
   - Adulto mayor (criterios Beers 2023 / STOPP).
   - Coincidencia estricta con `docs/DOSIS-CANONICAS.md` si el fármaco ya existe en otra app.
4. **Redacción editorial clínica mexicana:** tono impersonal o en «usted», sin muletillas de IA, unidades SI con espacio (`5 mg`, `< 30 mL/min`), coma de miles (`1,500 mg`) y solo nombres genéricos (nunca marcas comerciales).

---

## 4. Criterios adicionales para Resident Study y ENARM

Además de la sección 3, todo tema de Study o reactivo ENARM en revisión debe cumplir:

1. **Viñeta completa:** edad, sexo, contexto clínico y datos con unidades; **cero datos identificables** (LFPDPPP).
2. **Opciones homogéneas:** opciones únicas, extensión y estructura gramatical equivalentes, con **una sola respuesta correcta** y número de opciones acorde con CIFRHS vigente (decisión F3-1).
3. **Distractores plausibles:** reflejar errores reales de guardia o confusiones clínicas frecuentes, nunca opciones absurdas.
4. **Retroalimentación y equidad:** explicación fundamentada de **cada opción** (correcta e incorrectas) con referencia y año; ausencia de sesgos de género, región o nivel socioeconómico; etiqueta de dificultad (`fácil`, `media`, `difícil`) respetando la distribución `30 / 50 / 20 %` por bloque.

---

## 5. Formato para entregar dictamen de revisión

El revisor devuelve observaciones estructuradas indicando:
- **Módulo e identificador** (ej. `ENARM R-042`, `Study MI-18`, `Recetario catálogo atorvastatina`).
- **Hallazgo y severidad** (`Crítico / dosis`, `Alto / evidencia o vigencia`, `Medio / redacción o distractor`).
- **Propuesta concreta y fuente verificable** (organismo, año, DOI/URL).
- **Resolución de marcas `POR PRECISAR`** (si queda resuelta con cita o debe permanecer marcada).

Todas las observaciones se consolidan para validación final del Dr. Garduño y registro en `docs/DECISIONES-MEDICO.md`.
