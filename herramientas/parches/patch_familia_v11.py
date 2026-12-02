#!/usr/bin/env python3
"""Resident Assist · v1.1 de MG, Cx, GyO, MI y Pedi (misma plantilla).

- Lo clínico de cada app con prefijo propio (ra_v1_<app>_fichas, _active_ficha, _history, _modules).
- Compartido en ra_v1_: tema, puente (conn_mode, proxy_url, proxy_token, apikey, model), médico (med_*), rol y hist_ttl.
- Respaldo: 600,000 iteraciones (lee los de 120,000), solo datos compartidos + propios, mapea claves v1.0.
- Puente: acepta «text» (multipack v1) y «candidates» (puente v31/v32).
- Rol compartido con Psiq (cada/inicio ⇄ pattern/anchor).
- Fuera de /apps/ (p. ej. *.workers.dev) copia una vez los datos v1.0 a las claves propias.
Uso: patch_familia_v11.py <carpeta_entrada> <carpeta_salida> <app_key> <pruebas_v10>
"""
import pathlib, shutil, sys

src, dst, key, n = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), sys.argv[3], int(sys.argv[4])
n2 = n + 2
dst.mkdir(parents=True, exist_ok=True)
for f in src.iterdir():
    if f.name in ("index.html", "sw.js", "manifest.json", "icon.svg"):
        shutil.copy2(f, dst / f.name)

h = (dst / "index.html").read_text(encoding="utf-8")

def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"{key}: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)

BLOCK = '''      const K = (name) => APP_META.prefix + name;

      /* v1.1 · Resident Assist en un solo origen (residentassist.app/apps/<id>/):
         lo clínico de esta app va con prefijo propio; médico, puente, tema, rol y plazo del historial se comparten. */
      const APP_KEY = "__KEY__";
      const KA = (name) => APP_META.prefix + APP_KEY + "_" + name;
      const RA_SHARED = ["theme", "conn_mode", "proxy_url", "proxy_token", "apikey", "model", "rol", "hist_ttl"];
      const RA_LEGACY_OWN = ["fichas", "active_ficha", "history", "modules"];
      const RA_BK_ITER = 600000;        // respaldos nuevos (OWASP 2023; igual que TyO)
      const RA_BK_ITER_LEGACY = 120000; // respaldos de la v1.0
      function raIsShared(k) {
        if (typeof k !== "string" || k.indexOf(APP_META.prefix) !== 0) return false;
        const n = k.slice(APP_META.prefix.length);
        return RA_SHARED.indexOf(n) !== -1 || n.indexOf("med_") === 0;
      }
      function raIsOwn(k) { return typeof k === "string" && k.indexOf(APP_META.prefix + APP_KEY + "_") === 0; }
      // Pura: ¿a qué clave va cada dato de un respaldo? null = no se toca (es de otra app).
      function raBackupTarget(k, app) {
        if (raIsShared(k) || raIsOwn(k)) return k;
        const n = typeof k === "string" && k.indexOf(APP_META.prefix) === 0 ? k.slice(APP_META.prefix.length) : "";
        if (RA_LEGACY_OWN.indexOf(n) !== -1 && app === APP_META.id) return KA(n);
        return null;
      }
      // Pura: texto de la respuesta del puente («text» del multipack v1 o «candidates» del puente v31/v32).
      function raBridgeText(data) {
        if (data && typeof data.text === "string" && data.text) return data.text;
        const c = data && Array.isArray(data.candidates) ? data.candidates[0] : null;
        const parts = c && c.content && Array.isArray(c.content.parts) ? c.content.parts : [];
        return parts.map((p) => (p && typeof p.text === "string" ? p.text : "")).join("");
      }
      // Puras: rol compartido con las demás apps (esta usa cada/inicio; Psiq usa pattern/anchor).
      function raRolRead(r) {
        r = r && typeof r === "object" ? r : {};
        return { nombre: r.nombre || "", cada: Number(r.cada || r.pattern) || 4, inicio: r.inicio || r.anchor || "", horario: r.horario || "" };
      }
      function raRolMerge(prev, cur) {
        const base = prev && typeof prev === "object" ? prev : {};
        return Object.assign({}, base, cur, { pattern: cur.cada, anchor: cur.inicio });
      }
      // Solo fuera de /apps/ (p. ej. *.workers.dev, donde la app vive sola): copia una vez los datos v1.0
      // (ra_v1_fichas…) a las claves propias y retira la copia vieja cuando la nueva quedó verificada.
      function raMigrateLegacy() {
        try {
          if (location.pathname.indexOf("/apps/") !== -1) return;
          RA_LEGACY_OWN.forEach((n) => {
            const oldK = APP_META.prefix + n, v = localStorage.getItem(oldK);
            if (v === null || localStorage.getItem(KA(n)) !== null) return;
            localStorage.setItem(KA(n), v);
            if (localStorage.getItem(KA(n)) === v) localStorage.removeItem(oldK);
          });
        } catch (_) {}
      }'''.replace("__KEY__", key)

