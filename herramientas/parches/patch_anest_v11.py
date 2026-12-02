#!/usr/bin/env python3
"""Anest Assist v1.1: homologada con Base44 y lista para residentassist.app/apps/anest/.
- Paleta Base44 (oscuro #0b0b0c / tarjetas #141314 / texto #f3f1ee / dorado #d6a540; claro papel #f6f3ee),
  acentos cian → dorado, script anti-destello en <head>.
- Comparte con las demás apps: médico (ra_v1_med_*), puente (ra_v1_proxy_*) y tema (ra_v1_theme).
  Lo clínico sigue en anest_ (no choca con nadie). El rol de Anest es por día (G/P/Q) y se queda propio.
Uso: patch_anest_v11.py <repo ANEST-ASSIST> <salida>
"""
import pathlib, shutil, sys, json

src, dst = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
dst.mkdir(parents=True, exist_ok=True)
for f in src.iterdir():
    if f.is_file() and f.name not in ("README.md", "ANEST-VALIDAR.md"):
        shutil.copy2(f, dst / f.name)
h = (dst / "index.html").read_text(encoding="utf-8")

def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"anest: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)

# --- Interfaz Base44 ---
rep('<meta name="theme-color" content="#0b0f12" id="meta-theme-color" />', '<meta name="theme-color" content="#0b0b0c" id="meta-theme-color" />')
rep('  <title>Anest Assist v1.0 — Guardia de Anestesiología (México)</title>\n  <style>',
    '''  <title>Anest Assist v1.1 — Guardia de Anestesiología (México)</title>
  <script>
    (function () {
      try {
        var t = localStorage.getItem("ra_v1_theme") || localStorage.getItem("anest_theme");
        var dark = t !== "light";
        document.documentElement.style.background = dark ? "#0b0b0c" : "#f6f3ee";
        document.documentElement.dataset.initTheme = dark ? "dark" : "light";
      } catch (_) {}
    })();
  </script>
  <style>
    /* Anest Assist v1.1 · Tema "Base44" (Núcleo Resident Assist), igual que MG, Cx, GyO, MI, Pedi, Psiq, Urg y Geri */''')
rep('''      --bg: #f4f6f7; --bg-alt: #e9eef0; --card: #ffffff; --card-2: #eff3f5; --inset: #eef2f4;
      --text: #12181c; --text-2: #323d45; --muted: #5d6a73; --muted-2: #8a97a0;
      --line: rgba(18, 28, 36, 0.10); --line-2: rgba(18, 28, 36, 0.16);
      --tint-1: rgba(18, 28, 36, 0.03); --tint-2: rgba(18, 28, 36, 0.06);
      --accent: #0f8b9c; --accent-2: #24a9bc; --accent-soft: rgba(15, 139, 156, 0.12); --accent-line: rgba(15, 139, 156, 0.42);
      --gold: #b7862c; --gold-2: #d4a74e; --gold-ink: #1a1408; --gold-soft: rgba(183, 134, 44, 0.12); --gold-line: rgba(183, 134, 44, 0.45);
      --glow: rgba(36, 169, 188, 0.12); --header-bg: rgba(244, 246, 247, 0.88); --nav-bg: rgba(255, 255, 255, 0.95);
      --modal-bg: #ffffff; --solid-bg: #12181c; --solid-ink: #ffffff;
      --ok-bg: rgba(34, 139, 94, 0.10); --ok-line: rgba(34, 139, 94, 0.30); --ok-ink: #176642;
      --warn-bg: rgba(183, 134, 44, 0.11); --warn-line: rgba(183, 134, 44, 0.34); --warn-ink: #7a540d;
      --danger-bg: rgba(204, 46, 46, 0.10); --danger-line: rgba(204, 46, 46, 0.34); --danger-ink: #a12020;
      --shadow: 0 12px 28px rgba(16, 30, 40, 0.08);''', '''      --bg: #f6f3ee; --bg-alt: #efeae2; --card: #ffffff; --card-2: #f3efe8; --inset: #f3f0ea;
      --text: #1b1814; --text-2: #3b352d; --muted: #6f685e; --muted-2: #716a5e;
      --line: rgba(40, 30, 15, 0.10); --line-2: rgba(40, 30, 15, 0.16);
      --tint-1: rgba(40, 30, 15, 0.03); --tint-2: rgba(40, 30, 15, 0.06);
      --accent: #7f5c12; --accent-2: #b7862c; --accent-soft: rgba(183, 134, 44, 0.12); --accent-line: rgba(183, 134, 44, 0.45);
      --gold: #b7862c; --gold-2: #d4a74e; --gold-ink: #1a1408; --gold-soft: rgba(183, 134, 44, 0.12); --gold-line: rgba(183, 134, 44, 0.45);
      --glow: rgba(214, 165, 64, 0.14); --header-bg: rgba(246, 243, 238, 0.88); --nav-bg: rgba(255, 255, 255, 0.95);
      --modal-bg: #ffffff; --solid-bg: #1b1814; --solid-ink: #ffffff;
      --ok-bg: rgba(34, 139, 94, 0.09); --ok-line: rgba(34, 139, 94, 0.28); --ok-ink: #1f6b47;
      --warn-bg: rgba(183, 134, 44, 0.10); --warn-line: rgba(183, 134, 44, 0.34); --warn-ink: #7a540d;
      --danger-bg: rgba(200, 50, 50, 0.08); --danger-line: rgba(200, 50, 50, 0.32); --danger-ink: #a12a22;
      --shadow: 0 12px 30px rgba(60, 45, 20, 0.08);''')
