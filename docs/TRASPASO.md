# RESUMEN DE TRASPASO — Resident Assist (2 dic 2026)

## Cómo arrancar la sesión nueva
1. Abrir Claude Code con el repo **edgargm331/residentassist** (y **edgargm331/tyoassist-v29** si se trabaja el puente).
2. Pegar `PROMPT-INICIAL.md` y cambiar la «Primera tarea».
3. Al abrir, Claude lee solo `CLAUDE.md`, las reglas de `.claude/rules/` y los 5 subagentes de `.claude/agents/`. Antes de proponer, lee `docs/Resident-Assist-plan.md` y este traspaso.

## Qué es
Apps de guardia offline-first (PWA, CSS/JS vanilla, sin CDN) para residentes en México, interfaz Base44. Autor y responsable clínico: Dr. Edgar Leonardo Garduño Martínez. Publicado en GitHub Pages desde `main` → https://residentassist.app (repo público; `.nojekyll` publica todo, incluido `CLAUDE.md` y `docs/`).

## Estado publicado (main de residentassist, commit f471f38)
| App | Versión | Pruebas |
|---|---|---|
| Hub (raíz) | v0.3 | — |
| MG · GyO · MI · Pedi | v1.1 | 34 · 40 · 42 · 44 |
| **Cx** | **v1.2** (hoy) | **39** |
| Psiq | v1.2 | 41 |
| Urg | v1.2 | 49 |
| Geri · Anest | v1.1 | 41 · 46 |
| TyO (copia en apps/tyo) | v65 | 80 |
Autodiagnóstico 2 dic: **las 10 apps al 100 %** en oscuro y claro, sin errores JS.

## Lo que se hizo hoy
1. **Cx v1.2 (commit e51bca1):** decisión clínica del médico: la clase ATLS sale de la tabla de signos (FC 128, PAS 85, FR 32, confuso = **clase III**). El índice de choque ≥ 1.4 ya no sube a clase IV; ahora da un aviso de transfusión masiva (Mutschler, Crit Care 2013). +1 prueba (39). `CACHE_NAME cx-assist-v1.2`, tarjeta del Hub y README actualizados. Parche: `herramientas/parches/patch_cx_v12.py`.
2. **Kit de Claude Code instalado (commit f471f38):** `CLAUDE.md`, `.claude/agents` (explorador y probador = Haiku, programador = Sonnet, arquitecto y auditor-clinico = Opus), `.claude/rules`, `.claude/settings.json`, `docs/Resident-Assist-plan.md`, `pruebas/` (st_apps.cjs, e2e_ra.cjs, puente_local.mjs) y `herramientas/parches/`.
3. **Nueva regla del médico: commit y push a `main` siempre**, después de pruebas en verde y revisión del diff (ya escrita en `CLAUDE.md` y `settings.json`).
4. **Puente:** el v33 ya está en `main` de `tyoassist-v29` (commit ae09d06, VERSION "33": Geriatría, lee `note`/`context` de Urg, `imageMimeType`, indicación por acción). Pruebas: **93/93**. Punta a punta con el v33: **28/28**. **Falta que el médico confirme en Cloudflare → Workers → tyoassist-v29 → Deployments que está en Success.**
5. Quedó en GitHub la rama `cx-v1.2-atls` (ya está en main; se puede borrar).

## Pendientes (en orden)
1. ~~**Confirmar el despliegue del puente v33**~~ confirmado (3 dic 2026). Falta probar la IA en guardia.
2. **Anest v1.2:** encabezado y barra inferior iguales a las demás apps (íconos de línea en lugar de emojis, sin logo «An» + SOS distinto). Sin tocar datos ni contenido clínico.
3. **Decisión clínica de Cx:** el índice de choque ≥ 1.0 todavía sube a clase III y ≥ 0.9 a clase II. Solo se aprobó quitarlo de la clase IV.
4. ~~**Mudar TyO**~~ hecha (2 dic 2026): respaldo recuperado en `residentassist.app/apps/tyo/`, perfil/receta/rol/pacientes revisados por el médico, tarjeta del Hub en `./apps/tyo/`.
5. ~~**390 px del Hub**~~ y ~~**contrastes bajos del Hub (axe)**~~ hechas en Hub v0.5 (2 dic 2026).
6. **Ya venía así:** el chip de paciente de las apps v1.x no se actualiza al abrirlas (vive en cada app, no en el Hub).
6. Detalles menores: comentario con contador viejo («45 pruebas» en Anest); corregir cuando suba de versión. (El de Urg, «40 pruebas», ya se corrigió en v1.2.)
7. Opcional: puente v34 con Claude como proveedor, **solo con una clave propia creada en platform.claude.com** y guardada como secreto `ANTHROPIC_API_KEY` en Cloudflare.

## Reglas clave (detalle en CLAUDE.md)
- Datos: compartido `ra_v1_*` (theme, med_*, puente, rol, hist_ttl); clínico con prefijo propio por app; nunca borrar ni renombrar claves; respaldo AES-GCM 256 + PBKDF2 600,000.
- Contrato del puente intacto (TyO sin especialidad = idéntico al v31). Ningún dato que identifique al paciente viaja a la IA.
- Archivos del puente nunca en este repo; tokens solo como secretos de Cloudflare.
- No cambiar dosis ni criterios sin aprobación escrita del médico.
- Cambios por script con conteos (`rep(viejo, nuevo, veces)`); cada versión sube versión visible, `CACHE_NAME`, contador de pruebas, +1 prueba y tarjeta del Hub.
- Antes del commit: autodiagnóstico 100 % oscuro y claro, e2e en verde, 390 px.

## Cómo correr las pruebas
```bash
cd residentassist && python3 -m http.server 8111 &
node pruebas/st_apps.cjs "http://localhost:8111/apps/{id}/" mg cx gyo mi pedi psiq urg geri anest tyo ritmo
PUENTE_JS=../tyoassist-v29/index.js node pruebas/puente_local.mjs &
node pruebas/e2e_ra.cjs
cd ../tyoassist-v29 && node --test puente.test.js
```

## Aviso de seguridad
No configurar ningún `ANTHROPIC_BASE_URL` ni token de revendedores o servicios de terceros (tipo «Sub2API») en el repo ni en la sesión: mandarían el repo, las notas y los datos a un tercero (riesgo LFPDPPP) y van contra los términos de Anthropic. Lo seguro es un plan Pro o Max en claude.ai, o crédito de API propio en platform.claude.com.

## Ahorro de tokens
Opus solo coordina. Las búsquedas y pruebas van a Haiku y los parches a Sonnet. Usar `/clear` al cambiar de tema; `/model opusplan` es más barato.
