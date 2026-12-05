# ENARM Assist v1.0 — notas técnicas

App nueva en `apps/enarm/` (5 dic 2026). Sin frameworks, sin CDN, offline desde la primera visita. Enlazada en el Hub v0.16 (5 dic 2026).

## Archivos
| Archivo | Qué es |
|---|---|
| `index.html` | App completa (CSS Base44 + JS vanilla en IIFE). `ENARM_CFG` = id, versión, `cacheName`, prefijo, número de pruebas. |
| `enarm-schema-1.0.js` | Esquema `enarm-schema v1.0` (UMD): lo usan la app (`window.ENARMSchema`) y el validador CLI. Versionado: un cambio incompatible es archivo nuevo. |
| `scripts/validate-enarm.mjs` | `node apps/enarm/scripts/validate-enarm.mjs [carpeta] [--check-sw] [--strict]` (Node 18+, cero dependencias). |
| `data/manifest-index.json` | Lista de bancos que carga la app y precachea `sw.js`. |
| `data/{mi,pedi,gyo,cx}-alto-rendimiento.json`, `data/ingles-medico.json` | 24 casos seriados, 80 reactivos (12 en inglés). Estado `borrador`. |
| `data/srs-perlas-mx.json` | 66 perlas en 6 mazos (NOMs, vacunación, candados, umbrales, tríadas, inglés). Estado `borrador`. |
| `sw.js` | `CACHE_NAME = "enarm-v1.0"`, precaché atómico, limpieza solo de `enarm-*`. |

## Datos en el teléfono
Solo `ra_v1_enarm_*` (regla del repo; el encargo original decía `ra_enarm_v1_*`). Lee `ra_v1_theme` (compartido).
`perfil`, `resp` (intentos por reactivo), `diario`, `srs`, `misperlas`, `sims` (últimos 30), `sim_activo` (simulacro en pausa), `sim_ultimo` (para revisión).
Respaldo: formato `ra-enarm-backup-v1`, AAD `enarm-assist-v1`, AES-GCM 256 + PBKDF2-SHA256 600,000 (RACore 1.1), solo claves `ra_v1_enarm_*`. El respaldo del Hub ya lo incluye (copia todo `ra_v1_*`).

## Esquema del banco (resumen)
Banco: `schema_version "1.0"`, `modulo`, `titulo`, `autor_responsable`, `estado` (`borrador|aprobado`; aprobado exige fecha en `aprobado`), `casos_seriados[]`.
Caso: `id enarm_<modulo>_c001`, `troncal` (mi|pedi|gyo|cx), `subtema`, `idioma` (es|en), `enarm_alto_rendimiento`, `gpc_ref`, `nom_ref` (texto, puede ir vacío), `enlace_assist` (`/apps/<id>/` o vacío), `etiquetas` opcional (`urgencias|gpc_nom|salud_publica`), `vineta` (≥ 80 caracteres, sin CURP/NSS/correo/teléfono), `reactivos` 2–4.
Reactivo: `id <caso>_rN`, `enfoque`, `pregunta`, `opciones` (4 únicas), `correcta` 0–3, `explicacion`, `descarte_distractores` (3, en el orden de las opciones incorrectas).

## Motor
- **Simulacro:** 280/140/50 reactivos o especiales (inglés, GPC/NOM, urgencias). Reparto: 13 % inglés y el resto 37/22/22/19 por residuo mayor; si una troncal no alcanza, se rellena con casos no usados. Los casos seriados quedan juntos y en orden. Si el banco es menor que N, usa lo disponible al mismo ritmo (~64 s por reactivo). Completo y medio: 2 bloques con descanso (reloj detenido).
- **Reloj:** solo corre con la app visible (tope de 2 s por tick); se guarda cada 5 s, al ocultar la app y al cerrarla. Al recargar, el simulacro aparece «en pausa».
- **Puntaje:** % de aciertos 0–100 con un decimal; sin respuesta = incorrecta. Desglose MI/Pedi/GyO/Cx/Inglés (inglés es grupo propio). Fatiga: aciertos por cuartil de posición.
- **SRS:** SM-2 idéntico a Resident Study; 15 perlas nuevas por día.
- **Semáforo:** rojo < 60 %, ámbar 60–74 %, verde ≥ 75 %. Punto débil: subtema con menor acierto y ≥ 3 intentos.

## Pruebas
- Autodiagnóstico 49/49 en oscuro y claro (`node .claude/skills/run-residentassist/driver.cjs selftest enarm [--theme light]`).
- Flujo a 390 px (meta, bloque rápido, mini-simulacro con recarga/pausa/mapa/calificación/revisión, SRS, diagnóstico): verde en ambos temas.
- `validate-enarm.mjs --check-sw`: esquema válido.
- `pruebas/e2e_ra.cjs` ya incluye ENARM (tarjeta en el Hub, autodiagnóstico 49/49 + integridad, caché `enarm-v1.0`, sin red y solo `ra_v1_enarm_*`). **Pendiente:** correrla con el puente local; en la sesión de Claude no se permitió levantarlo.

## Auditoría clínica
Se aplicaron las correcciones del auditor con `herramientas/parches/patch_enarm_v1.0_auditoria.py` (CAD moderada con HCO3 12, zona discriminatoria de hCG, ATLS 11.ª, AAS en Kawasaki, ácido tranexámico, etc.). Decisiones pendientes del médico, marcadas «POR PRECISAR»: corte de potasio 3.3 (GPC/ADA 2009) vs 3.5 (consenso 2024), AAS 81 vs 150 mg, volumen del Plan B, edades CENSIA, códigos y años de GPC.

## En el Hub (v0.16)
Tarjeta en `SPECIALTIES` de `index.html` (raíz), aplicada con `herramientas/parches/patch_hub_v0.16_enarm.py`: `{ id: "enarm", name: "Preparación ENARM", appName: "ENARM Assist", version: "v1.0", status: "live", group: "spec", href: "./apps/enarm/", icon: "./apps/enarm/icon.svg", tags: ["Simulacros · Casos · SRS", "49 pruebas"], … }`; Hub v0.16 y `resident-assist-hub-v0.16` en su `sw.js`.
