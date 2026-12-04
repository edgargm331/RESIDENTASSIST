#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Urg Assist v1.3: usa el núcleo compartido RACore 1.0 (fase 5, alcance reducido).
Integra: crypto, backup.formats['urg-v1'] (AAD), bridge.text/headers, rol y keys.migrateLegacy.
No modifica detectPiiPure/scrubPiiPure ni claves propias.
Uso: patch_urg_v1.3.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
VIEJAS, NUEVAS = 49, 51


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


# ---------------------------------------------------------------- apps/urg/index.html
d = Doc("apps/urg/index.html")
rep = d.rep

# Versión y contadores
rep('/* ---------- Urg Assist v1.2 — Extensiones Base44 ---------- */', '/* ---------- Urg Assist v1.3 — Extensiones Base44 ---------- */')
rep('<strong>Urg Assist v1.2 · Motor determinístico offline</strong>', '<strong>Urg Assist v1.3 · Motor determinístico offline</strong>')
rep('<div><strong>Urg Assist v1.2</strong> · Resident Assist', '<div><strong>Urg Assist v1.3</strong> · Resident Assist')
rep('<span class="ver-chip">Urg v1.2</span>', '<span class="ver-chip">Urg v1.3</span>')
rep('  var APP_VERSION = "1.2.0";', '  var APP_VERSION = "1.3.0";')
rep(f'<!-- Suite de {VIEJAS} pruebas determinísticas -->', f'<!-- Suite de {NUEVAS} pruebas determinísticas -->')
rep(f'<h4>Autodiagnóstico Clínico Determinístico ({VIEJAS} pruebas)</h4>', f'<h4>Autodiagnóstico Clínico Determinístico ({NUEVAS} pruebas)</h4>')
rep(f'* 11. SUITE DE {VIEJAS} PRUEBAS DETERMINÍSTICAS (AJUSTES → AUTODIAGNÓSTICO)', f'* 11. SUITE DE {NUEVAS} PRUEBAS DETERMINÍSTICAS (AJUSTES → AUTODIAGNÓSTICO)')

# Carga síncrona del núcleo e inicialización
rep("""  <script>
(function () {
  "use strict";

  /* =========================================================================
   * 1. CONFIGURACIÓN, CLAVES COMPARTIDAS ra_v1_ Y UTILIDADES BASE""", """  <script src="../../core/ra-core-1.0.js"></script>
  <script>
(function () {
  "use strict";

  /* =========================================================================
   * 1. CONFIGURACIÓN, CLAVES COMPARTIDAS ra_v1_ Y UTILIDADES BASE""")

rep("""  var APP_VERSION = "1.3.0";""", """  var APP_VERSION = "1.3.0";
  var RAC = window.RACore && /^1\\./.test(window.RACore.version) ? window.RACore : null;
  var RA_CORE_MSG = "Recarga con internet para usar esta función.";
  function raNeedCore() { showToast(RA_CORE_MSG); throw new Error(RA_CORE_MSG); }""")

# Rol y migración
rep("""  function raRolUrg(r, todayStr) {
    r = r && typeof r === "object" ? r : {};
    return { pattern: Number(r.cada || r.pattern || r.freq) || 4, anchor: r.inicio || r.anchor || r.start || todayStr || "", notes: r.notes || "" };
  }
  function raRolMergeUrg(prev, cur) {
    var base = prev && typeof prev === "object" ? prev : {};
    return Object.assign({}, base, cur, { cada: cur.pattern, inicio: cur.anchor });
  }""", """  function raRolUrg(r, todayStr) {
    if (!RAC) return { pattern: 4, anchor: todayStr || "", notes: "" };
    r = r && typeof r === "object" ? r : {};
    var c = RAC.rol.read(r, { order: "urg", today: todayStr });
    return { pattern: c.cada, anchor: c.inicio, notes: r.notes || "" };
  }
  function raRolMergeUrg(prev, cur) {
    if (!RAC) raNeedCore();
    return RAC.rol.merge(prev, cur, { aliases: [["cada", "pattern"], ["inicio", "anchor"]] });
  }""")

