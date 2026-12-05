# Psiq Assist v1.9: estilo «Suave» (pedido del médico con referencias visuales, 4 dic 2026): misma paleta Base44 y mismas fuentes;
# tarjetas de 26 px con relieve suave, botones y controles en píldora, pill activa levantada y barra inferior como cápsula oscura flotante.
# Solo CSS (adaptado de herramientas/parches/estilo_suave.css a las clases reales de psiq) + 1 prueba. Sin cambios de datos ni de lógica. 52 -> 53 pruebas.
import io
R = r"C:\Users\52445\residentassist"
base = R + r"\apps\psiq"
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
    .card {
      border-radius: var(--r-card); padding: 18px; border-color: var(--line);
      background: linear-gradient(180deg, var(--card), var(--card) 60%, var(--card-2));
      box-shadow: var(--soft-hi), var(--soft-sh);
    }
    .kpi-card { border-radius: var(--r-inner); box-shadow: var(--soft-hi), var(--soft-in); }
    .mini-label { text-transform: none; letter-spacing: 0; font-weight: 600; font-size: 12.5px; }
    input[type="text"], input[type="password"], input[type="number"], input[type="date"], input[type="time"], select, textarea {
      border-radius: var(--r-ctl); min-height: 46px; padding-left: 14px; padding-right: 14px;
      box-shadow: inset 0 1px 2px rgba(0, 0, 0, 0.04);
    }
    textarea { min-height: 84px; }
    .btn { border-radius: 999px; min-height: 46px; padding: 10px 18px; box-shadow: var(--soft-hi), var(--soft-in); }
    .btn-sm { border-radius: 999px; min-height: 36px; padding: 6px 14px; }
    .btn-lg, .btn-xl { border-radius: 999px; }
    .btn-primary { box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.35), 0 6px 16px rgba(183, 134, 44, 0.28); }
    .btn:active, .pill:active, .nav-btn:active { transform: scale(0.97); }
    .alert { border-radius: var(--r-inner); padding: 12px 14px; }
    .pill { background: var(--tint-1); border-color: var(--line); color: var(--text-2); }
    .pill.active { background: var(--card); color: var(--gold-text); border-color: var(--gold-line); box-shadow: var(--soft-hi), var(--soft-sh); }
    .icon-round { box-shadow: var(--soft-hi), var(--soft-in); border-color: var(--line); }
    .app-header { border-bottom-color: transparent; }
    .modal { border-radius: 28px 28px 0 0; box-shadow: var(--soft-hi), var(--soft-sh); }
    .modal-backdrop { -webkit-backdrop-filter: blur(6px); backdrop-filter: blur(6px); }
    /* Barra inferior: cápsula oscura flotante (en pantallas anchas se conserva la barra lateral) */
    @media (max-width: 1099px) {
      .bottom-nav {
        left: var(--gutter); right: var(--gutter); bottom: calc(10px + env(safe-area-inset-bottom));
        padding: 7px; border-radius: 26px; border: 1px solid rgba(255, 255, 255, 0.06);
        background: var(--capsule-bg); box-shadow: 0 14px 34px rgba(0, 0, 0, 0.28);
        -webkit-backdrop-filter: none; backdrop-filter: none;
      }
      .nav-btn { color: var(--capsule-ink); border-radius: 18px; padding: 6px 2px 5px; }
      .nav-btn.active { color: var(--gold-2); background: var(--capsule-on); box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.06); }
      .nav-btn.active .ico { background: transparent; }
      main { padding-bottom: calc(112px + env(safe-area-inset-bottom)); }
      .toast { bottom: calc(98px + env(safe-area-inset-bottom)); }
    }
    @media (min-width: 1100px) { .modal { border-radius: 28px; } }
'''

H = rep(H, "Psiq Assist v1.8 · Extensiones mínimas compatibles Base44", "Psiq Assist v1.9 · Extensiones mínimas compatibles Base44", 1)
H = rep(H, "PSIQ · v1.8</span>", "PSIQ · v1.9</span>", 1)
H = rep(H, "Psiq Assist v1.8 · Resident Assist Ecosystem", "Psiq Assist v1.9 · Resident Assist Ecosystem", 1)
H = rep(H, 'const RA_PSIQ_VERSION = "1.8";', 'const RA_PSIQ_VERSION = "1.9";', 1)
H = rep(H, 'app: "psiq-assist",\n          version: "1.8",', 'app: "psiq-assist",\n          version: "1.9",', 1)
H = rep(H, "4. Suite de 52 Pruebas Determinísticas", "4. Suite de 53 Pruebas Determinísticas", 1)
H = rep(H, "Ejecutar 52 pruebas determinísticas", "Ejecutar 53 pruebas determinísticas", 1)
H = rep(H, "// 14. SUITE DE 52 PRUEBAS DETERMINÍSTICAS OFFLINE", "// 14. SUITE DE 53 PRUEBAS DETERMINÍSTICAS OFFLINE", 1)
S = rep(S, "Psiq Assist v1.8", "Psiq Assist v1.9", 1)
S = rep(S, 'const CACHE_NAME = "psiq-assist-v1.8";', 'const CACHE_NAME = "psiq-assist-v1.9";', 1)

H = rep(H, "\n  </style>", "\n" + CSS.rstrip("\n") + "\n  </style>", 1)
H = rep(H, "        }]\n      ];\n\n      let passed = 0;\n      const rows", """        }],
        ["53. v1.9: estilo «Suave» — tarjeta con radio >= 24 px, barra inferior flotante (radio >= 24 px, a >= 10 px del borde) y dorado sin cambios", () => {
          const cs = (sel) => { const el = document.querySelector(sel); return el ? getComputedStyle(el) : null; };
          const card = cs(".card"), nav = cs(".bottom-nav");
          const gold = getComputedStyle(document.body).getPropertyValue("--gold").trim();
          const ancho = window.matchMedia("(min-width: 1100px)").matches;
          return !!card && parseFloat(card.borderTopLeftRadius) >= 24 && !!nav &&
            (ancho || (parseFloat(nav.borderTopLeftRadius) >= 24 && parseFloat(nav.bottom) >= 10)) && (gold === "#d6a540" || gold === "#b7862c");
        }]
      ];

      let passed = 0;
      const rows""", 1)
save(base + r"\index.html", H); save(base + r"\sw.js", S)
print("ok psiq v1.9")