rep('      const K = (name) => APP_META.prefix + name;', BLOCK)

# Datos clínicos con prefijo propio
for name, cnt in (("fichas", 2), ("history", 2), ("modules", 3)):
    rep(f'K("{name}")', f'KA("{name}")', cnt)
c = h.count('K("active_ficha")')
assert c == 3, f"{key}: active_ficha {c}"
h = h.replace('K("active_ficha")', 'KA("active_ficha")')

# Puente
rep('if (!resp.ok || !data.ok) throw new Error(data.error || "HTTP " + resp.status);',
    'if (!resp.ok || data.ok === false || data.error) throw new Error(data.error || "HTTP " + resp.status);')
rep('return data.text || "";', 'return raBridgeText(data);')
rep('(data.specialties || [', '(data.specialties || data.supportedSpecialties || [')

# Respaldo
rep('async function deriveAesKey(pass, salt) {', 'async function deriveAesKey(pass, salt, iter) {')
rep('iterations: 120000,', 'iterations: iter || RA_BK_ITER_LEGACY,')
rep('const key = await deriveAesKey(p1, salt);', 'const key = await deriveAesKey(p1, salt, RA_BK_ITER);')
rep('if (k && k.startsWith(APP_META.prefix) && !k.includes("token") && !k.includes("apikey")) payload.data[k] = localStorage.getItem(k);',
    'if (k && (raIsShared(k) || raIsOwn(k)) && !k.includes("token") && !k.includes("apikey")) payload.data[k] = localStorage.getItem(k);')
rep('const out = JSON.stringify({ app: "resident-assist-backup", v: 1, salt: b64(salt), iv: b64(iv), ct: b64(ct) }, null, 2);',
    'const out = JSON.stringify({ app: "resident-assist-backup", v: 2, iter: RA_BK_ITER, salt: b64(salt), iv: b64(iv), ct: b64(ct) }, null, 2);')
rep('const key = await deriveAesKey(pass, unb64(parsed.salt));',
    'const key = await deriveAesKey(pass, unb64(parsed.salt), Number(parsed.iter) || RA_BK_ITER_LEGACY);')
rep('Object.entries(payload.data || {}).forEach(([k, v]) => { if (k.startsWith(APP_META.prefix)) localStorage.setItem(k, v); });',
    'Object.entries(payload.data || {}).forEach(([k, v]) => { const t = raBackupTarget(k, payload.app); if (t) localStorage.setItem(t, v); });')

# Rol compartido
rep('if (r) { $("rol-nombre").value = r.nombre || ""; $("rol-cada").value = String(r.cada || 4); $("rol-inicio").value = r.inicio || todayISO(); $("rol-horario").value = r.horario || ""; }',
    'if (r) { const rr = raRolRead(r); $("rol-nombre").value = rr.nombre; $("rol-cada").value = String(rr.cada); $("rol-inicio").value = rr.inicio || todayISO(); $("rol-horario").value = rr.horario; }')
