# Pruebas

Requisitos: Node 20+, Python 3 y Playwright (`npm i -D playwright && npx playwright install chromium`; o `CHROME_PATH=/ruta/a/chrome`).

```bash
python3 -m http.server 8111 &                                    # servir el repo (un solo origen, como residentassist.app)
node pruebas/st_apps.cjs "http://localhost:8111/apps/{id}/" mg cx gyo mi pedi psiq urg geri anest tyo ritmo
PUENTE_JS=../tyoassist-v29/index.js node pruebas/puente_local.mjs &   # puente real con IA simulada en :8788
node pruebas/e2e_ra.cjs                                          # Hub + 11 apps + puente
```

Resultados esperados (2 dic 2026, Cx v1.2): todas al 100 % (Cx 39/39); `e2e_ra.cjs` 28/28.

- `st_apps.cjs`: autodiagnóstico de cada app en tema oscuro y claro, con errores de JavaScript. Sale con código 1 si algo no está al 100 %.
- `e2e_ra.cjs`: perfil, puente y rol compartidos entre apps; IA por especialidad; ninguna clave clínica sin prefijo; pacientes que no se mezclan; cachés separados. Necesita el puente local (v33 o posterior: el v32 no lee la nota de Urg).
- `puente_local.mjs`: carga el `index.js` del repo `tyoassist-v29` (variable `PUENTE_JS`) y simula la IA; nunca llama a Google ni a Cloudflare.
- `e2e_fase_d.cjs` (15 dic 2026): la Historia clínica NOM-004 de las 14 especialidades con HC viaja al Expediente del Recetario («Atender en …» → HC → consulta completa o nota → «Historia clínica desde especialidad» → HC-000001; Psiq, Urg, Geri y Anest sin nombre) y, en el Recetario, «Editar HC» conserva lo que el formulario no muestra (v1.58), «Ninguna» en alergias = negadas (v1.59) y el apartado de la especialidad sale en el Expediente, en el PDF y de solo lectura (v1.60–v1.61); con receta, la HC se abre después de emitir la receta. Uso: `node pruebas/e2e_fase_d.cjs [apps…]` (`OUT=<carpeta>` para capturas a 390 px). No necesita el puente.

## Safari, accesibilidad y velocidad (19 dic 2026)

- **Motor de Safari:** `RA_BROWSER=webkit` corre cualquier prueba de Playwright con WebKit, el motor del iPhone (`npx playwright install webkit` en `~/.ra-tools`). Ejemplo: `RA_BROWSER=webkit node pruebas/st_apps.cjs "http://localhost:8111/apps/{id}/" mg receta tyo`. El 19 dic 2026 las 21 apps dieron 100 % en oscuro y claro, sin errores de JS. El autodiagnóstico del Recetario tarda ~75 s en WebKit de Windows por el cifrado (PBKDF2 600,000); `st_apps.cjs` espera hasta 120 s con WebKit (`ST_ESPERA_S` lo cambia).
- **`accesibilidad.cjs`:** Hub, 21 apps y páginas públicas a 390 px, sin librerías. Revisa idioma, zoom permitido, botones y enlaces sin nombre para lector de pantalla, campos sin etiqueta, imágenes sin `alt`, ids repetidos y diálogos sin nombre. Falla si algo **empeora** contra `fixtures/accesibilidad-linea-base.json`. Al corregir, `--actualizar`. Línea base del 19 dic 2026: 22 puntos (el buscador del Hub, el «salto rápido» de 15 apps, 4 campos de Anest y 5 diálogos de Ritmo).
- **`rendimiento.cjs`:** primera carga en un celular simulado (390 px, 1.6 Mbps, 150 ms, CPU 4x): KB, LCP y tiempo bloqueado por página. Falla si algo se pasa de `fixtures/rendimiento-presupuesto.json` (medición + 25 %). Solo Chromium. El 19 dic 2026 el Recetario fue la excepción: 2.6 MB y LCP de ~15 s.

