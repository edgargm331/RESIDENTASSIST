#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Geri Assist v1.3: usa el núcleo compartido RACore 1.0 (fase 5, alcance reducido).
Integra: crypto, backup.formats['geri-v1'], bridge.text/headers, rol y keys.migrateLegacy.
No modifica GERI.detectPII ni claves propias.
Uso: patch_geri_v1.3.py <repo residentassist>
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


# ---------------------------------------------------------------- apps/geri/index.html
d = Doc("apps/geri/index.html")
rep = d.rep

rep('Geri Assist v1.2 · Arquitectura Base44 (Resident Assist)', 'Geri Assist v1.3 · Arquitectura Base44 (Resident Assist)')
rep('<span class="ver-chip">GERI · v1.2</span>', '<span class="ver-chip">GERI · v1.3</span>')
rep('<p class="foot-name">Geri Assist v1.2 · Resident Assist (residentassist.app)</p>', '<p class="foot-name">Geri Assist v1.3 · Resident Assist (residentassist.app)</p>')
rep(f'<h4>Autodiagnóstico Clínico Determinístico ({VIEJAS} pruebas)</h4>', f'<h4>Autodiagnóstico Clínico Determinístico ({NUEVAS} pruebas)</h4>')
rep(f'Ejecutar {VIEJAS} pruebas determinísticas', f'Ejecutar {NUEVAS} pruebas determinísticas')
rep(f'// 14. SUITE DE {VIEJAS} PRUEBAS DETERMINÍSTICAS OFFLINE', f'// 14. SUITE DE {NUEVAS} PRUEBAS DETERMINÍSTICAS OFFLINE')

# Carga síncrona del núcleo e inicialización
rep("""  <div id="toast" class="toast" role="status" aria-live="polite"></div>
  <script>""", """  <div id="toast" class="toast" role="status" aria-live="polite"></div>
  <script src="../../core/ra-core-1.0.js"></script>
  <script>""")

rep("""    const RA_BK_ITER_LEGACY = 120000; // respaldos de la v1.0""",
    """    const RA_BK_ITER_LEGACY = 120000; // respaldos de la v1.0
    let RAC = window.RACore && /^1\\./.test(RACore.version) ? RACore : null;
    const RA_CORE_MSG = "Recarga con internet para usar esta función.";
    function raNeedCore() { showToast(RA_CORE_MSG); throw new Error(RA_CORE_MSG); }""")

# Rol y migración
rep("""    function raRolGeri(r) {
      if (!r || typeof r !== "object") return null;
      const start = r.inicio || r.anchor || r.start || "";
      if (!start) return null;
      return { start, freq: Number(r.cada || r.pattern || r.freq) || 4, sede: r.sede || "", hora: r.hora || "07:00" };
    }
    function raRolMergeGeri(prev, cur) {
      const base = prev && typeof prev === "object" ? prev : {};
      return Object.assign({}, base, cur, { cada: cur.freq, inicio: cur.start, pattern: cur.freq, anchor: cur.start });
    }""", """    function raRolGeri(r) {
      if (!RAC) return null;
      const c = RAC.rol.read(r, { order: "geri", requireInicio: true });
      if (!c) return null;
      return { start: c.inicio, freq: c.cada, sede: r.sede || "", hora: r.hora || "07:00" };
    }
    function raRolMergeGeri(prev, cur) {
      if (!RAC) raNeedCore();
      return RAC.rol.merge(prev, cur, { aliases: [["cada", "freq"], ["inicio", "start"], ["pattern", "freq"], ["anchor", "start"]] });
    }""")

rep("""    function raMigrateLegacy() {
      try {
        if (location.pathname.indexOf("/apps/") !== -1) return;
        RA_LEGACY.forEach(([oldK, newK]) => {
          const v = localStorage.getItem(oldK);
          if (v === null || localStorage.getItem(newK) !== null) return;
          localStorage.setItem(newK, v);
          if (localStorage.getItem(newK) === v) localStorage.removeItem(oldK);
        });
      } catch (_) {}
    }""", """    function raMigrateLegacy() {
      try {
        if (!RAC) return;
        RAC.keys.migrateLegacy(RA_LEGACY, location.pathname, localStorage);
      } catch (_) {}
    }""")

