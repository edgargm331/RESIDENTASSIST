#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Anest Assist v1.4: usa el núcleo compartido RACore 1.0 (fase 5, cierre) y actualiza e2e_ra.cjs.
Integra: crypto, backup.formats['anest-v1'] (AAD + 600,000 fijo) y bridge.text/headers.
No modifica detectAndRedactPII ni claves anest_*.
Uso: patch_anest_v1.4.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
VIEJAS, NUEVAS = 48, 50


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


# ---------------------------------------------------------------- apps/anest/index.html
d = Doc("apps/anest/index.html")
rep = d.rep

# Versión, caché y contadores (incluidos los 2 checks internos 01 y 46)
rep('<title>Anest Assist v1.3 — Guardia de Anestesiología (México)</title>', '<title>Anest Assist v1.4 — Guardia de Anestesiología (México)</title>')
rep('/* Anest Assist v1.3 · Tema "Base44"', '/* Anest Assist v1.4 · Tema "Base44"')
rep('<div class="brand-title">Anest Assist <span class="badge accent">v1.3</span></div>', '<div class="brand-title">Anest Assist <span class="badge accent">v1.4</span></div>')
rep(f'Autodiagnóstico ({VIEJAS} pruebas).</p>', f'Autodiagnóstico ({NUEVAS} pruebas).</p>')
rep(f'<button class="chip-btn" data-gview="tests">Pruebas ({VIEJAS})</button>', f'<button class="chip-btn" data-gview="tests">Pruebas ({NUEVAS})</button>')
rep('Anest Assist v1.3 · Anestesiología (México) · Caché <code>anest-assist-v1.3</code>', 'Anest Assist v1.4 · Anestesiología (México) · Caché <code>anest-assist-v1.4</code>')
rep('    version: "1.3",', '    version: "1.4",')
rep('    cacheName: "anest-assist-v1.3",', '    cacheName: "anest-assist-v1.4",')
rep(f'PESTAÑA 5: LABS/GASO · VISION IA · SBAR · HISTORIAL · ROL · {VIEJAS} PRUEBAS', f'PESTAÑA 5: LABS/GASO · VISION IA · SBAR · HISTORIAL · ROL · {NUEVAS} PRUEBAS')
rep('PRODID:-//Anest Assist v1.3//ES-MX//EN', 'PRODID:-//Anest Assist v1.4//ES-MX//EN')
rep(f'BATERÍA DE AUTODIAGNÓSTICO DETERMINÍSTICO ({VIEJAS} PRUEBAS)', f'BATERÍA DE AUTODIAGNÓSTICO DETERMINÍSTICO ({NUEVAS} PRUEBAS)')
rep('t("01. CACHE_NAME === \'anest-assist-v1.3\'", ANEST_CFG.cacheName === "anest-assist-v1.3");',
    't("01. CACHE_NAME === \'anest-assist-v1.4\'", ANEST_CFG.cacheName === "anest-assist-v1.4");')
rep('ANEST_CFG.version === "1.3"', 'ANEST_CFG.version === "1.4"')

# Carga síncrona del núcleo e inicialización
rep("""  <script src="./jspdf.umd.min.js"></script>
  <script>""", """  <script src="./jspdf.umd.min.js"></script>
  <script src="../../core/ra-core-1.0.js"></script>
  <script>""")

rep("""  window.ANEST_CONFIG = ANEST_CFG;""", """  window.ANEST_CONFIG = ANEST_CFG;
  let RAC = window.RACore && /^1\\./.test(RACore.version) ? RACore : null;
  const RA_CORE_MSG = "Recarga con internet para usar esta función.";
  function raNeedCore() { showToast(RA_CORE_MSG); throw new Error(RA_CORE_MSG); }""")

