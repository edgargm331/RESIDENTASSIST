# Resident Assist (`residentassist.app`) — v0.48

Plataforma de apps de guardia offline-first para residentes y médicos en México. Una app por especialidad con la interfaz Base44, publicadas juntas en GitHub Pages bajo `residentassist.app`.

## Qué hay en este repo

```text
├── CNAME              residentassist.app
├── .nojekyll          GitHub Pages sirve los archivos tal cual
├── inicio/index.html      Página de inicio comercial sin conexión (`v0.31` con la Marca 2.0, ENARM + Guardia con 1,708 reactivos aprobados en lenguaje médico claro; Pase $899 oculto hasta opinión legal), planes MXN, #sec-proximamente y enlaces Registro/Acceso/Offline
├── diagnostico/index.html Embudo gratuito sin registro: 5 preguntas clínicas del banco ENARM aprobado, brechas por área y enlace directo a Study / cuenta gratuita
├── acceso/index.html      Portal dedicado de Iniciar sesión y Crear cuenta (código por correo / Face ID / huella sin jerga técnica, entrega cookie HttpOnly sin tokens y aviso amable en pausa de correo)
├── index.html             Hub v0.48 (100 % gratis sin precios ni cobros + acceso obligatorio: cuenta con PIN y, cuando la nube confirma que funcionan, Google, Apple, Microsoft o correo; composición a 2 columnas en computadora y sin puertas para entrar sin cuenta; con cuenta activa, entrada a tu página principal y `/?apps` para el catálogo, «Guardia primero» móvil + bienvenida médica en 30 s, bóveda IndexedDB `RAVaultIDB`, CSP cerrada en 21 apps, `#wedge-focus-bar`, CIE-10 bajo demanda, telemetría opt-in y Fase 4)
├── citas/index.html   Consultorio Lite: página pública de reservas sin PII clínica + recordatorio .ics RFC 5545 + enlace nube oficial
├── manifest.json · sw.js · icon.svg · img/tyo.svg
├── 404.html           Regresa al Hub (sin bucle en carpetas inexistentes)
└── apps/
    ├── mg/    MG Assist v1.28    (164 pruebas · 222 plantillas · 15 esp. · Salud mental 5 · Prevención 3 · Materno-infantil · Docs NOM-004 · Protocolos ambulatorios · Escriba 1.1 · «Estudiar este tema»)
    ├── cx/    Cx Assist v1.22    (79 pruebas · HC NOM-004 · ficha rápida · Escriba 1.1 audio · nota a Expediente · «Estudiar este tema»)
    ├── gyo/   GyO Assist v1.22   (85 pruebas · ficha rápida · HC NOM-004 · Escriba 1.1 audio · nota a Expediente · «Estudiar este tema»)
    ├── mi/    MI Assist v1.22    (86 pruebas · HC NOM-004 · ficha rápida · Escriba 1.1 audio · nota a Expediente · «Estudiar este tema»)
    ├── pedi/  Pedi Assist v1.26  (88 pruebas · ficha rápida · HC NOM-004 · Escriba 1.1 audio · nota a Expediente · «Estudiar este tema»)
    ├── psiq/  Psiq Assist v1.18  (74 pruebas · HC NOM-004 · Escriba 1.1 audio apagado · SW drain · nota a Expediente · «Estudiar este tema»)
    ├── urg/   Urg Assist v1.17   (81 pruebas · ES5 · HC NOM-004 · Escriba 1.1 audio · SW drain · nota a Expediente · «Estudiar este tema»)
    ├── anest/ Anest Assist v1.22 (91 pruebas, tema Base44 · carga diferida jsPDF · HC NOM-004 · Escriba 1.1 audio · SW drain · nota a Expediente · «Estudiar este tema»)
    ├── ritmo/ Ritmo v2.2 (50 pruebas; el planificador de guardia: Hoy con captura escrita o dictada, Semana, Guardias con vacaciones y cambios, Rutinas automáticas, Avances y enfoque; `motor.js`, `app.js`, `vistas.js` y `core/ra-ritmo-1.0.js`)
    ├── geri/  Geri Assist v1.20  (79 pruebas · HC NOM-004 · Escriba 1.1 audio · SW drain · nota a Expediente · «Estudiar este tema»)
    ├── orl/   ORL Assist v1.17   (94 pruebas · ficha rápida · HC NOM-004 · Escriba 1.1 audio · nota a Expediente · «Estudiar este tema»)
    ├── oftalmo/ Oftalmo Assist v1.16 (91 pruebas · ficha rápida · HC NOM-004 · Escriba 1.1 audio · nota a Expediente · «Estudiar este tema»)
    ├── radio/ Radio Assist v1.13 (74 pruebas · ficha rápida · HC NOM-004 · Escriba 1.1 audio · informe a Expediente · «Estudiar este tema»)
    ├── derma/ Derma Assist v1.9 (96 pruebas · HC NOM-004 · ficha rápida · Escriba 1.1 audio · nota a Expediente · «Estudiar este tema»)
    ├── uci/   UCI Assist v1.10  (96 pruebas · ajuste móvil 390 px · HC NOM-004 · ficha rápida · Escriba 1.1 audio · nota a Expediente · «Estudiar este tema», medicina crítica)
    ├── receta/ Recetario v1.73     (191 pruebas · 222 plantillas en 15 esp., acceso obligatorio con Google, Apple, Microsoft o PIN sin puertas para entrar sin cuenta, página principal simplificada con registro por perfil y tu especialidad adentro [`docs/PLAN-PAGINA-PRINCIPAL.md`], Consultorio Lite citas en línea sin PII + citaRef, expediente NOM-004 cifrado, notas SOAP con adenda, descarga local HL7 FHIR R4 de notas emitidas vía `core/ra-fhir-r4-1.0.js` sin envío al backend; interoperabilidad técnica R4, no implica perfil DGIS ni certificación NOM-024)
    ├── study/ Resident Study v1.9 (65 pruebas, buscador RAG local trazable `RARagSearch 1.0.1` sobre 120 temas aprobados, audio offline `speechSynthesis`, enlace directo `#mod=&tema=`, compendio ilustrado R1–R4 + 5 lecciones en borrador offline, motor SM-2, Plan + Ritmo)
    ├── enarm/ ENARM Assist v1.26 (86 pruebas, esquema 1.1, 859 casos / 2,364 reactivos, 1,146 perlas. Volúmenes 6–11 en revisión con 312 casos y 656 reactivos. Filtros por volumen, dificultad y búsqueda, Plan + Ritmo)
    ├── usmle/ USMLE Assist v1.14 (85 pruebas, Step 1 con 296 casos y 560 preguntas, Step 2 CK con 175 casos y 316 preguntas en 16 bloques, 50 perlas SM-2. Bancos en revisión clínica)
    ├── mir/   MIR Assist v1.10 (82 pruebas, 420 casos, 421 preguntas en 30 asignaturas y 24 perlas. Aprobación clínica por conjunto, fila 126. Modelos A y B de 200 + 10 de reserva en 270 min, Plan y Ritmo)
    └── tyo/   TyO Assist v75    (103 pruebas · Escriba 1.1 audio · puente v31 · nota a Expediente · «Estudiar este tema»)
