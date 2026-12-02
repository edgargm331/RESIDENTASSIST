#!/usr/bin/env python3
"""Geri Assist v1.1: lista para residentassist.app/apps/geri/.
- Lo clínico con prefijo propio: ra_v1_geri_px_list, _px_active, _hist, _doc, _ai.
- Compartido: médico (ra_v1_med_*), puente (ra_v1_proxy_*), tema y rol (ra_v1_rol con cada/inicio).
- Respaldo 600,000 iteraciones (lee los de 120,000).
- Fuera de /apps/ copia una vez los datos v1.0 a las claves nuevas.
Uso: patch_geri_v11.py <repo GERIASSIST> <salida>
"""
import pathlib, shutil, sys

src, dst = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
dst.mkdir(parents=True, exist_ok=True)
for name in ("index.html", "sw.js", "manifest.json", "icon.svg"):
    shutil.copy2(src / name, dst / name)
h = (dst / "index.html").read_text(encoding="utf-8")

def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"geri: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)

rep('''    const KEYS = {
      THEME: "ra_v1_theme",
      DOC: "ra_v1_doc_profile",
      AI: "ra_v1_ai_cfg",
      PX_LIST: "ra_v1_px_list",
      PX_ACTIVE: "ra_v1_px_active",
      HIST: "ra_v1_hist",
      ROL: "ra_v1_rol"
    };''', '''    // v1.1 · En residentassist.app todas las apps comparten origen: lo clínico de Geri va con prefijo propio
    // (ra_v1_geri_…); médico, puente, tema y rol se comparten con las demás apps.
    const KEYS = {
      THEME: "ra_v1_theme",
      DOC: "ra_v1_geri_doc",
      AI: "ra_v1_geri_ai",
      PX_LIST: "ra_v1_geri_px_list",
      PX_ACTIVE: "ra_v1_geri_px_active",
      HIST: "ra_v1_geri_hist",
      ROL: "ra_v1_rol"
    };
    const RA_LEGACY = [["ra_v1_doc_profile", "ra_v1_geri_doc"], ["ra_v1_ai_cfg", "ra_v1_geri_ai"], ["ra_v1_px_list", "ra_v1_geri_px_list"], ["ra_v1_px_active", "ra_v1_geri_px_active"], ["ra_v1_hist", "ra_v1_geri_hist"]];
    const RA_MED_MAP = [["nombre", "ra_v1_med_nombre"], ["cedula", "ra_v1_med_cedula"], ["uni", "ra_v1_med_titulo"], ["dom", "ra_v1_med_domicilio"]];
    const RA_BK_ITER = 600000;        // respaldos nuevos (OWASP 2023; igual que TyO)
    const RA_BK_ITER_LEGACY = 120000; // respaldos de la v1.0''')

rep('''    function lsSet(key, val) {''', '''    // v1.1 · Puras: perfil y rol compartidos con las demás apps de Resident Assist
    function raDoctorMerge(own, shared) {
      const out = Object.assign({}, own && typeof own === "object" ? own : {});
      RA_MED_MAP.forEach(([k, s]) => { const v = shared && typeof shared[s] === "string" ? shared[s].trim() : ""; if (v) out[k] = v; });
      return out;
    }
    function raRolGeri(r) {
      if (!r || typeof r !== "object") return null;
      const start = r.inicio || r.anchor || r.start || "";
      if (!start) return null;
      return { start, freq: Number(r.cada || r.pattern || r.freq) || 4, sede: r.sede || "", hora: r.hora || "07:00" };
    }
    function raRolMergeGeri(prev, cur) {
      const base = prev && typeof prev === "object" ? prev : {};
      return Object.assign({}, base, cur, { cada: cur.freq, inicio: cur.start, pattern: cur.freq, anchor: cur.start });
    }
    function raSharedGet(k) { try { return localStorage.getItem(k) || ""; } catch (_) { return ""; } }
    function raSharedSet(k, v) { try { localStorage.setItem(k, v); } catch (_) {} }
    function raDocSet(doc) {
      lsSet(KEYS.DOC, doc);
      RA_MED_MAP.forEach(([k, s]) => { if (doc && typeof doc[k] === "string") raSharedSet(s, doc[k]); });
    }
    function raAiGet() {
      const own = lsGet(KEYS.AI, { url: "", token: "" }) || {};
      return { url: raSharedGet("ra_v1_proxy_url") || own.url || "", token: raSharedGet("ra_v1_proxy_token") || own.token || "" };
    }
    // Solo fuera de /apps/ (geri-assist.*.workers.dev, donde Geri vive sola): pasa una vez los datos v1.0 a las claves nuevas.
    function raMigrateLegacy() {
      try {
        if (location.pathname.indexOf("/apps/") !== -1) return;
        RA_LEGACY.forEach(([oldK, newK]) => {
          const v = localStorage.getItem(oldK);
          if (v === null || localStorage.getItem(newK) !== null) return;
          localStorage.setItem(newK, v);
          if (localStorage.getItem(newK) === v) localStorage.removeItem(oldK);
        });
      } catch (_) {}
    }

    function lsSet(key, val) {''')