rep("""      $("btn-rol-save").addEventListener("click", () => {
        const start = $("rol-start").value;""", """      $("btn-rol-save").addEventListener("click", () => {
        if (!RAC) { showToast(RA_CORE_MSG); return; }
        const start = $("rol-start").value;""")

# Puente IA
rep("""    async function callWorkerAI(payload) {
      const cfg = raAiGet();
      const url = String(cfg.url || "").trim().replace(/\\/+$/, "");
      const token = String(cfg.token || "").trim();
      if (!url || !token) {
        throw new Error("Configura primero la URL del Worker y el Token en Ajustes.");
      }
      const resp = await fetch(url + "/api/ai", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "X-RA-Token": token,
          "X-TyO-Token": token,
          "X-RA-Specialty": "geriatria"
        },
        body: JSON.stringify(Object.assign({ specialty: "geriatria" }, payload))
      });
      const data = await resp.json().catch(() => ({}));
      if (!resp.ok) {
        throw new Error(data.error || ("Error HTTP " + resp.status));
      }
      const text = data.text || (data.candidates && data.candidates[0] && data.candidates[0].content && data.candidates[0].content.parts && data.candidates[0].content.parts[0] && data.candidates[0].content.parts[0].text) || "";
      if (!text) throw new Error("Respuesta vacía del puente IA.");
      return text;
    }""", """    async function callWorkerAI(payload) {
      if (!RAC) raNeedCore();
      const cfg = raAiGet();
      const url = RAC.bridge.normalizeUrl(cfg.url);
      const token = String(cfg.token || "").trim();
      if (!url || !token) {
        throw new Error("Configura primero la URL del Worker y el Token en Ajustes.");
      }
      const resp = await fetch(url + "/api/ai", {
        method: "POST",
        headers: RAC.bridge.headers(token, { tokenHeaders: ["X-RA-Token", "X-TyO-Token"], specialty: "geriatria", specialtyHeader: "X-RA-Specialty" }),
        body: JSON.stringify(Object.assign({ specialty: "geriatria" }, payload))
      });
      const data = await resp.json().catch(() => ({}));
      if (!resp.ok) {
        throw new Error(data.error || ("Error HTTP " + resp.status));
      }
      const text = RAC.bridge.text(data, { order: "text", parts: "first" });
      if (!text) throw new Error("Respuesta vacía del puente IA.");
      return text;
    }""")

rep("""      if (pii.length) {
        showToast("Elimina PII detectada (" + pii.join(", ") + ") antes de enviar a IA.");
        return;
      }""", """      if (pii.length) {
        showToast("Elimina PII detectada (" + pii.join(", ") + ") antes de enviar a IA.");
        return;
      }
      if (!RAC) { showToast(RA_CORE_MSG); return; }""")

