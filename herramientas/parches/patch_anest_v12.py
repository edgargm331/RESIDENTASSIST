#!/usr/bin/env python3
# Anest Assist v1.1 -> v1.2 · Solo interfaz: encabezado y barra inferior igual al resto de las apps
# (referencia canonica: apps/cx/index.html, plantilla A). Sin cambios de datos, localStorage,
# contenido clinico, dosis, ids de pestana ni comportamiento JS.
# Decision del medico (2 dic 2026): conservar el boton SOS, rediseniado como pildora con icono de linea.
import sys, pathlib

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")


def patch(rel, pairs):
    p = ROOT / rel
    s = p.read_text(encoding="utf-8")
    for old, new, n in pairs:
        c = s.count(old)
        if c != n:
            sys.exit(f"{rel}: se esperaban {n} de {old[:90]!r} y hay {c}")
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8")
    print("ok", rel)


# ---------------------------------------------------------------------------
# Sprite SVG inline (simbolos copiados de apps/cx/index.html y apps/urg/index.html)
# ---------------------------------------------------------------------------
SPRITE = '''  <svg width="0" height="0" style="position:absolute" aria-hidden="true">
    <symbol id="i-calc" viewBox="0 0 24 24"><rect width="16" height="20" x="4" y="2" rx="2"/><path d="M8 6h8M8 10h.01M12 10h.01M16 10h.01M8 14h.01M12 14h.01M16 14v4M8 18h.01M12 18h.01"/></symbol>
    <symbol id="i-siren" viewBox="0 0 24 24"><path d="M7 18v-6a5 5 0 1 1 10 0v6"/><path d="M5 21a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-1a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2z"/><path d="M21 12h1M2 12h1M12 2v1M12 12v6"/></symbol>
    <symbol id="i-pill" viewBox="0 0 24 24"><path d="m10.5 20.5 10-10a4.95 4.95 0 1 0-7-7l-10 10a4.95 4.95 0 1 0 7 7Z"/><path d="m8.5 8.5 7 7"/></symbol>
    <symbol id="i-file" viewBox="0 0 24 24"><path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4M10 9H8M16 13H8M16 17H8"/></symbol>
    <symbol id="i-calendar" viewBox="0 0 24 24"><rect width="18" height="18" x="3" y="4" rx="2"/><path d="M16 2v4"/><path d="M8 2v4"/><path d="M3 10h18"/></symbol>
    <symbol id="i-sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></symbol>
    <symbol id="i-settings" viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></symbol>
  </svg>

'''

h = (ROOT / "apps/anest/index.html").read_text(encoding="utf-8")


def rep(old, new, count=1):
    global h
    c = h.count(old)
    if c != count:
        sys.exit(f"anest: se esperaban {count} de {old[:90]!r} y hay {c}")
    h = h.replace(old, new)


# --- 5. Sprite SVG (Anest no tenia uno) + regla base .ic, justo despues de <body> ---
rep('<body class="dark">\n\n  <header class="topbar">',
    '<body class="dark">\n\n' + SPRITE + '  <header class="topbar">')
rep('    button, input, select, textarea { font: inherit; color: inherit; }\n'
    '    button { cursor: pointer; -webkit-tap-highlight-color: transparent; }\n'
    '    h1, h2, h3, h4, p { margin: 0; }',
    '    button, input, select, textarea { font: inherit; color: inherit; }\n'
    '    button { cursor: pointer; -webkit-tap-highlight-color: transparent; }\n'
    '    h1, h2, h3, h4, p { margin: 0; }\n'
    '    .ic { width: 18px; height: 18px; flex: none; fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }')

# --- 1. Marca: quitar el logo de texto "An", usar el icono propio de la app ---
rep('<div class="brand-mark" aria-hidden="true">An</div>',
    '<img class="brand-mark" src="./icon.svg" alt="" aria-hidden="true">')
rep('''    .brand-mark {
      width: 34px; height: 34px; border-radius: 10px; flex-shrink: 0;
      background: linear-gradient(145deg, #172830, #0d1418);
      border: 1px solid var(--accent-line); display: grid; place-items: center;
      color: var(--accent); font-weight: 800; font-size: 13px;
    }''',
    '''    .brand-mark {
      width: 38px; height: 38px; border-radius: 10px; flex-shrink: 0;
      display: block; object-fit: cover;
      box-shadow: 0 0 0 1px var(--accent-line), 0 6px 16px rgba(0, 0, 0, 0.28);
    }''')

# --- 2. Botones de encabezado: iconos de linea en vez de ◐ / ⚙; restilo tipo .hbtn-round de cx ---
rep('<button class="icon-btn" id="btn-theme" title="Cambiar tema claro/oscuro" aria-label="Tema">◐</button>',
    '<button class="icon-btn" id="btn-theme" title="Cambiar tema claro/oscuro" aria-label="Tema"><svg class="ic"><use href="#i-sun"/></svg></button>')