# Puente IA
rep("""  async function callBridgeAI({ systemText, userParts, maxTokens = 2048 }) {
    const url = lsGet("proxy_url", "").trim().replace(/\\/+$/, "");
    const token = lsGet("proxy_token", "").trim();
    if (!url || !token) throw new Error("Configura URL HTTPS y Token del puente en ⚙ Ajustes.");
    if (!/^https:\\/\\/|^http:\\/\\/(localhost|127\\.0\\.0\\.1)/i.test(url)) throw new Error("La URL del puente debe ser HTTPS.");

    const payload = {
      specialty: ANEST_CFG.specialty,
      systemInstruction: { parts: [{ text: systemText }] },
      contents: [{ role: "user", parts: userParts }],
      generationConfig: { maxOutputTokens: maxTokens, temperature: 0.2 }
    };
    const ctrl = new AbortController();
    const tOut = setTimeout(() => ctrl.abort(), 45000);
    try {
      const resp = await fetch(url, {
        method: "POST",
        headers: { "Content-Type": "application/json", "X-TyO-Token": token },
        body: JSON.stringify(payload),
        signal: ctrl.signal
      });
      const data = await resp.json().catch(() => ({}));
      if (!resp.ok) throw new Error(data.error || `Error puente HTTP ${resp.status}`);
      const text = data && data.candidates && data.candidates[0] && data.candidates[0].content &&
                   data.candidates[0].content.parts && data.candidates[0].content.parts[0] &&
                   data.candidates[0].content.parts[0].text;
      if (!text) throw new Error("Respuesta vacía del puente IA.");
      return text;
    } finally { clearTimeout(tOut); }
  }""", """  async function callBridgeAI({ systemText, userParts, maxTokens = 2048 }) {
    if (!RAC) raNeedCore();
    const url = RAC.bridge.normalizeUrl(lsGet("proxy_url", ""));
    const token = lsGet("proxy_token", "").trim();
    if (!url || !token) throw new Error("Configura URL HTTPS y Token del puente en ⚙ Ajustes.");
    if (!/^https:\\/\\/|^http:\\/\\/(localhost|127\\.0\\.0\\.1)/i.test(url)) throw new Error("La URL del puente debe ser HTTPS.");

    const payload = {
      specialty: ANEST_CFG.specialty,
      systemInstruction: { parts: [{ text: systemText }] },
      contents: [{ role: "user", parts: userParts }],
      generationConfig: { maxOutputTokens: maxTokens, temperature: 0.2 }
    };
    const ctrl = new AbortController();
    const tOut = setTimeout(() => ctrl.abort(), 45000);
    try {
      const resp = await fetch(url, {
        method: "POST",
        headers: RAC.bridge.headers(token, { tokenHeaders: ["X-TyO-Token"] }),
        body: JSON.stringify(payload),
        signal: ctrl.signal
      });
      const data = await resp.json().catch(() => ({}));
      if (!resp.ok) throw new Error(data.error || `Error puente HTTP ${resp.status}`);
      const text = RAC.bridge.text(data, { order: "candidates", parts: "first", textFallback: false });
      if (!text) throw new Error("Respuesta vacía del puente IA.");
      return text;
    } finally { clearTimeout(tOut); }
  }""")

rep("""    const cleaned = normalizeAnestJargon(pii.sanitized);
    showToast("Enviando versión anonimizada al puente IA (specialty: anest)...");""",
    """    const cleaned = normalizeAnestJargon(pii.sanitized);
    if (!RAC) { showToast(RA_CORE_MSG); return; }
    showToast("Enviando versión anonimizada al puente IA (specialty: anest)...");""")

