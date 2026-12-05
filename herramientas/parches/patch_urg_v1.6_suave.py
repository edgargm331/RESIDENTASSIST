# Urg Assist v1.6: estilo «Suave» (pedido del médico con referencias visuales, 4 dic 2026): misma paleta Base44 y mismas fuentes;
# tarjetas de 26 px con relieve suave, botones y controles en píldora, pill activa levantada y barra inferior como cápsula oscura flotante.
# Solo CSS (adaptado de herramientas/parches/estilo_suave.css a las clases reales de urg) + 1 prueba. Sin cambios de datos ni de lógica. 57 -> 58 pruebas.
import io
R = r"C:\Users\52445\residentassist"
base = R + r"\apps\urg"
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
    @media (max-width: 1079px) {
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
    @media (min-width: 1080px) { .modal { border-radius: 28px; } }
'''

H = rep(H, "/* ---------- Urg Assist v1.5 — Extensiones Base44 ---------- */", "/* ---------- Urg Assist v1.6 — Extensiones Base44 ---------- */", 1)
H = rep(H, "<strong>Urg Assist v1.5 · Motor determinístico offline</strong>", "<strong>Urg Assist v1.6 · Motor determinístico offline</strong>", 1)
H = rep(H, "<strong>Urg Assist v1.5</strong> · Resident Assist", "<strong>Urg Assist v1.6</strong> · Resident Assist", 1)
H = rep(H, 'Ajustes <span class="ver-chip">Urg v1.5</span>', 'Ajustes <span class="ver-chip">Urg v1.6</span>', 1)
H = rep(H, 'var APP_VERSION = "1.5.0";', 'var APP_VERSION = "1.6.0";', 1)
H = rep(H, "<!-- Suite de 57 pruebas determinísticas -->", "<!-- Suite de 58 pruebas determinísticas -->", 1)
H = rep(H, "Autodiagnóstico Clínico Determinístico (57 pruebas)", "Autodiagnóstico Clínico Determinístico (58 pruebas)", 1)
H = rep(H, "11. SUITE DE 57 PRUEBAS DETERMINÍSTICAS", "11. SUITE DE 58 PRUEBAS DETERMINÍSTICAS", 1)
S = rep(S, "Urg Assist v1.5", "Urg Assist v1.6", 1)
S = rep(S, 'const CACHE_NAME = "urg-assist-v1.5";', 'const CACHE_NAME = "urg-assist-v1.6";', 1)

H = rep(H, "\n  </style>", "\n" + CSS.rstrip("\n") + "\n  </style>", 1)
H = rep(H, "\n    var passed = results.filter(function (r) { return r.pass; }).length;", """
    /* 58: v1.6 · estilo «Suave» (ES5) */
    var ok58 = false, d58 = "";
    try {
      var cs58 = function (sel) { var el = document.querySelector(sel); return el ? getComputedStyle(el) : null; };
      var card58 = cs58(".card"), nav58 = cs58(".bottom-nav");
      var gold58 = getComputedStyle(document.body).getPropertyValue("--gold").replace(/\\s+/g, "");
      var ancho58 = window.matchMedia("(min-width: 1080px)").matches;
      ok58 = !!card58 && parseFloat(card58.borderTopLeftRadius) >= 24 && !!nav58 &&
        (ancho58 || (parseFloat(nav58.borderTopLeftRadius) >= 24 && parseFloat(nav58.bottom) >= 10)) && (gold58 === "#d6a540" || gold58 === "#b7862c");
      d58 = card58 ? ("tarjeta " + card58.borderTopLeftRadius + ", barra " + (nav58 ? nav58.borderTopLeftRadius + "/" + nav58.bottom : "n/d") + ", dorado " + gold58) : "sin tarjeta";
    } catch (e58) { d58 = String(e58 && e58.message || e58); }
    check("58. v1.6: estilo «Suave» — tarjeta con radio >= 24 px, barra inferior flotante (radio >= 24 px, a >= 10 px del borde) y dorado sin cambios", ok58, d58);

    var passed = results.filter(function (r) { return r.pass; }).length;""", 1)
save(base + r"\index.html", H); save(base + r"\sw.js", S)
print("ok urg v1.6")
