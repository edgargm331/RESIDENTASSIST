# Resident Study · Esquema del contenido (v1.1 retrocompatible)

Cada especialidad vive en `contenido/<id>/`:
- `temario.json`: unidades y lista de temas.
- `<slug>.json`: un archivo por tema.

El índice global vive en `contenido/modulos.json`.

El motor (`apps/study/index.html`) y los validadores (`apps/study/scripts/validate-study.mjs` y `herramientas/study/validar_tema.py`) validan este esquema. Todo el texto va en **español de México**, es **original** (nunca copiado de libros, artículos ni bancos de preguntas) y sigue las reglas clínicas de `CLAUDE.md`. El contrato `esquema: 1` es **100 % retrocompatible**: los temas v1 existentes siguen siendo válidos sin cambios, y los campos v1.1 son opcionales.

## modulos.json

```json
{
  "esquema": 1,
  "modulos": [
    {
      "id": "tyo",
      "nombre": "Traumatología y Ortopedia",
      "corto": "TyO",
      "estado": "live",
      "nivel": 1,
      "app": "../tyo/"
    }
  ]
}
```

Contiene **15 especialidades activas (`"estado": "live"`):**
- **8 troncales (`"nivel": 1`):** `tyo` (TyO), `mi` (MI), `cx` (Cx), `gyo` (GyO), `pedi` (Pedi), `urg` (Urg), `anest` (Anest), `mg` (MG).
- **7 de segundo nivel (`"nivel": 2`):** `psiq` (Psiq), `geri` (Geri), `uci` (UCI), `oftalmo` (Oftalmo), `orl` (ORL), `derma` (Derma), `radio` (Radio).
- Cada módulo enlaza a su app hermana mediante `"app": "../<id>/"`.

## temario.json

```json
{
  "esquema": 1,
  "id": "tyo",
  "nombre": "Traumatología y Ortopedia",
  "version": "0.2",
  "unidades": [
    { "id": "u1", "titulo": "Trauma del adulto", "anios": "R1–R2", "temas": ["fractura-cadera"] }
  ]
}
```

## <slug>.json (v1 + campos opcionales v1.1)

```json
{
  "esquema": 1,
  "slug": "fractura-cadera",
  "titulo": "Fractura de cadera del adulto mayor",
  "anio": "R1",
  "minutos": 25,
  "estado": "borrador",
  "aprobado": null,
  "guias": [
    { "nombre": "Nombre exacto de la guía u organismo", "anio": 2021 }
  ],
  "resumen": {
    "intro": "Párrafo de 2–4 líneas.",
    "secciones": [
      { "titulo": "Diagnóstico", "puntos": ["Punto breve.", "Otro punto."] }
    ],
    "tabla_rapida": {
      "titulo": "Resumen operativo",
      "columnas": ["Escenario", "Conducta", "Meta / dosis"],
      "filas": [["Ejemplo", "Manejo inicial", "Dosis con máximo"]]
    },
    "perlas": ["Dato clave para la guardia o el examen."],
    "banderas_rojas": ["Dato de alarma que exige escalar o derivar de inmediato."]
  },
  "novedades": [
    { "anio": 2023, "texto": "Qué cambió y en qué guía." }
  ],
  "enlaces_assist": [
    { "etiqueta": "Abrir app de guardia", "href": "../tyo/" }
  ],
  "tarjetas": [
    { "id": "t1", "f": "Pregunta corta (frente)", "r": "Respuesta concisa (reverso)" }
  ],
  "preguntas": [
    {
      "id": "p1",
      "caso": "Viñeta clínica de 2–5 líneas, sin nombres ni datos que identifiquen.",
      "pregunta": "¿Cuál es la conducta más adecuada?",
      "opciones": [
        { "t": "Opción A", "ok": false, "e": "Por qué no." },
        { "t": "Opción B", "ok": true,  "e": "Por qué sí." },
        { "t": "Opción C", "ok": false, "e": "Por qué no." },
        { "t": "Opción D", "ok": false, "e": "Por qué no." }
      ]
    }
  ],
  "caso": {
    "titulo": "Título del caso",
    "inicio": "n1",
    "nodos": {
      "n1": {
        "texto": "Escena.",
        "opciones": [
          { "t": "Decisión", "ir": "n2", "ok": true, "fb": "Retroalimentación." },
          { "t": "Conducta peligrosa", "ir": "fin_mal", "ok": false, "error_critico": true, "fb": "Por qué pone en riesgo al paciente." }
        ]
      },
      "fin": { "texto": "Desenlace y enseñanza.", "fin": true }
    }
  }
}
```

