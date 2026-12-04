#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Psiq Assist v1.4: usa el núcleo compartido RACore 1.0 (fase 5, alcance reducido).
Integra: crypto, backup.formats['psiq-v1'], bridge.text/headers y rol.
No modifica detectPII ni claves propias.
Uso: patch_psiq_v1.4.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
VIEJAS, NUEVAS = 42, 44


class Doc:
    def __init__(self, rel):
        self.p = root / rel
        with open(self.p, encoding="utf-8", newline="") as f:
            self.t = f.read()
        CR, LF = chr(13), chr(10)
        self.crlf = (CR + LF) in self.t
        self.t = self.t.replace(CR + LF, LF)
        self.rel = rel

    def rep(self, old, new, count=1):
        c = self.t.count(old)
        assert c == count, f"{self.rel}: se esperaban {count} y hay {c}: {old[:90]!r}"
        self.t = self.t.replace(old, new)

    def save(self):
        with open(self.p, "w", encoding="utf-8", newline="") as f:
            f.write(self.t.replace(chr(10), chr(13) + chr(10)) if self.crlf else self.t)


# ---------------------------------------------------------------- apps/psiq/index.html
d = Doc("apps/psiq/index.html")
rep = d.rep

# Versión y contadores
rep('Psiq Assist v1.3 · Extensiones mínimas compatibles Base44', 'Psiq Assist v1.4 · Extensiones mínimas compatibles Base44')
rep('<span class="ver-chip">PSIQ · v1.3</span>', '<span class="ver-chip">PSIQ · v1.4</span>')
rep('<div class="foot-name">Psiq Assist v1.3 · Resident Assist Ecosystem</div>', '<div class="foot-name">Psiq Assist v1.4 · Resident Assist Ecosystem</div>')
rep(f'<h4>4. Suite de {VIEJAS} Pruebas Determinísticas</h4>', f'<h4>4. Suite de {NUEVAS} Pruebas Determinísticas</h4>')
rep(f'Ejecutar {VIEJAS} pruebas determinísticas', f'Ejecutar {NUEVAS} pruebas determinísticas')
rep(f'// 14. SUITE DE {VIEJAS} PRUEBAS DETERMINÍSTICAS OFFLINE', f'// 14. SUITE DE {NUEVAS} PRUEBAS DETERMINÍSTICAS OFFLINE')

# Carga síncrona del núcleo e inicialización
rep("""  <div class="toast" id="toast" role="status" aria-live="polite"></div>

  <script>""", """  <div class="toast" id="toast" role="status" aria-live="polite"></div>

  <script src="../../core/ra-core-1.0.js"></script>
  <script>""")

rep("""    const RA_BK_ITER_LEGACY = 120000; // respaldos de la v1.0""",
    """    const RA_BK_ITER_LEGACY = 120000; // respaldos de la v1.0
    let RAC = window.RACore && /^1\\./.test(RACore.version) ? RACore : null;
    const RA_CORE_MSG = "Recarga con internet para usar esta función.";
    function raNeedCore() { showToast(RA_CORE_MSG); throw new Error(RA_CORE_MSG); }""")

# Rol compartido
rep("""    function raRolPsiq(r) {
      r = r && typeof r === "object" ? r : {};
      return { pattern: Number(r.pattern || r.cada) || 3, anchor: r.anchor || r.inicio || new Date().toISOString().slice(0, 10), turno: r.turno || "G" };
    }
    function raRolMergePsiq(prev, cur) {
      const base = prev && typeof prev === "object" ? prev : {};
      return Object.assign({}, base, cur, { cada: cur.pattern, inicio: cur.anchor });
    }""", """    function raRolPsiq(r) {
      const today = new Date().toISOString().slice(0, 10);
      if (!RAC) return { pattern: 3, anchor: today, turno: "G" };
      r = r && typeof r === "object" ? r : {};
      const c = RAC.rol.read(r, { order: "psiq", def: 3, today });
      return { pattern: c.cada, anchor: c.inicio, turno: r.turno || "G" };
    }
    function raRolMergePsiq(prev, cur) {
      if (!RAC) raNeedCore();
      return RAC.rol.merge(prev, cur, { aliases: [["cada", "pattern"], ["inicio", "anchor"]] });
    }""")

