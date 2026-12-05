# Anest Assist v1.8: estilo «Suave» (pedido del médico con referencias visuales, 4 dic 2026): misma paleta Base44 y mismas fuentes;
# tarjetas de 26 px con relieve suave, botones y controles en píldora, pill activa levantada y barra inferior como cápsula oscura flotante.
# Solo CSS (adaptado de herramientas/parches/estilo_suave.css a las clases reales de anest) + 1 prueba. Sin cambios de datos ni de lógica. 57 -> 58 pruebas.
import io
R = r"C:\Users\52445\residentassist"
base = R + r"\apps\anest"
def load(p):
    with io.open(p, encoding="utf-8", newline="") as f: return f.read()
def save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
def rep(s, old, new, n):
    if "\r\n" in s:  # el archivo usa CRLF: los bloques de varias líneas se adaptan
        old = old.replace("\r\n", "\n").replace("\n", "\r\n"); new = new.replace("\r\n", "\n").replace("\n", "\r\n")
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)
H = load(base + r"\index.html"); S = load(base + r"\sw.js")
CSS = '''    /* ---------- Estilo «Suave» (Base44: misma paleta y fuentes; tarjetas suaves, píldoras y cápsula flotante) ---------- */
    body {
      --r-card: 26px; --r-inner: 18px; --r-ctl: 14px;
      --soft-hi: inset 0 1px 0 rgba(255, 255, 255, 0.85);
      --soft-sh: 0 1px 2px rgba(60, 45, 20, 0.06), 0 10px 28px rgba(60, 45, 20, 0.07);
      --soft-in: 0 1px 2px rgba(60, 45, 20, 0.05);
      --capsule-bg: #1b1814; --capsule-ink: rgba(246, 243, 238, 0.62); --capsule-on: rgba(246, 243, 238, 0.12);
    }
    body.dark {
      --soft-hi: inset 0 1px 0 rgba(255, 255, 255, 0.05);
      --soft-sh: 0 1px 2px rgba(0, 0, 0, 0.4), 0 14px 34px rgba(0, 0, 0, 0.38);
      --soft-in: 0 1px 2px rgba(0, 0, 0, 0.35);
      --capsule-bg: #1b1a1a; --capsule-ink: rgba(243, 241, 238, 0.55); --capsule-on: rgba(255, 255, 255, 0.08);
    }
    .card, .hero { border-radius: var(--r-card); border-color: var(--line); }
    .card {
      padding: 18px;
      background: linear-gradient(180deg, var(--card), var(--card) 60%, var(--card-2));
      box-shadow: var(--soft-hi), var(--soft-sh);
    }
    .hero { padding: 16px 18px; box-shadow: var(--soft-hi), var(--soft-sh); }
    .kpi, .px-pill, .check-row, .timer-bar { border-radius: var(--r-inner); }
    .kpi { padding: 12px 14px; box-shadow: var(--soft-hi), var(--soft-in); }
    .kpi .k { text-transform: none; font-size: 12px; }
    .kpi .v { font-size: clamp(18px, 5.6vw, 28px); font-weight: 700; letter-spacing: -0.03em; line-height: 1.15; }
    .ai-prev-lbl { text-transform: none; letter-spacing: 0; }
    .field input:not([type="checkbox"]):not([type="radio"]), .field select, .field textarea {
      border-radius: var(--r-ctl); min-height: 46px; padding-left: 14px; padding-right: 14px;
      box-shadow: inset 0 1px 0 rgba(0, 0, 0, 0.04);
    }
    .btn { border-radius: 999px; min-height: 46px; padding: 10px 18px; box-shadow: var(--soft-hi), var(--soft-in); }
    .btn.sm { border-radius: 999px; min-height: 36px; padding: 6px 14px; }
    .btn.primary, .btn.gold { box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.35), 0 6px 16px rgba(183, 134, 44, 0.28); }
    .btn:active, .chip-btn:active, .nav-btn:active { transform: scale(0.97); }
    .chip-btn { border-radius: 999px; min-height: 36px; padding: 6px 15px; background: var(--tint-1); border-color: var(--line); color: var(--text-2); }
    .chip-btn.active { background: var(--card); color: var(--gold); border-color: var(--gold-line); box-shadow: var(--soft-hi), var(--soft-sh); }
    .chip-btn.danger-chip.active { background: var(--danger-bg); border-color: var(--danger-line); color: var(--danger-ink); }
    .topbar { border-bottom-color: transparent; }
    .modal { border-radius: 28px 28px 0 0; box-shadow: var(--soft-hi), var(--soft-sh); }
    .modal-bg { -webkit-backdrop-filter: blur(6px); backdrop-filter: blur(6px); }
    @media (min-width: 640px) { .modal { border-radius: 28px; } }
    /* Barra inferior: cápsula oscura flotante (el SOS del encabezado sigue siendo píldora roja) */
    .bottom-nav {
      left: var(--gutter); right: var(--gutter); bottom: calc(10px + env(safe-area-inset-bottom, 0px));
      padding: 7px; border-radius: 26px; border: 1px solid rgba(255, 255, 255, 0.06);
      background: var(--capsule-bg); box-shadow: 0 14px 34px rgba(0, 0, 0, 0.28);
      -webkit-backdrop-filter: none; backdrop-filter: none;
    }
    .nav-btn { color: var(--capsule-ink); border-radius: 18px; padding: 6px 2px 5px; }
    .nav-btn.active { color: var(--gold-2); background: var(--capsule-on); box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.06); }
    .nav-btn.active .ico { background: transparent; }
    body { padding-bottom: calc(108px + env(safe-area-inset-bottom, 0px)); }
    .toast { bottom: calc(98px + env(safe-area-inset-bottom, 0px)); }
'''