rep('<button class="icon-btn" id="btn-settings" title="Ajustes, Puente IA y Respaldo" aria-label="Ajustes">⚙</button>',
    '<button class="icon-btn" id="btn-settings" title="Ajustes, Puente IA y Respaldo" aria-label="Ajustes"><svg class="ic"><use href="#i-settings"/></svg></button>')
rep('''    .icon-btn {
      min-width: 38px; height: 38px; padding: 0 10px; border-radius: 10px;
      border: 1px solid var(--line-2); background: var(--card); color: var(--text);
      display: inline-flex; align-items: center; justify-content: center; gap: 5px;
      font-size: 13px; font-weight: 600;
    }''',
    '''    .icon-btn {
      min-width: 40px; height: 40px; padding: 0 10px; border-radius: 999px;
      border: 1px solid var(--line-2); background: var(--tint-1); color: var(--text);
      display: inline-flex; align-items: center; justify-content: center; gap: 6px;
      font-size: 13px; font-weight: 600;
    }
    .icon-btn:active { transform: scale(0.95); }''')

# --- 3. SOS: pildora tipo .hbtn-px de cx, con icono de linea + texto, mismos colores de peligro ---
rep('<button class="icon-btn sos" id="btn-sos" title="Ir a Crisis en Quirófano" aria-label="Crisis en Quirófano">SOS</button>',
    '<button class="icon-btn sos" id="btn-sos" title="Ir a Crisis en Quirófano" aria-label="Crisis en Quirófano"><svg class="ic"><use href="#i-siren"/></svg><span>SOS</span></button>')
rep('.icon-btn.sos { background: var(--danger-bg); border-color: var(--danger-line); color: var(--danger-ink); }',
    '.icon-btn.sos { min-width: 0; padding: 0 14px; background: var(--danger-bg); border-color: var(--danger-line); color: var(--danger-ink); font-weight: 700; }')

# --- 4. Nav inferior: emojis -> svg.ic use, etiquetas sin cambio ---
rep('<button class="nav-btn active" data-tab="tab-motor"><span class="ico">🧮</span><span>Motor</span></button>',
    '<button class="nav-btn active" data-tab="tab-motor"><span class="ico"><svg class="ic"><use href="#i-calc"/></svg></span><span>Motor</span></button>')
rep('<button class="nav-btn" data-tab="tab-crisis"><span class="ico">🚨</span><span>Crisis</span></button>',
    '<button class="nav-btn" data-tab="tab-crisis"><span class="ico"><svg class="ic"><use href="#i-siren"/></svg></span><span>Crisis</span></button>')
rep('<button class="nav-btn" data-tab="tab-rx"><span class="ico">💊</span><span>Rx/Prot</span></button>',
    '<button class="nav-btn" data-tab="tab-rx"><span class="ico"><svg class="ic"><use href="#i-pill"/></svg></span><span>Rx/Prot</span></button>')
rep('<button class="nav-btn" data-tab="tab-notas"><span class="ico">📝</span><span>Notas</span></button>',
    '<button class="nav-btn" data-tab="tab-notas"><span class="ico"><svg class="ic"><use href="#i-file"/></svg></span><span>Notas</span></button>')
rep('<button class="nav-btn" data-tab="tab-guardia"><span class="ico">🏥</span><span>Guardia</span></button>',
    '<button class="nav-btn" data-tab="tab-guardia"><span class="ico"><svg class="ic"><use href="#i-calendar"/></svg></span><span>Guardia</span></button>')
rep('''    .nav-btn .ico { font-size: 18px; line-height: 1; }
    .nav-btn.active { color: var(--accent); background: var(--accent-soft); }''',
    '''    .nav-btn .ico { position: relative; width: 46px; height: 32px; border-radius: 11px; display: flex; align-items: center; justify-content: center; margin: 0 auto 2px; transition: background 0.18s; }
    .nav-btn .ico .ic { width: 21px; height: 21px; stroke-width: 1.85; }
    .nav-btn.active { color: var(--accent); font-weight: 650; }
    .nav-btn.active .ico { background: var(--accent-soft); }''')

# ---------------------------------------------------------------------------
# 6. Version v1.1 -> v1.2 en todos sus lugares
# ---------------------------------------------------------------------------
rep('  <title>Anest Assist v1.1 — Guardia de Anestesiología (México)</title>',
    '  <title>Anest Assist v1.2 — Guardia de Anestesiología (México)</title>')
rep('    /* Anest Assist v1.1 · Tema "Base44" (Núcleo Resident Assist), igual que MG, Cx, GyO, MI, Pedi, Psiq, Urg y Geri */',
    '    /* Anest Assist v1.2 · Tema "Base44" (Núcleo Resident Assist), igual que MG, Cx, GyO, MI, Pedi, Psiq, Urg y Geri */')
rep('<div class="brand-title">Anest Assist <span class="badge accent">v1.1</span></div>',
    '<div class="brand-title">Anest Assist <span class="badge accent">v1.2</span></div>')
rep('Anest Assist v1.1 · Anestesiología (México) · Caché <code>anest-assist-v1.1</code>',
    'Anest Assist v1.2 · Anestesiología (México) · Caché <code>anest-assist-v1.2</code>')
