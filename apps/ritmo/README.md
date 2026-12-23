# Ritmo v2.0

El planificador de guardia de Resident Assist: tu día, tu semana, tu rol, tus rutinas y tus avances. Funciona sin internet, no usa IA ni manda datos a ningún lado, y no guarda datos de pacientes.
Vive en `residentassist.app/apps/ritmo/`.

## Qué hace
- **Hoy:** lo que va ahora, lo que quedó pendiente, lo que sigue con tus ratos libres y empalmes, lo que no tiene hora y lo hecho. «Acomodar» reparte los pendientes en tus ratos libres; «Mover» cambia solo ese día.
- **Captura rápida:** escribe o dicta «Estudiar sepsis mañana 8 pm 45 min» o «Gym lunes, miércoles y viernes 18:30 cuando no tenga guardia» y la hoja se llena sola.
- **Semana:** mapa de 5 a 24 h por día, con la guardia de fondo, y en qué se van tus horas.
- **Guardias:** tu rol (el que comparten las especialidades en `ra_v1_rol`, o el de TyO, que se lee tal cual), otra guardia, vacaciones, cambios de un día, conteo del mes, compartir y `.ics`.
- **Rutinas:** se crean y se editan; pueden ponerse solas en guardia, posguardia o días sin guardia.
- **Avances:** lo que se repite con su racha, 12 semanas, horas cumplidas por tema y tiempo de enfoque.
- **Enfoque:** continuo o en ciclos de 25/5 y 50/10, con la pantalla encendida.
- Todo cambio importante deja 7 segundos para «Deshacer».

## Archivos
| Archivo | Qué es |
|---|---|
| `motor.js` | La lógica sin pantalla (captura en español, huecos, acomodo, hábitos, ciclos). Pruebas: `node --test pruebas/ritmo-motor.test.cjs` |
| `vistas.js` | Semana, Guardias, Avances, Ajustes y las hojas |
| `app.js` | Estado, Hoy, Rutinas, Enfoque, avisos y arranque |
| `selftest.js` | Autodiagnóstico (se carga al pulsar «Ejecutar» en Ajustes) |
| `../../core/ra-ritmo-1.0.js` | Rol, qué toca cada día, avisos e `.ics`, compartido con el Hub y las 21 apps. Pruebas: `pruebas/ra-ritmo.test.cjs` |

Los archivos propios se piden con `?v=<versión>`; al subir versión se cambia en `index.html`, en `sw.js` y en `RITMO_CFG`.

## Datos en el teléfono (`ra_v1_ritmo_*`)
- `acts`: actividades. Campos nuevos en v2.0, todos opcionales: `cat` (hospital, estudio, ejercicio, comida, descanso, pendiente, personal), `repeat: "dias"` con `dias` (0 = domingo) y `"mensual"`, `hasta`, `solo` (guardia, posguardia, libre) y `mov` (hora de un solo día).
- `marks`, `templates` (con `auto`), `scenes`, `fired`, `soundOn`: como en v1.
- `guardias`: `{ guardias, vacaciones, cambios }` con la misma forma que el rol de TyO. `rol_fuente`: `"tyo"` si el médico eligió ese rol. `ajustes`. `enfoque`: segundos por día y categoría.
- El rol principal se guarda en `ra_v1_rol`, que comparten las especialidades. `tyo_rol_v60` nunca se escribe desde aquí.

## Enlaces directos
`#semana`, `#guardias`, `#rutinas`, `#avances`, `#dia=2026-12-25` y `#nueva=Estudiar sepsis mañana 8 pm` (llena la hoja; guardar lo decide el médico). Con este último, un atajo del iPhone con «Dictar texto» → «Abrir URL» agrega actividades por voz.

## Atajos del iPhone
En Ajustes, cada atajo guarda el nombre de uno de la app Atajos y lo corre con un toque (`shortcuts://run-shortcut`). Sustituyen a las escenas por webhook de v1, que dejaron de funcionar con el cierre de seguridad de diciembre de 2026 (la página no se conecta a otros sitios); la dirección guardada no se borra.

## Avisos
Suenan con la app abierta. Para que el teléfono avise siempre, «Pasar a mi calendario» exporta un `.ics` para Apple o Google Calendar.
