#!/usr/bin/env python3
"""Hub de Resident Assist v0.2.
- 9 especialidades activas: MG, Cx, GyO, MI, Pedi y Psiq en apps/<id>/ (comparten origen);
  TyO, Urgencias y Anestesiología a su dirección actual hasta mudarlas (sin compartir datos todavía).
- Contadores calculados, respaldo global 600,000 (lee 120,000) con claves v1.0 mapeadas, 404 sin bucle.
Uso: patch_hub_v02.py <hub_entrada> <salida>
"""
import pathlib, shutil, sys, json

src, dst = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
dst.mkdir(parents=True, exist_ok=True)
for name in ("index.html", "sw.js", "manifest.json", "icon.svg", "CNAME"):
    shutil.copy2(src / name, dst / name)
(dst / ".nojekyll").write_text("")
h = (dst / "index.html").read_text(encoding="utf-8")

def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"hub: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)

def spec_block(sid):
    """Devuelve el texto exacto del objeto de SPECIALTIES con id sid."""
    i = h.index(f'          id: "{sid}",')
    a = h.rindex("        {\n", 0, i)
    b = h.index("\n        }", i) + len("\n        }")
    return h[a:b]

def set_fields(sid, **fields):
    global h
    old = spec_block(sid)
    new = old
    for k, v in fields.items():
        line_start = f"          {k}: "
        val = json.dumps(v, ensure_ascii=False)
        if line_start in new:
            j = new.index(line_start); e = new.index("\n", j)
            new = new[:j] + line_start + val + ("," if new[e - 1] == "," else "") + new[e:]
        else:
            j = new.index("          desc: ")
            new = new[:j] + line_start + val + ",\n" + new[j:]
    assert h.count(old) == 1
    h = h.replace(old, new)

def set_tag(sid, old_tag, new_tag):
    global h
    old = spec_block(sid)
    assert old.count(f'"{old_tag}"') == 1, (sid, old_tag)
    h = h.replace(old, old.replace(f'"{old_tag}"', f'"{new_tag}"'))

# --- Especialidades ---
set_fields("tyo", version="v65", href="https://tyoassistx.edgargm331.workers.dev/", icon="./img/tyo.svg", external=True)
set_tag("tyo", "77 pruebas", "80 pruebas")
set_fields("mg", version="v1.1"); set_tag("mg", "32 pruebas", "34 pruebas")
set_fields("cx", version="v1.1"); set_tag("cx", "36 pruebas", "38 pruebas")
set_fields("gyo", version="v1.1"); set_tag("gyo", "38 pruebas", "40 pruebas")
set_fields("mi", version="v1.1", status="live", href="./apps/mi/", icon="./apps/mi/icon.svg")
set_tag("mi", "Nivel 1", "42 pruebas")
set_fields("pedi", version="v1.1", status="live", href="./apps/pedi/", icon="./apps/pedi/icon.svg")
set_tag("pedi", "Nivel 1", "44 pruebas")
set_fields("urg", version="v1.0", status="live", href="https://urg-assist.edgargm331.workers.dev/", external=True)
set_fields("anest", version="v1.0", status="live", href="https://anest-assist.edgargm331.workers.dev/", external=True)
set_fields("psiq", version="v1.1", status="live", href="./apps/psiq/", icon="./apps/psiq/icon.svg")
set_tag("psiq", "Nivel 2", "41 pruebas")

# --- Tarjetas: aviso para las que aún viven en su propia dirección ---
rep("""              (live ? '<span class="badge ok">Activa · Offline</span>' : '<span class="badge warn">En roadmap</span>') +""",
    """              (live ? (s.external ? '<span class="badge warn" title="Todavía en su propia dirección: aún no comparte perfil, puente ni rol con las demás">Activa · dirección propia</span>' : '<span class="badge ok">Activa · Offline</span>') : '<span class="badge warn">En roadmap</span>') +""")

# --- Contadores calculados ---
rep('<div class="stat"><b id="stat-live">4</b><span>Especialidades activas</span></div>',
    '<div class="stat"><b id="stat-live">9</b><span>Especialidades activas</span></div>')
rep('<button type="button" class="pill" data-filter="live">Activas (4)</button>',
    '<button type="button" class="pill" data-filter="live" id="pill-live">Activas (9)</button>')
rep("""      /* ---------- Init ---------- */
      applyTheme(""", """      /* ---------- Init ---------- */
      (function () {
        const n = SPECIALTIES.filter((s) => s.status === "live").length;
        if ($("stat-live")) $("stat-live").textContent = String(n);
        if ($("pill-live")) $("pill-live").textContent = "Activas (" + n + ")";
      })();
      applyTheme(""")

# --- Probar conexión con el puente v32 ---
rep('escapeHtml((d.specialties || []).join(", "))', 'escapeHtml((d.specialties || d.supportedSpecialties || []).join(", "))')

