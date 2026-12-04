#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Radio Assist v1.1: usa el núcleo compartido RACore 1.0 (fase 4b).
Uso: patch_radio_v1.1.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
VIEJAS, NUEVAS = 47, 49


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


d = Doc("apps/radio/index.html")
rep = d.rep

rep('Radio Assist v1.0 · Tema "Base44"', 'Radio Assist v1.1 · Tema "Base44"')
rep('<span class="spec-pill">RAD · v1.0</span>', '<span class="spec-pill">RAD · v1.1</span>')
rep('<strong>Radio Assist v1.0</strong> · Base Resident Assist', '<strong>Radio Assist v1.1</strong> · Base Resident Assist')
rep('Ajustes · Radio Assist v1.0', 'Ajustes · Radio Assist v1.1')
rep('specialty: "radiologia", version: "1.0"', 'specialty: "radiologia", version: "1.1"')
rep(f'<h4 id="cfg-selftest-title">Autodiagnóstico determinístico ({VIEJAS} pruebas)</h4>', f'<h4 id="cfg-selftest-title">Autodiagnóstico determinístico ({NUEVAS} pruebas)</h4>')
rep(f'Ejecutar pruebas ({VIEJAS})', f'Ejecutar pruebas ({NUEVAS})')
rep(f'RESPALDO CIFRADO AES-GCM & {VIEJAS} PRUEBAS', f'RESPALDO CIFRADO AES-GCM & {NUEVAS} PRUEBAS')
rep(f'// {VIEJAS} Pruebas Determinísticas Reales', f'// {NUEVAS} Pruebas Determinísticas Reales')

rep("""  <script>
    (function () {
      "use strict";

      /* =======================================================
         CONFIGURACIÓN BASE (NÚCLEO RESIDENT ASSIST → RADIO ASSIST)""", """  <script src="../../core/ra-core-1.0.js"></script>
  <script>
    (function () {
      "use strict";

      /* =======================================================
         CONFIGURACIÓN BASE (NÚCLEO RESIDENT ASSIST → RADIO ASSIST)""")

rep("""specialty: "radiologia", version: "1.1", prefix: "ra_v1_" };
""", """specialty: "radiologia", version: "1.1", prefix: "ra_v1_" };
      let RAC = window.RACore && /^1\\./.test(RACore.version) ? RACore : null;
      const RA_CORE_MSG = "Recarga con internet para usar esta función.";
      function raNeedCore() { showToast(RA_CORE_MSG); throw new Error(RA_CORE_MSG); }
""")

rep("""      function raIsShared(k) {
        if (typeof k !== "string" || k.indexOf(APP_META.prefix) !== 0) return false;
        const n = k.slice(APP_META.prefix.length);
        return RA_SHARED.indexOf(n) !== -1 || n.indexOf("med_") === 0;
      }
      function raIsOwn(k) { return typeof k === "string" && k.indexOf(APP_META.prefix + APP_KEY + "_") === 0; }""",
    """      function raIsShared(k) { return RAC ? RAC.keys.isShared(k) : false; }
      function raIsOwn(k) { return RAC ? RAC.keys.isOwn(k, APP_KEY) : false; }""")
rep("""      function raBackupTarget(k, app) {
        if (raIsShared(k) || raIsOwn(k)) return k;
        const n = typeof k === "string" && k.indexOf(APP_META.prefix) === 0 ? k.slice(APP_META.prefix.length) : "";
        if (RA_LEGACY_OWN.indexOf(n) !== -1 && app === APP_META.id) return KA(n);
        return null;
      }""", """      function raBackupTarget(k, app) {
        return RAC ? RAC.keys.backupTarget(k, app, { appKey: APP_KEY, appId: APP_META.id, legacyOwn: RA_LEGACY_OWN }) : null;
      }""")
rep("""      function raBridgeText(data) {
        if (data && typeof data.text === "string" && data.text) return data.text;
        const c = data && Array.isArray(data.candidates) ? data.candidates[0] : null;
        const parts = c && c.content && Array.isArray(c.content.parts) ? c.content.parts : [];
        return parts.map((p) => (p && typeof p.text === "string" ? p.text : "")).join("");
      }""", """      function raBridgeText(data) { return RAC ? RAC.bridge.text(data) : ""; }""")
rep("""      function raRolRead(r) {
        r = r && typeof r === "object" ? r : {};
        return { nombre: r.nombre || "", cada: Number(r.cada || r.pattern) || 4, inicio: r.inicio || r.anchor || "", horario: r.horario || "" };
      }
      function raRolMerge(prev, cur) {
        const base = prev && typeof prev === "object" ? prev : {};
        return Object.assign({}, base, cur, { pattern: cur.cada, anchor: cur.inicio });
      }""", """      function raRolRead(r) {
        if (!RAC) return { nombre: "", cada: 4, inicio: "", horario: "" };
        r = r && typeof r === "object" ? r : {};
        const c = RAC.rol.read(r, { def: 4 });
        return { nombre: r.nombre || "", cada: c.cada, inicio: c.inicio, horario: r.horario || "" };
      }
      function raRolMerge(prev, cur) {
        if (!RAC) raNeedCore();
        return RAC.rol.merge(prev, cur);
      }""")
