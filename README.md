# Resident Assist (`residentassist.app`) — v0.3

Plataforma de apps de guardia offline-first para residentes y médicos en México. Una app por especialidad con la interfaz Base44, publicadas juntas en GitHub Pages bajo `residentassist.app`.

## Qué hay en este repo

```text
├── CNAME              residentassist.app
├── .nojekyll          GitHub Pages sirve los archivos tal cual
├── index.html         Hub: selector, buscador, perfil del médico, puente IA y respaldo global
├── manifest.json · sw.js · icon.svg · img/tyo.svg
├── 404.html           Regresa al Hub (sin bucle en carpetas inexistentes)
└── apps/
    ├── mg/    MG Assist v1.1    (34 pruebas)
    ├── cx/    Cx Assist v1.2    (39 pruebas)
    ├── gyo/   GyO Assist v1.1   (40 pruebas)
    ├── mi/    MI Assist v1.1    (42 pruebas)
    ├── pedi/  Pedi Assist v1.1  (44 pruebas)
    ├── psiq/  Psiq Assist v1.2  (41 pruebas)
    ├── urg/   Urg Assist v1.1   (47 pruebas)
    ├── anest/ Anest Assist v1.2 (47 pruebas, tema Base44)
    ├── ritmo/ Ritmo v1.0 (12 pruebas, diseño propio; planificador + escenas de casa, sin datos clínicos)
    ├── geri/  Geri Assist v1.1  (41 pruebas)
    └── tyo/   TyO Assist v65    (80 pruebas; lista para la mudanza)
```

TyO ya está copiada en `apps/tyo/`, pero el Hub la sigue abriendo en `tyoassistx.edgargm331.workers.dev` (etiqueta «dirección propia») hasta que pases tus datos con el respaldo cifrado. Después se cambia la tarjeta a `./apps/tyo/`.

**El puente de IA no vive aquí.** Es el Worker del repo `tyoassist-v29` (puente v32 multipack). Este repo nunca lleva `worker.js`, `wrangler.toml`, `index.js` del puente ni `package.json`.

## Datos en el teléfono (`localStorage`)

Todas las apps de `apps/` comparten origen, así que comparten lo que es del médico y separan lo clínico:

| Compartido (`ra_v1_…`) | Propio de cada app |
|---|---|
| `theme`, `med_*` (datos del médico, RIS art. 29), `conn_mode`, `proxy_url`, `proxy_token`, `apikey`, `model`, `rol`, `hist_ttl` | MG, Cx, GyO, MI, Pedi: `ra_v1_<app>_fichas`, `_active_ficha`, `_history`, `_modules` · Psiq: `ra_v1_psiq_*` · Urg: `ra_v1_urg_*` · Geri: `ra_v1_geri_*` · Anest: `anest_*` · TyO: `tyo_*` |

- Los pacientes no se comparten entre apps porque cada una guarda campos distintos (GyO: SDG, FUM, G-P-C-A; Pedi: edad en meses o años).
- El rol cíclico (cada N días desde una fecha) se comparte entre todas: cada app escribe `cada`/`inicio` y además sus propios nombres (`pattern`/`anchor`, `freq`/`start`). Anest marca su rol día por día (G/P/Q) y lo guarda aparte; TyO usa su propio rol (`tyo_rol_v60`).
- Fuera de `apps/` (por ejemplo en `*.workers.dev`), cada app v1.1 copia una sola vez sus datos v1.0 a sus claves propias.
- TyO conserva sus claves `tyo_` para siempre. El Hub ya escribe el perfil y el puente también en `tyo_*`, para cuando TyO se mude aquí.

## Respaldo cifrado

- AES-GCM 256 con PBKDF2-SHA256 de **600,000 iteraciones** (antes 120,000). Los respaldos viejos se siguen pudiendo recuperar.
- El respaldo de cada app incluye lo compartido y lo suyo, y al recuperarlo no toca a las demás.
- El respaldo del Hub incluye todo (`ra_v1_*` y `tyo_*`). Ninguno lleva tokens ni claves de API.
- Psiq usa su propio formato de respaldo: se crea y se recupera dentro de Psiq.

## Publicar

GitHub Pages ya está activo con `residentassist.app`. Para actualizar:

1. **Borra del repo** `worker.js` y `download`.
2. **Sube** el contenido de este paquete a la raíz de `main`, con la carpeta `apps/` completa (*Add file → Upload files* acepta carpetas desde la computadora).
3. Espera 1–2 minutos y abre `https://residentassist.app/apps/mg/` para confirmar.
4. Sube el puente v32 al repo `tyoassist-v29`. Su `wrangler.toml` ya autoriza `https://residentassist.app`. En el Hub → Ajustes, pon la URL y el token del puente una sola vez: las 6 apps los toman de ahí.

## Agregar o mudar una especialidad

1. Copia su carpeta a `apps/<id>/` (`index.html`, `sw.js`, `manifest.json`, `icon.svg`).
2. Sus datos clínicos van con prefijo propio (`ra_v1_<id>_…`); lo compartido, con los nombres de la tabla de arriba.
3. Su `sw.js` solo borra cachés que empiecen con su propio nombre (`<id>-assist-`).
4. En `index.html` del Hub, en `SPECIALTIES`, pon `status: "live"` y `href: "./apps/<id>/"`.
5. Cambiar de dirección no lleva los datos: primero un respaldo cifrado en la dirección vieja y luego se recupera en la nueva.

## Mudar TyO (cuando quieras)

1. En `tyoassistx.edgargm331.workers.dev` → Ajustes → Respaldo cifrado → crea el respaldo.
2. Abre `residentassist.app/apps/tyo/` → Ajustes → Respaldo cifrado → recupéralo con la misma contraseña.
3. Revisa que estén tu perfil, la receta, el rol y los pacientes. Avísale a Claude para cambiar la tarjeta del Hub; la dirección vieja sigue funcionando.
