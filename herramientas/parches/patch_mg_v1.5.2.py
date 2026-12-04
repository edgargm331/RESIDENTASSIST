#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MG Assist v1.5.2: usa el nucleo compartido RACore 1.0 (fase 4a, piloto).
1. <script src="../../core/ra-core-1.0.js"> sincrono antes del script principal; RAC = RACore 1.x o null.
2. Las funciones raIsShared, raIsOwn, raBackupTarget, raBridgeText, raRolRead, raRolMerge, raMigrateLegacy,
   deriveAesKey, stripForAi y detectPii pasan a ser envolturas delgadas (mismo nombre y firma). Base64 del respaldo: RAC.crypto.b64.
3. Modo seguro sin nucleo: lo que corre al iniciar no lanza error; la IA, el respaldo y el rol avisan
   "Recarga con internet para usar esta funcion." y no envian nada. detectPii y stripForAi FALLAN CERRADO
   (detectPii nunca devuelve [] sin verificar; stripForAi lanza). Las calculadoras no dependen del nucleo.
4. sw.js: mg-assist-v1.5.2 y el nucleo en CORE_ASSETS (instalacion atomica).
5. Pruebas 47 -> 49. Sin cambios de dosis, claves de localStorage, formato del respaldo ni estetica.
Uso: patch_mg_v1.5.2.py <repo residentassist>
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


# ---------------------------------------------------------------- apps/mg/index.html
d = Doc("apps/mg/index.html")
rep = d.rep

# Version visible y contador
rep('MG Assist v1.5.1 · Tema "Base44"', 'MG Assist v1.5.2 · Tema "Base44"')
rep('<span class="spec-pill">MG · v1.5.1</span>', '<span class="spec-pill">MG · v1.5.2</span>')
rep('<strong>MG Assist v1.5.1</strong> · Base Resident Assist', '<strong>MG Assist v1.5.2</strong> · Base Resident Assist')
rep('Ajustes · MG Assist v1.5.1', 'Ajustes · MG Assist v1.5.2')
rep('specialty: "mg", version: "1.5.1"', 'specialty: "mg", version: "1.5.2"')
rep(f'Autodiagnóstico determinístico ({VIEJAS} pruebas)', f'Autodiagnóstico determinístico ({NUEVAS} pruebas)')
rep(f'Ejecutar pruebas ({VIEJAS})', f'Ejecutar pruebas ({NUEVAS})')
rep(f'& {VIEJAS} PRUEBAS', f'& {NUEVAS} PRUEBAS')
rep(f'// {VIEJAS} Pruebas Determin', f'// {NUEVAS} Pruebas Determin')

# 1) Nucleo sincrono antes del script principal
rep("""  <script>
    (function () {
      "use strict";

      /* =======================================================
         CONFIGURACIÓN BASE (NÚCLEO RESIDENT ASSIST → MG ASSIST)""", """  <script src="../../core/ra-core-1.0.js"></script>
  <script>
    (function () {
      "use strict";

      /* =======================================================
         CONFIGURACIÓN BASE (NÚCLEO RESIDENT ASSIST → MG ASSIST)""")