rep("""  function raMigrateLegacy() {
    try {
      if (location.pathname.indexOf("/apps/") !== -1) return;
      RA_LEGACY.forEach(function (p) {
        var v = localStorage.getItem(p[0]);
        if (v === null || localStorage.getItem(p[1]) !== null) return;
        if (p[1] === "ra_v1_rol") { try { var r = JSON.parse(v); v = JSON.stringify(raRolMergeUrg(r, raRolUrg(r))); } catch (e) {} }
        localStorage.setItem(p[1], v);
        if (localStorage.getItem(p[1]) === v) localStorage.removeItem(p[0]);
      });
    } catch (e) {}
  }""", """  function raMigrateLegacy() {
    try {
      if (!RAC) return;
      RAC.keys.migrateLegacy(RA_LEGACY, location.pathname, localStorage, {
        transform: function (oldK, newK, v) {
          if (newK === "ra_v1_rol") {
            try { var r = JSON.parse(v); v = JSON.stringify(raRolMergeUrg(r, raRolUrg(r))); } catch (e) {}
          }
          return v;
        }
      });
    } catch (e) {}
  }""")

rep("""    $("btn-rol-save").addEventListener("click", function () {
      lsSet(KEYS.rol,""", """    $("btn-rol-save").addEventListener("click", function () {
      if (!RAC) { showToast(RA_CORE_MSG); return; }
      lsSet(KEYS.rol,""")

# Puente IA
rep("""  async function callAiBridge(payload) {
    var cfg = getAiConfig();
    var url = String(cfg.url || "").trim();
    if (!url) {
      throw new Error("Configura la URL de tu Puente Cloudflare Worker en Ajustes → Puente IA.");
    }
    var headers = { "Content-Type": "application/json", "X-RA-Specialty": "urgencias" };
    if (cfg.token) {
      headers["X-RA-Token"] = cfg.token;
      headers["Authorization"] = "Bearer " + cfg.token;
    }
    var reqBody = Object.assign({ specialty: "urgencias", model: cfg.model || "gemini-2.5-flash" }, payload);
    var resp = await fetch(url, { method: "POST", headers: headers, body: JSON.stringify(reqBody) });
    var data = await resp.json().catch(function () { return {}; });
    if (!resp.ok || data.ok === false) {
      throw new Error(data.error || ("Error HTTP " + resp.status));
    }
    var txt = data.text || (data.candidates && data.candidates[0] && data.candidates[0].content && data.candidates[0].content.parts
      ? data.candidates[0].content.parts.map(function (p) { return p.text || ""; }).join("")
      : "");
    if (!txt) throw new Error("El puente IA devolvió una respuesta vacía.");
    return { text: txt.trim(), model: data.model || cfg.model };
  }""", """  async function callAiBridge(payload) {
    if (!RAC) raNeedCore();
    var cfg = getAiConfig();
    var url = String(cfg.url || "").trim();
    if (!url) {
      throw new Error("Configura la URL de tu Puente Cloudflare Worker en Ajustes → Puente IA.");
    }
    var headers = RAC.bridge.headers(cfg.token, { tokenHeaders: ["X-RA-Token"], bearer: true, specialty: "urgencias", specialtyHeader: "X-RA-Specialty" });
    var reqBody = Object.assign({ specialty: "urgencias", model: cfg.model || "gemini-2.5-flash" }, payload);
    var resp = await fetch(url, { method: "POST", headers: headers, body: JSON.stringify(reqBody) });
    var data = await resp.json().catch(function () { return {}; });
    if (!resp.ok || data.ok === false) {
      throw new Error(data.error || ("Error HTTP " + resp.status));
    }
    var txt = RAC.bridge.text(data);
    if (!txt) throw new Error("El puente IA devolvió una respuesta vacía.");
    return { text: txt.trim(), model: data.model || cfg.model };
  }""")