# Respaldo cifrado anest-v1
rep("""  function validateBackupEnvelope(obj) {
    return Boolean(obj && obj.app === ANEST_CFG.appId && typeof obj.iv === "string" && typeof obj.salt === "string" && typeof obj.ct === "string");
  }
  async function deriveAesKey(pass, saltBytes) {
    const enc = new TextEncoder();
    const keyMat = await crypto.subtle.importKey("raw", enc.encode(pass), "PBKDF2", false, ["deriveKey"]);
    return crypto.subtle.deriveKey({ name: "PBKDF2", salt: saltBytes, iterations: 600000, hash: "SHA-256" }, keyMat, { name: "AES-GCM", length: 256 }, false, ["encrypt", "decrypt"]);
  }
  const toB64 = (u8) => btoa(String.fromCharCode(...u8));
  const fromB64 = (s) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0));

  async function exportEncryptedBackup() {
    const pass = $("s-bk-pass").value;
    if (!pass || pass.length < 8) { showToast("Contraseña mínima de 8 caracteres"); return; }
    const data = {};
    const skip = new Set(["anest_proxy_token", "anest_apikey"]);
    for (let i = 0; i < localStorage.length; i++) {
      const k = localStorage.key(i);
      if (k && k.startsWith(ANEST_CFG.prefix) && !skip.has(k)) data[k] = localStorage.getItem(k);
    }
    const salt = crypto.getRandomValues(new Uint8Array(16));
    const iv = crypto.getRandomValues(new Uint8Array(12));
    const key = await deriveAesKey(pass, salt);
    const plain = new TextEncoder().encode(JSON.stringify(data));
    const aad = new TextEncoder().encode(ANEST_CFG.appId);
    const ctBuf = await crypto.subtle.encrypt({ name: "AES-GCM", iv, additionalData: aad }, key, plain);
    const env = { app: ANEST_CFG.appId, version: ANEST_CFG.version, ts: new Date().toISOString(), salt: toB64(salt), iv: toB64(iv), ct: toB64(new Uint8Array(ctBuf)) };
    const blob = new Blob([JSON.stringify(env, null, 2)], { type: "application/json" });
    const a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = `respaldo-anest-assist-${new Date().toISOString().slice(0,10)}.json`; a.click();
    showToast("Respaldo cifrado descargado");
  }

  async function importEncryptedBackup(file) {
    const pass = $("s-bk-pass").value;
    if (!pass || pass.length < 8) { showToast("Escribe tu contraseña (mín. 8 caracteres) antes de restaurar"); return; }
    try {
      const obj = JSON.parse(await file.text());
      if (!validateBackupEnvelope(obj)) throw new Error("Archivo incompatible: no pertenece a anest-assist.");
      const key = await deriveAesKey(pass, fromB64(obj.salt));
      const aad = new TextEncoder().encode(ANEST_CFG.appId);
      const plainBuf = await crypto.subtle.decrypt({ name: "AES-GCM", iv: fromB64(obj.iv), additionalData: aad }, key, fromB64(obj.ct));
      const kv = JSON.parse(new TextDecoder().decode(plainBuf));""", """  function validateBackupEnvelope(obj) {
    if (!RAC) return false;
    try { RAC.backup.formats["anest-v1"].unpack(obj); return true; } catch (_) { return false; }
  }
  async function deriveAesKey(pass, saltBytes) {
    if (!RAC) raNeedCore();
    return RAC.crypto.deriveKey(pass, saltBytes, 600000);
  }
  const toB64 = (u8) => { if (!RAC) raNeedCore(); return RAC.crypto.b64(u8); };
  const fromB64 = (s) => { if (!RAC) raNeedCore(); return RAC.crypto.unb64(s); };

  async function exportEncryptedBackup() {
    if (!RAC) { showToast(RA_CORE_MSG); return; }
    const pass = $("s-bk-pass").value;
    if (!pass || pass.length < 8) { showToast("Contraseña mínima de 8 caracteres"); return; }
    const data = {};
    const skip = new Set(["anest_proxy_token", "anest_apikey"]);
    for (let i = 0; i < localStorage.length; i++) {
      const k = localStorage.key(i);
      if (k && k.startsWith(ANEST_CFG.prefix) && !skip.has(k)) data[k] = localStorage.getItem(k);
    }
    const env = await RAC.backup.seal("anest-v1", data, pass, { version: ANEST_CFG.version, ts: new Date().toISOString() });
    const blob = new Blob([JSON.stringify(env, null, 2)], { type: "application/json" });
    const a = document.createElement("a");
    const url = URL.createObjectURL(blob);
    a.href = url;
    a.download = `respaldo-anest-assist-${new Date().toISOString().slice(0,10)}.json`;
    a.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
    showToast("Respaldo cifrado descargado");
  }

  async function importEncryptedBackup(file) {
    if (!RAC) { showToast(RA_CORE_MSG); return; }
    const pass = $("s-bk-pass").value;
    if (!pass || pass.length < 8) { showToast("Escribe tu contraseña (mín. 8 caracteres) antes de restaurar"); return; }
    try {
      const obj = JSON.parse(await file.text());
      const kv = await RAC.backup.open("anest-v1", obj, pass);""")

