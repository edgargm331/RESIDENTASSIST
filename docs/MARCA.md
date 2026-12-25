# Marca 2.0 de Resident Assist

23 dic 2026, con la segunda pasada 2.1 del 24 dic (letra, etiquetas y orden de las pantallas). Pedido del médico: «hazle un rebrand a los logos y a todo en general, que se vea lo más profesional posible».

**Idea central: lo importante, en dorado.** En el logo, en los íconos, en cada pantalla y en cada publicación hay una sola cosa dorada: la que importa. Todo lo demás es tinta, marfil o papel.

## Símbolo: la R de Esculapio

- La vara es el asta de la **R**. La serpiente dibuja el resto: hace el ojal, cruza por delante de la vara, regresa por detrás y termina en la pierna. Es medicina y es la inicial de la marca.
- Solo círculos y rectas, un solo grosor (44 de 512) y un solo corte (13) en todos los cruces. Los cortes son reales, no máscaras: funciona en un color, sobre foto, en sello, bordado o grabado.
- Hay dos dibujos: el **normal** (40 px o más) y el **chico** (16 a 32 px, trazo más grueso). `favicon.ico` usa el chico.

| Versión | Vara | Serpiente | Dónde |
|---|---|---|---|
| Oscuro | marfil `#F3EFE6` | oro `#D6A540` | sobre tinta (la principal) |
| Claro | tinta `#141312` | oro oscuro `#B07E22` | sobre papel o blanco |
| Negro o blanco | un color | un color | sobre oro, sellos, bordado, grabado |

- **Aire:** alrededor del logo, al menos el ancho de la vara por tres. **Mínimo:** símbolo 16 px; logo con nombre 96 px de ancho; con lema 180 px.
- **Nombre:** «Resident Assist» en Crimson Pro 600, siempre completo. **Lema:** «Tu compañero de estudio y guardia».
- **No se hace:** girarlo, estirarlo, cambiarle colores, ponerle brillo, sombra o aro, encerrarlo en un círculo, escribir el nombre en otra letra, ni usar la vara de Esculapio anterior.

## Color

| Nombre | Hex | Uso |
|---|---|---|
| Tinta | `#0B0B0C` | fondo oscuro |
| Carbón | `#141312` · `#161515` | tarjetas, texto sobre oro |
| Marfil | `#F3EFE6` | texto y trazo sobre tinta |
| Papel | `#F6F3EE` | fondo claro |
| Oro | `#D6A540` | superficies e íconos: lo que importa. Con texto tinta encima (8:1) |
| Oro de letra | `#7A5710` | texto dorado sobre papel (5.9:1). El oro normal no se usa como letra en claro |
| Gris de letra | `#665F55` / `#9A948C` | texto secundario en claro / en oscuro |

El oro va liso: sin degradados, brillos ni halos. Verde, rojo y ámbar quedan solo para estados clínicos (bien, alerta, precaución).

## Letra

Dos familias, las dos libres (OFL) y guardadas en `fonts/`:

- **Crimson Pro 600** para el nombre, los títulos y las cifras grandes. Interletraje de −0.012 a −0.028 em.
- **Commissioner** para todo lo demás: texto, botones, pestañas, etiquetas, dosis, notas y recetas en pantalla. Cifras tabulares solo en tablas y cronómetros.
- **Nada de letra de máquina** (en los estilos, `--mono` apunta a Commissioner) **ni mayúsculas forzadas**: una etiqueta se escribe «Acción rápida», no «ACCIÓN RÁPIDA». La única excepción son las alertas clínicas («⛔ ACTIVAR CÓDIGO MATER»), donde la mayúscula es énfasis de seguridad.
- Las dos traen los símbolos que se usan a diario: ≥ ≤ ≈ → ₂ ⁺ ⁻ Δ β µ ✓. El recorte de Google no los incluye y el teléfono los pintaba con otra letra; se regeneran con `herramientas/marca/fuentes.py` a partir de las fuentes originales.
- Contraste mínimo 4.5:1.

## Íconos

El color de la ficha dice para qué es la app:

