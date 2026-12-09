# Manifiesto de corpus aprobado para RAG

**Estado:** ingesta y recuperación léxica local disponibles en Resident Study; sin embeddings ni generación de respuestas.

## Alcance

`herramientas/rag/build-study-corpus.mjs` compila exclusivamente el resumen de temas que están referenciados por módulos `live` de Resident Study y tienen `estado: "aprobado"`. Hoy produce 120 documentos y fragmenta introducción, secciones, tablas rápidas, perlas, banderas rojas y novedades. No incorpora preguntas, tarjetas ni casos educativos como evidencia clínica.

El artefacto versionado es `herramientas/rag/corpus-study-approved-v1.json`. Cada documento conserva módulo, título, slug, fecha de aprobación, fuentes declaradas, ruta de origen y SHA-256 del JSON original. Cada fragmento conserva identificador estable, título de sección, cita legible, ruta y puntero JSON de origen, texto íntegro y SHA-256 del texto. El SHA-256 de corpus cubre el manifiesto completo sin timestamp, para permitir builds reproducibles.

## Reglas fail-closed

- Borradores y temas en revisión se excluyen; un estado desconocido detiene la construcción.
- Un tema aprobado sin fecha válida, fuentes, resumen o secciones detiene la construcción.
- `POR PRECISAR`, patrones de datos identificables y el dominio prohibido detienen la construcción de un tema aprobado.
- El temario debe resolver a archivos existentes con slugs únicos. La salida del CLI requiere una ruta explícita fuera de `apps/study/contenido`.
- No se sintetiza, parafrasea ni completa contenido durante la ingesta; el texto proviene literalmente de campos aprobados.

## Regenerar y verificar

```powershell
node apps/study/scripts/validate-study.mjs apps/study/contenido --strict --check-sw
node herramientas/rag/build-study-corpus.mjs --out herramientas/rag/corpus-study-approved-v1.json
node --test pruebas/rag-study-corpus.test.cjs
```

El test de artefacto compara el JSON generado con las fuentes actuales y falla si quedó obsoleto. El artefacto actual tiene **120 documentos, 1,045 fragmentos y 0 temas no aprobados**; SHA-256 del corpus: `60ab3499b06a9307df06d6232b47c62909487947cd2209e412563fffe90d942a`.

`core/ra-rag-search-1.0.js` ejecuta búsqueda léxica BM25 en el navegador, sin red ni persistencia. Resident Study carga el corpus del mismo origen, verifica ese SHA-256 fijado y conserva cada resultado con cita, fecha de aprobación, ruta y puntero al JSON fuente. El buscador exige al menos dos términos con evidencia, limita resultados y se abstiene ante corpus inválido o evidencia insuficiente. La caché offline incluye el buscador y el manifiesto. El campo de búsqueda envía la consulta solo al código local; no hay llamada a modelos.

## Puertas pendientes antes de RAG clínico activo

No se calculan embeddings ni se llama a modelos, endpoints o bases vectoriales. Antes de generación clínica hace falta validar relevancia con revisión humana, definir el contrato de abstención y citas y conectar exclusivamente calculadoras determinísticas auditadas; los datos identificables deben mantenerse fuera de cualquier consulta. Un modelo futuro puede citar calculadoras, pero no sustituirlas ni inventar resultados.