# 2 pruebas nuevas (48 -> 50)
rep("""      return a.w === 1600 && a.h === 1200 && b.w === 640 && b.h === 480 && /^data:image\\/jpeg;base64,/.test(url) && inl.mimeType === "image/jpeg" && inl.data === "QUJD" && buildVisionInline("QUJD").inlineData.data === "QUJD";
    })());

    return res;""", """      return a.w === 1600 && a.h === 1200 && b.w === 640 && b.h === 480 && /^data:image\\/jpeg;base64,/.test(url) && inl.mimeType === "image/jpeg" && inl.data === "QUJD" && buildVisionInline("QUJD").inlineData.data === "QUJD";
    })());

    t("49. v1.4: Usa el núcleo RACore 1.0 (bridge.text/headers, crypto y formato anest-v1 con AAD)", (() => {
      if (!RAC || window.RACore !== RAC || !/^1\\./.test(RACore.version)) return false;
      const d1 = { candidates: [{ content: { parts: [{ text: "p0" }, { text: "p1" }] } }], text: "fb" };
      const d2 = { text: "solo" };
      const h = RACore.bridge.headers("tok-123", { tokenHeaders: ["X-TyO-Token"] });
      const env = RACore.backup.formats["anest-v1"].pack({ salt: "s", iv: "i", ct: "c" }, { version: "1.4", ts: "2026-12-03T00:00:00Z" });
      const un = RACore.backup.formats["anest-v1"].unpack(env);
      const dk = deriveAesKey("prueba-ra", new Uint8Array(16)); dk.catch(() => {});
      return RACore.bridge.text(d1, { order: "candidates", parts: "first", textFallback: false }) === "p0" &&
        RACore.bridge.text(d2, { order: "candidates", parts: "first", textFallback: false }) === "" &&
        h["X-TyO-Token"] === "tok-123" && !("X-RA-Token" in h) &&
        env.app === "anest-assist" && un.iter === 600000 && un.aad === "anest-assist" &&
        toB64(fromB64("QUJD")) === "QUJD" && dk instanceof Promise;
    })());

    t("50. v1.4: modo seguro sin núcleo — calculadoras anestésicas (Devine/ABW/LBW) siguen; IA y respaldo fallan cerrado y no mandan nada", (() => {
      const sv = RAC, realFetch = window.fetch, llamadas = [];
      const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
      try {
        window.fetch = (u) => { llamadas.push(String(u)); return Promise.reject(new Error("prueba")); };
        localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
        localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
        RAC = null;
        let lanzaB64 = false; try { toB64(new Uint8Array([1])); } catch (_) { lanzaB64 = true; }
        callBridgeAI({ systemText: "s", userParts: [{ text: "x" }] }).catch(() => {});
        deriveAesKey("p", new Uint8Array(16)).catch(() => {});
        const p = calcPesosInduccion({ sexo: "M", peso: 110, talla: 175, edad: 40 });
        return lanzaB64 && llamadas.length === 0 && validateBackupEnvelope({ app: "anest-assist", iv: "x", salt: "y", ct: "z" }) === false &&
          Math.abs(p.ibw - 70.6) < 0.2 && Math.abs(p.abw - 86.3) < 0.3 && p.lbw > 60;
      } finally {
        RAC = sv; window.fetch = realFetch;
        if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
        if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
      }
    })());

    return res;""")
