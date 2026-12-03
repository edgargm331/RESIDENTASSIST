# 🟣 Ritmo v1.0

Planificador visual del día (estilo Tiimo) + control de escenas de casa inteligente.
Vive en `residentassist.app/apps/ritmo/` (parte de Resident Assist); sin datos clínicos, diseño propio de Ritmo (no Base44).

## Qué incluye
- Línea de tiempo del día con colores, emojis y una tarjeta de "Ahora / Siguiente".
- Barra de progreso en la actividad en curso.
- Actividades que se repiten: diario, lunes a viernes o semanal.
- Pasos (checklist) dentro de cada actividad.
- Pestaña **Casa**: escenas que llaman a un webhook (Home Assistant, IFTTT…).
- Una escena se puede **enlazar a una actividad** y se activa sola cuando empieza (con la app abierta).
- Aviso cuando empieza una actividad (con la app abierta o en segundo plano reciente).
- Modo oscuro automático, funciona sin internet y se puede instalar en el teléfono.
- Exportar e importar respaldo en JSON.

## Probar en tu computadora
```bash
cd residentassist
python -m http.server 8111
# abre http://localhost:8111/apps/ritmo/
```

## Dónde vive
Publicado junto con las demás apps de Resident Assist: `https://residentassist.app/apps/ritmo/`.
Abre esa URL en Chrome (Android) o Safari (iPhone) → "Agregar a pantalla de inicio".

## Conectar Home Assistant
1. En Home Assistant: Configuración → Automatizaciones → Nueva.
2. Disparador: **Webhook**. Copia el ID (por ejemplo `modo_estudio`).
   En las opciones del webhook, activa POST y desactiva "Solo red local" si vas a usarlo fuera de casa.
3. Acción: lo que quieras (encender luces al 80 %, apagar la TV, etc.).
4. En Ritmo → Casa → ✎ en la escena → pega la URL:
   `https://TU-DIRECCION/api/webhook/modo_estudio`

⚠️ Como Ritmo vive en HTTPS, la URL de Home Assistant también debe ser **HTTPS**
(Nabu Casa o un Cloudflare Tunnel). Una dirección `http://192.168...` será bloqueada por el navegador.

## Próximas fases
2. Temporizador visual en anillo y modo enfoque
3. Notificaciones aunque la app esté cerrada (Push con Cloudflare Worker)
4. Plantillas de guardia y posguardia
5. Planificador con IA (Gemini vía Worker)
6. Estado en vivo de los dispositivos (sensores, luces) dentro de la app