# --- Respaldo global: 600,000 iteraciones; lee los de 120,000 y mapea claves v1.0 de cada app ---
rep("""      async function deriveKey(pass, salt) {
        const base = await crypto.subtle.importKey("raw", new TextEncoder().encode(pass), "PBKDF2", false, ["deriveKey"]);
        return crypto.subtle.deriveKey({ name: "PBKDF2", salt, iterations: 120000, hash: "SHA-256" }, base, { name: "AES-GCM", length: 256 }, false, ["encrypt", "decrypt"]);
      }""", """      const BK_ITER = 600000;        // v0.2: respaldos nuevos (OWASP 2023; igual que TyO)
      const BK_ITER_LEGACY = 120000; // respaldos v0.1 y de las apps v1.0
      const BK_APP_KEYS = { "mg-assist": "mg", "cx-assist": "cx", "gyo-assist": "gyo", "mi-assist": "mi", "pedi-assist": "pedi" };
      const BK_LEGACY_OWN = ["fichas", "active_ficha", "history", "modules"];
      // Pura: clave destino de un dato del respaldo (las claves v1.0 sin app pasan a ra_v1_<app>_…).
      function bkTarget(k, app) {
        if (typeof k !== "string" || !(k.startsWith(PREFIX) || k.startsWith("tyo_"))) return null;
        const n = k.startsWith(PREFIX) ? k.slice(PREFIX.length) : "";
        if (BK_LEGACY_OWN.indexOf(n) !== -1) return BK_APP_KEYS[app] ? PREFIX + BK_APP_KEYS[app] + "_" + n : null;
        return k;
      }
      async function deriveKey(pass, salt, iter) {
        const base = await crypto.subtle.importKey("raw", new TextEncoder().encode(pass), "PBKDF2", false, ["deriveKey"]);
        return crypto.subtle.deriveKey({ name: "PBKDF2", salt, iterations: iter || BK_ITER_LEGACY, hash: "SHA-256" }, base, { name: "AES-GCM", length: 256 }, false, ["encrypt", "decrypt"]);
      }""")
rep('        const key = await deriveKey(p1, salt);', '        const key = await deriveKey(p1, salt, BK_ITER);')
rep('const out = JSON.stringify({ app: "resident-assist-backup", v: 1, salt: b64(salt), iv: b64(iv), ct: b64(ct) }, null, 2);',
    'const out = JSON.stringify({ app: "resident-assist-backup", v: 2, iter: BK_ITER, salt: b64(salt), iv: b64(iv), ct: b64(ct) }, null, 2);')
rep('          const key = await deriveKey(pass, unb64(parsed.salt));',
    '          if (!parsed || !parsed.ct) throw new Error("formato");  // Psiq tiene su propio formato: se recupera dentro de Psiq\n          const key = await deriveKey(pass, unb64(parsed.salt), Number(parsed.iter) || BK_ITER_LEGACY);')
rep("""          Object.entries(payload.data || {}).forEach(([k, v]) => {
            if (k.startsWith(PREFIX) || k.startsWith("tyo_")) localStorage.setItem(k, v);
          });""", """          Object.entries(payload.data || {}).forEach(([k, v]) => {
            const t = bkTarget(k, payload.app);
            if (t) localStorage.setItem(t, v);
          });""")

# --- Versión ---
rep("Resident Assist v0.1 · Tema Base44", "Resident Assist v0.2 · Tema Base44")
rep('<span class="ver-pill">v0.1 Beta</span>', '<span class="ver-pill">v0.2 Beta</span>')
rep("(Versión Preliminar v0.1)", "(Versión Preliminar v0.2)")
(dst / "index.html").write_text(h, encoding="utf-8")

s = (dst / "sw.js").read_text(encoding="utf-8")
assert s.count('const CACHE_NAME = "resident-assist-hub-v0.1";') == 1
s = s.replace('const CACHE_NAME = "resident-assist-hub-v0.1";', 'const CACHE_NAME = "resident-assist-hub-v0.2";')
assert s.count('const OPTIONAL_ASSETS = ["./manifest.json", "./icon.svg"];') == 1
s = s.replace('const OPTIONAL_ASSETS = ["./manifest.json", "./icon.svg"];', 'const OPTIONAL_ASSETS = ["./manifest.json", "./icon.svg", "./img/tyo.svg"];')
(dst / "sw.js").write_text(s, encoding="utf-8")

# 404 sin bucle: en una carpeta inexistente "./" apuntaba a sí misma
(dst / "404.html").write_text("""<!DOCTYPE html>
<html lang="es-MX">
<head>
  <meta charset="UTF-8" />
  <meta http-equiv="refresh" content="0; url=/" />
  <title>Resident Assist</title>
  <style>body{margin:0;background:#0b0b0c;color:#f3f1ee;font-family:system-ui,sans-serif;display:grid;place-items:center;min-height:100vh}a{color:#d6a540}</style>
</head>
<body><p>Esta página no existe. Regresando a <a href="/">Resident Assist</a>…</p></body>
</html>
""", encoding="utf-8")
print("hub: ok (v0.2, 9 activas)")