| Familia | Ficha | Apps |
|---|---|---|
| Guardia | tinta | MG, GyO, MI, Pedi, Cx, TyO, Urg, Anest, UCI, Psiq, Geri, ORL, Oftalmo, Radio, Derma |
| Estudio | papel | Study, ENARM, USMLE, MIR |
| Consultorio | oro | Recetario, Ritmo |

Reglas del dibujo: lienzo de 512, zona viva de 300, grosor 34 idéntico en los 21, extremos redondos y **una sola pieza de acento**, que pasa por delante y deja el mismo aire (13) al cruzar el trazo, igual que la serpiente y la vara.

| App | Dibujo | Acento | App | Dibujo | Acento |
|---|---|---|---|---|---|
| MG | estetoscopio | membrana | Geri | árbol | tronco |
| GyO | útero | ovarios | ORL | oreja | conducto |
| MI | pulmones | tráquea | Oftalmo | ojo | iris |
| Pedi | osito | nariz | Radio | placa de tórax | columna |
| Cx | bisturí | hoja | Derma | epidermis | pelo y folículo |
| TyO | hueso | placa con tornillos | Study | libro | lomo |
| Urg | torreta | luz | ENARM | hoja de examen | palomita |
| Anest | jeringa | dosis | USMLE | escalones (Steps) | meta |
| UCI | trazo del monitor | punto que avanza | MIR | diana (el error resta) | centro |
| Psiq | psi | asta | Recetario | ℞ | cruce |
| | | | Ritmo | reloj del rol | el cuarto de guardia |

## Interfaz

La capa compartida está al final de `core/ra-ds-1.0.css` («Marca 2.0»). El Hub y las páginas públicas la repiten en su propio `<style>`.

- Un botón dorado por pantalla: la acción principal. Los demás van en contorno.
- La versión de la app acompaña al nombre en gris, sin cápsula.
- En una misma fila, las casillas quedan a la misma altura aunque una etiqueta ocupe dos renglones; los botones chicos no se parten.
- La pestaña activa se marca con fondo tenue y letra dorada, no con un bloque dorado: ese se guarda para la acción principal.
- Nada que parezca sello o certificación oficial (se retiró el del pie del Hub, que decía «NOM-004»).
- Capturas reales de la app en lugar de ilustraciones genéricas (`img/pantallas/`).

## Voz

Le hablamos de tú a un colega ocupado. Frases cortas, una promesa a la vez y nada de jerga técnica. Prometemos solo lo que ya funciona: «Ábrelo una vez con internet y sigue funcionando sin señal», no «100 % sin conexión». Sin garantías de aprobar un examen ni avales que no existen.

## Archivos y cómo regenerarlos

| Qué | Dónde |
|---|---|
| Logos en SVG (oscuro, claro, blanco, negro; horizontal, apilado, con lema, símbolo) | `img/marca/` |
| Ícono del Hub y de cada app: `icon.svg`, `icon-180.png` (iPhone), `icon-192/512.png`, `icon-maskable-192/512.png` (Android) | raíz y `apps/<id>/` |
| Vistas previas al compartir | `img/og-residentassist.png`, `img/og-las-5.png` |
| Dibujo del símbolo, de los íconos y de los logos | `herramientas/marca/simbolo.py`, `iconos.py`, `logos.py`, `letras.py` |
| Las dos letras, con sus símbolos clínicos | `fonts/*.woff2`, `herramientas/marca/fuentes.py` |

```
pip install fonttools brotli skia-pathops uharfbuzz pillow
python herramientas/marca/exportar.py --trabajo <carpeta temporal>
node herramientas/marca/rasterizar.cjs <carpeta temporal> .
python herramientas/marca/compactar.py <carpeta temporal> .
node --test pruebas/marca.test.cjs
```

**Para agregar una app:** dibuja su función en `iconos.py`, súmala a `APPS` con su familia, exporta, y copia el interior de `icon.svg` al símbolo `i-brand` de su encabezado (lo hace `herramientas/parches/patch_marca_2.0.py`). `pruebas/marca.test.cjs` revisa que todo siga siendo un solo sistema.

**Pendiente del médico:** antes de imprimir en grande o registrar el logo, pedir una búsqueda de anterioridades en el IMPI (nombre y símbolo).
