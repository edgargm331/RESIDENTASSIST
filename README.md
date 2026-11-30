# Resident Assist (`residentassist.app`) — Versión Preliminar v0.1

Plataforma clínica progresiva (PWA) offline-first para residentes y médicos en México. Esta versión preliminar integra las **4 especialidades ya desarrolladas** bajo un mismo dominio (`residentassist.app`) compartiendo almacenamiento local (`ra_v1_*`), perfil médico, configuración del Puente IA y estética Base44.

## Estructura del repositorio
```text
├── CNAME              # Dominio personalizado: residentassist.app
├── .nojekyll          # Permite servir archivos estáticos sin procesamiento Jekyll
├── index.html         # Hub principal de Resident Assist (selector, búsqueda global y ajustes compartidos)
├── manifest.json      # Manifiesto PWA instalable
├── sw.js              # Service Worker Offline-First del Hub
├── icon.svg           # Ícono oficial de Resident Assist
├── 404.html           # Redirección limpia a la raíz
├── worker.js          # Puente único de Cloudflare Workers (multipack IA)
└── apps/
    ├── tyo/           # Traumatología y Ortopedia (TyO Assist v62)
    ├── mg/            # Medicina General (MG Assist v1.0)
    ├── cx/            # Cirugía General (Cx Assist v1.0)
    └── gyo/           # Ginecología y Obstetricia (GyO Assist v1.0)
```

## Cómo publicarlo en GitHub Pages con `residentassist.app`

### Paso 1 — Subir a GitHub
1. Crea un repositorio nuevo en GitHub (por ejemplo `resident-assist`).
2. Descomprime este ZIP y sube todo el contenido a la rama `main` (asegúrate de que `index.html`, `CNAME` y la carpeta `apps/` queden en la raíz del repositorio).

### Paso 2 — Activar GitHub Pages
1. En tu repositorio ve a **Settings → Pages**.
2. En **Build and deployment → Source**, elige **Deploy from a branch** → rama `main` → carpeta `/ (root)` → **Save**.
3. GitHub leerá automáticamente el archivo `CNAME` con `residentassist.app`.

### Paso 3 — Configurar DNS donde compraste `residentassist.app`
Agrega estos registros DNS en tu registrador (Namecheap, Cloudflare, GoDaddy, Porkbun, etc.):

| Tipo | Host / Nombre | Valor |
|---|---|---|
| `A` | `@` | `185.199.108.153` |
| `A` | `@` | `185.199.109.153` |
| `A` | `@` | `185.199.110.153` |
| `A` | `@` | `185.199.111.153` |
| `CNAME` | `www` | `edgargm331.github.io` *(tu usuario de GitHub)* |

Cuando el DNS propague (5–30 min), regresa a **Settings → Pages** y marca **Enforce HTTPS**.

> **Alternativa Cloudflare Pages:** Si prefieres Cloudflare Pages, conecta el mismo repositorio de GitHub sin comando de build (directorio raíz `.`) y vincula `residentassist.app` desde **Custom domains**.

## Cómo agregar la siguiente especialidad (MI, Pediatría, Urgencias, Anestesia...)
1. Coloca su carpeta en `apps/<slug>/` (por ejemplo `apps/mi/`).
2. En el `index.html` raíz, cambia `status: "soon"` a `status: "active"` y agrega `href: "./apps/mi/"` dentro del arreglo `SPECIALTIES`.
