# MIR Assist v1.0 — notas técnicas (6 dic 2026)

Pedido del médico (6 dic 2026): «falta la app de MIR». Propuesta: `docs/PROPUESTA-MIR-USMLE-v0.1.md`.

## Qué es
App offline en `apps/mir/` para preparar el **examen MIR** (España). Deriva de ENARM Assist v1.4 (commit 6b4b9a9, con RA_FLOW 1.0 y Plan de estudio) por script: `herramientas/parches/patch_mir_v1.0.py` lee ENARM con `git show 6b4b9a9:…`, así que `apps/enarm/` no se toca. Enlaza `core/ra-ds-1.0.css` desde el inicio.

## Formato (Orden SND/854/2026; examen el 23 ene 2027)
- 200 preguntas + 10 de reserva, 4 opciones, 270 min en un solo bloque.
- Acierto +3, error −1, en blanco 0. Netas = aciertos − errores/3; puntos sobre 3 × n (600 en el completo). Sin respuesta = en blanco (en ENARM cuenta como error).
- En el completo, las preguntas 201–210 se califican aparte como reserva y no cuentan.
- «Dejar en blanco» quita la respuesta; «Duda» alimenta el análisis «¿Te convino arriesgar?» (netas ganadas o perdidas en las preguntas con duda).

## Modos
Completo (210 / 270 min), Medio (105 / 135 min), Mini (50 / 64 min), Solo mis errores y Preventiva y bioestadística. Con el banco actual se arman con lo disponible.

## Datos
- `MIR_CFG = { id:"mir", version:"1.0", cacheName:"mir-v1.0", prefix:"ra_v1_mir_", tests:70 }`; claves solo `ra_v1_mir_*`. Respaldo `ra-mir-backup-v1`, AAD `mir-assist-v1`, extensión `.ramir` (RACore 1.1, 600,000 iteraciones).
- Esquema `apps/mir/mir-schema-1.0.js` (`window.MIRSchema`): áreas `med, cx, pedi, gyo, psiq, prev`; 30 asignaturas; exactamente 4 opciones; 1–4 preguntas por caso; `imagen` opcional; detección de DNI, NIE, n.º de la Seguridad Social, historia clínica, teléfono español, correo y CURP; `puntuar()`.
- Validador: `node apps/mir/scripts/validate-mir.mjs --check-sw`.
- Banco (`build_mir_banco_v1.0.py` → `apps/mir/data/`): med 13, cx 4, pedi 4, gyo 4, psiq 2, prev 4 = 31 preguntas en 30 casos; 24 perlas en 6 mazos (guías, fichas técnicas CIMA, calendario CISNS, bioestadística, legislación, asociaciones). Letras correctas 8/8/8/7. Todo en **borrador**.
- Reparto por área `DIST` 45/15/10/10/5/15: **POR PRECISAR** (aproximado; ajustar con el análisis de convocatorias).

## Auditoría clínica (auditor-clinico, 6 dic 2026)
Aplicada al borrador antes de publicar: cribado colorrectal 50–74 (Orden SND/356/2026, crítico); litiasis de 7 mm y EAU 2026; ATLS 11.ª; NICE NG9 (umbral 90 %/92 %); Kawasaki AHA 2024 con AAS 30–50 mg/kg/día; ectópico con útero vacío; hemorragia posparto OMS/FIGO/ICM 2025 y guía multidisciplinar 2025; triple vírica 12 meses y 3–4 años (CISNS 2026); metamizol (AEMPS 04/2024); citas actualizadas (ESC 2025 pericardio, ESC 2026 IC, EULAR 2025, GOLD 2026/GesEPOC 2025, ERC 2025, ISTH 2025, SEGO/GEDE 2021, ESGE 2026).

## POR PRECISAR
- Número BOE de la Orden SND/356/2026 y si dice «inmunológica».
- Texto literal del ATLS 11.ª; si existe GAP SEGO de ectópico posterior a 2007; año de los protocolos AEP; tope adulto de AAS en Kawasaki; temporada de gripe 2026–2027; referencia primaria ESGE 2026.
- Pesos por área y asignatura; reparto 90/10 de la nota; número de preguntas con imagen.
- Cotejo manual contra cuadernillos oficiales para descartar parecidos.

## Pruebas
- Autodiagnóstico 70/70 (+ integridad = 71/71) en oscuro y claro.
- Flujo a 390 px (mini, dejar en blanco, duda, pausa y reanudar, resultado con netas y puntos, riesgo, por asignatura, solo `ra_v1_mir_*`): 9/9 por tema.
- `pruebas/e2e_ra.cjs`: 190/190 (Hub v0.19, 21 módulos, puente local).

## Siguiente
- v1.1: banco a 210 preguntas por lotes aprobados, imágenes propias y pesos por asignatura.
- Agregar «mir» al `APP_CATALOG` de `core/ra-ritmo-1.0.js` (hoy la sincronización con Ritmo funciona sin él).
- Versión de escritorio igual que ENARM/USMLE cuando la otra sesión la cierre.
