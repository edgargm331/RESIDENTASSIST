#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cx Assist v1.6: usa el núcleo compartido RACore 1.0 (fase 4b).
Uso: patch_cx_v1.6.py <repo residentassist>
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


d = Doc("apps/cx/index.html")
rep = d.rep

# Versión visible y contador
rep('Cx Assist v1.5 · Tema "Base44"', 'Cx Assist v1.6 · Tema "Base44"')
rep('<span class="spec-pill">CX · v1.5</span>', '<span class="spec-pill">CX · v1.6</span>')
rep('<strong>Cx Assist v1.5</strong> · Base Resident Assist', '<strong>Cx Assist v1.6</strong> · Base Resident Assist')
rep('Ajustes · Cx Assist v1.5', 'Ajustes · Cx Assist v1.6')
rep('specialty: "cirugia", version: "1.5"', 'specialty: "cirugia", version: "1.6"')
rep(f'Autodiagnóstico determinístico ({VIEJAS} pruebas)', f'Autodiagnóstico determinístico ({NUEVAS} pruebas)')
rep(f'Ejecutar pruebas ({VIEJAS})', f'Ejecutar pruebas ({NUEVAS})')
rep(f'RESPALDO AES-GCM & {VIEJAS} PRUEBAS', f'RESPALDO AES-GCM & {NUEVAS} PRUEBAS')
rep(f'// {VIEJAS} Pruebas Determinísticas Quirúrgicas', f'// {NUEVAS} Pruebas Determinísticas Quirúrgicas')

# 1) Carga síncrona del núcleo antes del script principal
rep("""  <script>
    (function () {
      "use strict";

      /* =======================================================
         CONFIGURACIÓN BASE (NÚCLEO RESIDENT ASSIST → CX ASSIST)""", """  <script src="../../core/ra-core-1.0.js"></script>
  <script>
    (function () {
      "use strict";

      /* =======================================================
         CONFIGURACIÓN BASE (NÚCLEO RESIDENT ASSIST → CX ASSIST)""")

# 2) RAC y raNeedCore
rep("""specialty: "cirugia", version: "1.6", prefix: "ra_v1_" };
""", """specialty: "cirugia", version: "1.6", prefix: "ra_v1_" };
      let RAC = window.RACore && /^1\\./.test(RACore.version) ? RACore : null;
      const RA_CORE_MSG = "Recarga con internet para usar esta función.";
      function raNeedCore() { showToast(RA_CORE_MSG); throw new Error(RA_CORE_MSG); }
""")

# 3) Envolturas delgadas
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

# 4) stripForAi y detectPii (perfil mg para strip, a4 para detect)
i0 = d.t.index("      function stripForAi(text, folio) {")
i1 = d.t.index("      function detectPii(text) {")
i2 = d.t.index('      $("nota-input").addEventListener("input"')
assert 0 < i0 < i1 < i2
d.t = d.t[:i0] + """      function stripForAi(text, folio) {
        if (!RAC) raNeedCore();
        try { return RAC.pii.stripForAi(text, folio, { profile: "mg" }); } catch (_) { raNeedCore(); }
      }
      function detectPii(text) {
        const noVerificado = () => { const h = ["no se pudo verificar"]; h.noVerificado = true; return h; };
        if (!RAC) return noVerificado();
        try { return RAC.pii.detect(text, "a4"); } catch (_) { return noVerificado(); }
      }

""" + d.t[i2:]

rep("""        const pii = detectPii(txt);
        const st = $("nota-pii-status");
        st.textContent = pii.length ? "⚠️ Posible dato personal: " + pii.join(", ") : "Sin datos personales detectados";""",
    """        const pii = detectPii(txt);
        const st = $("nota-pii-status");
        st.textContent = pii.noVerificado ? "⚠️ No se pudo verificar datos personales: recarga con internet" : pii.length ? "⚠️ Posible dato personal: " + pii.join(", ") : "Sin datos personales detectados";""")