rep('"PRODID:-//Anest Assist v1.1//ES-MX//EN"', '"PRODID:-//Anest Assist v1.2//ES-MX//EN"')
rep('    version: "1.1",\n    specialty: "anest",', '    version: "1.2",\n    specialty: "anest",')
rep('    cacheName: "anest-assist-v1.1",', '    cacheName: "anest-assist-v1.2",')
rep('''t("01. CACHE_NAME === 'anest-assist-v1.1'", ANEST_CFG.cacheName === "anest-assist-v1.1");''',
    '''t("01. CACHE_NAME === 'anest-assist-v1.2'", ANEST_CFG.cacheName === "anest-assist-v1.2");''')
rep('ANEST_CFG.version === "1.1");', 'ANEST_CFG.version === "1.2");')

# ---------------------------------------------------------------------------
# 7. Prueba nueva (47) que cubre la UI del encabezado y la barra inferior
# ---------------------------------------------------------------------------
rep(
    '''t("45. Validador de respaldo rechaza app ajena (app !== 'anest-assist')", validateBackupEnvelope({ app: "tyo-assist", iv: "x", salt: "y", ct: "z" }) === false && validateBackupEnvelope({ app: "anest-assist", iv: "x", salt: "y", ct: "z" }) === true);''',
    '''t("45. Validador de respaldo rechaza app ajena (app !== 'anest-assist')", validateBackupEnvelope({ app: "tyo-assist", iv: "x", salt: "y", ct: "z" }) === false && validateBackupEnvelope({ app: "anest-assist", iv: "x", salt: "y", ct: "z" }) === true);
    t("47. v1.2: interfaz homologada — nav sin emoji con simbolos existentes, marca sin texto 'An' y SOS presente", (() => {
      const navOk = Array.from(document.querySelectorAll(".bottom-nav .nav-btn .ico")).every((ico) => {
        const use = ico.querySelector("svg.ic use");
        if (!use) return false;
        const href = (use.getAttribute("href") || "").replace("#", "");
        return !!href && !!document.getElementById(href);
      });
      const noEmoji = !Array.from(document.querySelectorAll(".bottom-nav .nav-btn .ico")).some((ico) => /[\\u{1F300}-\\u{1FAFF}\\u2600-\\u27BF]/u.test(ico.textContent));
      const brandMark = document.querySelector(".brand-mark");
      const brandOk = !!brandMark && !brandMark.textContent.includes("An");
      const sosOk = !!document.getElementById("btn-sos");
      return navOk && noEmoji && brandOk && sosOk;
    })());'''
)

(ROOT / "apps/anest/index.html").write_text(h, encoding="utf-8")

# ---------------------------------------------------------------------------
# Textos de conteo de pruebas: 46 -> 47 en todos los lugares visibles
# ---------------------------------------------------------------------------
patch("apps/anest/index.html", [
    ("Rol de guardias y Autodiagnóstico (46 pruebas).", "Rol de guardias y Autodiagnóstico (47 pruebas).", 1),
    ("Pruebas (45)", "Pruebas (47)", 1),
    ("PESTAÑA 5: LABS/GASO · VISION IA · SBAR · HISTORIAL · ROL · 45 PRUEBAS",
     "PESTAÑA 5: LABS/GASO · VISION IA · SBAR · HISTORIAL · ROL · 47 PRUEBAS", 1),
    ("BATERÍA DE AUTODIAGNÓSTICO DETERMINÍSTICO (45 PRUEBAS)",
     "BATERÍA DE AUTODIAGNÓSTICO DETERMINÍSTICO (47 PRUEBAS)", 1),
])

# ---------------------------------------------------------------------------
# apps/anest/sw.js: CACHE_NAME v1.1 -> v1.2 (icon.svg ya esta en OPTIONAL_ASSETS)
# ---------------------------------------------------------------------------
patch("apps/anest/sw.js", [
    ("Anest Assist v1.1", "Anest Assist v1.2", 1),
    ('const CACHE_NAME = "anest-assist-v1.1";', 'const CACHE_NAME = "anest-assist-v1.2";', 1),
])

# ---------------------------------------------------------------------------
# 8. Hub: tarjeta de SPECIALTIES para anest, version y conteo de pruebas
# ---------------------------------------------------------------------------
patch("index.html", [
    ('          appName: "Anest Assist",\n          version: "v1.1",',
     '          appName: "Anest Assist",\n          version: "v1.2",', 1),
    ('["NOM-006", "3 Pesos", "Anestésicos locales", "46 pruebas"]',
     '["NOM-006", "3 Pesos", "Anestésicos locales", "47 pruebas"]', 1),
])

patch("README.md", [
    ("anest/ Anest Assist v1.1 (46 pruebas, tema Base44)",
     "anest/ Anest Assist v1.2 (47 pruebas, tema Base44)", 1),
])

print("anest: ok (v1.1 -> v1.2, 46 -> 47 pruebas, interfaz homologada con cx)")