rep('''      --bg: #0b0f12; --bg-alt: #10161a; --card: #141a1f; --card-2: #1b2329; --inset: #0c1014;
      --text: #eef3f6; --text-2: #cfd8de; --muted: #8f9ea8; --muted-2: #62717b;
      --line: rgba(255, 255, 255, 0.08); --line-2: rgba(255, 255, 255, 0.14);
      --tint-1: rgba(255, 255, 255, 0.03); --tint-2: rgba(255, 255, 255, 0.06);
      --accent: #38c5d6; --accent-2: #5dd8e7; --accent-soft: rgba(56, 197, 214, 0.14); --accent-line: rgba(56, 197, 214, 0.44);
      --gold: #d6a540; --gold-2: #e3b862; --gold-ink: #1a1408; --gold-soft: rgba(214, 165, 64, 0.13); --gold-line: rgba(214, 165, 64, 0.45);
      --glow: rgba(43, 184, 201, 0.10); --header-bg: rgba(11, 15, 18, 0.88); --nav-bg: rgba(12, 16, 20, 0.96);
      --modal-bg: #13191e; --solid-bg: #eef3f6; --solid-ink: #0c1014;
      --ok-bg: rgba(63, 191, 143, 0.10); --ok-line: rgba(63, 191, 143, 0.30); --ok-ink: #8ce5bf;
      --warn-bg: rgba(214, 165, 64, 0.10); --warn-line: rgba(214, 165, 64, 0.34); --warn-ink: #f0cc7a;
      --danger-bg: rgba(229, 72, 77, 0.12); --danger-line: rgba(229, 72, 77, 0.36); --danger-ink: #f7a29b;
      --shadow: 0 18px 40px rgba(0, 0, 0, 0.42);''', '''      --bg: #0b0b0c; --bg-alt: #100f10; --card: #141314; --card-2: #1b1a1a; --inset: #0b0a0c;
      --text: #f3f1ee; --text-2: #d9d4cc; --muted: #9a948c; --muted-2: #938d85;
      --line: rgba(255, 255, 255, 0.07); --line-2: rgba(255, 255, 255, 0.12);
      --tint-1: rgba(255, 255, 255, 0.03); --tint-2: rgba(255, 255, 255, 0.06);
      --accent: #d6a540; --accent-2: #e3b862; --accent-soft: rgba(214, 165, 64, 0.13); --accent-line: rgba(214, 165, 64, 0.45);
      --gold: #d6a540; --gold-2: #e3b862; --gold-ink: #1a1408; --gold-soft: rgba(214, 165, 64, 0.13); --gold-line: rgba(214, 165, 64, 0.45);
      --glow: rgba(214, 165, 64, 0.10); --header-bg: rgba(11, 11, 12, 0.86); --nav-bg: rgba(12, 11, 13, 0.96);
      --modal-bg: #121112; --solid-bg: #f3f1ee; --solid-ink: #111111;
      --ok-bg: rgba(63, 191, 143, 0.08); --ok-line: rgba(63, 191, 143, 0.26); --ok-ink: #9fe3c4;
      --warn-bg: rgba(214, 165, 64, 0.09); --warn-line: rgba(214, 165, 64, 0.30); --warn-ink: #ecc672;
      --danger-bg: rgba(229, 72, 77, 0.11); --danger-line: rgba(229, 72, 77, 0.34); --danger-ink: #f2a199;
      --shadow: 0 18px 40px rgba(0, 0, 0, 0.35);''')
rep('    html { -webkit-text-size-adjust: 100%; background: #0b0f12; }', '    html { -webkit-text-size-adjust: 100%; background: #0b0b0c; }')
rep('$("meta-theme-color").content = savedTheme === "dark" ? "#0b0f12" : "#f4f6f7";', '$("meta-theme-color").content = savedTheme === "dark" ? "#0b0b0c" : "#f6f3ee";')
rep('$("meta-theme-color").content = dark ? "#0b0f12" : "#f4f6f7";', '$("meta-theme-color").content = dark ? "#0b0b0c" : "#f6f3ee";')
rep('doc.setDrawColor(15, 139, 156); doc.line(14, 19, 200, 19);', 'doc.setDrawColor(183, 134, 44); doc.line(14, 19, 200, 19);')