# Respaldo cifrado geri-v1
rep("""    function bytesToB64(bytes) {
      let bin = "";
      for (let i = 0; i < bytes.length; i++) bin += String.fromCharCode(bytes[i]);
      return btoa(bin);
    }

    function b64ToBytes(b64) {
      const bin = atob(b64);
      const out = new Uint8Array(bin.length);
      for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
      return out;
    }

    async function deriveAesKey(password, salt, iter) {
      const enc = new TextEncoder();
      const keyMat = await crypto.subtle.importKey("raw", enc.encode(password), "PBKDF2", false, ["deriveKey"]);
      return crypto.subtle.deriveKey(
        { name: "PBKDF2", salt, iterations: iter || RA_BK_ITER_LEGACY, hash: "SHA-256" },
        keyMat,
        { name: "AES-GCM", length: 256 },
        false,
        ["encrypt", "decrypt"]
      );
    }

    async function exportEncryptedBackup() {
      const pass = ($("cfg-bk-pass").value || "").trim();
      if (pass.length < 8) {
        showToast("Usa una contraseña de al menos 8 caracteres.");
        return;
      }
      if (!window.crypto || !crypto.subtle) {
        showToast("WebCrypto requiere contexto seguro (HTTPS o localhost).");
        return;
      }
      // Excluye estrictamente tokens, API keys y fichas PII
      const payload = {
        app: "geri-assist",
        version: "1.2",
        exportedAt: new Date().toISOString(),
        theme: localStorage.getItem(KEYS.THEME) || "dark",
        doc: lsGet(KEYS.DOC, null),
        rol: lsGet(KEYS.ROL, null)
      };
      const salt = crypto.getRandomValues(new Uint8Array(16));
      const iv = crypto.getRandomValues(new Uint8Array(12));
      const key = await deriveAesKey(pass, salt, RA_BK_ITER);
      const cipher = await crypto.subtle.encrypt({ name: "AES-GCM", iv }, key, new TextEncoder().encode(JSON.stringify(payload)));
      const bundle = {
        format: "ra_v1_aes_gcm_256",
        iterations: RA_BK_ITER,
        salt: bytesToB64(salt),
        iv: bytesToB64(iv),
        data: bytesToB64(new Uint8Array(cipher))
      };
      const blob = new Blob([JSON.stringify(bundle, null, 2)], { type: "application/json" });
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "geri-assist-respaldo-cifrado.json";
      a.click();
      setTimeout(() => URL.revokeObjectURL(a.href), 1500);
      showToast("Respaldo AES-GCM 256 exportado (sin tokens ni API keys).");
    }

    async function importEncryptedBackup(file) {
      const pass = ($("cfg-bk-pass").value || "").trim();
      if (!file || pass.length < 8) {
        showToast("Escribe primero la contraseña del respaldo (>=8 caracteres).");
        return;
      }
      try {
        const text = await file.text();
        const bundle = JSON.parse(text);
        if (bundle.format !== "ra_v1_aes_gcm_256") throw new Error("Formato de respaldo no reconocido.");
        const key = await deriveAesKey(pass, b64ToBytes(bundle.salt), Number(bundle.iterations) || RA_BK_ITER_LEGACY);
        const plainBuf = await crypto.subtle.decrypt({ name: "AES-GCM", iv: b64ToBytes(bundle.iv) }, key, b64ToBytes(bundle.data));
        const payload = JSON.parse(new TextDecoder().decode(plainBuf));""", """    function bytesToB64(bytes) {
      if (!RAC) raNeedCore();
      return RAC.crypto.b64(bytes);
    }

    function b64ToBytes(b64) {
      if (!RAC) raNeedCore();
      return RAC.crypto.unb64(b64);
    }

    async function deriveAesKey(password, salt, iter) {
      if (!RAC) raNeedCore();
      return RAC.crypto.deriveKey(password, salt, iter || RA_BK_ITER_LEGACY);
    }

    async function exportEncryptedBackup() {
      if (!RAC) { showToast(RA_CORE_MSG); return; }
      const pass = ($("cfg-bk-pass").value || "").trim();
      if (pass.length < 8) {
        showToast("Usa una contraseña de al menos 8 caracteres.");
        return;
      }
      if (!window.crypto || !crypto.subtle) {
        showToast("WebCrypto requiere contexto seguro (HTTPS o localhost).");
        return;
      }
      // Excluye estrictamente tokens, API keys y fichas PII
      const payload = {
        app: "geri-assist",
        version: "1.3",
        exportedAt: new Date().toISOString(),
        theme: localStorage.getItem(KEYS.THEME) || "dark",
        doc: lsGet(KEYS.DOC, null),
        rol: lsGet(KEYS.ROL, null)
      };
      const bundle = await RAC.backup.seal("geri-v1", payload, pass, {}, { iter: RA_BK_ITER });
      const blob = new Blob([JSON.stringify(bundle, null, 2)], { type: "application/json" });
      const a = document.createElement("a");
      const url = URL.createObjectURL(blob);
      a.href = url;
      a.download = "geri-assist-respaldo-cifrado.json";
      a.click();
      setTimeout(() => URL.revokeObjectURL(url), 1500);
      showToast("Respaldo AES-GCM 256 exportado (sin tokens ni API keys).");
    }

    async function importEncryptedBackup(file) {
      if (!RAC) { showToast(RA_CORE_MSG); return; }
      const pass = ($("cfg-bk-pass").value || "").trim();
      if (!file || pass.length < 8) {
        showToast("Escribe primero la contraseña del respaldo (>=8 caracteres).");
        return;
      }
      try {
        const text = await file.text();
        const bundle = JSON.parse(text);
        const payload = await RAC.backup.open("geri-v1", bundle, pass);""")