rep('localStorage.setItem(K("rol"), JSON.stringify({ nombre: $("rol-nombre").value, cada: Number($("rol-cada").value), inicio: $("rol-inicio").value, horario: $("rol-horario").value }));',
    'localStorage.setItem(K("rol"), JSON.stringify(raRolMerge((() => { try { return JSON.parse(localStorage.getItem(K("rol")) || "null"); } catch { return null; } })(), { nombre: $("rol-nombre").value, cada: Number($("rol-cada").value), inicio: $("rol-inicio").value, horario: $("rol-horario").value })));')

# Migración (solo fuera de /apps/) antes de cargar datos
rep('      /* ---------- Bootstrap inicial ---------- */\n',
    '      /* ---------- Bootstrap inicial ---------- */\n      raMigrateLegacy();\n')

# Pruebas nuevas
rep('\n        ];\n        let ok = 0; const fails = [];',
    ''',
          ["v1.1: datos clínicos con prefijo propio y respaldo sin pisar otras apps", () => KA("fichas") === "ra_v1___KEY___fichas" && raIsShared("ra_v1_med_cedula") && raIsShared("ra_v1_rol") && raIsShared("ra_v1_proxy_url") && !raIsShared("ra_v1_fichas") && !raIsShared("ra_v1_zz_fichas") && raBackupTarget("ra_v1_fichas", APP_META.id) === KA("fichas") && raBackupTarget("ra_v1_fichas", "otra-assist") === null && raBackupTarget("ra_v1_zz_history", APP_META.id) === null && raBackupTarget("ra_v1_med_nombre", "otra-assist") === "ra_v1_med_nombre" && RA_BK_ITER === 600000],
          ["v1.1: puente v31/v32 (candidates) y rol compartido con Psiq", () => raBridgeText({ candidates: [{ content: { parts: [{ text: "ok" }] } }] }) === "ok" && raBridgeText({ ok: true, text: "t" }) === "t" && raBridgeText({}) === "" && raRolRead({ pattern: 5, anchor: "2026-12-01" }).cada === 5 && raRolRead({ pattern: 5, anchor: "2026-12-01" }).inicio === "2026-12-01" && raRolMerge({ turno: "N" }, { cada: 3, inicio: "2026-12-02" }).anchor === "2026-12-02" && raRolMerge({ turno: "N" }, { cada: 3, inicio: "2026-12-02" }).pattern === 3 && raRolMerge({ turno: "N" }, { cada: 3, inicio: "2026-12-02" }).turno === "N"]
        ];
        let ok = 0; const fails = [];'''.replace("__KEY__", key))

# Versión
rep('Assist v1.0', 'Assist v1.1', 3)
rep('· v1.0</span>', '· v1.1</span>')
rep('version: "1.0", prefix', 'version: "1.1", prefix')
rep(f'({n} pruebas)', f'({n2} pruebas)')
rep(f'& {n} PRUEBAS', f'& {n2} PRUEBAS')
rep(f'// {n} Pruebas', f'// {n2} Pruebas')
rep(f'Ejecutar pruebas ({n})', f'Ejecutar pruebas ({n2})')

(dst / "index.html").write_text(h, encoding="utf-8")

s = (dst / "sw.js").read_text(encoding="utf-8")
old = f'const CACHE_NAME = "{key}-assist-v1";'
assert s.count(old) == 1, f"{key}: CACHE_NAME"
s = s.replace(old, f'const CACHE_NAME = "{key}-assist-v1.1";')
assert s.count("v1.0") == 1, f"{key}: comentario sw"
s = s.replace("v1.0", "v1.1")
(dst / "sw.js").write_text(s, encoding="utf-8")
print(f"{key}: ok ({n} → {n2} pruebas)")
