# Página principal y acceso obligatorio (Recetario v1.74 + Hub v0.48)

**Qué pidió el médico (24 y 25 dic 2026):** una página principal hecha con el Recetario, que pida registrarse y decir si eres médico general, residente o estudiante; con el Expediente a la mano y la app de tu especialidad ahí mismo, que se pueda cambiar cuando quieras, «de una manera fluida y sin trabas»; y simplificarla para usuarios nuevos sin perder funcionalidad ni calidad. Vio la maqueta y respondió «IMPLEMENTALO».

## Qué ve cada quien

| Perfil | Inicio | Lo que no ve |
|---|---|---|
| Médico general | «Nueva consulta», acceso directo a su app («Abrir …»), buscar, guía rápida la primera vez, citas de hoy, pacientes recientes, seis herramientas de su app | — |
| Residente | Próxima guardia (Ritmo o TyO), «Nueva consulta», acceso directo a su app («Abrir …»), buscar, guía rápida la primera vez, sus pacientes, seis herramientas | Citas en Inicio (siguen en «Más») |
| Estudiante | «Las 5 de hoy», acceso directo a su rotación («Abrir …»), guía rápida la primera vez, tres casos ficticios, ENARM y Study, seis herramientas | Recetar, referir, consentimientos, agenda y caja |

- **Acceso obligatorio (v1.72 / Hub v0.46):** nadie entra al Hub (`/`) ni a ninguna de las 21 apps (`/apps/*/`) sin iniciar sesión o crear cuenta. Se ofrecen **Google, Apple y Microsoft** (OAuth 2.0 / OIDC por redirección vía `residentassist-cloud v1.6.0`, sin SDKs externos y con CSP intacta), correo/Face ID y creación de cuenta cifrada con PIN en este equipo. **Solo sale lo que funciona (v1.73 / Hub v0.48):** los botones de Google, Apple y Microsoft y el correo nacen ocultos y aparecen cuando la nube los confirma (`RACloud.accesos` lee `/v1/health`); la cuenta con PIN va primero y no depende de la nube. **Sin internet nadie se queda fuera de sus pacientes:** no se puede crear una cuenta, así que la puerta deja pasar. Quien pidió una app sin tener cuenta llega a ella al terminar su registro. Solo permanecen públicas `/inicio/`, `/citas/` (para pacientes), `/diagnostico/` (`/las5/`), `/r1/` y `/sin-senal/`. Guía de activación de llaves: [GUIA-OAUTH-GOOGLE-APPLE-MICROSOFT.md](GUIA-OAUTH-GOOGLE-APPLE-MICROSOFT.md).
- **Registro en tres pasos:** quién eres → especialidad → nombre y PIN (cédula opcional). Si entraste con Google, Apple o Microsoft, tu nombre llega prellenado y el PIN cifra tu expediente localmente en el teléfono. El código de recuperación trae botón «Copiar código» para guardarlo sin transcribirlo a mano.
- **Inicio directo a tu especialidad y guía para nuevos:** tarjeta visible «Abrir <App>» justo debajo de la acción principal, bloque «Primeros pasos» que se oculta en un toque («Entendido») o al registrar el primer paciente, y «Cómo funciona esta página» siempre disponible en «Más».
- **Botón `(+)` de Nuevo ingreso para las 15 especialidades (v1.74, fila 132):** abajo a la derecha en Inicio, Pacientes, Estudio y Más (arriba de la barra en móvil; en la esquina en computadora), igual que en TyO. Abre la hoja «Nuevo ingreso» con «Escríbelo todo junto» (`RACaptura 1.0`, local sin IA ni red), ficha completa, alergias conectadas a las clases RIS, antecedentes, signos vitales con IMC, exploración física, estudios, diagnóstico CIE-10, plan y pronóstico. Guarda al paciente y su Historia clínica NOM-004 cifrados en el Expediente y permite «Guardar ingreso» (abre el Expediente) o «Guardar y abrir <App>» (abre tu especialidad con el paciente ya cargado).
- **Alta rápida de paciente sin saturar:** muestra las 4 alergias más frecuentes (penicilinas, cefalosporinas, sulfas, AINEs) y agrupa las otras 14 clases + alergia libre en «Otras 14 alergias», conservando íntegras todas las alertas RIS.
- **Consulta compacta:** paciente y alergia arriba, bloque compacto de tu app (abrir completa, cambiar de especialidad y seis accesos rápidos), nota con pistas claras, diagnóstico (CIE-10), plan y guardar. Dentro de la app, botón claro «‹ Consulta» o «‹ Inicio». «Guardar y recetar» sigue en la receta de siempre.
- **Abajo:** Inicio · Pacientes · tu app · Estudio · Más. Todo lo demás del Recetario está completo en «Más» y en «Pacientes»; no se quitó ninguna función.
- **Cuentas que ya existían:** se les ofrece una vez al entrar. «Ahora no» las deja en la vista clásica, y se cambia después en Perfil o en «Más» → «Quién soy».

