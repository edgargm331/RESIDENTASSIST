# Resident Study · Esquema del contenido (v1)

Cada especialidad vive en `contenido/<id>/`:
- `temario.json`: unidades y lista de temas.
- `<slug>.json`: un archivo por tema.

El motor (`apps/study/index.html`) valida este esquema en su autodiagnóstico. Todo el texto va en **español de México**, es **original** (nunca copiado de libros, artículos ni bancos de preguntas) y sigue las reglas clínicas de `CLAUDE.md`.

## temario.json
```json
{
  "esquema": 1,
  "id": "tyo",
  "nombre": "Traumatología y Ortopedia",
  "version": "0.1",
  "unidades": [
    { "id": "u1", "titulo": "Trauma del adulto", "anios": "R1–R2", "temas": ["fractura-cadera"] }
  ]
}
```

## <slug>.json
```json
{
  "esquema": 1,
  "slug": "fractura-cadera",
  "titulo": "Fractura de cadera del adulto mayor",
  "anio": "R1",
  "minutos": 25,
  "estado": "borrador",
  "aprobado": null,
  "guias": [ { "nombre": "Nombre exacto de la guía u organismo", "anio": 2021 } ],
  "resumen": {
    "intro": "Párrafo de 2–4 líneas.",
    "secciones": [ { "titulo": "Diagnóstico", "puntos": ["Punto breve.", "Otro punto."] } ],
    "perlas": ["Dato clave para la guardia o el examen."]
  },
  "novedades": [ { "anio": 2023, "texto": "Qué cambió y en qué guía." } ],
  "tarjetas": [ { "id": "t1", "f": "Pregunta corta (frente)", "r": "Respuesta concisa (reverso)" } ],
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
      "n1": { "texto": "Escena.", "opciones": [ { "t": "Decisión", "ir": "n2", "ok": true, "fb": "Retroalimentación." } ] },
      "fin": { "texto": "Desenlace y enseñanza.", "fin": true }
    }
  }
}
```

## Reglas
- `estado`: `"borrador"` hasta que el médico apruebe por escrito; entonces `"aprobado"` y `aprobado: "AAAA-MM-DD"`.
- `guias`: al menos una, con nombre y año (número de 4 dígitos, o el texto exacto `"POR PRECISAR"` si no se verificó; nunca `null`). No inventes claves de GPC; si no estás seguro del código o del año, escribe el nombre y marca «POR PRECISAR».
- Dosis: siempre con máximo y ajuste renal o pediátrico cuando aplique. Lo no verificado lleva «POR PRECISAR».
- `tarjetas`: 12–18. `preguntas`: 8–12, cada una con 4 opciones y **exactamente una** `ok: true`, todas con explicación `e`.
- `caso`: en un nodo al que solo se llega por un error, **ninguna** opción lleva `ok: true`, ni siquiera la que corrige (decisión del autor, 5 dic 2026); su `fb` explica que es lo indicado pero no cuenta como acierto. 4–8 nodos; todo `ir` apunta a un nodo existente; al menos un nodo con `fin: true`; cada nodo sin `fin` tiene 2–3 opciones.
- `novedades`: opcional (lista vacía si no hay cambios seguros).
- Ids únicos dentro del tema (`t1…`, `p1…`).
- **Nunca renombres un slug ni un id publicado** (`t#`, `p#`): el avance del médico se guarda como `<mod>:<slug>:<id>`. Lo nuevo va con id nuevo; lo retirado se borra sin reutilizar su id.
- **Publicar un cambio de contenido:** subir `CACHE_NAME` en `apps/study/sw.js` (el SW sirve desde caché primero) y agregar cada archivo nuevo a `CORE_ASSETS`.
- Sin nombres, expedientes, CURP ni otros datos que identifiquen a un paciente, ni siquiera ficticios.