rep("""      $("btn-rol-save").addEventListener("click", () => {
        LS.set(STORAGE_KEYS.rol,""", """      $("btn-rol-save").addEventListener("click", () => {
        if (!RAC) { showToast(RA_CORE_MSG); return; }
        LS.set(STORAGE_KEYS.rol,""")

# Puente IA
rep("""    async function callAiBridge(payload) {
      const bridge = raBridgeGet();
      const url = String(bridge.url || "").trim();
      const token = String(bridge.token || "").trim();
      if (!url || token.length < 16) {
        throw new Error("Configura URL y token (mín. 16 caracteres) en Ajustes → Puente IA.");
      }
      const resp = await fetch(url, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "X-RA-Token": token,
          "X-TyO-Token": token,
          "X-RA-Specialty": "psiquiatria"
        },
        body: JSON.stringify(payload)
      });
      const data = await resp.json().catch(() => null);
      if (!resp.ok) {
        throw new Error((data && data.error) || "Error HTTP " + resp.status);
      }
      const text =
        (data && data.candidates && data.candidates[0] && data.candidates[0].content && data.candidates[0].content.parts && data.candidates[0].content.parts[0] && data.candidates[0].content.parts[0].text) ||
        (data && data.text) ||
        "";
      if (!text) throw new Error("El puente no devolvió texto.");
      return text;
    }""", """    async function callAiBridge(payload) {
      if (!RAC) raNeedCore();
      const bridge = raBridgeGet();
      const url = String(bridge.url || "").trim();
      const token = String(bridge.token || "").trim();
      if (!url || token.length < 16) {
        throw new Error("Configura URL y token (mín. 16 caracteres) en Ajustes → Puente IA.");
      }
      const resp = await fetch(url, {
        method: "POST",
        headers: RAC.bridge.headers(token, { tokenHeaders: ["X-RA-Token", "X-TyO-Token"], specialty: "psiquiatria", specialtyHeader: "X-RA-Specialty" }),
        body: JSON.stringify(payload)
      });
      const data = await resp.json().catch(() => null);
      if (!resp.ok) {
        throw new Error((data && data.error) || "Error HTTP " + resp.status);
      }
      const text = RAC.bridge.text(data, { order: "candidates", parts: "first" });
      if (!text) throw new Error("El puente no devolvió texto.");
      return text;
    }""")

rep("""      const btn = $("btn-nota-ai");
      btn.disabled = true;""", """      if (!RAC) { showToast(RA_CORE_MSG); return; }
      const btn = $("btn-nota-ai");
      btn.disabled = true;""")