### Campos opcionales v1.1 en `<slug>.json`
1. `resumen.tabla_rapida`: objeto `{ "titulo": string, "columnas": [col1, col2, ...], "filas": [[celda1, celda2, ...], ...] }`. Mínimo 2 columnas y 1 fila; cada fila debe tener la misma longitud que `columnas`.
2. `resumen.banderas_rojas`: arreglo de cadenas no vacías (`>= 1`, recomendado `>= 2` en temas nuevos) con signos de alarma clínica.
3. `enlaces_assist`: arreglo de objetos `{ "etiqueta": string, "href": string }`. **Seguridad obligatoria:** solo se permiten rutas relativas internas que empiecen con `"../"` o `"./"` y cumplan `/^(?:\.\.\/|\.\/)[a-z0-9_/?=&-]+$/i` (por ejemplo `"../mi/"`). Quedan estrictamente prohibidos `http:`, `https:`, `javascript:`, `data:` y `//`.
4. `caso.nodos.<id>.opciones[].error_critico`: booleano opcional (`true`) que marca errores críticos de seguridad clínica para resaltarlos en la retroalimentación del caso.

## Reglas clínicas, de seguridad e integridad
- `estado`: `"borrador"` al escribirse; `"en_revision"` cuando el auditor clínico ya lo revisó y espera al médico; `"aprobado"` y `aprobado: "AAAA-MM-DD"` solo cuando el médico lo aprueba por escrito (fila en `docs/DECISIONES-MEDICO.md`). En `"borrador"` y `"en_revision"`, `aprobado` debe ser `null`. (Estado «en revisión» desde Study v0.5.)
- `slug`: coincide exactamente con el nombre del archivo `<slug>.json`.
- `anio`: `"R1"`, `"R2"`, `"R3"` o `"R4"`.
- `guias`: al menos una (recomendado `>= 2` en temas nuevos), con `nombre` y `anio` entero de 4 dígitos (`1900–2100`) o el texto exacto `"POR PRECISAR"` (nunca `null` ni cadena numérica). No inventes claves de GPC.
- **Dominio prohibido:** nunca cites ni enlaces `cenetec-difusion.com`.
- **Dosis:** siempre con dosis máxima y ajuste renal o pediátrico cuando aplique. Lo no verificado lleva `"POR PRECISAR"`.
- `tarjetas`: 12–18, con `id` único `t1`..`tN`, `f` y `r`.
- `preguntas`: 8–12, con `id` único `p1`..`pN`, 4 opciones y **exactamente una** `ok: true`, todas con explicación `e`.
- `caso`: 4–8 nodos; todo `ir` apunta a un nodo existente; todos los nodos deben ser alcanzables desde `inicio` (BFS); al menos un nodo con `fin: true`; cada nodo sin `fin` tiene 2–3 opciones.
  - **Regla de rescate (decisión del autor, 5 dic 2026):** en un nodo al que solo se llega por un error (`ok: false`), **ninguna** opción lleva `ok: true`, ni siquiera la que corrige (`rescatesConAcierto == 0`); su `fb` explica que es lo indicado pero no cuenta como acierto.
- `novedades`: opcional (lista vacía `[]` si no hay cambios seguros; si tiene entradas, `anio` entero o `"POR PRECISAR"` y `texto`).
- **Nunca renombres un slug ni un id publicado** (`t#`, `p#`): el avance del médico se guarda en claves `ra_v1_study_*` como `<mod>:<slug>:<id>`. Lo nuevo va con id nuevo; lo retirado se borra sin reutilizar su id.
- **Privacidad (LFPDPPP):** cero nombres propios de pacientes, expedientes, CURP, NSS, RFC, teléfonos ni correos electrónicos, ni siquiera ficticios.
- **Publicar un cambio de contenido:** subir `CACHE_NAME` (con prefijo `study-v`) en `apps/study/sw.js` y agregar `./contenido/modulos.json`, cada `./contenido/<live>/temario.json` y cada `./contenido/<live>/<slug>.json` a `CORE_ASSETS`.

## Validación
- Validador completo (esquema v1/v1.1, BFS, rescates, PII, dominios prohibidos y Service Worker):
  ```powershell
  node apps/study/scripts/validate-study.mjs apps/study/contenido --strict --check-sw
  ```
- Validador Python por tema:
  ```powershell
  python herramientas/study/validar_tema.py apps/study/contenido/<esp>/<slug>.json
  ```