# 2) RAC y aviso de modo seguro
rep("""specialty: "mg", version: "1.5.2", prefix: "ra_v1_" };
""", """specialty: "mg", version: "1.5.2", prefix: "ra_v1_" };
      /* v1.5.2: núcleo compartido (core/ra-core-1.0.js). Si no cargó (primera vez sin internet) queda en null:
         lo clínico y las calculadoras siguen; la IA, el respaldo y el rol avisan y no hacen nada. `let` solo para la prueba de modo seguro. */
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

# stripForAi y detectPii: cuerpo completo al nucleo (perfil mg explicito); fallan cerrado
i0 = d.t.index("      function stripForAi(text, folio) {")
i1 = d.t.index("      function detectPii(text) {")
i2 = d.t.index('      $("nota-input").addEventListener("input"')
assert 0 < i0 < i1 < i2
assert d.t.count("      function stripForAi(text, folio) {") == 1 and d.t.count("      function detectPii(text) {") == 1
d.t = d.t[:i0] + """      function stripForAi(text, folio) {
        if (!RAC) raNeedCore(); /* sin núcleo no se anonimiza: nunca se manda texto sin limpiar */
        try { return RAC.pii.stripForAi(text, folio, { profile: "mg" }); } catch (_) { raNeedCore(); }
      }
      /* Falla cerrado: sin núcleo (o si el núcleo falla) no devuelve [] ni "sin datos": marca noVerificado y el envío se bloquea. */
      function detectPii(text) {
        const noVerificado = () => { const h = ["no se pudo verificar"]; h.noVerificado = true; return h; };
        if (!RAC) return noVerificado();
        try { return RAC.pii.detect(text, "mg"); } catch (_) { return noVerificado(); }
      }

""" + d.t[i2:]

rep("""        const pii = detectPii(txt);
        const st = $("nota-pii-status");
        st.textContent = pii.length ? "⚠️ Posible dato personal: " + pii.join(", ") : "Sin datos personales detectados";""",
    """        const pii = detectPii(txt);
        const st = $("nota-pii-status");
        st.textContent = pii.noVerificado ? "⚠️ No se pudo verificar datos personales: recarga con internet" : pii.length ? "⚠️ Posible dato personal: " + pii.join(", ") : "Sin datos personales detectados";""")

# IA: guardas
rep("""      $("btn-format-ai").addEventListener("click", async () => {
        const base = $("nota-output").value.trim() || buildNom004Note();""", """      $("btn-format-ai").addEventListener("click", async () => {
        if (!RAC) { showToast(RA_CORE_MSG); return; }
        const base = $("nota-output").value.trim() || buildNom004Note();""")
rep("""        const pii = detectPii(baseAi);
        if (pii.length) {""", """        const pii = detectPii(baseAi);
        if (pii.noVerificado) { showToast(RA_CORE_MSG); return; }
        if (pii.length) {""")
rep("""      async function callAiBridge({ task = "texto", prompt, contents, systemInstruction }) {
""", """      async function callAiBridge({ task = "texto", prompt, contents, systemInstruction }) {
        if (!RAC) raNeedCore(); /* nada sale sin el núcleo (ni al puente ni a la API directa) */
""")

# Rol: guarda
rep("""      $("btn-rol-save").addEventListener("click", () => {
""", """      $("btn-rol-save").addEventListener("click", () => {
        if (!RAC) { showToast(RA_CORE_MSG); return; }
""")

# Respaldo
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
rep("""        const file = e.target.files?.[0]; e.target.value = ""; if (!file) return;
        const pass = $("bk-pass").value;""", """        const file = e.target.files?.[0]; e.target.value = ""; if (!file) return;
        if (!RAC) { showToast(RA_CORE_MSG); return; }
        const pass = $("bk-pass").value;""")

# Pruebas (47 -> 49)
rep("""              src.indexOf("hcIterValida") > -1 && src.indexOf("hcIterValida") < src.indexOf("deriveAesKey") && src.indexOf("env.iter) ||") === -1;
          }]
        ];""", """              src.indexOf("hcIterValida") > -1 && src.indexOf("hcIterValida") < src.indexOf("deriveAesKey") && src.indexOf("env.iter) ||") === -1;
          }],
          ["v1.5.2: Usa el núcleo RACore 1.0 (las envolturas delegan y dan lo mismo que el núcleo)", () => {
            if (!RAC || window.RACore !== RAC || !/^1\\./.test(RACore.version)) return false;
            const entradas = [{ candidates: [{ content: { parts: [{ text: "a" }, { text: "b" }] } }] }, { ok: true, text: "t" }, {}, null];
            const claves = ["ra_v1_rol", "ra_v1_med_cedula", "ra_v1_proxy_token", "ra_v1_fichas", "ra_v1_mg_fichas", "ra_v1_mg_hc", "ra_v1_zz_history", "ra_v1_psiq_x", "otra"];
            const dd = deriveAesKey("prueba-ra", new Uint8Array(16), 1000); dd.catch(() => {});
            const folio = "EXP-998877", nota = "Elabora: Dr. X\\nIdentificación: 40a M | " + folio + " | cama 3\\nFC 83 lpm";
            return entradas.every((x) => raBridgeText(x) === RACore.bridge.text(x)) &&
              claves.every((k) => raIsShared(k) === RACore.keys.isShared(k) && raIsOwn(k) === RACore.keys.isOwn(k, "mg") &&
                raBackupTarget(k, APP_META.id) === RACore.keys.backupTarget(k, APP_META.id, { appKey: "mg", appId: APP_META.id, legacyOwn: RA_LEGACY_OWN }) &&
                raBackupTarget(k, "otra-assist") === RACore.keys.backupTarget(k, "otra-assist", { appKey: "mg", appId: APP_META.id, legacyOwn: RA_LEGACY_OWN })) &&
              raBackupTarget("ra_v1_fichas", APP_META.id) === "ra_v1_mg_fichas" &&
              raRolRead({ pattern: 5, anchor: "2026-12-01" }).cada === RACore.rol.read({ pattern: 5, anchor: "2026-12-01" }).cada &&
              stripForAi(nota, [folio]) === RACore.pii.stripForAi(nota, [folio], { profile: "mg" }) && stripForAi(nota, [folio]).indexOf(folio) === -1 &&
              detectPii("CURP GAML010426HGTXYZ01 Tel 4431234567").join() === RACore.pii.detect("CURP GAML010426HGTXYZ01 Tel 4431234567", "mg").join() &&
              dd instanceof Promise && String(deriveAesKey).indexOf("RAC.crypto.deriveKey") !== -1 && String(raBridgeText).indexOf("RAC.bridge.text") !== -1;
          }],
          ["v1.5.2: modo seguro sin núcleo — calculadoras siguen; IA, rol y respaldo fallan cerrado y no mandan nada", () => {
            const sv = RAC, realFetch = window.fetch, llamadas = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {
              window.fetch = (u) => { llamadas.push(String(u)); return Promise.reject(new Error("prueba")); };
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              const verificar = () => {
                const a = detectPii("Tel 4431234567"), b = detectPii("Dolor torácico");
                let lanza = false; try { stripForAi("texto", ["EXP-998877"]); } catch (_) { lanza = true; }
                let lanzaRol = false; try { raRolMerge(null, { cada: 3, inicio: "2026-12-02" }); } catch (_) { lanzaRol = true; }
                callAiBridge({ prompt: "x" }).catch(() => {});
                deriveAesKey("p", new Uint8Array(16), 1000).catch(() => {});
                return a.noVerificado === true && b.noVerificado === true && b.length > 0 && lanza && lanzaRol && llamadas.length === 0;
              };
              RAC = null;
              raMigrateLegacy();
              const sinNucleo = verificar() && raIsShared("ra_v1_rol") === false && raIsOwn("ra_v1_mg_hc") === false && raBackupTarget("ra_v1_rol", APP_META.id) === null &&
                raBridgeText({ text: "x" }) === "" && raRolRead({ cada: 5 }).cada === 4 && computeRenal(40, 70, 170, 0.9, "M").valid && computeHollidaySegar(8) === 800;
              RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { detect() { throw new Error("falla"); }, stripForAi() { throw new Error("falla"); } } };
              /* núcleo roto solo en la anonimización: detectPii y stripForAi fallan cerrado (rol y puente sí siguen disponibles) */
              const ra = detectPii("Tel 4431234567"), rb = detectPii("Dolor torácico");
              let rl = false; try { stripForAi("texto", ["EXP-998877"]); } catch (_) { rl = true; }
              const nucleoRoto = ra.noVerificado === true && rb.noVerificado === true && rb.length > 0 && rl;
              return sinNucleo && nucleoRoto;
            } finally {
              RAC = sv; window.fetch = realFetch;
              kk.forEach((k, i) => { if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); });
            }
          }]
        ];""")
d.save()

# ---------------------------------------------------------------- apps/mg/sw.js
s = Doc("apps/mg/sw.js")
s.rep("MG Assist v1.5.1 (Núcleo Resident Assist)", "MG Assist v1.5.2 (Núcleo Resident Assist)")
s.rep('const CACHE_NAME = "mg-assist-v1.5.1";', 'const CACHE_NAME = "mg-assist-v1.5.2";')
s.rep('const CORE_ASSETS = ["./", "./index.html"];', 'const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.0.js"]; // el núcleo va en la instalación atómica')
s.save()

# ---------------------------------------------------------------- Hub, README, CLAUDE.md, plan, e2e
h = Doc("index.html")
h.rep('version: "v1.5.1",', 'version: "v1.5.2",')
h.rep('"Historia clínica NOM-004", "47 pruebas"]', f'"Historia clínica NOM-004", "{NUEVAS} pruebas"]')
h.save()
r = Doc("README.md")
r.rep("MG Assist v1.5.1  (47 pruebas)", f"MG Assist v1.5.2  ({NUEVAS} pruebas)")
r.save()
c = Doc("CLAUDE.md")
c.rep("| mg | MG Assist | v1.5.1 | 47 |", f"| mg | MG Assist | v1.5.2 | {NUEVAS} |")
c.save()
p = Doc("docs/Resident-Assist-plan.md")
p.rep("v1.5.1 (47 pruebas, historia clínica completa NOM-004; guardado, purga y archivo cifrado corregidos)",
      f"v1.5.2 ({NUEVAS} pruebas, historia clínica completa NOM-004; usa el núcleo compartido RACore 1.0, con modo seguro si no carga)")
p.rep("MG 47/47 (v1.5.1, historia clínica NOM-004)", f"MG {NUEVAS}/{NUEVAS} (v1.5.2, núcleo RACore 1.0, historia clínica NOM-004)")
p.save()
e = Doc("pruebas/e2e_ra.cjs")
e.rep("'mg-assist-v1.5.1'", "'mg-assist-v1.5.2'")
e.rep("  ok('Sin errores de JavaScript', errs.length === 0, errs.join(' ; '));", r"""  // MG v1.5.2: núcleo RACore 1.0 (caché, sin red y con el núcleo bloqueado)
  const mgCore = await hub.evaluate(async () => { try { return (await (await caches.open('mg-assist-v1.5.2')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
  ok('MG: la caché mg-assist-v1.5.2 contiene /core/ra-core-1.0.js', mgCore.includes('/core/ra-core-1.0.js'), mgCore.join(', '));
  await ctx.setOffline(true);
  let mgOff = 'sin datos';
  try { await mg.reload(); await mg.waitForTimeout(800); mgOff = await mg.evaluate(() => typeof window.RACore + ' ' + (window.RACore && window.RACore.version) + ' ' + document.title); } catch (x) { mgOff = 'error: ' + x.message; }
  await ctx.setOffline(false);
  ok('MG sin red: recarga y abre con window.RACore definido', /^object 1\./.test(mgOff) && /MG Assist/.test(mgOff), mgOff);
  const ctxB = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
  const pb = await ctxB.newPage(); const postsB = [];
  pb.on('pageerror', (x) => errs.push('mg-sin-nucleo: ' + x.message));
  pb.on('request', (q) => { if (q.method() === 'POST') postsB.push(q.url()); });
  await pb.route('**/core/**', (q) => q.abort());
  await pb.addInitScript(([u, t]) => { localStorage.setItem('ra_v1_conn_mode', 'proxy'); localStorage.setItem('ra_v1_proxy_url', u); localStorage.setItem('ra_v1_proxy_token', t); }, [PUENTE, TOKEN]);
  await pb.goto(BASE + '/apps/mg/'); await pb.waitForTimeout(800);
  ok('MG con /core/** bloqueado: abre sin RACore', (await pb.evaluate(() => typeof window.RACore)) === 'undefined');
  await pb.fill('#ren-edad', '40'); await pb.selectOption('#ren-sexo', 'M'); await pb.fill('#ren-peso', '70'); await pb.fill('#ren-talla', '170'); await pb.fill('#ren-cr', '0.9');
  await pb.waitForTimeout(300);
  const cg = await pb.evaluate(() => document.getElementById('ren-cg-val').textContent);
  ok('MG sin núcleo: la calculadora renal funciona (Cockcroft-Gault ~108)', /10[78]/.test(cg), cg);
  await pb.evaluate(() => { const t = document.getElementById('nota-input'); t.value = 'Paciente masculino con dolor torácico 4431234567'; t.dispatchEvent(new Event('input', { bubbles: true })); });
  const piiTxt = await pb.evaluate(() => document.getElementById('nota-pii-status').textContent);
  ok('MG sin núcleo: el indicador de datos personales dice «No se pudo verificar» (no «Sin datos personales»)', /No se pudo verificar/.test(piiTxt) && !/Sin datos personales/.test(piiTxt), piiTxt);
  await pb.evaluate(() => document.getElementById('btn-format-ai').click()); await pb.waitForTimeout(700);
  const toastB = await pb.evaluate(() => document.getElementById('toast').textContent);
  ok('MG sin núcleo: la IA avisa «Recarga con internet» y no envía nada al puente', /Recarga con internet/.test(toastB) && postsB.filter((u) => u.startsWith(PUENTE)).length === 0, toastB + ' | POST: ' + postsB.join(','));
  await pb.evaluate(() => { document.getElementById('bk-pass').value = 'clave-prueba-123'; document.getElementById('bk-pass2').value = 'clave-prueba-123'; document.getElementById('btn-bk-crear').click(); }); await pb.waitForTimeout(500);
  ok('MG sin núcleo: el respaldo avisa «Recarga con internet»', /Recarga con internet/.test(await pb.evaluate(() => document.getElementById('toast').textContent)));
  ok('MG sin núcleo: ningún POST salió al puente', postsB.filter((u) => u.startsWith(PUENTE)).length === 0, postsB.join(','));
  await ctxB.close();
  ok('Sin errores de JavaScript', errs.length === 0, errs.join(' ; '));""")
e.save()
print("OK")
