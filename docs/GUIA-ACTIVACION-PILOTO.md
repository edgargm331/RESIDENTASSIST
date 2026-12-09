# Guía de activación comercial del Piloto Real (10 minutos)

Esta guía resume el único trabajo manual en el Dashboard de Cloudflare necesario para abrir cuentas reales de piloto, enviar códigos OTP reales por correo y habilitar cobros MXN con Stripe (incluido el **Pase Temporada ENARM $899 MXN pago único**).

## 1. Requisitos previos ya listos en código y despliegue
- Frontend publicado en `https://residentassist.app/` (Hub `v0.27`, `/inicio/`, `/diagnostico/`, `/acceso/`, `/citas/`).
- Backend `residentassist-cloud v1.3.0` activo en `https://residentassist-cloud.edgargm331.workers.dev` con D1 migrado (`0001`–`0004` incluyendo `telemetry_events`).
- `SESSION_SIGNING_KEY` y `STRIPE_PUBLISHABLE_KEY` ya configurados como Secrets en Cloudflare.
- **No necesitas habilitar R2 ahora:** `vault_blobs` en D1 ya resguarda los sobres cifrados E2EE mientras decides habilitar R2 (`código 10042`).

## 2. Cargar únicamente 3 Secrets en Cloudflare (`residentassist-cloud`)
Desde `C:\Users\52445\residentassist-cloud` (con sesión de Wrangler activa):

1. **Correo OTP (Resend):** verifica primero el dominio emisor en Resend (`citas@residentassist.app` o tu subdominio verificado) y carga la clave:
   ```powershell
   & npx.cmd wrangler secret put EMAIL_API_KEY
   ```
2. **Cobros MXN (Stripe México):** obtén tu clave secreta de Stripe México (modo prueba controlado o producción) y crea el webhook apuntando a `https://residentassist-cloud.edgargm331.workers.dev/v1/billing/webhook` escuchando `checkout.session.completed`, `customer.subscription.updated`, `customer.subscription.deleted` e `invoice.payment_failed`:
   ```powershell
   & npx.cmd wrangler secret put STRIPE_SECRET_KEY
   & npx.cmd wrangler secret put STRIPE_WEBHOOK_SECRET
   ```

## 3. Encender las banderas en `wrangler.toml` y redesplegar
En [`C:\Users\52445\residentassist-cloud\wrangler.toml`](file:///C:/Users/52445/residentassist-cloud/wrangler.toml) (con autorización del médico):
- Cambia `EMAIL_MODE = "disabled"` → `"resend"`
- Cambia `STRIPE_MODE = "disabled"` → `"test"` (para ensayo con tarjeta de prueba) o `"live"` (para cobro real)
- Verifica `ADMIN_EMAILS = "edgargm331@gmail.com"` (para consultar `pilotBoard` en `/v1/telemetry/summary`)
- Deja `WHATSAPP_MODE`, `PAC_MODE` y `PSC_MODE` en `"disabled"` durante el piloto.

Redespliega y valida salud:
```powershell
Set-Location C:\Users\52445\residentassist-cloud
& npx.cmd wrangler deploy
node -e "fetch('https://residentassist-cloud.edgargm331.workers.dev/v1/health').then(r=>r.json()).then(console.log)"
```

## 4. Prueba de humo previa a invitar colegas (5 minutos)
1. Abre `https://residentassist.app/diagnostico/`, contesta 5 preguntas y sigue el enlace a **Pase Temporada ENARM ($899 único)** (`/acceso/?modo=registro&plan=enarm&interval=season`).
2. Registra una cuenta de prueba (`edgargm331@gmail.com`), verifica llegada del OTP en 10 s y entra al Hub `v0.27`.
3. En **Ajustes → Piloto cerrado**, activa la casilla opt-in de telemetría en nube y abre `ENARM Assist`; pulsa **«Consultar resumen nube / piloto»** y confirma `myEventsCount >= 1` y visibilidad de `pilotBoard`.
4. Prueba un pago completo (Stripe Checkout en modo `test` o cobro real de `$899 MXN`) y confirma que el Hub muestra plan activo `ENARM Pro`.

## 5. Regla de decisión al Día 45 (Go / Pivot)
Consulta `GET /v1/telemetry/summary` desde tu sesión de administrador (`edgargm331@gmail.com`):
- **GO (`gateDecision === "go"`):** `≥ 30 %` de retención activa en Semana 4 (`retentionW4Pct`) **y** `≥ 10 %` conversión pagada (`paidConversionPct`) sobre cohorte piloto (`≥ 10` usuarios con telemetría opt-in). Luz verde para refactor selectivo de las apps ganadoras y dictamen jurídico final.
- **PIVOT (`gateDecision === "pivot_review"`):** ajustar propuesta de valor/precio con entrevistas breves antes de invertir en reescrituras o módulos de consultorio.