# --- Compartido con las demás apps ---
rep('''  function lsGet(k, def = "") {
    try { const v = localStorage.getItem(ANEST_CFG.prefix + k); return v === null ? def : v; } catch (_) { return def; }
  }
  function lsSet(k, v) {
    try { localStorage.setItem(ANEST_CFG.prefix + k, String(v)); return true; } catch (_) { return false; }
  }''', '''  // v1.1 · Lo que es del médico se comparte con las demás apps de residentassist.app (mismas claves que MG, Cx, GyO,
  // MI, Pedi, Psiq, Urg, Geri y el Hub). Anest guarda además su copia anest_ para no perder nada.
  const RA_SHARED_MAP = {
    medico: "ra_v1_med_nombre", cedula: "ra_v1_med_cedula", titulo_inst: "ra_v1_med_titulo",
    unidad: "ra_v1_med_unidad", domicilio: "ra_v1_med_domicilio",
    proxy_url: "ra_v1_proxy_url", proxy_token: "ra_v1_proxy_token", theme: "ra_v1_theme"
  };
  // Pura: valor compartido si trae algo; si no, el propio; si no, el predeterminado.
  function raPick(shared, own, def) {
    if (typeof shared === "string" && shared !== "") return shared;
    return own === null || own === undefined ? def : own;
  }
  function lsGet(k, def = "") {
    try {
      const s = RA_SHARED_MAP[k] ? localStorage.getItem(RA_SHARED_MAP[k]) : null;
      return raPick(s, localStorage.getItem(ANEST_CFG.prefix + k), def);
    } catch (_) { return def; }
  }
  function lsSet(k, v) {
    try {
      localStorage.setItem(ANEST_CFG.prefix + k, String(v));
      if (RA_SHARED_MAP[k]) localStorage.setItem(RA_SHARED_MAP[k], String(v));
      if (k === "proxy_url") localStorage.setItem("ra_v1_conn_mode", "proxy");
      return true;
    } catch (_) { return false; }
  }''')

# --- Prueba 46 ---
rep('''    t("45. Validador de respaldo rechaza app ajena (app !== 'anest-assist')",''', '''    t("46. v1.1: perfil, puente y tema compartidos con Resident Assist (ra_v1_*); lo clínico sigue en anest_",
      RA_SHARED_MAP.medico === "ra_v1_med_nombre" && RA_SHARED_MAP.cedula === "ra_v1_med_cedula" && RA_SHARED_MAP.proxy_url === "ra_v1_proxy_url" &&
      RA_SHARED_MAP.theme === "ra_v1_theme" && !RA_SHARED_MAP.fichas_v1 && !RA_SHARED_MAP.history && !RA_SHARED_MAP.rol_v1 && !RA_SHARED_MAP.cedula_esp &&
      raPick("Dra. Nueva", "Viejo", "") === "Dra. Nueva" && raPick("", "Viejo", "") === "Viejo" && raPick(null, null, "x") === "x" && ANEST_CFG.version === "1.1");
    t("45. Validador de respaldo rechaza app ajena (app !== 'anest-assist')",''')

# --- Versión ---
rep('    version: "1.0",\n    specialty: "anest",', '    version: "1.1",\n    specialty: "anest",')
rep('    cacheName: "anest-assist-v1",', '    cacheName: "anest-assist-v1.1",')
rep('<div class="brand-title">Anest Assist <span class="badge accent">v1.0</span></div>', '<div class="brand-title">Anest Assist <span class="badge accent">v1.1</span></div>')
rep('Rol de guardias y Autodiagnóstico (45 pruebas).', 'Rol de guardias y Autodiagnóstico (46 pruebas).')
rep('Anest Assist v1.0 · Anestesiología (México) · Caché <code>anest-assist-v1</code>', 'Anest Assist v1.1 · Anestesiología (México) · Caché <code>anest-assist-v1.1</code>')
rep('"PRODID:-//Anest Assist v1.0//ES-MX//EN"', '"PRODID:-//Anest Assist v1.1//ES-MX//EN"')
rep("""t("01. CACHE_NAME === 'anest-assist-v1'", ANEST_CFG.cacheName === "anest-assist-v1");""", """t("01. CACHE_NAME === 'anest-assist-v1.1'", ANEST_CFG.cacheName === "anest-assist-v1.1");""")
(dst / "index.html").write_text(h, encoding="utf-8")

s = (dst / "sw.js").read_text(encoding="utf-8")
assert s.count('const CACHE_NAME = "anest-assist-v1";') == 1 and s.count("Anest Assist v1.0") == 1
s = s.replace('const CACHE_NAME = "anest-assist-v1";', 'const CACHE_NAME = "anest-assist-v1.1";').replace("Anest Assist v1.0", "Anest Assist v1.1")
(dst / "sw.js").write_text(s, encoding="utf-8")

m = json.loads((dst / "manifest.json").read_text(encoding="utf-8"))
m["background_color"] = "#0b0b0c"; m["theme_color"] = "#0b0b0c"
(dst / "manifest.json").write_text(json.dumps(m, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("anest: ok (45 → 46 pruebas, paleta Base44)")