# Médico compartido
rep('''    function getDocProfile() {
      return lsGet(KEYS.DOC, {''', '''    function getDocProfile() {
      const shared = {};
      RA_MED_MAP.forEach(([, s]) => { shared[s] = raSharedGet(s); });
      return raDoctorMerge(lsGet(KEYS.DOC, {''')
rep('''        esp: "Geriatría",
        dom: "[Hospital / Domicilio profesional]"
      });
    }''', '''        esp: "Geriatría",
        dom: "[Hospital / Domicilio profesional]"
      }), shared);
    }''')
rep('''        lsSet(KEYS.DOC, {
          nombre: ($("cfg-doc-nombre").value || "").trim(),''', '''        raDocSet({
          nombre: ($("cfg-doc-nombre").value || "").trim(),''')
rep('if (payload.doc) lsSet(KEYS.DOC, payload.doc);', 'if (payload.doc) raDocSet(payload.doc);')
rep('''      const doc = lsGet(KEYS.DOC, null);
      $("greet-text").textContent''', '''      const doc = raSharedGet("ra_v1_med_nombre") ? getDocProfile() : lsGet(KEYS.DOC, null);
      $("greet-text").textContent''')

# Puente compartido
rep('      const cfg = lsGet(KEYS.AI, { url: "", token: "" });', '      const cfg = raAiGet();')
rep('      const ai = lsGet(KEYS.AI, { url: "", token: "" });', '      const ai = raAiGet();')
rep('''        lsSet(KEYS.AI, {
          url: ($("cfg-ai-url").value || "").trim().replace(/\\/+$/, ""),
          token: ($("cfg-ai-token").value || "").trim()
        });''', '''        lsSet(KEYS.AI, {
          url: ($("cfg-ai-url").value || "").trim().replace(/\\/+$/, ""),
          token: ($("cfg-ai-token").value || "").trim()
        });
        raSharedSet("ra_v1_proxy_url", ($("cfg-ai-url").value || "").trim().replace(/\\/+$/, ""));
        raSharedSet("ra_v1_proxy_token", ($("cfg-ai-token").value || "").trim());
        raSharedSet("ra_v1_conn_mode", "proxy");''')

# Rol compartido
rep('''      const saved = lsGet(KEYS.ROL, null);
      state.rol = saved;''', '''      const saved = raRolGeri(lsGet(KEYS.ROL, null));
      state.rol = saved;''')
rep('        lsSet(KEYS.ROL, state.rol);', '        lsSet(KEYS.ROL, raRolMergeGeri(lsGet(KEYS.ROL, null), state.rol));')
rep('if (payload.rol) lsSet(KEYS.ROL, payload.rol);', 'if (payload.rol && raRolGeri(payload.rol)) lsSet(KEYS.ROL, raRolMergeGeri(lsGet(KEYS.ROL, null), raRolGeri(payload.rol)));')