# Respaldo cifrado urg-v1
rep("""  function bytesToB64(bytes) {
    var bin = "";
    for (var i = 0; i < bytes.length; i++) bin += String.fromCharCode(bytes[i]);
    return btoa(bin);
  }
  function b64ToBytes(b64) {
    var bin = atob(b64);
    var out = new Uint8Array(bin.length);
    for (var i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
    return out;
  }

  async function encryptBackupPayload(obj, password, iterations) {
    var enc = new TextEncoder();
    var salt = crypto.getRandomValues(new Uint8Array(16));
    var iv = crypto.getRandomValues(new Uint8Array(12));
    var iters = iterations || 600000;
    var keyMat = await crypto.subtle.importKey("raw", enc.encode(password), "PBKDF2", false, ["deriveKey"]);
    var key = await crypto.subtle.deriveKey(
      { name: "PBKDF2", salt: salt, iterations: iters, hash: "SHA-256" },
      keyMat,
      { name: "AES-GCM", length: 256 },
      false,
      ["encrypt"]
    );
    var aad = enc.encode("resident-assist-urg-v1");
    var pt = enc.encode(JSON.stringify(obj));
    var ct = await crypto.subtle.encrypt({ name: "AES-GCM", iv: iv, additionalData: aad }, key, pt);
    return {
      format: "ra-aes-gcm-256-v1",
      app: "urg-assist",
      createdAt: nowIso(),
      iterations: iters,
      salt: bytesToB64(salt),
      iv: bytesToB64(iv),
      ciphertext: bytesToB64(new Uint8Array(ct))
    };
  }

  async function decryptBackupPayload(envelope, password) {
    if (!envelope || envelope.format !== "ra-aes-gcm-256-v1" || !envelope.ciphertext) {
      throw new Error("Formato de respaldo no reconocido.");
    }
    var enc = new TextEncoder();
    var salt = b64ToBytes(envelope.salt);
    var iv = b64ToBytes(envelope.iv);
    var ct = b64ToBytes(envelope.ciphertext);
    var keyMat = await crypto.subtle.importKey("raw", enc.encode(password), "PBKDF2", false, ["deriveKey"]);
    var key = await crypto.subtle.deriveKey(
      { name: "PBKDF2", salt: salt, iterations: envelope.iterations || 600000, hash: "SHA-256" },
      keyMat,
      { name: "AES-GCM", length: 256 },
      false,
      ["decrypt"]
    );
    var aad = enc.encode("resident-assist-urg-v1");
    var pt = await crypto.subtle.decrypt({ name: "AES-GCM", iv: iv, additionalData: aad }, key, ct);
    return JSON.parse(new TextDecoder().decode(pt));
  }""", """  function bytesToB64(bytes) {
    if (!RAC) raNeedCore();
    return RAC.crypto.b64(bytes);
  }
  function b64ToBytes(b64) {
    if (!RAC) raNeedCore();
    return RAC.crypto.unb64(b64);
  }

  async function encryptBackupPayload(obj, password, iterations) {
    if (!RAC) raNeedCore();
    return RAC.backup.seal("urg-v1", obj, password, { createdAt: nowIso() }, { iter: iterations || 600000 });
  }

  async function decryptBackupPayload(envelope, password) {
    if (!RAC) raNeedCore();
    return RAC.backup.open("urg-v1", envelope, password);
  }""")

rep("""    $("btn-bk-export").addEventListener("click", async function () {
      var p1 = $("bk-pass").value;""", """    $("btn-bk-export").addEventListener("click", async function () {
      if (!RAC) { showToast(RA_CORE_MSG); return; }
      var p1 = $("bk-pass").value;""")

rep("""        var a = document.createElement("a");
        a.href = URL.createObjectURL(blob);
        a.download = "UrgAssist-respaldo-" + new Date().toISOString().slice(0, 10) + ".json";
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);""", """        var a = document.createElement("a");
        var url = URL.createObjectURL(blob);
        a.href = url;
        a.download = "UrgAssist-respaldo-" + new Date().toISOString().slice(0, 10) + ".json";
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        setTimeout(function () { URL.revokeObjectURL(url); }, 1000);""")

rep("""    $("bk-import-file").addEventListener("change", async function () {
      var file = $("bk-import-file").files && $("bk-import-file").files[0];
      if (!file) return;
      var p1 = $("bk-pass").value;""", """    $("bk-import-file").addEventListener("change", async function () {
      var file = $("bk-import-file").files && $("bk-import-file").files[0];
      if (!file) return;
      if (!RAC) { $("bk-import-file").value = ""; showToast(RA_CORE_MSG); return; }
      var p1 = $("bk-pass").value;""")