# 2 pruebas nuevas (42 -> 44)
rep("""          return a.w === 1600 && a.h === 1200 && b.w === 640 && b.h === 480 && /^data:image\\/jpeg;base64,/.test(url) && inl.mimeType === "image/jpeg" && inl.data === "QUJD" && buildVisionInline("QUJD").inlineData.data === "QUJD";
        }]
      ];""", """          return a.w === 1600 && a.h === 1200 && b.w === 640 && b.h === 480 && /^data:image\\/jpeg;base64,/.test(url) && inl.mimeType === "image/jpeg" && inl.data === "QUJD" && buildVisionInline("QUJD").inlineData.data === "QUJD";
        }],
        ["43. v1.3: Usa el núcleo RACore 1.0 (rol, bridge.text/headers, crypto y formato geri-v1)", () => {
          if (!RAC || window.RACore !== RAC || !/^1\\./.test(RACore.version)) return false;
          const r1 = raRolGeri({ cada: 5, inicio: "2026-12-01", sede: "Piso 3", hora: "07:00" });
          const r2 = raRolMergeGeri({ nombre: "A-C" }, { start: "2026-12-05", freq: 6, sede: "U", hora: "08:00" });
          const d = { text: "t", candidates: [{ content: { parts: [{ text: "c0" }] } }] };
          const d2 = { candidates: [{ content: { parts: [{ text: "c0" }, { text: "c1" }] } }] };
          const h = RACore.bridge.headers("tok-1234567890abcdef", { tokenHeaders: ["X-RA-Token", "X-TyO-Token"], specialty: "geriatria", specialtyHeader: "X-RA-Specialty" });
          const env = RACore.backup.formats["geri-v1"].pack({ iter: 600000, salt: "s", iv: "i", ct: "c" });
          const un = RACore.backup.formats["geri-v1"].unpack(env);
          const dk = deriveAesKey("prueba-ra", new Uint8Array(16), 1000); dk.catch(() => {});
          return r1.freq === 5 && r1.start === "2026-12-01" && raRolGeri({}) === null &&
            r2.cada === 6 && r2.inicio === "2026-12-05" && r2.pattern === 6 && r2.anchor === "2026-12-05" &&
            RACore.bridge.text(d, { order: "text", parts: "first" }) === "t" &&
            RACore.bridge.text(d2, { order: "text", parts: "first" }) === "c0" &&
            h["X-RA-Token"] === "tok-1234567890abcdef" && h["X-RA-Specialty"] === "geriatria" &&
            env.format === "ra_v1_aes_gcm_256" && un.iter === 600000 && un.ct === "c" &&
            bytesToB64(b64ToBytes("QUJD")) === "QUJD" && dk instanceof Promise;
        }],
        ["44. v1.3: modo seguro sin núcleo — escalas VGI (Barthel, Cockcroft-Gault) siguen; IA, rol y respaldo fallan cerrado y no mandan nada", () => {
          const sv = RAC, realFetch = window.fetch, llamadas = [];
          const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
          try {
            window.fetch = (u) => { llamadas.push(String(u)); return Promise.reject(new Error("prueba")); };
            localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
            localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
            RAC = null;
            raMigrateLegacy();
            let lanzaRol = false; try { raRolMergeGeri(null, { start: "2026-12-02", freq: 4 }); } catch (_) { lanzaRol = true; }
            let lanzaB64 = false; try { bytesToB64(new Uint8Array([1])); } catch (_) { lanzaB64 = true; }
            callWorkerAI({ prompt: "x" }).catch(() => {});
            deriveAesKey("p", new Uint8Array(16), 1000).catch(() => {});
            const bart = GERI.calcBarthel([10, 5, 10, 5, 10, 10, 10, 15, 15, 10]);
            const cg = GERI.calcCockcroftGault(80, "M", 1.0, 70);
            return lanzaRol && lanzaB64 && llamadas.length === 0 && raRolGeri({ cada: 3, inicio: "2026-12-01" }) === null &&
              bart.cat === "Independiente" && Math.abs(cg - 58.3) < 0.2;
          } finally {
            RAC = sv; window.fetch = realFetch;
            if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
            if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
          }
        }]
      ];""")
