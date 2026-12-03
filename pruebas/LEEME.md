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
