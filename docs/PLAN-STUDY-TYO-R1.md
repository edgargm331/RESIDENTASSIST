# Estado y Plan de Trabajo — Resident Study (TyO R1)

> **Propósito:** Punto de reanudación único para futuras sesiones. Al abrir un chat nuevo, basta indicar:
> *"Lee `docs/PLAN-STUDY-TYO-R1.md` y ejecuta la Fase X"*.
> **Objetivo acordado:** Terminar los **35 temas de TyO R1 (Bloques 1 a 7)** con interfaz simplificada, resúmenes amplios (~1,800–2,500 palabras), ilustraciones Nano Banana 3 y videoclases didácticas con voz natural (`es-MX-DaliaNeural`), y **detenerse al completar R1 para revisión del usuario** antes de pasar a R2.

---

## 1. Dónde nos quedamos (Estado exacto al 2026-12-15)

### A. Publicado en producción (v1.19)
- **Interfaz v1.19** desplegada en Vercel y Cloudflare (`https://residentassist.app/apps/study/`): abre directo en Biblioteca, búsqueda por apartado, «Continuar» recupera sección, lector sin marcos con `Índice` y `Aa` fijos.
- **20 de 35 temas de TyO R1 publicados** (`apps/study/galeria/tyo-r1-b1.json` a `b4.json`, ~1,400–1,700 palabras por tema, 20 MP4 + VTT en `apps/study/galeria/` con voz anterior y diagramas SVG/PNG previos).

### B. Avanzado y respaldado localmente (SIN commit ni despliegue aún)
1. **Mejoras de interfaz v1.20 ya aplicadas en working tree** (sin commit):
   - Parche reproducible: `herramientas/parches/patch_study_v1.20.py`
   - Archivos modificados en `apps/study/`: `index.html`, `lectura.css`, `selftest.js` (prueba 66), `sw.js`, y `galeria/ao-yesos-material.png` optimizado (2.9 MB → 175 KB).
   - Incluye: chips rápidos en Biblioteca (`#chips-rapidos`), control de velocidad y capítulos de 1 toque en videoclase, mejor jerarquía visual en lectura (tablas rápidas, banderas rojas, perlas). Sintaxis JS verificada (`node --check` OK).