d.save()

# ---------------------------------------------------------------- apps/anest/sw.js (instalación atómica)
s = Doc("apps/anest/sw.js")
s.rep("Anest Assist v1.3", "Anest Assist v1.4")
s.rep('const CACHE_NAME = "anest-assist-v1.3";', 'const CACHE_NAME = "anest-assist-v1.4";')
s.rep('const CORE_ASSETS = ["./"];', 'const CORE_ASSETS = ["./", "../../core/ra-core-1.0.js"];')
s.rep("""    caches.open(CACHE_NAME).then(async (cache) => {
      for (const asset of CORE_ASSETS) {
        const resp = await fetch(asset, { cache: "no-cache" });
        if (!isCacheable(asset, resp, true)) {
          throw new Error("La página principal no es Anest Assist: se conserva la versión guardada.");
        }
        await cache.put(asset, resp);
      }
      await Promise.allSettled(
        OPTIONAL_ASSETS.map(async (asset) => {
          const resp = await fetch(asset, { cache: "no-cache" });
          if (isCacheable(asset, resp, false)) await cache.put(asset, resp);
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
          if (isCacheable(asset, resp, false)) await cache.put(asset, resp);
        })
      );
    })()""")
s.save()

# ---------------------------------------------------------------- Hub, Docs y cierre Fase 5
h = Doc("index.html")
h.rep('appName: "Anest Assist",\n          version: "v1.3",', 'appName: "Anest Assist",\n          version: "v1.4",')
h.rep('"Anestésicos locales", "48 pruebas"', '"Anestésicos locales", "50 pruebas"')
h.save()

r = Doc("README.md")
r.rep("anest/ Anest Assist v1.3 (48 pruebas, tema Base44)", "anest/ Anest Assist v1.4 (50 pruebas, tema Base44)")
r.save()

c = Doc("CLAUDE.md")
c.rep("| anest | Anest Assist | v1.3 | 48 | E (deriva de TyO; `ANEST_CFG`, `lsGet`) |", "| anest | Anest Assist | v1.4 | 50 | E (deriva de TyO; `ANEST_CFG`, `lsGet`) |")
c.save()

p = Doc("docs/Resident-Assist-plan.md")
p.rep("v1.3 (48 pruebas), Vision IA con recorte y candado de privacidad; Base44 completo, SOS conservado",
      "v1.4 (50 pruebas, núcleo RACore 1.0: crypto/backup/bridge y modo seguro), Vision IA con recorte; Base44 completo, SOS conservado")
p.rep("Anest 48/48 (v1.3, Vision IA con recorte)", "Anest 50/50 (v1.4, RACore 1.0)")
p.save()

pn = Doc("docs/PLAN-NUCLEO.md")
pn.rep("- **Fase 5:** psiq, urg, geri y anest, una por versión, con el alcance reducido.",
       "- ~~**Fase 5:**~~ hecha (3 dic 2026): Psiq v1.4 (44), Urg v1.3 (51), Geri v1.3 (44) y Anest v1.4 (50) usan `RACore 1.0` (alcance reducido: crypto, backup.formats, bridge, rol y migrateLegacy), modo seguro sin núcleo e instalación atómica de `/core/ra-core-1.0.js` en cada `sw.js`.")
pn.save()