# 2 pruebas nuevas (49 -> 51)
rep("""      "payload OK, sin nombre crudo, sin clave de almacenamiento para la imagen");

    var passed = results.filter(function (r) { return r.pass; }).length;""",
    """      "payload OK, sin nombre crudo, sin clave de almacenamiento para la imagen");

    /* 50: v1.3 · Usa el núcleo RACore 1.0 */
    var r50a = raRolUrg({ cada: 6, inicio: "2026-12-01", notes: "Guardia" }, "2026-12-09");
    var r50c = RAC ? RAC.rol.read({ cada: 6, inicio: "2026-12-01" }, { order: "urg", today: "2026-12-09" }) : null;
    var r50m = RAC ? raRolMergeUrg({ nombre: "A-C" }, { pattern: 5, anchor: "2026-12-04", notes: "n" }) : null;
    var r50h = RAC ? RAC.bridge.headers("tok-123", { tokenHeaders: ["X-RA-Token"], bearer: true, specialty: "urgencias", specialtyHeader: "X-RA-Specialty" }) : null;
    var r50e = RAC ? RAC.backup.formats["urg-v1"].pack({ iter: 600000, salt: "s", iv: "i", ct: "c" }, { createdAt: "2026-12-03T00:00:00Z" }) : null;
    var r50u = RAC && r50e ? RAC.backup.formats["urg-v1"].unpack(r50e) : null;
    check("50. v1.3: Usa el núcleo RACore 1.0 (rol, bridge.text/headers, crypto y formato urg-v1 con AAD)",
      Boolean(RAC && window.RACore === RAC && /^1\\./.test(RAC.version) &&
        r50a.pattern === r50c.cada && r50a.anchor === r50c.inicio && r50m.cada === 5 && r50m.inicio === "2026-12-04" &&
        RAC.bridge.text({ text: "ok" }) === "ok" && RAC.bridge.text({ candidates: [{ content: { parts: [{ text: "a" }, { text: "b" }] } }] }) === "ab" &&
        r50h["X-RA-Token"] === "tok-123" && r50h["Authorization"] === "Bearer tok-123" && r50h["X-RA-Specialty"] === "urgencias" &&
        r50e.format === "ra-aes-gcm-256-v1" && r50u.aad === "resident-assist-urg-v1" && bytesToB64(b64ToBytes("QUJD")) === "QUJD"),
      "delegación RACore 1.0 OK");

    /* 51: v1.3 · modo seguro sin núcleo */
    var sv51 = RAC, rf51 = window.fetch, calls51 = [];
    var bkU51 = localStorage.getItem("ra_v1_proxy_url"), bkT51 = localStorage.getItem("ra_v1_proxy_token");
    var ok51 = false;
    try {
      window.fetch = function (u) { calls51.push(String(u)); return Promise.reject(new Error("prueba")); };
      localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
      localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
      RAC = null;
      raMigrateLegacy();
      var lr51 = false; try { raRolMergeUrg(null, { pattern: 4, anchor: "2026-12-02" }); } catch (e) { lr51 = true; }
      var lb51 = false; try { bytesToB64(new Uint8Array([1])); } catch (e) { lb51 = true; }
      callAiBridge({ prompt: "x" }).catch(function () {});
      encryptBackupPayload({ ok: 1 }, "clave1234", 600000).catch(function () {});
      var p51 = calcPumpPure("norepi", "to_ml", 70, 0.1, 8, 250);
      var rd51 = raRolUrg({ cada: 6 }, "2026-12-09");
      ok51 = lr51 && lb51 && calls51.length === 0 && rd51.pattern === 4 && approx(p51.mlh, 13.13, 0.05);
    } finally {
      RAC = sv51; window.fetch = rf51;
      if (bkU51 === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU51);
      if (bkT51 === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT51);
    }
    check("51. v1.3: modo seguro sin núcleo — bombas e infusiones siguen; IA, rol y respaldo fallan cerrado y no mandan nada",
      ok51, ok51 ? "modo seguro cerrado OK" : "falló guardia sin núcleo");

    var passed = results.filter(function (r) { return r.pass; }).length;""")
d.save()