# 5) Guardas en IA, rol y respaldo
rep("""      async function callAiBridge({ task = "texto", prompt, contents, systemInstruction }) {
        const mode = localStorage.getItem(K("conn_mode")) || "proxy";""",
    """      async function callAiBridge({ task = "texto", prompt, contents, systemInstruction }) {
        if (!RAC) raNeedCore();
        const mode = localStorage.getItem(K("conn_mode")) || "proxy";""")
rep("""      $("btn-format-ai").addEventListener("click", async () => {
        const base = $("nota-output").value.trim() || buildNom004Note();""",
    """      $("btn-format-ai").addEventListener("click", async () => {
        if (!RAC) { showToast(RA_CORE_MSG); return; }
        const base = $("nota-output").value.trim() || buildNom004Note();""")
rep("""        const pii = detectPii(baseAi);
        if (pii.length && !await appConfirm(""",
    """        const pii = detectPii(baseAi);
        if (pii.noVerificado) { showToast(RA_CORE_MSG); return; }
        if (pii.length && !await appConfirm(""")

rep("""      $("btn-rol-save").addEventListener("click", () => {
""", """      $("btn-rol-save").addEventListener("click", () => {
        if (!RAC) { showToast(RA_CORE_MSG); return; }
""")

rep("""      async function deriveAesKey(pass, salt, iter) {
        const baseKey = await crypto.subtle.importKey("raw", new TextEncoder().encode(pass), "PBKDF2", false, ["deriveKey"]);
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
        a.download = "cx-assist-respaldo-" + todayISO() + ".json";
        a.click(); showToast("Respaldo cifrado descargado.");""",
    """        const a = document.createElement("a");
        const url = URL.createObjectURL(new Blob([out], { type: "application/json" }));
        a.href = url;
        a.download = "cx-assist-respaldo-" + todayISO() + ".json";
        a.click(); setTimeout(() => URL.revokeObjectURL(url), 1000); showToast("Respaldo cifrado descargado.");""")
rep("""      $("bk-file").addEventListener("change", async (e) => {
        const file = e.target.files?.[0]; e.target.value = ""; if (!file) return;
        const pass = $("bk-pass").value;""",
    """      $("bk-file").addEventListener("change", async (e) => {
        const file = e.target.files?.[0]; e.target.value = ""; if (!file) return;
        if (!RAC) { showToast(RA_CORE_MSG); return; }
        const pass = $("bk-pass").value;""")

