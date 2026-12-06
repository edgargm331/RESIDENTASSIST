# USMLE Assist v1.0 — notas técnicas (6 dic 2026)

Aprobada por el médico con «USMLE primero» (propuesta: `docs/PROPUESTA-MIR-USMLE-v0.1.md`).

## Qué es
App offline en `apps/usmle/` para preparar el **USMLE Step 2 CK** con el formato oficial 2026 (usmle.org). Deriva de ENARM Assist v1.1 por script (`herramientas/parches/patch_usmle_v1.0.py`); `apps/enarm/` no se modifica.

## Formato del examen
- Bloques de 30 min, ≤ 20 preguntas cada uno; Step 2 CK completo: 16 bloques, ~316 preguntas, descanso mínimo 55 min + tutorial 5 min.
- Al cerrar un bloque queda bloqueado (no se puede regresar); el descanso es una bolsa compartida entre bloques y se marca «+» si se excede.
- 4 a 9 opciones (A–I). Aprobatorio de referencia: Step 2 CK 218 (desde jul 2025); la app muestra % de aciertos, no una puntuación escalada.

## Modos (`MODOS`, todos `step: "2ck"`)
| Modo | Preguntas | Bloques | Descanso |
|---|---|---|---|
| bloque | 20 | 1 | — |
| medio | 160 | 8 | 25 min |
| completo | 316 | 16 | 55 min |
| etica | ética y bioestadística | — | — |
| urg | urgencias | — | — |

Con el banco actual (40 preguntas) los simulacros se arman con lo que hay; `limitesBloques()` nunca parte un caso entre dos bloques.

## Datos
- `USMLE_CFG = { id:"usmle", version:"1.0", cacheName:"usmle-v1.0", prefix:"ra_v1_usmle_", tests:54 }`.
- Claves: solo `ra_v1_usmle_*` (más `ra_v1_theme` compartida). Respaldo cifrado `ra-usmle-backup-v1`, AAD `usmle-assist-v1`, AES-GCM 256 + PBKDF2 600,000 (RACore 1.1).
- Esquema: `apps/usmle/usmle-schema-1.0.js` (`window.USMLESchema`). Validador: `node apps/usmle/scripts/validate-usmle.mjs --check-sw`.
- Banco en `apps/usmle/data/` (inglés, `estado: borrador`): med 18 casos/20 preguntas, peds 7/8, obgyn 5/5, psych 4/4, surg 3/3; `perlas-us.json` 30 perlas en 6 mazos. Letras correctas 8/8/8/8/8.
- Campos con nombres de ENARM (`reactivos`, `vineta`, `pregunta`, `opciones`, `correcta`, `explicacion`, `descarte_distractores`, `subtema`) + nuevos `step`, `disciplina`, `sistema`, `alto_rendimiento`, `guia_ref`.
- Reparto por disciplina (puntos medios oficiales normalizados): medicina 50 %, pediatría 19 %, GyO 13 %, psiquiatría 10 %, cirugía 8 %.

## Pruebas
- Autodiagnóstico 54/54 (+ integridad = 55/55 en la E2E) en oscuro y claro; ENARM sigue 50/50.
- Flujo a 390 px (medio día con 2 bloques, candado, descanso, pausa y reanudar, resultado, diagnóstico): 15/15 por tema.
- `pruebas/e2e_ra.cjs`: 171/171 (Hub v0.17, 20 módulos).

## POR PRECISAR (banco)
- Esquema de VPH: CDC ene 2026 (dosis única) vs AAP.
- Nódulo tiroideo: guía ATA vigente.
- SSC 2026: lugar de la albúmina / cristaloides balanceados.
- Año de la guía ACR para intususcepción.
- Año de la ficha del litio.
- Boletines ACOG que pudieron ser reemplazados.

## Siguiente / Historial reciente
- **v1.4 (6 dic 2026):** Soporte completo para **USMLE Step 1** (selector `Step 1 · Pass/Fail` | `Step 2 CK` en Hoy, Simulacros, Practicar, Plan de estudio y Progreso; formato oficial may 2026: 14 bloques × 30 min, 280 preguntas, descanso 55 min; nuevo banco `data/step1.json` con 36 casos / 40 preguntas + 20 perlas nuevas en `data/perlas-us.json`, total 73 casos / 80 preguntas / 50 perlas; `usmle-v1.4`; **73 pruebas** + integridad).
- Pendiente: Step 3 Día 1 y ampliar bancos por lotes aprobados por el médico; MIR Assist como app aparte.