# ---------------------------------------------------------------- apps/urg/sw.js (instalación atómica)
s = Doc("apps/urg/sw.js")
s.rep("/* Urg Assist v1.0 — Service Worker 100% Offline (residentassist.app/apps/urg/)",
      "/* Urg Assist v1.3 — Service Worker 100% Offline (residentassist.app/apps/urg/)")
s.rep('const CACHE_NAME = "urg-assist-v1.2";', 'const CACHE_NAME = "urg-assist-v1.3";')
s.rep('const CORE_ASSETS = ["./", "./index.html"];', 'const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.0.js"];')
s.rep("""    caches.open(CACHE_NAME).then(async (cache) => {
      for (const asset of CORE_ASSETS) {
        try {
          const resp = await fetch(asset, { cache: "no-cache" });
          if (isCacheable(asset, resp, true)) {
            await cache.put(asset, resp);
          }
        } catch (err) {
          /* En despliegue donde ./ redirige a ./index.html o viceversa, continúa con el otro */
        }
      }
      await Promise.allSettled(
        OPTIONAL_ASSETS.map(async (asset) => {
          const resp = await fetch(asset, { cache: "no-cache" });
          if (isCacheable(asset, resp, false)) {
            await cache.put(asset, resp);
          }
        })
      );
      await self.skipWaiting();
    })""", """    (async () => {
      const coreEntries = [];
      let anyPageOk = false;
      for (const asset of CORE_ASSETS) {
        const isHtml = asset.endsWith("/") || asset.endsWith(".html");
        if (isHtml) {
          try {
            const resp = await fetch(asset, { cache: "no-cache" });
            if (isCacheable(asset, resp, true)) {
              coreEntries.push([asset, resp]);
              anyPageOk = true;
            }
          } catch (err) {
            /* En despliegue donde ./ redirige a ./index.html o viceversa, continúa con el otro */
          }
        } else {
          const resp = await fetch(asset, { cache: "no-cache" });
          if (!isCacheable(asset, resp, false)) {
            throw new Error("Falta activo esencial del núcleo: se conserva la versión guardada.");
          }
          coreEntries.push([asset, resp]);
        }
      }
      if (!anyPageOk) {
        throw new Error("La página principal no es HTML válido.");
      }
      const cache = await caches.open(CACHE_NAME);
      for (const [asset, resp] of coreEntries) {
        await cache.put(asset, resp);
      }
      await Promise.allSettled(
        OPTIONAL_ASSETS.map(async (asset) => {
          const resp = await fetch(asset, { cache: "no-cache" });
          if (isCacheable(asset, resp, false)) {
            await cache.put(asset, resp);
          }
        })
      );
      await self.skipWaiting();
    })()""")
s.save()

# ---------------------------------------------------------------- Hub, Docs y e2e_ra.cjs
h = Doc("index.html")
h.rep('appName: "Urg Assist",\n          version: "v1.2",', 'appName: "Urg Assist",\n          version: "v1.3",')
h.rep('"ACLS · Tox", "49 pruebas"', '"ACLS · Tox", "51 pruebas"')
h.save()

r = Doc("README.md")
r.rep("urg/   Urg Assist v1.2   (49 pruebas)", "urg/   Urg Assist v1.3   (51 pruebas)")
r.save()

c = Doc("CLAUDE.md")
c.rep("| urg | Urg Assist | v1.2 | 49 | C (`KEYS`, ES5) |", "| urg | Urg Assist | v1.3 | 51 | C (`KEYS`, ES5) |")
c.save()

p = Doc("docs/Resident-Assist-plan.md")
p.rep("v1.2 (49 pruebas), Vision IA con recorte y candado de privacidad antes de enviar foto",
      "v1.3 (51 pruebas, núcleo RACore 1.0: crypto/backup/bridge/rol y modo seguro), Vision IA con recorte")
p.rep("Urg 49/49 (v1.2, Vision IA con foto)", "Urg 51/51 (v1.3, RACore 1.0)")
p.save()

e = Doc("pruebas/e2e_ra.cjs")
e.rep("'urg-assist-v1.2'", "'urg-assist-v1.3'")
e.save()

print("urg v1.3 aplicado")
