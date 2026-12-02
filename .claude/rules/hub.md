---
paths:
  - "index.html"
  - "sw.js"
  - "404.html"
---

# Al tocar el Hub (raíz)

- Las especialidades viven en el arreglo `SPECIALTIES` (id, name, short, version, status `live`/`soon`, group, href, icon, tags, desc; `external: true` si todavía se abre en otra dirección).
- Los contadores «Especialidades activas» y «Activas (N)» se calculan solos al iniciar; deja el número estático igual al real.
- El Hub escribe el perfil del médico, el tema y el puente en `ra_v1_*` y también en `tyo_*` (para TyO).
- Su respaldo cifrado incluye todo `ra_v1_*` y `tyo_*` (sin tokens) y mapea las claves v1.0 por app (`bkTarget`).
- `404.html` redirige a `/` (ruta absoluta; con `./` hace un ciclo).
- `sw.js` del Hub ignora `/apps/` y solo borra cachés `resident-assist-hub-*`.