2. **Nuevo motor de voz natural listo y respaldado**:
   - Archivo: `herramientas/study/motor_voz.py` (copiado desde `%TEMP%\ra-pdf_tools`).
   - Usa **`es-MX-DaliaNeural` (`edge-tts`)** con respaldo local offline **`Kokoro ef_dora`**, diccionario fonético médico (`_PRON`), ritmo diferenciado por escena (`apertura`, `pregunta`, `caso`, `cierre`), concurrencia de 6 workers y caché SHA-256 en `%TEMP%\ra-pdf_tools\voces\narraciones_v4\`.
3. **Pipeline de generación respaldado fuera de `%TEMP%`**:
   - Copiados a `herramientas/study/pipeline/`: `voz.py`, `voz_v3.py`, `clase.py`, `clase3.py`, `lesson-build.py`, `publicar-study.py`, `manual.py`, `atlas_art.py`, `cuaderno.py`, `cuaderno-b3.py`, `cuaderno-b4.py`, `build.py`.
4. **Primer borrador ampliado de B1 (`bases-consolidacion`) respaldado**:
   - `C:\Users\52445\Downloads\Resident-Study-TyO-R1\respaldo-sesion\tyo-r1-b1-ampliado.json` (148 KB; `bases-consolidacion` ampliado a ~2,905 palabras totales en JSON / ~1,919 palabras de cuerpo).
   - `C:\Users\52445\Downloads\Resident-Study-TyO-R1\respaldo-sesion\bases-consolidacion-draft.mp4` (16.6 MB, 137 láminas) + `.vtt`.
5. **Ilustraciones Nano Banana 3 iniciadas (Bloque 1)**:
   - Guardadas en `C:\Users\52445\Downloads\Resident-Study-TyO-R1\fuentes-nb3\`:
     - `b1-grid1.jpg` (618 KB)
     - `b1-grid2.jpg` (558 KB)
     - `b1-grid3.jpg` (546 KB)
   - Pendiente: recortar paneles con Python, renombrar/optimizar WebP/PNG (<180 KB c/u) e integrarlos en `tyo-r1-b1.json` y diapositivas.

> **Nota de Git:** Existen cambios en el mismo repo pertenecientes a otros módulos (`apps/mg`, `apps/receta`, `docs/TRASPASO.md`, etc.). Al hacer commits de Study, usar siempre `git add` selectivo únicamente sobre `apps/study`, `herramientas/study`, `herramientas/parches/patch_study_*` y `docs/PLAN-STUDY-TYO-R1.md`.

---

## 2. Inventario de los 35 temas de TyO R1

| Bloque | Título | Temas (5 c/u) | Estado actual |
|---|---|---|---|
| **B1** | Ciencias Básicas y Biomecánica | `bases-consolidacion`, `bases-miembro-superior`, `bases-miembro-inferior`, `bases-tejidos`, `bases-biomecanica` | Publicado v1.17 (corto + voz vieja). `bases-consolidacion` ya ampliado en borrador + 3 grids NB3 listos. |
| **B2** | Semiología, Imagenología y Evaluación | `evaluacion-historia-ortopedica`, `evaluacion-exploracion-regional`, `evaluacion-radiologia-fracturas`, `evaluacion-imagen-musculoesqueletica`, `evaluacion-valoracion-preoperatoria` | Publicado v1.18 (corto + voz vieja). Tiene 6 estudios clínicos reales con licencia. |
| **B3** | Principios AO y Manejo Conservador | `ao-principios`, `ao-implantes`, `ao-fijacion-externa`, `ao-yesos-ferulas`, `ao-traccion` | Publicado (solo `ao-yesos-ferulas` está largo ~2,470w; falta ampliar otros 4 + NB3 + voz v4). |
| **B4** | Urgencias Traumáticas (R1) | `trauma-politrauma`, `trauma-expuestas`, `trauma-compartimental`, `trauma-luxaciones`, `trauma-embolia-vascular` | Publicado v1.16 (corto + voz vieja). Falta ampliar + NB3 + voz v4. |
| **B5** | Trauma Básico de Extremidad Superior | Clavícula/AC-EC, Húmero proximal/diáfisis, Codo/antebrazo (Monteggia/Galeazzi), Radio distal, Mano/muñeca (escafoides) | **Pendiente de crear** (0/5 en `galeria/`). |
| **B6** | Trauma Básico de Extremidad Inferior | Cadera adulto mayor, Diáfisis femoral/rótula, Diáfisis tibia/peroné, Tobillo (Weber/Lauge-Hansen/Ottawa), Pie (calcáneo/astrágalo/Lisfranc/Jones) | **Pendiente de crear** (0/5 en `galeria/`). |
| **B7** | Infecciones, Procedimientos R1 y Normativa | Artritis séptica/osteomielitis, Tejidos blandos/mano (Kanavel), Procedimientos R1, Asepsia/torniquete/OMS, Bioética/NOM-004/MBE | **Pendiente de crear** (0/5 en `galeria/`). |

---

## 3. Plan de Trabajo por Fases (1 chat nuevo por fase)

### Fase 0 — Cerrar y publicar UI v1.20 (15 min, 1 chat corto)
1. Revisar/ajustar simplificación de UI de `apps/study` (menos cajas/botones, búsqueda inmediata, lectura limpia tipo libro médico).
2. Ejecutar las 66 pruebas (`selftest.js`) en un solo paso.
3. Commit selectivo de `apps/study` + `herramientas/study/` y deploy a Vercel/Cloudflare.
4. Dejar listo un script único `herramientas/study/build_bloque.py` que reciba un bloque (`b1`..`b7`) y ejecute: validación de esquema/palabras → recorte/optimización de grids NB3 → audio `motor_voz.py` (`es-MX-DaliaNeural`) → video MP4/VTT → cuaderno PDF + Anki + ZIP.

### Fase 1 — Piloto definitivo de calidad: Bloque 1 (B1)
1. Recortar `b1-grid1..3.jpg` en láminas limpias (<180 KB) y verificar que no haya artefactos anatómicos ni texto corrupto.
2. Ampliar los 4 temas restantes de B1 (`miembro-superior`, `miembro-inferior`, `tejidos`, `biomecanica`) al estándar de `bases-consolidacion` (resumen profundo de 1,800–2,400 palabras reales, tablas comparativas, banderas rojas, casos clínicos con razonamiento paso a paso y guion oral didáctico separado del texto escrito).
3. Generar las 5 videoclases de B1 con `motor_voz.py` (`es-MX-DaliaNeural`) + láminas NB3.
4. **Mini-check opcional con el usuario** sobre 1 tema de B1 (audio + resumen + lámina NB3) para confirmar que el estándar cumple al 100% antes de replicar en B2–B7.

### Fase 2 — Crear Bloques nuevos B5, B6 y B7 (1 chat por bloque)
- **Chat Fase 2A → Bloque 5 (Extremidad Superior, 5 temas):** Redactar JSON completo desde cero ya en formato amplio + 3 grids NB3 (12–18 láminas) + correr `build_bloque.py b5` + publicar.
- **Chat Fase 2B → Bloque 6 (Extremidad Inferior, 5 temas):** Mismo flujo batch + publicar.
- **Chat Fase 2C → Bloque 7 (Infecciones, Procedimientos y Normativa, 5 temas):** Mismo flujo batch + publicar.
*(Al cerrar Fase 2, los 35/35 temas de R1 ya existen en la app).*

### Fase 3 — Actualizar Bloques B2, B3 y B4 al nuevo estándar (1 chat por bloque)
- **Chat Fase 3A → Bloque 2:** Ampliar resúmenes de los 5 temas, conservar las 6 imágenes clínicas reales con créditos, complementar con 2–3 grids NB3, regenerar audio con `es-MX-DaliaNeural` y publicar.
- **Chat Fase 3B → Bloque 3:** Ampliar los 4 temas cortos (`ao-principios`, `ao-implantes`, `ao-fijacion-externa`, `ao-traccion`), generar 2–3 grids NB3, regenerar audio v4 y publicar.
- **Chat Fase 3C → Bloque 4:** Ampliar los 5 temas de urgencias, generar 2–3 grids NB3, regenerar audio v4 y publicar.

### Fase 4 — Cierre R1 y Pausa para Revisión
1. Ejecutar validación integral de los 35 temas de R1 (duraciones, VTT, pesos, `selftest.js`, offline SW, cuadernos PDF y Anki).
2. Entregar resumen final de R1 al usuario y **detener producción** hasta recibir feedback (no iniciar R2 todavía).

---

## 4. Protocolo de Eficiencia de Tokens (Ahorro estimado: 65–80%)

### Por qué se agotaba la cuota de 5 h tan rápido
1. **Efecto bola de nieve del historial:** En un chat de >50–100 turnos, cada mensaje reenvía el contexto acumulado completo. Trabajar varios bloques en el mismo chat multiplica el costo por 5×–10×.
2. **Lectura de archivos grandes al contexto:** Leer `tyo-r1-b*.json` (~140 KB ≈ 45k tokens) o `index.html` entero cuesta una fracción enorme de la cuota cada vez que se abre.
3. **Imágenes de 1 en 1 y verificaciones visuales repetidas:** Pedir ilustraciones individuales o abrir capturas de pantalla en múltiples rondas quema tokens de visión e imagen rápidamente.
4. **Logs verbosos y micro-comandos:** Comandos que imprimen cientos de líneas (`Get-ChildItem -Recurse`, diffs largos, logs de FFmpeg/Edge-TTS) inflan la ventana de contexto sin aportar decisiones.

### Reglas estrictas para las siguientes sesiones (sin bajar calidad ni razonamiento)
1. **1 fase/bloque = 1 chat nuevo.** Al terminar cada bloque, actualizar la tabla de estado en este archivo (`docs/PLAN-STUDY-TYO-R1.md`) y abrir un hilo limpio para el siguiente bloque.
2. **Nunca leer JSONs de >15 KB ni HTML monolíticos con `read_file`.** Inspeccionar estructura, conteos o fragmentos puntuales con Python en 1 línea (`@' ... '@ | python -`), y escribir contenido mediante generadores Python limpios (`herramientas/study/gen_b5.py`, etc.).
3. **Nano Banana 3 siempre en grids 2×2 o 3×2.** Generar 3 grids por bloque (= 12 a 18 ilustraciones coherentes en solo 3 llamadas) con fondos limpios y sin texto incrustado complejo (los rótulos nítidos en español los añade Python/SVG encima si hacen falta, evitando regeneraciones por faltas de ortografía en la IA de imagen).
4. **Pipeline local sin supervisión paso a paso.** Una vez escritos los 5 temas del bloque, un solo comando (`python herramientas/study/build_bloque.py b5`) hace todo: recorte de imágenes, TTS con caché SHA-256, ensamblaje FFmpeg, VTT, PDF, Anki y validación automática. **Costo en tokens de todo el render: ~0.**
5. **Salida mínima en terminal.** Redirigir logs largos a archivo y mostrar solo 5–10 líneas de resumen (`OK/FAIL`, duración, tamaño en KB).
6. **Una sola verificación visual/browser al cierre de UI o por bloque.** Usar `selftest.js` + assertions en Python para validar el 95% de errores automáticamente antes de mirar capturas.
7. **Razonamiento concentrado donde importa.** Gastar tokens en la calidad clínica, pedagógica, casos con trampas reales de guardia y claridad de explicaciones — no en buscar archivos, depurar rutas ni repetir trabajo mecánico.
