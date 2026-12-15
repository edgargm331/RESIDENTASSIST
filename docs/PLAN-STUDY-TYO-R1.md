# Estado y Plan de Trabajo — Resident Study (TyO R1)

> **Estado actual (2026-12-15):** **TyO R1 COMPLETADO AL 100 % (35/35 temas, Bloques B1–B7) en Resident Study v1.21.**
> En pausa para revisión del usuario antes de iniciar R2 (tal como se acordó).

---

## 1. Resumen de lo completado y publicado (v1.21)

- **Interfaz Resident Study v1.21:**
  - Biblioteca directa al abrir, búsqueda instantánea con ponderación mejorada por apartado (`biblioteca.js`), chips rápidos en móvil/tablet sin duplicar la barra lateral en escritorio (`lectura.css`), controles didácticos de videoclase (velocidad persistente `ra_v1_study_video_rate` y capítulos de 1 toque), mejor jerarquía visual en lectura y precaché atómico offline (`study-v1.21`, `455` activos / `91` huellas SHA-256 verificadas).
- **Motor de voz natural v4 (`es-MX-DaliaNeural`):**
  - [motor_voz.py](file:///C:/Users/52445/residentassist/herramientas/study/motor_voz.py) con diccionario fonético médico (`_PRON`), ritmo por escena, caché SHA-256 y respaldo offline Kokoro (`ef_dora`).
  - **35 de 35 videoclases** narradas con voz neuronal `es-MX-DaliaNeural` y guiones didácticos orales separados del texto escrito (cero voz sintética heredada en R1).
- **Ilustraciones médicas Nano Banana 3:**
  - **48 láminas originales estilo atlas quirúrgico** sobre fondo clínico oscuro `#0a1b24` (12 grids 2×2 en `C:\Users\52445\Downloads\Resident-Study-TyO-R1\fuentes-nb3\`), recortadas y optimizadas a PNG de 17–81 KB en `apps/study/galeria/`, integradas en todos los bloques junto con las 6 imágenes clínicas Wikimedia con licencia y créditos de B2.
- **Orquestación determinística local (0 tokens al renderizar):**
  - [build_bloque.py](file:///C:/Users/52445/residentassist/herramientas/study/build_bloque.py): validación estricta, recorte NB3, audio v4, video HD VFR (1280×720, audio filtrado), sincronización automática de `sw.js` y empaquetado PDF/Anki/ZIP.
  - [publish_study.py](file:///C:/Users/52445/residentassist/herramientas/study/publish_study.py): publicación selectiva en `main` sin mezclar cambios de otros módulos.

---

## 2. Inventario final de los 35 temas de TyO R1 (B1–B7)

| Bloque | Título | Temas | Palabras/tema | Video neuronal HD | Descargables (`Downloads/Resident-Study-TyO-R1`) |
|---|---|---|---|---|---|
| **B1** | Ciencias Básicas y Biomecánica | 5/5 | 2,244–2,346 | 18.2–20.2 min | `TyO-R1-B1-Ilustrado` (PDF, Anki, ZIP) |
| **B2** | Semiología, Imagenología y Evaluación | 5/5 | 1,802–1,941 | 15.5–17.6 min | `TyO-R1-B2-Ilustrado` (PDF, Anki, ZIP) |
| **B3** | Principios AO y Manejo Conservador | 5/5 | 1,880–2,113 | 15.8–16.5 min | `TyO-R1-B3-Ilustrado` (PDF, Anki, ZIP) |
| **B4** | Urgencias Traumáticas (Nivel R1) | 5/5 | 1,730–1,927 | 15.7–17.4 min | `TyO-R1-B4-Ilustrado` (PDF, Anki, ZIP) |
| **B5** | Trauma Básico de Extremidad Superior | 5/5 | 1,826–1,970 | 16.4–17.3 min | `TyO-R1-B5-Ilustrado` (PDF, Anki, ZIP) |
| **B6** | Trauma Básico de Extremidad Inferior | 5/5 | 1,760–1,840 | 15.4–16.8 min | `TyO-R1-B6-Ilustrado` (PDF, Anki, ZIP) |
| **B7** | Infecciones, Procedimientos R1 y Normativa | 5/5 | 1,733–1,854 | 16.0–17.7 min | `TyO-R1-B7-Ilustrado` (PDF, Anki, ZIP) |

- **Totales R1:** **35 temas** · **~9 h 50 min** de videoclases HD con subtítulos WebVTT · **420 tarjetas Anki** · **280 preguntas de caso clínico** · **35 casos interactivos** · **48 láminas Nano Banana 3** + diagramas técnicos y estudios clínicos.

---

## 3. Protocolo para siguientes fases (cuando el usuario apruebe R1 y decida seguir con R2–R4)

1. **Ajustes post-revisión de R1 (si aplica):** aplicar cualquier cambio de estilo, interfaz o contenido sobre R1 antes de iniciar R2.
2. **Reglas de eficiencia de tokens (ya validadas en esta corrida):**
   - 1 bloque = 1 script generador limpio (`herramientas/study/gen_r2_bX.py`) sin leer JSONs grandes en el chat.
   - Nano Banana 3 siempre en grids 2×2 (3 grids = 12 láminas por bloque, sin texto incrustado) y recorte local con `build_bloque.py --crop`.
   - Renderizado de audio, video VFR, `sw.js` y PDF/Anki/ZIP en un solo comando local batch (**0 tokens**).
   - Commit y push selectivo mediante `herramientas/study/publish_study.py`.