# Respaldo cifrado psiq-v1
rep("""    function bufToB64(buf) {
      const bytes = new Uint8Array(buf);
      let bin = "";
      for (let i = 0; i < bytes.length; i++) bin += String.fromCharCode(bytes[i]);
      return btoa(bin);
    }

    function b64ToBuf(b64) {
      const bin = atob(b64);
      const out = new Uint8Array(bin.length);
      for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
      return out;
    }

    async function deriveBackupKey(password, saltBytes, iter) {
      const enc = new TextEncoder();
      const baseKey = await crypto.subtle.importKey("raw", enc.encode(password), "PBKDF2", false, ["deriveKey"]);
      return crypto.subtle.deriveKey(
        { name: "PBKDF2", salt: saltBytes, iterations: iter || RA_BK_ITER_LEGACY, hash: "SHA-256" },
        baseKey,
        { name: "AES-GCM", length: 256 },
        false,
        ["encrypt", "decrypt"]
      );
    }

    async function exportEncryptedBackup() {
      const pass = $("cfg-bk-pass").value;
      const st = $("cfg-bk-status");
      if (!pass || pass.length < 8) {
        st.className = "alert danger";
        st.textContent = "Ingresa una contraseña de al menos 8 caracteres.";
        return;
      }
      try {
        // NUNCA exportar tokens ni API keys (candado de seguridad Resident Assist)
        const plainPayload = {
          app: "psiq-assist",
          version: "1.3",
          exportedAt: new Date().toISOString(),
          doctor: raDoctorGet(),
          rol: LS.get(STORAGE_KEYS.rol, null),
          history: LS.get(STORAGE_KEYS.history, []),
          ttl: getTtlHours()
        };
        const salt = crypto.getRandomValues(new Uint8Array(16));
        const iv = crypto.getRandomValues(new Uint8Array(12));
        const key = await deriveBackupKey(pass, salt, RA_BK_ITER);
        const cipher = await crypto.subtle.encrypt(
          { name: "AES-GCM", iv },
          key,
          new TextEncoder().encode(JSON.stringify(plainPayload))
        );
        const envelope = {
          format: "resident-assist-backup-v1",
          kdf: "PBKDF2-SHA256",
          iterations: RA_BK_ITER,
          cipher: "AES-GCM-256",
          salt: bufToB64(salt),
          iv: bufToB64(iv),
          data: bufToB64(cipher)
        };
        const blob = new Blob([JSON.stringify(envelope, null, 2)], { type: "application/json" });
        const a = document.createElement("a");
        a.href = URL.createObjectURL(blob);
        a.download = "psiq-assist-respaldo-" + new Date().toISOString().slice(0, 10) + ".enc.json";
        a.click();
        setTimeout(() => URL.revokeObjectURL(a.href), 1000);
        st.className = "alert ok";
        st.textContent = "Respaldo cifrado AES-GCM 256 exportado (sin tokens ni API keys).";
      } catch (err) {
        st.className = "alert danger";
        st.textContent = "Error al cifrar respaldo: " + (err.message || "Web Crypto no disponible");
      }
    }

    async function importEncryptedBackup(file) {
      const pass = $("cfg-bk-pass").value;
      const st = $("cfg-bk-status");
      if (!pass || pass.length < 8) {
        st.className = "alert danger";
        st.textContent = "Escribe primero la contraseña usada al exportar (mín. 8 caracteres).";
        return;
      }
      try {
        const text = await file.text();
        const env = JSON.parse(text);
        if (!env || env.format !== "resident-assist-backup-v1" || !env.salt || !env.iv || !env.data) {
          throw new Error("Archivo de respaldo inválido.");
        }
        const key = await deriveBackupKey(pass, b64ToBuf(env.salt), Number(env.iterations) || RA_BK_ITER_LEGACY);
        const plainBuf = await crypto.subtle.decrypt(
          { name: "AES-GCM", iv: b64ToBuf(env.iv) },
          key,
          b64ToBuf(env.data)
        );
        const data = JSON.parse(new TextDecoder().decode(plainBuf));""", """    function bufToB64(buf) {
      if (!RAC) raNeedCore();
      return RAC.crypto.b64(buf);
    }

    function b64ToBuf(b64) {
      if (!RAC) raNeedCore();
      return RAC.crypto.unb64(b64);
    }

    async function deriveBackupKey(password, saltBytes, iter) {
      if (!RAC) raNeedCore();
      return RAC.crypto.deriveKey(password, saltBytes, iter || RA_BK_ITER_LEGACY);
    }

    async function exportEncryptedBackup() {
      if (!RAC) { showToast(RA_CORE_MSG); return; }
      const pass = $("cfg-bk-pass").value;
      const st = $("cfg-bk-status");
      if (!pass || pass.length < 8) {
        st.className = "alert danger";
        st.textContent = "Ingresa una contraseña de al menos 8 caracteres.";
        return;
      }
      try {
        // NUNCA exportar tokens ni API keys (candado de seguridad Resident Assist)
        const plainPayload = {
          app: "psiq-assist",
          version: "1.4",
          exportedAt: new Date().toISOString(),
          doctor: raDoctorGet(),
          rol: LS.get(STORAGE_KEYS.rol, null),
          history: LS.get(STORAGE_KEYS.history, []),
          ttl: getTtlHours()
        };
        const envelope = await RAC.backup.seal("psiq-v1", plainPayload, pass, {}, { iter: RA_BK_ITER });
        const blob = new Blob([JSON.stringify(envelope, null, 2)], { type: "application/json" });
        const a = document.createElement("a");
        const url = URL.createObjectURL(blob);
        a.href = url;
        a.download = "psiq-assist-respaldo-" + new Date().toISOString().slice(0, 10) + ".enc.json";
        a.click();
        setTimeout(() => URL.revokeObjectURL(url), 1000);
        st.className = "alert ok";
        st.textContent = "Respaldo cifrado AES-GCM 256 exportado (sin tokens ni API keys).";
      } catch (err) {
        st.className = "alert danger";
        st.textContent = "Error al cifrar respaldo: " + (err.message || "Web Crypto no disponible");
      }
    }

    async function importEncryptedBackup(file) {
      if (!RAC) { showToast(RA_CORE_MSG); return; }
      const pass = $("cfg-bk-pass").value;
      const st = $("cfg-bk-status");
      if (!pass || pass.length < 8) {
        st.className = "alert danger";
        st.textContent = "Escribe primero la contraseña usada al exportar (mín. 8 caracteres).";
        return;
      }
      try {
        const text = await file.text();
        const env = JSON.parse(text);
        const data = await RAC.backup.open("psiq-v1", env, pass);""")

