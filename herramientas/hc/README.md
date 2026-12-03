# ra-hc: núcleo de la historia clínica NOM-004

Versión del núcleo y del formato: **1.0.0**. Es captura y formato; no contiene dosis, criterios ni escalas clínicas.

Archivos:
- `ra-hc-core.js`: objeto `RAHC` en ES5 puro (sin red, sin almacenamiento). `nuevo`, `normalizar`, `validar`, `calcIMC`, `aTexto`, `aHtmlImpresion`, `purgarVencidas`, `estados`, `secciones`.
- `ra-hc-1.0.0.schema.json`: JSON Schema 2020-12 del formato.
- `ra-hc.test.cjs`: pruebas en Node. Se corren con `node --test herramientas/hc/ra-hc.test.cjs`.

Cómo se copia a cada app: el script de parche de la app (`herramientas/parches/patch_<id>_vX.Y.py`) lee `ra-hc-core.js` y lo inserta dentro del `index.html` entre los marcadores:

```
/* RA-HC-CORE 1.0.0 INICIO */
... contenido íntegro de ra-hc-core.js ...
/* RA-HC-CORE 1.0.0 FIN */
```

Este archivo es la fuente única: nunca se edita la copia dentro de una app. Si cambia el núcleo, se sube la versión, se vuelve a copiar con el parche de cada app y la prueba que compara el contenido entre marcadores con el canónico vive en `ra-hc.test.cjs` (Node, sin navegador): lee `apps/<id>/index.html` y `ra-hc-core.js`, normaliza CRLF/LF y falla si difieren. Hoy cubre `apps/mg/`; al sumar una app se agrega su ruta en esa lista.

Reglas: la historia clínica nunca viaja a la IA, `identificacion.extendida` es siempre `null` y la firma nunca guarda imagen (`metodo: "ninguna"`).