# ---------------------------------------------------------------- pruebas/e2e_ra.cjs
e = Doc("pruebas/e2e_ra.cjs")
e.rep("'anest-assist-v1.3'", "'anest-assist-v1.4'")
e.rep("  await ctxB4b.close();\n  ok('Sin errores de JavaScript', errs.length === 0, errs.join(' ; '));", """  await ctxB4b.close();
  // Fase 5: Psiq, Urg, Geri y Anest (caché de ra-core-1.0.js, offline, bloqueo /core/** y falla atómica de sw.js sin núcleo)
  const fase5 = [
    ['psiq', 'psiq-assist-v1.4', /Psiq Assist/],
    ['urg', 'urg-assist-v1.3', /Urg Assist/],
    ['geri', 'geri-assist-v1.3', /Geri Assist/],
    ['anest', 'anest-assist-v1.4', /Anest Assist/]
  ];
  const psiqPage = await page('/apps/psiq/');
  await psiqPage.waitForTimeout(400);
  await psiqPage.reload();
  await psiqPage.waitForTimeout(500);
  const pages5 = { psiq: psiqPage, urg, geri, anest };
  for (const [id, cache] of fase5) {
    const hasCore5 = await hub.evaluate(async (cn) => {
      try { return (await (await caches.open(cn)).keys()).map((q) => new URL(q.url).pathname).includes('/core/ra-core-1.0.js'); } catch (_) { return false; }
    }, cache);
    ok(id + ': la caché ' + cache + ' contiene /core/ra-core-1.0.js', hasCore5);
  }
  await ctx.setOffline(true);
  for (const [id, , tit] of fase5) {
    let st = 'sin datos';
    try { await pages5[id].reload(); await pages5[id].waitForTimeout(600); st = await pages5[id].evaluate(() => typeof window.RACore + ' ' + (window.RACore && window.RACore.version) + ' ' + document.title); } catch (x) { st = 'error: ' + x.message; }
    ok(id + ' sin red: recarga con window.RACore definido', /^object 1\\./.test(st) && tit.test(st), st);
  }
  await ctx.setOffline(false);
  const ctxB5 = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
  for (const [id, , tit] of fase5) {
    const p5 = await ctxB5.newPage();
    p5.on('pageerror', (x) => errs.push(id + '-sin-nucleo: ' + x.message));
    await p5.route('**/core/**', (q) => q.abort());
    await p5.goto(BASE + '/apps/' + id + '/'); await p5.waitForTimeout(600);
    const sinRac = await p5.evaluate((reSrc) => typeof window.RACore === 'undefined' && new RegExp(reSrc).test(document.title), tit.source);
    ok(id + ' con /core/** bloqueado: abre sin RACore ni errores de JS', sinRac);
    await p5.close();
  }
  await ctxB5.close();
  // Atomicidad de install en los 4 sw.js: si /core/** falla al instalar, la caché no queda instalada sin el núcleo
  const ctxSwFail = await b.newContext({ viewport: { width: 390, height: 844 } });
  await ctxSwFail.route('**/core/**', (q) => q.abort());
  for (const [id, cache] of fase5) {
    const pSw = await ctxSwFail.newPage();
    await pSw.goto(BASE + '/apps/' + id + '/');
    await pSw.waitForTimeout(1200);
    const swAtomicOk = await pSw.evaluate(async (cn) => {
      try {
        const reg = await navigator.serviceWorker.getRegistration();
        const hasCache = (await caches.keys()).includes(cn);
        const cacheKeys = hasCache ? (await (await caches.open(cn)).keys()).map((q) => new URL(q.url).pathname) : [];
        const badInstalled = Boolean(reg && (reg.active || reg.waiting)) && !cacheKeys.includes('/core/ra-core-1.0.js');
        return !badInstalled && !hasCache;
      } catch (_) { return false; }
    }, cache);
    ok(id + ': sw.js falla atómicamente en install si falta /core/ra-core-1.0.js', swAtomicOk);
    await pSw.close();
  }
  await ctxSwFail.close();
  ok('Sin errores de JavaScript', errs.length === 0, errs.join(' ; '));""")
e.save()

print("anest v1.4 y cierre fase 5 aplicado")