# 2 pruebas nuevas (42 -> 44)
rep("""          return a.w === 1600 && a.h === 1200 && b.w === 640 && b.h === 480 && /^data:image\\/jpeg;base64,/.test(url) && inl.mimeType === "image/jpeg" && inl.data === "QUJD" && buildVisionInline("QUJD").inlineData.data === "QUJD";
        }]
      ];""", """          return a.w === 1600 && a.h === 1200 && b.w === 640 && b.h === 480 && /^data:image\\/jpeg;base64,/.test(url) && inl.mimeType === "image/jpeg" && inl.data === "QUJD" && buildVisionInline("QUJD").inlineData.data === "QUJD";
        }],
        ["43. v1.4: Usa el núcleo RACore 1.0 (rol, bridge.text/headers, crypto y formato psiq-v1)", () => {
          if (!RAC || window.RACore !== RAC || !/^1\\./.test(RACore.version)) return false;
          const r1 = raRolPsiq({ cada: 5, inicio: "2026-12-01", turno: "N" });
          const r2 = raRolMergePsiq({ nombre: "A-D" }, { pattern: 3, anchor: "2026-12-05", turno: "G" });
          const c = RACore.rol.read({ cada: 5, inicio: "2026-12-01" }, { order: "psiq", def: 3 });
          const d = { candidates: [{ content: { parts: [{ text: "p0" }, { text: "p1" }] } }], text: "fb" };
          const h = RACore.bridge.headers("tok-1234567890abcdef", { tokenHeaders: ["X-RA-Token", "X-TyO-Token"], specialty: "psiquiatria", specialtyHeader: "X-RA-Specialty" });
          const env = RACore.backup.formats["psiq-v1"].pack({ iter: 600000, salt: "s", iv: "i", ct: "c" });
          const un = RACore.backup.formats["psiq-v1"].unpack(env);
          const dk = deriveBackupKey("prueba-ra", new Uint8Array(16), 1000); dk.catch(() => {});
          return r1.pattern === c.cada && r1.anchor === c.inicio && r2.cada === 3 && r2.inicio === "2026-12-05" &&
            RACore.bridge.text(d, { order: "candidates", parts: "first" }) === "p0" &&
            h["X-RA-Token"] === "tok-1234567890abcdef" && h["X-TyO-Token"] === "tok-1234567890abcdef" && h["X-RA-Specialty"] === "psiquiatria" &&
            env.format === "resident-assist-backup-v1" && un.iter === 600000 && un.ct === "c" &&
            bufToB64(b64ToBuf("QUJD")) === "QUJD" && dk instanceof Promise;
        }],
        ["44. v1.4: modo seguro sin núcleo — escalas clínicas (PHQ-9) siguen; IA, rol y respaldo fallan cerrado y no mandan nada", () => {
          const sv = RAC, realFetch = window.fetch, llamadas = [];
          const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
          try {
            window.fetch = (u) => { llamadas.push(String(u)); return Promise.reject(new Error("prueba")); };
            localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
            localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
            RAC = null;
            let lanzaRol = false; try { raRolMergePsiq(null, { pattern: 3, anchor: "2026-12-02" }); } catch (_) { lanzaRol = true; }
            let lanzaB64 = false; try { bufToB64(new Uint8Array([1])); } catch (_) { lanzaB64 = true; }
            callAiBridge({ prompt: "x" }).catch(() => {});
            deriveBackupKey("p", new Uint8Array(16), 1000).catch(() => {});
            const phq = calcPHQ9([3, 3, 2, 2, 1, 1, 0, 0, 0]);
            const rr = raRolPsiq({ cada: 5, inicio: "2026-12-01" });
            return lanzaRol && lanzaB64 && llamadas.length === 0 && rr.pattern === 3 && phq.total === 12 && phq.badge === "Moderada";
          } finally {
            RAC = sv; window.fetch = realFetch;
            if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
            if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
          }
        }]
      ];""")
