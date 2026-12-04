---
name: run-residentassist
description: Run, launch, serve, drive, screenshot or smoke-test Resident Assist (the Hub and the PWA apps in apps/<id>/: mg, cx, gyo, mi, pedi, orl, oftalmo, radio, psiq, urg, geri, anest, tyo, ritmo). Use to open an app headless at 390 px, take screenshots in dark/light theme, run an app's self-test (autodiagnóstico), evaluate JS in the page, open the MG historia clínica, or exercise a calculator.
---

# Correr y manejar Resident Assist

Es un sitio estático: el Hub está en la raíz y cada app en `apps/<id>/index.html`, sin build ni dependencias. Se maneja con `driver.cjs`. Ese script levanta su propio servidor estático en Node (puerto 8131, sin Python) y abre la página en Chromium headless con Playwright, a 390×844 (iPhone). Cada comando abre su servidor y su navegador y los cierra al terminar.

Todas las rutas son relativas a la raíz del repo.

## Requisitos (Windows, Git Bash)
- Node en `C:\Program Files\nodejs`. En Git Bash: `export PATH="/c/Program Files/nodejs:$PATH"`.
- Playwright y Chromium en `~/ra-tools` (ya instalados en esta máquina). El driver los busca ahí solo; para las pruebas del repo hay que exportar `NODE_PATH`. En una máquina nueva:
  ```bash
  npm i --prefix ~/ra-tools playwright && npx --prefix ~/ra-tools playwright install chromium
  ```

## Correr (camino del agente)
```bash
export PATH="/c/Program Files/nodejs:$PATH"
D=.claude/skills/run-residentassist/driver.cjs
node $D shot hub                          # captura del Hub
node $D shot mg                           # captura de MG (tema oscuro)
node $D shot mg --theme light --tab tab-notas   # otra pestaña y tema claro
node $D flow-hc                           # MG: ficha ficticia → abre "Historia clínica completa" (13 secciones) → captura
node $D flow-calc                         # MG: Función renal (60 a, 70 kg, 170 cm, Cr 1.2) → CG 64.8 / CKD-EPI 69.2 / KDIGO G2
node $D selftest mg urg --theme light     # autodiagnóstico: "mg [light] 53/53 · errores JS: ninguno"
node $D eval mg "({core: window.RA_CORE_VERSION, keys: Object.keys(localStorage).sort()})"
```
- **Capturas:** quedan en `.claude/skills/run-residentassist/shots/<nombre>.png`, carpeta ignorada por git. Con `--out ruta.png` se elige otro destino. Ábrelas con Read para verlas.
- **Ids de pestaña** (plantilla A): `tab-calc`, `tab-urg`, `tab-rx`, `tab-notas` y `tab-more`. Las demás plantillas tienen otros ids: confírmalos con Grep (`data-tab=`).
- **Código de salida 1** si hubo errores de JS, un diálogo nativo (`alert`/`confirm` están prohibidos en el proyecto) o un autodiagnóstico incompleto.
- **Agregar un flujo:** se escribe un `else if (cmd === "flow-…")` en `driver.cjs` con selectores reales (confírmalos con Grep en `apps/<id>/index.html`). Usa siempre datos ficticios.

## Correr (camino humano)
```bash
node .claude/skills/run-residentassist/driver.cjs serve   # http://127.0.0.1:8131/ ; Ctrl-C para salir
```
Luego se abre `http://127.0.0.1:8131/apps/mg/` en el navegador.

## Pruebas del repo
```bash
export PATH="/c/Program Files/nodejs:$PATH" NODE_PATH=/c/Users/52445/ra-tools/node_modules
python -m http.server 8111 &        # servidor que esperan st_apps y e2e
node pruebas/st_apps.cjs "http://localhost:8111/apps/{id}/" mg cx gyo mi pedi orl oftalmo radio psiq urg geri anest tyo ritmo
PUENTE_JS=file:///C:/Users/52445/tyoassist-v29/index.js node pruebas/puente_local.mjs &   # puente de IA local
node pruebas/e2e_ra.cjs              # "Resumen: 96 bien · 0 con falla"
node --test pruebas/ra-core.test.cjs herramientas/hc/ra-hc.test.cjs
```

## Trampas
- **Las funciones de la app no son globales.** El script principal de cada app vive dentro de un IIFE: en `eval`, `APP_META`, `RAHC`, `calcRenal` y similares dan `undefined`. Solo son globales `window.RACore`/`RA_CORE_VERSION`, el DOM y `localStorage`. Para probar lógica interna, maneja el DOM (clic, llenado) o usa el autodiagnóstico de la app.
- **Service worker bloqueado a propósito** (`serviceWorkers: "block"`). Si no, una versión vieja guardada en caché taparía los cambios locales. Para probar el modo sin internet o el caché, usa `pruebas/e2e_ra.cjs`, que sí registra el SW.
- **Cada comando empieza con `localStorage` vacío** (contexto nuevo), y el driver solo escribe `ra_v1_theme` y `anest_theme`. Sin ficha activa, MG muestra «Px» y la historia clínica pide crear la ficha primero: `flow-hc` la crea.
- **Puerto:** 8131 (cámbialo con `--port`). Las pruebas del repo usan 8111, y los subagentes 8121, 8122 y 8123: no los reutilices en paralelo.
- **En PUENTE_JS de Windows** hay que usar la forma `file:///C:/…`. Con una ruta normal, `puente_local.mjs` no carga el Worker.
- **Diálogos nativos:** el driver los cierra y los cuenta como error, porque el proyecto prohíbe `alert`/`confirm`.

## Problemas conocidos
- **«No encuentro Playwright»:** instálalo en `~/ra-tools` (ver Requisitos) o exporta `RA_TOOLS=<carpeta que contiene node_modules>`.
- **`eval` falla con `ReferenceError: APP_META is not defined`:** ver la primera trampa. Lee los datos del DOM o de `localStorage`.