## Cómo funciona

- `apps/receta/principal.js` y `principal.css`. `index.html` les entrega sus funciones una sola vez en `RAPrincipal.iniciar(prBase)`; nada del paciente queda en `window`.
- **Las otras apps se abren en marcos del mismo sitio** (`frame-src 'self'`). Por eso la sesión no se cierra, no se vuelve a pedir el PIN y cambiar de especialidad conserva paciente y nota. Hay a lo más 3 abiertas; la de tu especialidad se prepara antes de que la toques.
- **No hubo que cambiar ninguna especialidad.** El paciente viaja con `ra-atender` y la nota, la receta y la Historia clínica regresan con los contratos de siempre ([PLAN-VIAJE-REDONDO.md](PLAN-VIAJE-REDONDO.md)). Psiq, Urg, Geri y Anest siguen recibiendo solo iniciales.
- **El paciente de la app y el de la consulta son siempre el mismo.** Ver «Seguridad del paciente».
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
| `ra_v1_principal_invitada` | `1` si a una cuenta de antes ya se le ofreció la página principal (sale una sola vez) |
| `ra_v1_receta_consulta` | Consultas a medias, cifradas con la llave de la cuenta |
| `ra_v1_cuenta_activa` | Sesión no secreta tras Google/Apple/Microsoft o correo (`email`, `name`, `provider`, `ts`); permite abrir las apps sin internet tras iniciar sesión (cero tokens) |
| `ra_v1_hub_casa_skip` | `1` si dijo «Ahora no» al aviso «Estrena tu página principal» (solo cuentas previas) |
| `sessionStorage["ra_v1_hub_apps"]` | Esta pestaña salió al catálogo; el Hub no la regresa |

### Direcciones

- `/apps/receta/#registro` y `#registro=general|residente|estudiante`: registro, con el perfil ya elegido. Si ya hay cuenta, no le cambia el perfil.
- `?de=ig|tiktok|wa|cartel` (antes del `#`): de dónde llega la gente. Hoy no se cuenta; contarlo necesita primero el aviso de privacidad.
- `/?apps`: el Hub como catálogo, sin mandarte a la página principal.

## Seguridad del paciente (v1.69)

La revisión de la v1.68 encontró cuatro caminos por los que un dato podía quedar en otro paciente. Se reprodujeron con pruebas y se cerraron:

| Lo que pasaba | Cómo quedó |
|---|---|
| Adentro de la app se capturaba a otra persona y su nota entraba a la consulta abierta | La nota entra solo con el mismo número de expediente y el mismo nombre (`esDe`). Si no, se abre para elegir de quién es |
| Dos pacientes con el nombre idéntico compartían peso, alergias y nota: 11 apps buscan por nombre | No se registran dos nombres iguales: se pide el segundo apellido o algo que los distinga |
| Se corregía el peso o la alergia en el expediente y la app seguía con el anterior (las apps solo llenan lo vacío) | La tira lo dice en rojo («Corrige adentro: peso 61 kg (aquí 16 kg)») cada vez que abres la app (`distinto`) |
| Abrir otra consulta borraba la grabación en curso | No se toca mientras se graba o hay una nota sin enviar; al abrir la app se pregunta |

- **Cómo se comprueba al paciente de adentro (`tieneA`):** sus iniciales a la vista y su número de expediente en la ficha activa que guarda la app (`FICHAS`, medido en las 15). Si no coinciden se vuelve a mandar; si a los 4 s no entró, la tira lo dice en rojo.
- **Alergias que viajan a la app:** si además de las marcadas hay una escrita, van todas escritas con su nombre. Antes llegaba solo la escrita.
- **Receta en curso:** es una sola para todo el Recetario. «Guardar y recetar» pregunta si se empieza en blanco cuando quedó otra sin emitir.
- **Pendiente de decisión del médico:** que la app acepte sola el dato corregido en el expediente. Hoy se corrige a mano adentro.

## Para quien entra por primera vez

