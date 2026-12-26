# Página principal (Recetario v1.68 + Hub v0.42)

**Qué pidió el médico (24 y 25 dic 2026):** una página principal hecha con el Recetario, que pida registrarse y decir si eres médico general, residente o estudiante; con el Expediente a la mano y la app de tu especialidad ahí mismo, que se pueda cambiar cuando quieras, «de una manera fluida y sin trabas»; y simplificarla para usuarios nuevos sin perder funcionalidad ni calidad. Vio la maqueta y respondió «IMPLEMENTALO».

## Qué ve cada quien

| Perfil | Inicio | Lo que no ve |
|---|---|---|
| Médico general | «Nueva consulta», acceso directo a su app («Abrir …»), buscar, guía rápida la primera vez, citas de hoy, pacientes recientes, seis herramientas de su app | — |
| Residente | Próxima guardia (Ritmo o TyO), «Nueva consulta», acceso directo a su app («Abrir …»), buscar, guía rápida la primera vez, sus pacientes, seis herramientas | Citas en Inicio (siguen en «Más») |
| Estudiante | «Las 5 de hoy», acceso directo a su rotación («Abrir …»), guía rápida la primera vez, tres casos ficticios, ENARM y Study, seis herramientas | Recetar, referir, consentimientos, agenda y caja |

- **Registro en tres pasos:** quién eres → especialidad → nombre y PIN (cédula opcional). No pide correo: la cuenta es la bóveda cifrada de siempre y queda en el teléfono. El código de recuperación trae botón «Copiar código» para guardarlo sin transcribirlo a mano.
- **Inicio directo a tu especialidad y guía para nuevos:** tarjeta visible «Abrir <App>» justo debajo de la acción principal, bloque «Primeros pasos» que se oculta en un toque («Entendido») o al registrar el primer paciente, y «Cómo funciona esta página» siempre disponible en «Más».
- **Alta rápida de paciente sin saturar:** muestra las 4 alergias más frecuentes (penicilinas, cefalosporinas, sulfas, AINEs) y agrupa las otras 14 clases + alergia libre en «Otras 14 alergias», conservando íntegras todas las alertas RIS.
- **Consulta compacta:** paciente y alergia arriba, bloque compacto de tu app (abrir completa, cambiar de especialidad y seis accesos rápidos), nota con pistas claras, diagnóstico (CIE-10), plan y guardar. Dentro de la app, botón claro «‹ Consulta» o «‹ Inicio». «Guardar y recetar» sigue en la receta de siempre.
- **Abajo:** Inicio · Pacientes · tu app · Estudio · Más. Todo lo demás del Recetario está completo en «Más» y en «Pacientes»; no se quitó ninguna función.
- **Cuentas que ya existían:** se les ofrece una vez al entrar. «Ahora no» las deja en la vista clásica, y se cambia después en Perfil o en «Más» → «Quién soy».

## Cómo funciona

- `apps/receta/principal.js` y `principal.css`. `index.html` les entrega sus funciones una sola vez en `RAPrincipal.iniciar(prBase)`; nada del paciente queda en `window`.
- **Las otras apps se abren en marcos del mismo sitio** (`frame-src 'self'`). Por eso la sesión no se cierra, no se vuelve a pedir el PIN y cambiar de especialidad conserva paciente y nota. Hay a lo más 3 abiertas; la de tu especialidad se prepara antes de que la toques.
- **No hubo que cambiar ninguna especialidad.** El paciente viaja con `ra-atender` y la nota, la receta y la Historia clínica regresan con los contratos de siempre ([PLAN-VIAJE-REDONDO.md](PLAN-VIAJE-REDONDO.md)). Psiq, Urg, Geri y Anest siguen recibiendo solo iniciales.
- **El paciente de la app y el de la consulta son siempre el mismo.** Cada app enseña las iniciales de su paciente activo (`#px-chip-label`, `#px-chip-lbl` o `.px-strip`). Al abrirla con una consulta se comparan; si no coinciden se vuelve a mandar, y la app no se deja usar hasta que cambió. Si a los 4 s no entró, la tira lo dice en rojo. Una nota escrita adentro para otro paciente no entra a la consulta.
- **Regresar:** cuando una app abre `../receta/#importar…` o el Hub dentro de su marco, el `<head>` de esa página llama a `parent.RAPrincipal.recibe()` y se detiene. La página principal atiende el pendiente y el marco vuelve a su app.
- **«Copiar a nota» en una app** llega a la nota de la consulta: se compara el campo de nota de la app antes y después (`CAMPO_NOTA`).
- **Lo que escribes no se pierde:** se guarda solo, cifrado, en `ra_v1_receta_consulta` (hasta 20 consultas a medias) y se retoma con el PIN.
- **El candado no corta el trabajo.** Grabar una consulta o ver una clase cuenta como uso. Si se bloquea sola, las apps quedan vivas y ocultas, y con el PIN regresan como estaban; si cierras tú la sesión, se cierran.
- **Botón «atrás» del teléfono:** cierra una capa a la vez (app, consulta, expediente, hoja).