```

TyO ya vive en `apps/tyo/` y el Hub abre su tarjeta ahí (`./apps/tyo/`); sus datos se migraron el 2 dic 2026. `tyoassistx.edgargm331.workers.dev` se conserva solo como respaldo propio del médico.

**El puente de IA no vive aquí.** Es el Worker del repo `tyoassist-v29` (puente v32 multipack). Este repo nunca lleva `worker.js`, `wrangler.toml`, `index.js` del puente ni `package.json`.

## Datos en el teléfono (`localStorage`)

Todas las apps de `apps/` comparten origen, así que comparten lo que es del médico y separan lo clínico:

| Compartido (`ra_v1_…`) | Propio de cada app |
|---|---|
| `theme`, `med_*` (datos del médico, RIS art. 29), `conn_mode`, `proxy_url`, `proxy_token`, `apikey`, `model`, `rol`, `hist_ttl`, `metrics_*` (Modo A piloto) | MG, Cx, GyO, MI, Pedi: `ra_v1_<app>_fichas`, `_active_ficha`, `_history`, `_modules` · Psiq: `ra_v1_psiq_*` · Urg: `ra_v1_urg_*` · Geri: `ra_v1_geri_*` · ORL, Oftalmo, Radio, Derma y UCI: `ra_v1_<app>_*` · Anest: `anest_*` · TyO: `tyo_*` |

- Los pacientes no se comparten entre apps porque cada una guarda campos distintos (GyO: SDG, FUM, G-P-C-A; Pedi: edad en meses o años).
- El rol cíclico (cada N días desde una fecha) se comparte entre todas: cada app escribe `cada`/`inicio` y además sus propios nombres (`pattern`/`anchor`, `freq`/`start`). Anest marca su rol día por día (G/P/Q) y lo guarda aparte; TyO usa su propio rol (`tyo_rol_v60`).
- Fuera de `apps/` (por ejemplo en `*.workers.dev`), cada app v1.1 copia una sola vez sus datos v1.0 a sus claves propias.
- TyO conserva sus claves `tyo_` para siempre. El Hub escribe el perfil y el puente también en `tyo_*`.

## Respaldo cifrado

- AES-GCM 256 con PBKDF2-SHA256 de **600,000 iteraciones** (antes 120,000). Los respaldos viejos se siguen pudiendo recuperar.
- El respaldo de cada app incluye lo compartido y lo suyo, y al recuperarlo no toca a las demás.
- El respaldo del Hub incluye todo (`ra_v1_*` y `tyo_*`). Ninguno lleva tokens ni claves de API. Desde el Hub v0.8, restaurar abre una hoja «Revisar antes de restaurar» (qué se reemplaza o agrega, sin mostrar valores), avisa si el respaldo es de otra bóveda del Recetario y permite «Deshacer» mientras la página siga abierta.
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

## TyO ya migrada

Sus datos se recuperaron en `residentassist.app/apps/tyo/` (respaldo cifrado hecho el 2 dic 2026); perfil, receta, rol y pacientes revisados por el médico. `tyoassistx.edgargm331.workers.dev` sigue respondiendo, pero solo como copia de respaldo: ya no es la dirección que usa el Hub.