- **Portada (Hub v0.43):** si ninguna app ha guardado nada, se ve una sola pregunta. El catálogo queda abajo y en «Ahora no, solo quiero las apps».
- **Cada herramienta dice para qué sirve** (tercer dato de `ES`, tomado del título que tiene adentro de su app) y se busca por el problema: «trombosis» encuentra Caprini.
- **Con red lenta (Hub v0.44 y Recetario v1.70).** Medido con 1.6 Mbps y un teléfono modesto: «¿Quién eres?» pasó de 13 s a 3 s, y el registro, de 8.6 s a 6.2 s.
  - La pregunta sale con el primer pintado y sus opciones son enlaces: no espera a ningún archivo.
  - Los archivos bajan a la vez. Con la política de seguridad escrita en la página (meta CSP), Chrome no adelanta descargas y bajaban de uno en uno; por eso van listados arriba con `preload`. Si agregas un `<script src>`, agrégalo también ahí: lo vigila `principal.test.cjs`.
  - Mientras abre dice «Abriendo tu página…». La vista anterior ya no se asoma; solo sale si algo falló. Se oculta lo de adentro y no el `<body>`, porque Safari no pinta nada con el cuerpo oculto.
- **La primera visita desde la portada** ya no anuncia «Nueva versión lista» ni recarga la app: el service worker de la portada cubre todo el sitio y las apps lo tomaban por una versión suya anterior. Corregido en el Recetario v1.69, TyO v87 y las otras 14 apps (`patch_primera_visita.py`, sin cambio de versión: a quien ya las usa no le pasaba); lo vigila `pruebas/e2e_sin_internet.cjs`.
- **«Probar con un paciente ficticio»** abre una consulta de práctica, marcada en la ficha, la nota y los PDF. «Primeros pasos» sigue hasta registrar a un paciente real.

## Caso de práctica

La marca va en la **ficha del paciente** (`practica: true`), no en el perfil de quien entra: aunque alguien cambie de perfil, un caso ficticio nunca se confunde con un paciente real. Su nota no pide cédula, la línea de tiempo dice «Práctica» y los PDF de nota e Historia clínica dicen «CASO DE PRÁCTICA. PACIENTE FICTICIO, SIN VALIDEZ CLÍNICA». Recetar sigue exigiendo cédula (RIS art. 29–30; LGS art. 28 Bis).

## iPhone: Safari y el ícono guardan por separado

Lo que se registra en Safari no aparece en el ícono de la pantalla de inicio, y Safari puede borrar lo de un sitio que no se usa en una semana. El navegador interno de Instagram, Facebook y TikTok también guarda aparte. Por eso:

- el primer paso del registro lo avisa antes de capturar nada;
- «Ya tengo cuenta: recuperarla con mi respaldo» la pasa de un lado a otro con el respaldo cifrado de siempre;
- al instalarla desde aquí queda como «Resident Assist», con su símbolo.

## Pruebas

- `node --test pruebas/principal.test.cjs`: sin navegador, corre en GitHub.
- `node pruebas/e2e_principal.cjs`: 30 recorridos, cerca de 1 min y medio. `otranota`, `datosdistintos`, `grabando` y `otrareceta` cuidan lo de «Seguridad del paciente»; `nuevo`, `hub` y `lenta` (red lenta), la primera vez. `TODAS=1` abre las 90 herramientas; `RA_BROWSER=webkit`, con el motor del iPhone.
- Las pruebas de antes recorren la vista clásica: `_pw.cjs` la deja puesta, salvo con `launch({ principal: true })`.

## Riesgo que se acepta a sabiendas

Las apps de adentro son del mismo sitio, así que su código puede leer la pantalla de la página principal (los datos ya abiertos, no la llave). Antes, el Recetario abierto solo se podía leer a sí mismo. Se sostiene porque todas traen CSP cerrada, sin código de terceros. Es otra razón para no poner nunca un guion externo (anuncios, medición, chat) en ninguna app del sitio.

## Lo que sigue

1. ~~**Quitar los precios** de `/inicio/`, `/acceso/` y el Hub: la app será gratuita. Al hacerlo, «Crear cuenta gratis» debe llevar al registro nuevo.~~ **Hecho en Hub v0.47 + `/inicio/` v0.32 + `/acceso/` (26 dic 2026).**
2. **Activar Google, Apple y Microsoft en Cloudflare:** cargar las llaves siguiendo [GUIA-OAUTH-GOOGLE-APPLE-MICROSOFT.md](GUIA-OAUTH-GOOGLE-APPLE-MICROSOFT.md) y autorizar `wrangler deploy` de `residentassist-cloud v1.6.0` (migraciones `0005`–`0007`).
3. **Anuncios.** Decisión del médico: gratis y con anuncios. Recomendación aceptada: solo patrocinadores directos y rotulados, nunca con un paciente en pantalla. Un guion de anuncios de terceros podría leer las fichas que las apps guardan en el teléfono, porque comparten origen. Antes del primer anuncio hay que cambiar el aviso de privacidad (hoy dice que no hay publicidad) y revisar el art. 310 de la LGS si se anuncian medicamentos.
4. **Campaña:** la lleva la sesión de marca; la entrada para R1 es `#registro=residente`.