H = rep(H, "<title>Anest Assist v1.7 —", "<title>Anest Assist v1.8 —", 1)
H = rep(H, "/* Anest Assist v1.7 · Tema", "/* Anest Assist v1.8 · Tema", 1)
H = rep(H, '<div class="brand-title">Anest Assist <span class="badge accent">v1.7</span></div>', '<div class="brand-title">Anest Assist <span class="badge accent">v1.8</span></div>', 1)
H = rep(H, "Anest Assist v1.7 · Anestesiología (México) · Caché <code>anest-assist-v1.7</code>", "Anest Assist v1.8 · Anestesiología (México) · Caché <code>anest-assist-v1.8</code>", 1)
H = rep(H, 'version: "1.7",', 'version: "1.8",', 1)
H = rep(H, 'cacheName: "anest-assist-v1.7",', 'cacheName: "anest-assist-v1.8",', 1)
H = rep(H, "PRODID:-//Anest Assist v1.7//ES-MX//EN", "PRODID:-//Anest Assist v1.8//ES-MX//EN", 1)
H = rep(H, "CACHE_NAME === 'anest-assist-v1.7'\", ANEST_CFG.cacheName === \"anest-assist-v1.7\"", "CACHE_NAME === 'anest-assist-v1.8'\", ANEST_CFG.cacheName === \"anest-assist-v1.8\"", 1)
H = rep(H, 'ANEST_CFG.version === "1.7");', 'ANEST_CFG.version === "1.8");', 1)
H = rep(H, "Autodiagnóstico (57 pruebas).", "Autodiagnóstico (58 pruebas).", 1)
H = rep(H, "Pruebas (57)</button>", "Pruebas (58)</button>", 1)
H = rep(H, "ROL · 57 PRUEBAS", "ROL · 58 PRUEBAS", 1)
H = rep(H, "DETERMINÍSTICO (57 PRUEBAS)", "DETERMINÍSTICO (58 PRUEBAS)", 1)
S = rep(S, "Anest Assist v1.7", "Anest Assist v1.8", 1)
S = rep(S, 'const CACHE_NAME = "anest-assist-v1.7";', 'const CACHE_NAME = "anest-assist-v1.8";', 1)

H = rep(H, "\n  </style>", "\n" + CSS.rstrip("\n") + "\n  </style>", 1)
H = rep(H, "\n    return res;\n  }\n\n  let activeGView", """
    t("58. v1.8: estilo «Suave» — tarjeta con radio >= 24 px, barra inferior flotante (radio >= 24 px, a >= 10 px del borde) y dorado sin cambios", (() => {
      const cs = (sel) => { const el = document.querySelector(sel); return el ? getComputedStyle(el) : null; };
      const card = cs(".card"), nav = cs(".bottom-nav");
      const gold = getComputedStyle(document.body).getPropertyValue("--gold").trim();
      return !!card && parseFloat(card.borderTopLeftRadius) >= 24 && !!nav && parseFloat(nav.borderTopLeftRadius) >= 24 && parseFloat(nav.bottom) >= 10 &&
        (gold === "#d6a540" || gold === "#b7862c");
    })());

    return res;
  }

  let activeGView""", 1)
save(base + r"\index.html", H); save(base + r"\sw.js", S)
print("ok anest v1.8")