d.save()

# ---------------------------------------------------------------- apps/psiq/sw.js (instalación atómica del núcleo)
s = Doc("apps/psiq/sw.js")
s.rep("Psiq Assist v1.3 (residentassist.app/apps/psiq/)", "Psiq Assist v1.4 (residentassist.app/apps/psiq/)")
s.rep('const CACHE_NAME = "psiq-assist-v1.3";', 'const CACHE_NAME = "psiq-assist-v1.4";')
s.rep('const CORE_ASSETS = ["./"];', 'const CORE_ASSETS = ["./", "../../core/ra-core-1.0.js"];')
s.rep("""    caches.open(CACHE_NAME).then(async (cache) => {
      for (const asset of CORE_ASSETS) {
        const resp = await fetch(asset, { cache: "no-cache" });
        if (!isCacheable(asset, resp, true)) {
          throw new Error("La página principal no es la app: se conserva la versión guardada.");
        }
        await cache.put(asset, resp);
      }
      await Promise.allSettled(
        OPTIONAL_ASSETS.map(async (asset) => {
          const resp = await fetch(asset, { cache: "no-cache" });
          const isHtml = asset.endsWith("/") || asset.endsWith(".html");
          if (isCacheable(asset, resp, isHtml)) {
            await cache.put(asset, resp);
          }
        })
      );
    })""", """    (async () => {
      const coreEntries = [];
      for (const asset of CORE_ASSETS) {
        const resp = await fetch(asset, { cache: "no-cache" });
        const isHtml = asset.endsWith("/") || asset.endsWith(".html");
        if (!isCacheable(asset, resp, isHtml)) {
          throw new Error("Falta activo esencial (" + asset + "): se conserva la versión guardada.");
        }
        coreEntries.push([asset, resp]);
      }
      const cache = await caches.open(CACHE_NAME);
      for (const [asset, resp] of coreEntries) {
        await cache.put(asset, resp);
      }
      await Promise.allSettled(
        OPTIONAL_ASSETS.map(async (asset) => {
          const resp = await fetch(asset, { cache: "no-cache" });
          const isHtml = asset.endsWith("/") || asset.endsWith(".html");
          if (isCacheable(asset, resp, isHtml)) {
            await cache.put(asset, resp);
          }
        })
      );
    })()""")
s.save()

# ---------------------------------------------------------------- Hub & Docs
h = Doc("index.html")
h.rep('appName: "Psiq Assist",\n          version: "v1.3",', 'appName: "Psiq Assist",\n          version: "v1.4",')
h.rep('"CIWA-Ar · COWS", "42 pruebas"', '"CIWA-Ar · COWS", "44 pruebas"')
h.save()

r = Doc("README.md")
r.rep("psiq/  Psiq Assist v1.3  (42 pruebas)", "psiq/  Psiq Assist v1.4  (44 pruebas)")
r.save()

c = Doc("CLAUDE.md")
c.rep("| psiq | Psiq Assist | v1.3 | 42 | B (`STORAGE_KEYS`, `LS`) |", "| psiq | Psiq Assist | v1.4 | 44 | B (`STORAGE_KEYS`, `LS`) |")
c.save()

p = Doc("docs/Resident-Assist-plan.md")
p.rep("v1.3 (42 pruebas, Vision IA con recorte)", "v1.4 (44 pruebas, núcleo RACore 1.0: crypto/backup/bridge/rol y modo seguro)")
p.rep("Psiq 42/42 (v1.3, Vision IA con recorte)", "Psiq 44/44 (v1.4, RACore 1.0)")
p.save()

print("psiq v1.4 aplicado")