rep("""      function raMigrateLegacy() {
        try {
          if (location.pathname.indexOf("/apps/") !== -1) return;
          RA_LEGACY_OWN.forEach((n) => {
            const oldK = APP_META.prefix + n, v = localStorage.getItem(oldK);
            if (v === null || localStorage.getItem(KA(n)) !== null) return;
            localStorage.setItem(KA(n), v);
            if (localStorage.getItem(KA(n)) === v) localStorage.removeItem(oldK);
          });
        } catch (_) {}
      }""", """      function raMigrateLegacy() {
        try {
          if (!RAC) return;
          RAC.keys.migrateLegacy(RA_LEGACY_OWN.map((n) => [K(n), KA(n)]), location.pathname, localStorage);
        } catch (_) {}
      }""")

rep("""      function bridgeBody(o) {
        o = o || {};
        return { specialty: APP_META.specialty, task: o.task || "texto", prompt: o.prompt, contents: o.contents, systemInstruction: o.systemInstruction };
      }

      async function callAiBridge({ task = "texto", prompt, contents, systemInstruction }) {
        const mode = localStorage.getItem(K("conn_mode")) || "proxy";""",
    """      function bridgeBody(o) {
        o = o || {};
        return RAC ? RAC.bridge.body(APP_META.specialty, o) : { specialty: APP_META.specialty, task: o.task || "texto", prompt: o.prompt, contents: o.contents, systemInstruction: o.systemInstruction };
      }

      async function callAiBridge({ task = "texto", prompt, contents, systemInstruction }) {
        if (!RAC) raNeedCore();
        const mode = localStorage.getItem(K("conn_mode")) || "proxy";""")
rep("""      $("btn-vision-run").addEventListener("click", async () => {
        if (!visionCropImg || !visionCropRect) { showToast("Selecciona una imagen primero."); return; }""",
    """      $("btn-vision-run").addEventListener("click", async () => {
        if (!RAC) { showToast(RA_CORE_MSG); return; }
        if (!visionCropImg || !visionCropRect) { showToast("Selecciona una imagen primero."); return; }""")

rep("""      $("btn-rol-save").addEventListener("click", () => {
""", """      $("btn-rol-save").addEventListener("click", () => {
        if (!RAC) { showToast(RA_CORE_MSG); return; }
""")

rep("""      async function deriveAesKey(pass, salt, iter) {
        const enc = new TextEncoder();
        const baseKey = await crypto.subtle.importKey("raw", enc.encode(pass), "PBKDF2", false, ["deriveKey"]);
        return crypto.subtle.deriveKey({ name: "PBKDF2", salt, iterations: iter || RA_BK_ITER_LEGACY, hash: "SHA-256" }, baseKey, { name: "AES-GCM", length: 256 }, false, ["encrypt", "decrypt"]);
      }""", """      async function deriveAesKey(pass, salt, iter) {
        if (!RAC) raNeedCore();
        return RAC.crypto.deriveKey(pass, salt, iter || RA_BK_ITER_LEGACY);
      }""")
rep("""      $("btn-bk-crear").addEventListener("click", async () => {
        const p1""", """      $("btn-bk-crear").addEventListener("click", async () => {
        if (!RAC) { showToast(RA_CORE_MSG); return; }
        const p1""")
rep("""        const b64 = (arr) => btoa(String.fromCharCode(...new Uint8Array(arr)));""",
    """        const b64 = (arr) => RAC.crypto.b64(arr);""")
rep("""        const a = document.createElement("a");
        a.href = URL.createObjectURL(new Blob([out], { type: "application/json" }));
        a.download = "radio-assist-respaldo-" + todayISO() + ".json";
        a.click();
        showToast("Respaldo cifrado descargado.");""",
    """        const a = document.createElement("a");
        const url = URL.createObjectURL(new Blob([out], { type: "application/json" }));
        a.href = url;
        a.download = "radio-assist-respaldo-" + todayISO() + ".json";
        a.click();
        setTimeout(() => URL.revokeObjectURL(url), 1000);
        showToast("Respaldo cifrado descargado.");""")
rep("""      $("bk-file").addEventListener("change", async (e) => {
        const file = e.target.files?.[0]; e.target.value = ""; if (!file) return;
        const pass = $("bk-pass").value;""",
    """      $("bk-file").addEventListener("change", async (e) => {
        const file = e.target.files?.[0]; e.target.value = ""; if (!file) return;
        if (!RAC) { showToast(RA_CORE_MSG); return; }
        const pass = $("bk-pass").value;""")