# 6) 2 pruebas nuevas (42 -> 44)
rep("""              entrega.indexOf("EXP987654") === -1 && entrega.indexOf("JP") !== -1;
          }]
        ];""", """              entrega.indexOf("EXP987654") === -1 && entrega.indexOf("JP") !== -1;
          }],
          ["v1.6: Usa el núcleo RACore 1.0 (las envolturas delegan y dan lo mismo que el núcleo)", () => {
            if (!RAC || window.RACore !== RAC || !/^1\\./.test(RACore.version)) return false;
            const entradas = [{ candidates: [{ content: { parts: [{ text: "a" }, { text: "b" }] } }] }, { ok: true, text: "t" }, {}, null];
            const claves = ["ra_v1_rol", "ra_v1_med_cedula", "ra_v1_proxy_token", "ra_v1_fichas", "ra_v1_cx_fichas", "ra_v1_mg_fichas", "ra_v1_zz_history", "otra"];
            const dd = deriveAesKey("prueba-ra", new Uint8Array(16), 1000); dd.catch(() => {});
            const folio = "EXP-998877", nota = "Elabora: Dr. X\\nIdentificación: 40a M | " + folio + " | cama 3\\nFC 83 lpm";
            return entradas.every((x) => raBridgeText(x) === RACore.bridge.text(x)) &&
              claves.every((k) => raIsShared(k) === RACore.keys.isShared(k) && raIsOwn(k) === RACore.keys.isOwn(k, "cx") &&
                raBackupTarget(k, APP_META.id) === RACore.keys.backupTarget(k, APP_META.id, { appKey: "cx", appId: APP_META.id, legacyOwn: RA_LEGACY_OWN }) &&
                raBackupTarget(k, "otra-assist") === RACore.keys.backupTarget(k, "otra-assist", { appKey: "cx", appId: APP_META.id, legacyOwn: RA_LEGACY_OWN })) &&
              raBackupTarget("ra_v1_fichas", APP_META.id) === "ra_v1_cx_fichas" &&
              raRolRead({ pattern: 5, anchor: "2026-12-01" }).cada === RACore.rol.read({ pattern: 5, anchor: "2026-12-01" }).cada &&
              stripForAi(nota, [folio]) === RACore.pii.stripForAi(nota, [folio], { profile: "mg" }) && stripForAi(nota, [folio]).indexOf(folio) === -1 &&
              detectPii("CURP GAML010426HGTXYZ01 Tel 4431234567").join() === RACore.pii.detect("CURP GAML010426HGTXYZ01 Tel 4431234567", "a4").join() &&
              dd instanceof Promise && String(deriveAesKey).indexOf("RAC.crypto.deriveKey") !== -1 && String(raBridgeText).indexOf("RAC.bridge.text") !== -1;
          }],
          ["v1.6: modo seguro sin núcleo — calculadoras siguen; IA, rol y respaldo fallan cerrado y no mandan nada", () => {
            const sv = RAC, realFetch = window.fetch, llamadas = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {
              window.fetch = (u) => { llamadas.push(String(u)); return Promise.reject(new Error("prueba")); };
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              const verificar = () => {
                const a = detectPii("Tel 4431234567"), b = detectPii("Dolor abdominal");
                let lanza = false; try { stripForAi("texto", ["EXP-998877"]); } catch (_) { lanza = true; }
                let lanzaRol = false; try { raRolMerge(null, { cada: 3, inicio: "2026-12-02" }); } catch (_) { lanzaRol = true; }
                callAiBridge({ prompt: "x" }).catch(() => {});
                deriveAesKey("p", new Uint8Array(16), 1000).catch(() => {});
                return a.noVerificado === true && b.noVerificado === true && b.length > 0 && lanza && lanzaRol && llamadas.length === 0;
              };
              RAC = null;
              raMigrateLegacy();
              const sinNucleo = verificar() && raIsShared("ra_v1_rol") === false && raIsOwn("ra_v1_cx_fichas") === false && raBackupTarget("ra_v1_rol", APP_META.id) === null &&
                raBridgeText({ text: "x" }) === "" && raRolRead({ cada: 5 }).cada === 4 && computeRenal(40, 70, 170, 0.9, "M").valid && computeHollidaySegar(8) === 800;
              RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { detect() { throw new Error("falla"); }, stripForAi() { throw new Error("falla"); } } };
              const ra = detectPii("Tel 4431234567"), rb = detectPii("Dolor abdominal");
              let rl = false; try { stripForAi("texto", ["EXP-998877"]); } catch (_) { rl = true; }
              return sinNucleo && ra.noVerificado === true && rb.noVerificado === true && rb.length > 0 && rl;
            } finally {
              RAC = sv; window.fetch = realFetch;
              kk.forEach((k, i) => { if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); });
            }
          }]
        ];""")
d.save()

s = Doc("apps/cx/sw.js")
s.rep("Cx Assist v1.5 (Núcleo Resident Assist)", "Cx Assist v1.6 (Núcleo Resident Assist)")
s.rep('const CACHE_NAME = "cx-assist-v1.5";', 'const CACHE_NAME = "cx-assist-v1.6";')
s.rep('const CORE_ASSETS = ["./", "./index.html"];', 'const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.0.js"]; // el núcleo va en la instalación atómica')
s.save()
print("cx v1.6 aplicado")