### Cambiar una herramienta

Las seis de cada app están en `ES`, al inicio de `principal.js`: nombre y selector del botón que ya existe en esa app. `pruebas/principal.test.cjs` falla si el botón desaparece.

### Claves

| Clave | Qué guarda |
|---|---|
| `ra_v1_principal` | `1` encendida · `0` vista clásica · sin clave, todavía no elige |
| `ra_v1_perfil_rol` | `general`, `residente` o `estudiante` |
| `ra_v1_principal_esp` | Especialidad elegida (id de la app) |
| `ra_v1_principal_guia` | `1` si ya cerró el bloque «Primeros pasos» de Inicio |
| `ra_v1_receta_consulta` | Consultas a medias, cifradas con la llave de la cuenta |
| `ra_v1_hub_casa_skip` | `1` si dijo «Ahora no» en el Hub |
| `sessionStorage["ra_v1_hub_apps"]` | Esta pestaña salió al catálogo; el Hub no la regresa |

### Direcciones

- `/apps/receta/#registro` y `#registro=general|residente|estudiante`: registro, con el perfil ya elegido. Si ya hay cuenta, no le cambia el perfil.
- `?de=ig|tiktok|wa|cartel` (antes del `#`): de dónde llega la gente. Hoy no se cuenta; contarlo necesita primero el aviso de privacidad.
- `/?apps`: el Hub como catálogo, sin mandarte a la página principal.

## Caso de práctica

La marca va en la **ficha del paciente** (`practica: true`), no en el perfil de quien entra: aunque alguien cambie de perfil, un caso ficticio nunca se confunde con un paciente real. Su nota no pide cédula, la línea de tiempo dice «Práctica» y los PDF de nota e Historia clínica dicen «CASO DE PRÁCTICA. PACIENTE FICTICIO, SIN VALIDEZ CLÍNICA». Recetar sigue exigiendo cédula (RIS art. 29–30; LGS art. 28 Bis).

## iPhone: Safari y el ícono guardan por separado

Lo que se registra en Safari no aparece en el ícono de la pantalla de inicio, y Safari puede borrar lo de un sitio que no se usa en una semana. El navegador interno de Instagram, Facebook y TikTok también guarda aparte. Por eso:

- el primer paso del registro lo avisa antes de capturar nada;
- «Ya tengo cuenta: recuperarla con mi respaldo» la pasa de un lado a otro con el respaldo cifrado de siempre;
- al instalarla desde aquí queda como «Resident Assist», con su símbolo.

## Pruebas

- `node --test pruebas/principal.test.cjs`: sin navegador, corre en GitHub.
- `node pruebas/e2e_principal.cjs`: 24 recorridos, cerca de 1 min y medio. `TODAS=1` abre las 90 herramientas; `RA_BROWSER=webkit`, con el motor del iPhone.
- Las pruebas de antes recorren la vista clásica: `_pw.cjs` la deja puesta, salvo con `launch({ principal: true })`.

## Riesgo que se acepta a sabiendas

Las apps de adentro son del mismo sitio, así que su código puede leer la pantalla de la página principal (los datos ya abiertos, no la llave). Antes, el Recetario abierto solo se podía leer a sí mismo. Se sostiene porque todas traen CSP cerrada, sin código de terceros. Es otra razón para no poner nunca un guion externo (anuncios, medición, chat) en ninguna app del sitio.

## Lo que sigue

1. **Quitar los precios** de `/inicio/`, `/acceso/` y el Hub: la app será gratuita. Al hacerlo, «Crear cuenta gratis» debe llevar al registro nuevo.
2. **Anuncios.** Decisión del médico: gratis y con anuncios. Recomendación aceptada: solo patrocinadores directos y rotulados, nunca con un paciente en pantalla. Un guion de anuncios de terceros podría leer las fichas que las apps guardan en el teléfono, porque comparten origen. Antes del primer anuncio hay que cambiar el aviso de privacidad (hoy dice que no hay publicidad) y revisar el art. 310 de la LGS si se anuncian medicamentos.
3. **Campaña:** la lleva la sesión de marca; la entrada para R1 es `#registro=residente`.
