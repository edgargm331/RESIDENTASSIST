#!/usr/bin/env python3
"""Psiq Assist v1.1: comparte médico, puente y rol con las demás apps de residentassist.app; respaldo 600,000.
Uso: patch_psiq_v11.py <carpeta_entrada apps/psiq> <carpeta_salida>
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
    assert c == count, f"psiq: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)

HELPERS = '''    let toastTimer = null;

    /* v1.1 · Lo compartido con las demás apps de residentassist.app (MG, Cx, GyO, MI, Pedi y el Hub):
       médico en ra_v1_med_*, puente en ra_v1_proxy_url / ra_v1_proxy_token y rol con cada/inicio.
       Psiq sigue guardando su propia copia (ra_v1_doctor_profile, ra_v1_ai_bridge) para no perder nada. */
    const RA_MED_MAP = [["name", "med_nombre"], ["ced", "med_cedula"], ["inst", "med_unidad"], ["tel", "med_tel"], ["dir", "med_domicilio"]];
    const RA_BK_ITER = 600000;        // respaldos nuevos (OWASP 2023; igual que TyO)
    const RA_BK_ITER_LEGACY = 120000; // respaldos de la v1.0
    // Pura: une el perfil propio de Psiq con los datos compartidos (lo compartido gana si trae valor).
    function raDoctorMerge(own, shared) {
      const out = Object.assign({}, own && typeof own === "object" ? own : {});
      RA_MED_MAP.forEach(([k, s]) => { const v = shared && typeof shared[s] === "string" ? shared[s].trim() : ""; if (v) out[k] = v; });
      return out;
    }
    function raDoctorGet() {
      const shared = {};
      RA_MED_MAP.forEach(([, s]) => { shared[s] = LS.getRaw("ra_v1_" + s, ""); });
      return raDoctorMerge(LS.get(STORAGE_KEYS.doctor, {}), shared);
    }
    function raDoctorSet(doc) {
      LS.set(STORAGE_KEYS.doctor, doc);
      RA_MED_MAP.forEach(([k, s]) => { if (typeof doc[k] === "string") LS.setRaw("ra_v1_" + s, doc[k]); });
    }
    function raBridgeGet() {
      const own = LS.get(STORAGE_KEYS.bridge, { url: "", token: "" }) || {};
      return { url: LS.getRaw("ra_v1_proxy_url", "") || own.url || "", token: LS.getRaw("ra_v1_proxy_token", "") || own.token || "" };
    }
    function raBridgeSet(br) {
      LS.set(STORAGE_KEYS.bridge, br);
      LS.setRaw("ra_v1_proxy_url", br.url || "");
      LS.setRaw("ra_v1_proxy_token", br.token || "");
      LS.setRaw("ra_v1_conn_mode", "proxy");
    }
    // Puras: rol compartido (Psiq usa pattern/anchor; las demás apps, cada/inicio).
    function raRolPsiq(r) {
      r = r && typeof r === "object" ? r : {};
      return { pattern: Number(r.pattern || r.cada) || 3, anchor: r.anchor || r.inicio || new Date().toISOString().slice(0, 10), turno: r.turno || "G" };
    }
    function raRolMergePsiq(prev, cur) {
      const base = prev && typeof prev === "object" ? prev : {};
      return Object.assign({}, base, cur, { cada: cur.pattern, inicio: cur.anchor });
    }'''


# Médico compartido
rep('LS.get(STORAGE_KEYS.doctor, {})', 'raDoctorGet()', 5)
rep('if (data.doctor) LS.set(STORAGE_KEYS.doctor, data.doctor);', 'if (data.doctor) raDoctorSet(data.doctor);')
rep('''        LS.set(STORAGE_KEYS.doctor, {
          name: $("cfg-doc-name").value.trim(),''', '''        raDoctorSet({
          name: $("cfg-doc-name").value.trim(),''')

# Puente compartido
rep('const bridge = LS.get(STORAGE_KEYS.bridge, { url: "", token: "" });', 'const bridge = raBridgeGet();')
rep('const br = LS.get(STORAGE_KEYS.bridge, {});', 'const br = raBridgeGet();')
rep('''        LS.set(STORAGE_KEYS.bridge, {
          url: $("cfg-ai-url").value.trim(),''', '''        raBridgeSet({
          url: $("cfg-ai-url").value.trim(),''')
rep('$("cfg-ai-status").textContent = "Puente IA guardado localmente (ra_v1_ai_bridge).";',
    '$("cfg-ai-status").textContent = "Puente IA guardado en este teléfono y compartido con las demás apps de Resident Assist.";')

# Rol compartido
rep('const cfg = LS.get(STORAGE_KEYS.rol, { pattern: 3, anchor: new Date().toISOString().slice(0, 10), turno: "G" });',
    'const cfg = raRolPsiq(LS.get(STORAGE_KEYS.rol, null));')
rep('''        LS.set(STORAGE_KEYS.rol, {
          pattern: Number($("rol-pattern").value) || 3,
          anchor: $("rol-anchor").value || new Date().toISOString().slice(0, 10),
          turno: $("rol-turno").value.trim() || "G"
        });''', '''        LS.set(STORAGE_KEYS.rol, raRolMergePsiq(LS.get(STORAGE_KEYS.rol, null), {
          pattern: Number($("rol-pattern").value) || 3,
          anchor: $("rol-anchor").value || new Date().toISOString().slice(0, 10),
          turno: $("rol-turno").value.trim() || "G"
        }));''')

rep('    let toastTimer = null;', HELPERS)

# Respaldo 600,000 (lee los de 120,000)
rep('async function deriveBackupKey(password, saltBytes) {', 'async function deriveBackupKey(password, saltBytes, iter) {')
rep('{ name: "PBKDF2", salt: saltBytes, iterations: 120000, hash: "SHA-256" },', '{ name: "PBKDF2", salt: saltBytes, iterations: iter || RA_BK_ITER_LEGACY, hash: "SHA-256" },')
rep('const key = await deriveBackupKey(pass, salt);', 'const key = await deriveBackupKey(pass, salt, RA_BK_ITER);')
rep('          iterations: 120000,\n', '          iterations: RA_BK_ITER,\n')
rep('const key = await deriveBackupKey(pass, b64ToBuf(env.salt));', 'const key = await deriveBackupKey(pass, b64ToBuf(env.salt), Number(env.iterations) || RA_BK_ITER_LEGACY);')
rep('          version: "1.0",\n          exportedAt', '          version: "1.1",\n          exportedAt')
rep('Respaldo Cifrado AES-GCM 256 (PBKDF2 120,000 iter.)', 'Respaldo Cifrado AES-GCM 256 (PBKDF2 600,000 iter.)')
rep('RESPALDO CIFRADO AES-GCM 256 (PBKDF2 120,000 ITER.)', 'RESPALDO CIFRADO AES-GCM 256 (PBKDF2 600,000 ITER.)')

# Prueba 41
rep('''          return lr.maxLevel === "danger" && lr.alerts.length === 2 && pii.includes("CURP");
        }]
      ];''', '''          return lr.maxLevel === "danger" && lr.alerts.length === 2 && pii.includes("CURP");
        }],
        ["41. v1.1: médico, puente y rol compartidos con las demás apps; respaldo 600,000", () => {
          const d = raDoctorMerge({ name: "Viejo", esp: "Psiquiatría" }, { med_nombre: "Dra. Nueva", med_cedula: "1234567", med_unidad: "" });
          const r1 = raRolPsiq({ cada: 4, inicio: "2026-12-01", nombre: "A-D" });
          const r2 = raRolMergePsiq({ nombre: "A-D", horario: "07-07" }, { pattern: 3, anchor: "2026-12-05", turno: "N" });
          return d.name === "Dra. Nueva" && d.ced === "1234567" && d.esp === "Psiquiatría" && !("inst" in d) &&
            r1.pattern === 4 && r1.anchor === "2026-12-01" && r2.cada === 3 && r2.inicio === "2026-12-05" && r2.nombre === "A-D" && r2.horario === "07-07" &&
            RA_BK_ITER === 600000 && RA_BK_ITER_LEGACY === 120000;
        }]
      ];''')

# Versión
rep('Psiq Assist v1.0', 'Psiq Assist v1.1', 2)
rep('PSIQ · v1.0', 'PSIQ · v1.1')
rep('Suite de 40 Pruebas Determinísticas', 'Suite de 41 Pruebas Determinísticas')
rep('Ejecutar 40 pruebas determinísticas', 'Ejecutar 41 pruebas determinísticas')
rep('SUITE DE 40 PRUEBAS DETERMINÍSTICAS OFFLINE', 'SUITE DE 41 PRUEBAS DETERMINÍSTICAS OFFLINE')
(dst / "index.html").write_text(h, encoding="utf-8")

s = (dst / "sw.js").read_text(encoding="utf-8")
assert s.count('const CACHE_NAME = "psiq-assist-v1";') == 1 and s.count("v1.0") == 1
s = s.replace('const CACHE_NAME = "psiq-assist-v1";', 'const CACHE_NAME = "psiq-assist-v1.1";').replace("v1.0", "v1.1")
(dst / "sw.js").write_text(s, encoding="utf-8")
print("psiq: ok (40 → 41 pruebas)")