# Respaldo 600,000
rep('    async function deriveAesKey(password, salt) {', '    async function deriveAesKey(password, salt, iter) {')
rep('        { name: "PBKDF2", salt, iterations: 120000, hash: "SHA-256" },', '        { name: "PBKDF2", salt, iterations: iter || RA_BK_ITER_LEGACY, hash: "SHA-256" },')
rep('      const key = await deriveAesKey(pass, salt);', '      const key = await deriveAesKey(pass, salt, RA_BK_ITER);')
rep('        iterations: 120000,\n', '        iterations: RA_BK_ITER,\n')
rep('        const key = await deriveAesKey(pass, b64ToBytes(bundle.salt));', '        const key = await deriveAesKey(pass, b64ToBytes(bundle.salt), Number(bundle.iterations) || RA_BK_ITER_LEGACY);')
rep('        version: "1.0",\n        exportedAt', '        version: "1.1",\n        exportedAt')
rep('<h4>Respaldo Cifrado AES-GCM 256 (PBKDF2 120,000 iter.)</h4>', '<h4>Respaldo Cifrado AES-GCM 256 (PBKDF2 600,000 iter.)</h4>')
rep('    // 13. RESPALDO CIFRADO AES-GCM 256 (PBKDF2 120,000 ITERACIONES)', '    // 13. RESPALDO CIFRADO AES-GCM 256 (PBKDF2 600,000 ITERACIONES)')

# Migración antes de cargar datos
rep('''    function init() {
      // Tema inicial sincronizado''', '''    function init() {
      raMigrateLegacy();
      // Tema inicial sincronizado''')

# Prueba 41
i = h.index('        ["40. Controlados cantidad en letra + Detector PII"')
j = h.index('\n      ];', i)
h = h[:j] + ''',
        ["41. v1.1: datos propios (ra_v1_geri_*), perfil, puente y rol compartidos; respaldo 600,000", () => {
          const d = raDoctorMerge({ nombre: "Viejo", esp: "Geriatría" }, { ra_v1_med_nombre: "Dra. Nueva", ra_v1_med_cedula: "1234567", ra_v1_med_titulo: "" });
          const r1 = raRolGeri({ cada: 3, inicio: "2026-12-01", nombre: "A-C" });
          const r2 = raRolMergeGeri({ nombre: "A-C", turno: "N" }, { start: "2026-12-05", freq: 5, sede: "Piso", hora: "08:00" });
          return KEYS.PX_LIST === "ra_v1_geri_px_list" && KEYS.HIST === "ra_v1_geri_hist" && KEYS.ROL === "ra_v1_rol" &&
            d.nombre === "Dra. Nueva" && d.cedula === "1234567" && d.esp === "Geriatría" && !("uni" in d) &&
            r1.freq === 3 && r1.start === "2026-12-01" && raRolGeri({}) === null &&
            r2.cada === 5 && r2.inicio === "2026-12-05" && r2.pattern === 5 && r2.turno === "N" && r2.nombre === "A-C" &&
            RA_BK_ITER === 600000 && RA_BK_ITER_LEGACY === 120000;
        }]''' + h[j:]

# Versión
rep('Geri Assist v1.0', 'Geri Assist v1.1', 2)
rep('<span class="ver-chip">GERI · v1.0</span>', '<span class="ver-chip">GERI · v1.1</span>')
rep('Autodiagnóstico Clínico Determinístico (40 pruebas)', 'Autodiagnóstico Clínico Determinístico (41 pruebas)')
rep('Ejecutar 40 pruebas determinísticas', 'Ejecutar 41 pruebas determinísticas')
rep('// 14. SUITE DE 40 PRUEBAS DETERMINÍSTICAS OFFLINE', '// 14. SUITE DE 41 PRUEBAS DETERMINÍSTICAS OFFLINE')
(dst / "index.html").write_text(h, encoding="utf-8")

s = (dst / "sw.js").read_text(encoding="utf-8")
assert s.count('const CACHE_NAME = "geri-assist-v1";') == 1
s = s.replace('const CACHE_NAME = "geri-assist-v1";', 'const CACHE_NAME = "geri-assist-v1.1";')
(dst / "sw.js").write_text(s, encoding="utf-8")
print("geri: ok (40 → 41 pruebas)")
