# Guía para activar Google, Apple y Microsoft en Resident Assist

El código de acceso obligatorio (frontend + backend `residentassist-cloud v1.6.0`) ya está listo. Para que los botones **Continuar con Google**, **Continuar con Apple** y **Continuar con Microsoft** entren en producción solo falta dar de alta las llaves en cada plataforma y cargarlas como **Secrets** en Cloudflare.

> **Privacidad clínica:** Google, Apple y Microsoft únicamente verifican tu identidad al iniciar sesión. **Nunca** reciben pacientes, diagnósticos, notas ni recetas; el expediente sigue cifrado solo en el equipo del médico.

## URLs de retorno (Callback) que debes registrar

| Proveedor | Costo | Redirect URI / Callback exacto |
|---|---|---|
| **Google** | Gratis | `https://residentassist-cloud.edgargm331.workers.dev/v1/auth/oauth/google/callback` |
| **Microsoft** | Gratis | `https://residentassist-cloud.edgargm331.workers.dev/v1/auth/oauth/microsoft/callback` |
| **Apple** | Apple Developer ($99 USD/año) | `https://residentassist-cloud.edgargm331.workers.dev/v1/auth/oauth/apple/callback` |

---

## 1. Google (5 minutos · Gratis)
1. Entra a [Google Cloud Console → APIs y servicios → Pantalla de consentimiento de OAuth](https://console.cloud.google.com/apis/credentials/consent) y crea un proyecto (ej. `Resident Assist`) en modo **Externo**.
2. Nombre de la app: **Resident Assist**, dominio autorizado: `residentassist.app` y `workers.dev`. Alcances: `openid`, `email`, `profile`.
3. Ve a **Credenciales → Crear credenciales → ID de cliente de OAuth → Aplicación web**.
4. En **URI de redireccionamiento autorizados** agrega:
   `https://residentassist-cloud.edgargm331.workers.dev/v1/auth/oauth/google/callback`
5. Copia el **Client ID** y el **Client Secret**.

## 2. Microsoft (5 minutos · Gratis)
1. Entra a [Microsoft Entra Admin Center → Registros de aplicaciones](https://entra.microsoft.com/#view/Microsoft_AAD_RegisteredApps/ApplicationsListBlade) → **Nuevo registro**.
2. Nombre: **Resident Assist**.
3. Tipos de cuenta compatibles: **Cuentas en cualquier directorio organizativo y cuentas personales de Microsoft** (para que funcionen Outlook, Hotmail, Live y cuentas universitarias/hospitalarias).
4. En **URI de redirección (Web)** pon:
   `https://residentassist-cloud.edgargm331.workers.dev/v1/auth/oauth/microsoft/callback`
5. Copia el **Application (client) ID**.
6. En **Certificados y secretos → Nuevo secreto de cliente**, crea uno y copia el **Valor** (Client Secret).

## 3. Apple (Requiere cuenta Apple Developer)
1. En [Apple Developer → Certificates, Identifiers & Profiles → Identifiers](https://developer.apple.com/account/resources/identifiers/list):
   - Crea un **App ID** (ej. `app.residentassist.id`) y activa **Sign in with Apple**.
   - Crea un **Services ID** (ej. `app.residentassist.web`), activa **Sign in with Apple → Configure**:
     - Primary App ID: el anterior.
     - Domains and Subdomains: `residentassist-cloud.edgargm331.workers.dev`
     - Return URLs: `https://residentassist-cloud.edgargm331.workers.dev/v1/auth/oauth/apple/callback`
2. En **Keys → +**, crea una llave con **Sign in with Apple** habilitado, descarga el archivo `.p8` y anota el **Key ID** (10 caracteres) y tu **Team ID** (10 caracteres, esquina superior derecha).

---

## 4. Cargar las llaves en Cloudflare y publicar `residentassist-cloud v1.6.0`

Desde PowerShell en `C:\Users\52445\residentassist-cloud` (puedes activar primero solo Google y Microsoft, y sumar Apple después; los que no tengan llaves fallan cerrado de forma limpia):

```powershell
# 1) Aplicar migraciones pendientes en D1 (0005, 0006 y 0007_oauth_identities)
npx.cmd wrangler d1 migrations apply residentassist-cloud-db --remote

# 2) Cargar secretos de Google
npx.cmd wrangler secret put GOOGLE_OAUTH_CLIENT_ID
npx.cmd wrangler secret put GOOGLE_OAUTH_CLIENT_SECRET

# 3) Cargar secretos de Microsoft
npx.cmd wrangler secret put MICROSOFT_OAUTH_CLIENT_ID
npx.cmd wrangler secret put MICROSOFT_OAUTH_CLIENT_SECRET

# 4) Cargar secretos de Apple (cuando tengas Apple Developer)
npx.cmd wrangler secret put APPLE_OAUTH_CLIENT_ID
npx.cmd wrangler secret put APPLE_TEAM_ID
npx.cmd wrangler secret put APPLE_KEY_ID
Get-Content .\AuthKey_XXXXXXXXXX.p8 -Raw | npx.cmd wrangler secret put APPLE_PRIVATE_KEY

# 5) Publicar el Worker
npx.cmd wrangler deploy
```

Para comprobar que quedaron activos (sin mostrar ningún secreto):
```powershell
Invoke-RestMethod https://residentassist-cloud.edgargm331.workers.dev/v1/auth/providers
```
Debe mostrar `google: true`, `microsoft: true`, `apple: true`.
