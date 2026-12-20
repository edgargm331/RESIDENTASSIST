# Respaldos y recuperación ante desastres

> **Para qué sirve:** saber qué se pierde y qué no si algo falla, y cómo regresar a la normalidad.
> **Regla de oro:** los expedientes viven en el teléfono de cada médico, cifrados. Ningún servidor guarda texto clínico (cifrado de extremo a extremo), así que una falla de servidores **no** borra expedientes; perder el teléfono **sin respaldo** sí.
> Complementa `docs/GOBERNANZA-RELEASE.md` (§4 reversión de una versión).

---

## 1. Qué vive dónde

| Pieza | Dónde vive | Copia de seguridad que ya existe |
|---|---|---|
| Expedientes, notas, recetas, agenda local | Teléfono del médico (`localStorage` / IndexedDB), cifrado donde la app lo indica | **Respaldo cifrado** que genera el médico (AES-GCM 256, PBKDF2-SHA256 600,000). Sin respaldo no hay copia: es a propósito |
| Código del sitio y de las 21 apps | GitHub `edgargm331/RESIDENTASSIST` (público) | GitHub + copia en la PC del médico. Cloudflare guarda los despliegues anteriores |
| Sitio publicado `residentassist.app` | Cloudflare (publica `main` directo desde GitHub) | Despliegues anteriores en el panel de Cloudflare |
| Nube (Resident ID, sobres cifrados, agenda en línea, planes) | Worker `residentassist-cloud` + base D1 `residentassist-cloud-db` (Cloudflare); código en GitHub privado | **Time Travel de D1** (automático: 30 días en plan de pago, 7 en el gratuito) + versiones del Worker |
| Puente de IA | Worker `tyoassist-v29` (Cloudflare) + su repo | Versiones del Worker (`wrangler deployments list`) |
| Secretos (`SESSION_SIGNING_KEY`, Stripe, correo, tokens del puente) | Solo en Cloudflare (`wrangler secret put`) | No se respaldan: si se pierden, se **rotan** (§4.6) |
| Dominio `residentassist.app` | DNS en Cloudflare; registrador **POR PRECISAR** | Renovación automática **POR PRECISAR** |

---

## 2. Respaldo extra recomendado de la base de la nube

Time Travel ya guarda el historial, pero conviene tener además una copia fuera de Cloudflare **antes de cada despliegue de la nube** y una vez al mes.

```powershell
# Desde C:\Users\52445\residentassist-cloud
npx.cmd wrangler d1 export residentassist-cloud-db --remote --output=..\respaldos-nube\d1-AAAA-MM-DD.sql
```

- El archivo trae correos de cuentas y la agenda en línea (nombre o alias y contacto de pacientes): **datos personales**. Guárdalo fuera de cualquier repo y comprimido con contraseña (7-Zip, AES-256).
- No trae expedientes: el servidor solo guarda sobres cifrados que no puede leer.

---

## 3. Cómo restaurar

### 3.1 Base de la nube a un momento exacto (Time Travel)
```powershell
npx.cmd wrangler d1 time-travel info residentassist-cloud-db
npx.cmd wrangler d1 time-travel restore residentassist-cloud-db --timestamp=2026-12-19T18:00:00-06:00
```
Restaurar regresa **toda** la base a ese momento: lo que se escribió después se pierde. Antes de hacerlo, saca un `export` (§2) por si hay que recuperar algo puntual.

### 3.2 Base de la nube desde un `export`
```powershell
npx.cmd wrangler d1 create residentassist-cloud-db-restaurada
npx.cmd wrangler d1 execute residentassist-cloud-db-restaurada --remote --file=..\respaldos-nube\d1-AAAA-MM-DD.sql
# Cambiar database_id en wrangler.toml a la base restaurada y desplegar
npx.cmd wrangler deploy
```

### 3.3 Worker de la nube o del puente a la versión anterior
```powershell
npx.cmd wrangler deployments list
npx.cmd wrangler rollback <id-de-versión>
```

### 3.4 Sitio publicado
- **Lo más rápido:** en el panel de Cloudflare, Workers y Pages → proyecto del sitio → Despliegues → «Revertir a este despliegue» en el último que funcionaba.
- **Lo definitivo:** `git revert` del commit que falló, con `CACHE_NAME` nuevo (`docs/GOBERNANZA-RELEASE.md` §4).

### 3.5 Teléfono nuevo
En cada app: Ajustes → respaldo cifrado → «Restaurar» con el archivo y la frase. Sin archivo de respaldo, los datos de ese teléfono no se pueden recuperar.

---

## 4. Escenarios

| # | Qué pasa | Qué se afecta | Qué hacer |
|---|---|---|---|
| 1 | Cloudflare rechaza un despliegue (archivo de más de 25 MiB o más de 20,000 archivos) | Nada visible: sigue el último despliegue bueno, pero `main` deja de publicarse | `node herramientas/limites_publicacion.cjs` lo avisa antes; la prueba automática de GitHub también. Achicar o sacar el archivo y volver a subir |
| 2 | Cloudflare caído | Las apps ya instaladas **siguen funcionando sin internet**; la nube, la agenda en línea y la IA no | Esperar. No se pierden datos clínicos |
| 3 | GitHub caído o cuenta bloqueada | Nada: Cloudflare sigue sirviendo el último despliegue | Publicar desde la copia de la PC con `wrangler` mientras se resuelve |
| 4 | Se borra o daña la base D1 | Cuentas, agenda en línea, sobres de sincronización (los teléfonos conservan su copia local) | Time Travel (§3.1) o último `export` (§3.2) |
| 5 | Teléfono perdido o robado | Los datos de ese teléfono (cifrados con PIN o frase) | Restaurar el respaldo cifrado en otro teléfono (§3.5). Recomendar respaldo semanal |
| 6 | Se filtra un secreto | Según el secreto | Rotarlo: `wrangler secret put <NOMBRE>`. Rotar `SESSION_SIGNING_KEY` cierra todas las sesiones; las llaves de Stripe se rotan en su panel |
| 7 | Vence el dominio | Todo el sitio deja de abrir con su nombre | Renovar de inmediato; dejar renovación automática y aviso al correo del médico |
| 8 | Se pierde la PC del médico | Nada publicado | El código está en GitHub y los secretos en Cloudflare; reinstalar herramientas (`~/.ra-tools`) |

**Objetivos:** sitio de vuelta en 1 hora (reversión), sin perder código. Nube de vuelta en 4 horas, perdiendo como máximo 1 minuto de datos (Time Travel). Expedientes: tan recientes como el último respaldo del médico.

---

## 5. Simulacro (cada 6 meses y antes de abrir la nube al público)

1. Sacar un `export` de la base (§2).
2. Restaurarlo en una base de prueba (`wrangler d1 create residentassist-simulacro` + `execute --file`) y comparar conteos: `SELECT COUNT(*) FROM users;` y lo mismo con `public_bookings` y `sync_records`.
3. Borrar la base de prueba (`wrangler d1 delete residentassist-simulacro`).
4. En el panel de Cloudflare, revisar que se ve la lista de despliegues anteriores del sitio y que «Revertir» está disponible.
5. Restaurar un respaldo cifrado de una app en otro navegador y abrir un paciente de prueba.
6. Anotar fecha, resultado y tiempo en `docs/TRASPASO.md`.