d.save()

# ---------------------------------------------------------------- apps/geri/sw.js (instalación atómica)
s = Doc("apps/geri/sw.js")
s.rep("Geri Assist v1.2 (apps/geri/)", "Geri Assist v1.3 (apps/geri/)")
s.rep('const CACHE_NAME = "geri-assist-v1.2";', 'const CACHE_NAME = "geri-assist-v1.3";')
s.rep('const CORE_ASSETS = ["./"];', 'const CORE_ASSETS = ["./", "../../core/ra-core-1.0.js"];')
s.rep("""    caches.open(CACHE_NAME).then(async (cache) => {
      for (const asset of CORE_ASSETS) {
        const resp = await fetch(asset, { cache: "no-cache" });
        if (!isCacheableResponse(asset, resp, true)) {
          throw new Error("La respuesta principal no es HTML válido; se conserva el caché previo.");
        }
        await cache.put(asset, resp);
      }
      await Promise.allSettled(
        OPTIONAL_ASSETS.map(async (asset) => {
          const resp = await fetch(asset, { cache: "no-cache" });
          const isHtml = asset.endsWith(".html");
          if (isCacheableResponse(asset, resp, isHtml)) {
            await cache.put(asset, resp);
          }
        })
      );
    })""", """    (async () => {
      const coreEntries = [];
      for (const asset of CORE_ASSETS) {
        const resp = await fetch(asset, { cache: "no-cache" });
        const isHtml = asset.endsWith("/") || asset.endsWith(".html");
        if (!isCacheableResponse(asset, resp, isHtml)) {
          throw new Error("Falta activo esencial (" + asset + "); se conserva el caché previo.");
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
          const isHtml = asset.endsWith(".html");
          if (isCacheableResponse(asset, resp, isHtml)) {
            await cache.put(asset, resp);
          }
        })
      );
    })()""")
s.save()

# ---------------------------------------------------------------- Hub, Docs y e2e_ra.cjs
h = Doc("index.html")
h.rep('appName: "Geri Assist",\n          version: "v1.2",', 'appName: "Geri Assist",\n          version: "v1.3",')
h.rep('"Beers / STOPP", "42 pruebas"', '"Beers / STOPP", "44 pruebas"')
h.save()

r = Doc("README.md")
r.rep("geri/  Geri Assist v1.2  (42 pruebas)", "geri/  Geri Assist v1.3  (44 pruebas)")
r.save()

c = Doc("CLAUDE.md")
c.rep("| geri | Geri Assist | v1.2 | 42 | D (`KEYS`, `GERI.*`) |", "| geri | Geri Assist | v1.3 | 44 | D (`KEYS`, `GERI.*`) |")
c.save()

p = Doc("docs/Resident-Assist-plan.md")
p.rep("v1.2 (42 pruebas, Vision IA con recorte)", "v1.3 (44 pruebas, núcleo RACore 1.0: crypto/backup/bridge/rol y modo seguro)")
p.rep("Geri 42/42 (v1.2, Vision IA con recorte)", "Geri 44/44 (v1.3, RACore 1.0)")
p.save()

e = Doc("pruebas/e2e_ra.cjs")
e.rep("'geri-assist-v1.2'", "'geri-assist-v1.3'")
e.save()

print("geri v1.3 aplicado")
