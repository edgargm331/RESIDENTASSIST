# Campaña 2027 «En buena compañía»: lo que vive en el sitio

Los videos, carteles, textos y el calendario están en la computadora del Dr. Garduño: `Documentos\Resident-Assist-Campana-2027` (empieza por `Abrir-primero.html`). Aquí solo están las páginas a las que llevan.

## Direcciones

| Dirección | Para quién | Qué hace |
|---|---|---|
| `/las5/` | Quien prepara el ENARM | Lleva a `/diagnostico/` (mezcla de áreas). Tiene su propia vista previa para WhatsApp |
| `/las5/pediatria/`, `/cirugia/`, `/gine/`, `/ingles/` | Igual, por área | Llevan a `/diagnostico/?area=pedi`, `cx`, `gyo`, `en` |
| `/sin-senal/` | Pasantes de servicio social | Prepara las apps elegidas para abrir sin internet y luego sirve de lanzador |
| `/r1/` | Quien empieza la residencia | Las 15 especialidades, la noche hora por hora y el rol en Ritmo |

Los códigos QR ya impresos apuntan a estas direcciones con `?de=cartel`, `?de=tarjeta` o `?de=vivo` (la última lámina de las sesiones en vivo). El perfil usa `?de=perfil`, los grupos `?de=grupo` y los anuncios `?de=anuncio`. **No se borran ni se renombran.** Hoy nadie cuenta ese dato: contarlo es decisión del médico y antes se actualiza el aviso de privacidad. **Hallazgo del 25 de diciembre de 2026:** Cloudflare Web Analytics está encendido e inserta su medidor (`static.cloudflareinsights.com/beacon.min.js`) en todas las páginas, pero nuestra CSP (`script-src 'self' 'unsafe-inline'`) lo bloquea: no cuenta a nadie. Para contar visitas por dirección bastaría permitir ese archivo en las páginas públicas (`/las5/`, `/sin-senal/`, `/r1/`, `/diagnostico/`), nunca en las apps con pacientes; `connect-src 'self'` ya deja pasar el envío. No guarda lo que va después de `?`, así que `?de=` no se vería ahí.

Medicina Interna no tiene dirección corta a propósito: `enarm_mi_c007` (tromboembolia pulmonar) sigue pendiente de revisión clínica.

**Pendiente:**

- Cuando el registro del Recetario esté publicado (`/apps/receta/#registro=residente`), `/r1/` lo pone como botón principal. El cambio se hace en la página; los carteles y anuncios no se tocan.
- `sitemap.xml` (lo lleva la sesión de la página principal): sumar `/sin-senal/` y `/r1/`. `/las5/` no, porque es `noindex`.

## Cuándo

| Fechas de 2027 | Ola | A dónde lleva |
|---|---|---|
| 4 al 17 de enero | Estudio | `/las5/` |
| 18 de enero al 14 de febrero | Sin señal (el servicio social empieza el 1 de febrero) | `/sin-senal/` |
| 15 de febrero al 14 de marzo | Primera guardia (la residencia empieza el 1 de marzo) | `/r1/` |
| 15 al 28 de marzo | Estudio, otra vez | `/las5/` |

En esas fechas, las tres páginas y las apps que preparan no deben cambiar de dirección ni quedar a medias: se publica los lunes, miércoles y viernes a las 8 de la noche.

## Cómo prepara las apps `/sin-senal/`

`core/ra-prepara-1.0.js` (RAPrepara 1.0) registra el `sw.js` de cada app elegida, una por una, y solo dice «Lista» cuando la página de esa app ya está guardada. No guarda ni envía datos.

- **iPhone:** lo guardado en Safari no pasa al ícono de la pantalla de inicio. Por eso ahí primero se agrega a inicio y se prepara desde el ícono. Quien siga en Safari recibe el aviso de que se puede borrar en una semana sin uso.
- **Instagram, Facebook, TikTok:** su navegador interno guarda aparte o no guarda. La página lo detecta y pide abrirla en Safari o Chrome.
- **El ícono:** la página tiene su manifiesto (`scope: "/"`) y su `sw.js` (`sin-senal-v…`), así abre sin señal y enseña las apps ya preparadas.
- **Study** no se ofrece ahí: baja cientos de archivos y se prepara mejor abriéndola con Wi-Fi.
- El `sw.js` del Hub cubre todo el sitio, pero no cuenta como «app preparada»: se revisa el alcance de cada una.

## Reglas de lo que se dice

«Gratis», nunca «sin anuncios» (el modelo será gratis con anuncios). «Sin registro» solo para Las 5 de hoy. Sin prometer aprobar, sin avales y sin jerga. Solo funciones que ya existen: ninguna app trae alacranes, serpientes ni rabia. «Herramienta de apoyo. No sustituye tu criterio» va en las dos páginas largas.

## Lo que lee el público en Las 5

Los cinco bancos base traían notas internas en 22 casos («fila 67», «DECISIONES-MEDICO fila 68», «implementada en MI Assist»). Se quitaron el 25 de diciembre de 2026 con `herramientas/parches/patch_banco_notas_internas.py`: 37 textos, sin tocar dosis, criterios, opciones ni respuestas. `pruebas/campana.test.cjs` no deja que regresen. ENARM Assist enseñará el texto corregido con su siguiente versión.

**El ENARM de 2025 fue todo en español.** Las piezas de Inglés dicen «preguntas en inglés, explicadas en español», nunca que el examen las trae.

**Para el médico:** en `enarm_cx_c011` (isquemia de extremidad) la viñeta dice «hipoestesia en dedos» y la pregunta, «déficit sensitivo que excede los dedos». La respuesta no cambia, pero conviene que coincidan.

## Pruebas

- `node --test pruebas/campana.test.cjs pruebas/ra-prepara-1.0.test.cjs`
- `node pruebas/e2e_sin_senal.cjs` (y con `RA_BROWSER=webkit`, el motor del iPhone): prepara dos apps, apaga el servidor y las abre.