rep("""          ["El contador de pruebas coincide en el título, el botón y la versión visible", () => $("btn-run-selftest").textContent.indexOf("(" + tests.length + ")") !== -1 && $("cfg-selftest-title").textContent.indexOf("(" + tests.length + " pruebas)") !== -1 && $("cfg-title").textContent.indexOf("v" + APP_META.version) !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v" + APP_META.version) !== -1]
        ];""", """          ["El contador de pruebas coincide en el título, el botón y la versión visible", () => $("btn-run-selftest").textContent.indexOf("(" + tests.length + ")") !== -1 && $("cfg-selftest-title").textContent.indexOf("(" + tests.length + " pruebas)") !== -1 && $("cfg-title").textContent.indexOf("v" + APP_META.version) !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v" + APP_META.version) !== -1],
          ["v1.1: Usa el núcleo RACore 1.0 (las envolturas delegan y dan lo mismo que el núcleo)", () => {
            if (!RAC || window.RACore !== RAC || !/^1\\./.test(RACore.version)) return false;
            const entradas = [{ candidates: [{ content: { parts: [{ text: "a" }, { text: "b" }] } }] }, { ok: true, text: "t" }, {}, null];
            const claves = ["ra_v1_rol", "ra_v1_med_cedula", "ra_v1_proxy_token", "ra_v1_fichas", "ra_v1_radio_fichas", "ra_v1_mg_fichas", "ra_v1_zz_history", "otra"];
            const dd = deriveAesKey("prueba-ra", new Uint8Array(16), 1000); dd.catch(() => {});
            return entradas.every((x) => raBridgeText(x) === RACore.bridge.text(x)) &&
              claves.every((k) => raIsShared(k) === RACore.keys.isShared(k) && raIsOwn(k) === RACore.keys.isOwn(k, "radio") &&
                raBackupTarget(k, APP_META.id) === RACore.keys.backupTarget(k, APP_META.id, { appKey: "radio", appId: APP_META.id, legacyOwn: RA_LEGACY_OWN }) &&
                raBackupTarget(k, "otra-assist") === RACore.keys.backupTarget(k, "otra-assist", { appKey: "radio", appId: APP_META.id, legacyOwn: RA_LEGACY_OWN })) &&
              raBackupTarget("ra_v1_fichas", APP_META.id) === null &&
              raBackupTarget("ra_v1_radio_fichas", "otra-assist") === "ra_v1_radio_fichas" &&
              raRolRead({ pattern: 5, anchor: "2026-12-01" }).cada === RACore.rol.read({ pattern: 5, anchor: "2026-12-01" }).cada &&
              bridgeBody({ prompt: "x" }).specialty === "radiologia" &&
              dd instanceof Promise && String(deriveAesKey).indexOf("RAC.crypto.deriveKey") !== -1 && String(raBridgeText).indexOf("RAC.bridge.text") !== -1;
          }],
          ["v1.1: modo seguro sin núcleo — calculadoras siguen; IA, rol y respaldo fallan cerrado y no mandan nada", () => {
            const sv = RAC, realFetch = window.fetch, llamadas = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {
              window.fetch = (u) => { llamadas.push(String(u)); return Promise.reject(new Error("prueba")); };
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              RAC = null;
              raMigrateLegacy();
              let lanzaRol = false; try { raRolMerge(null, { cada: 3, inicio: "2026-12-02" }); } catch (_) { lanzaRol = true; }
              callAiBridge({ prompt: "x" }).catch(() => {});
              deriveAesKey("p", new Uint8Array(16), 1000).catch(() => {});
              return lanzaRol && llamadas.length === 0 && raIsShared("ra_v1_rol") === false && raIsOwn("ra_v1_radio_fichas") === false &&
                raBackupTarget("ra_v1_rol", APP_META.id) === null && raBridgeText({ text: "x" }) === "" && raRolRead({ cada: 5 }).cada === 4 &&
                Math.abs(egfrCkdEpi2021(40, "M", 0.9) - 110.7) < 0.3 && contrastoYodado({ egfr: 25 }).nivel === "danger";
            } finally {
              RAC = sv; window.fetch = realFetch;
              kk.forEach((k, i) => { if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); });
            }
          }]
        ];""")
d.save()

s = Doc("apps/radio/sw.js")
s.rep("Radio Assist v1.0 (Núcleo Resident Assist)", "Radio Assist v1.1 (Núcleo Resident Assist)")
s.rep('const CACHE_NAME = "radio-assist-v1.0";', 'const CACHE_NAME = "radio-assist-v1.1";')
s.rep('const CORE_ASSETS = ["./", "./index.html"];', 'const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.0.js"]; // el núcleo va en la instalación atómica')
s.save()
print("radio v1.1 aplicado")
