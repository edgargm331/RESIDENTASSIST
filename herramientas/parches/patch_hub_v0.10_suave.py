# Hub v0.10: estilo «Suave» (pedido del médico, 4 dic 2026). Misma paleta y fuentes; solo CSS.
# Adapta herramientas/parches/estilo_suave.css a las clases del Hub (el Hub no tiene barra inferior ni autodiagnóstico).
# No toca el arreglo SPECIALTIES.
import io
R = r"C:\Users\52445\residentassist"
def load(p):
    with io.open(p, encoding="utf-8", newline="") as f: return f.read()
def save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)
H = load(R + r"\index.html"); S = load(R + r"\sw.js")
CSS = """
    /* ---------- Estilo «Suave» v0.10 (misma paleta y fuentes; tarjetas suaves, píldoras, hojas de 28 px) ---------- */
    body {
      --r-card: 26px; --r-inner: 18px; --r-ctl: 14px;
      --soft-hi: inset 0 1px 0 rgba(255, 255, 255, 0.85);
      --soft-sh: 0 1px 2px rgba(60, 45, 20, 0.06), 0 10px 28px rgba(60, 45, 20, 0.07);
      --soft-in: 0 1px 2px rgba(60, 45, 20, 0.05);
    }
    body.dark {
      --soft-hi: inset 0 1px 0 rgba(255, 255, 255, 0.05);
      --soft-sh: 0 1px 2px rgba(0, 0, 0, 0.4), 0 14px 34px rgba(0, 0, 0, 0.38);
      --soft-in: 0 1px 2px rgba(0, 0, 0, 0.35);
    }
    .spec-card { border-radius: var(--r-card); padding: 18px; gap: 11px; background: linear-gradient(180deg, var(--card), var(--card) 60%, var(--card-2)); box-shadow: var(--soft-hi), var(--soft-sh); }
    .spec-card.is-live:hover { box-shadow: var(--soft-hi), var(--soft-sh); }
    .spec-card.is-soon { box-shadow: var(--soft-hi), var(--soft-in); }
    .sc-ico { border-radius: 16px; }
    .sc-title { font-size: 19px; }
    .sc-sub { font-size: 12.5px; }
    .mini-tag { text-transform: none; letter-spacing: 0; padding: 3px 10px; }
    .resume-bar, .foot-card, .rv-group { border-radius: var(--r-inner); box-shadow: var(--soft-hi), var(--soft-in); }
    .search-box { height: 50px; border-radius: 999px; padding: 0 14px 0 18px; box-shadow: var(--soft-hi), var(--soft-sh); }
    .search-box:focus-within { box-shadow: 0 0 0 3px var(--gold-soft), var(--soft-sh); }
    .search-menu { border-radius: var(--r-inner); }
    .quick-chip { box-shadow: var(--soft-hi), var(--soft-in); }
    .pill { min-height: 36px; padding: 0 15px; background: var(--tint-1); border-color: var(--line); color: var(--text-2); box-shadow: none; }
    .pill.active { box-shadow: var(--soft-hi), var(--soft-sh); transform: translateY(-1px); }
    .hbtn { box-shadow: var(--soft-hi), var(--soft-in); border-color: var(--line); }
    .app-header { border-bottom-color: transparent; }
    .btn { border-radius: 999px; min-height: 46px; padding: 10px 18px; box-shadow: var(--soft-hi), var(--soft-in); }
    .btn-sm { border-radius: 999px; min-height: 38px; padding: 6px 14px; }
    .btn-primary { box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.35), 0 6px 16px rgba(183, 134, 44, 0.28); }
    .btn:active, .pill:active, .hbtn:active { transform: scale(0.97); }
    .modal { border-radius: 28px 28px 0 0; padding: 8px 20px calc(26px + env(safe-area-inset-bottom)); box-shadow: var(--soft-hi), var(--soft-sh); }
    .modal-backdrop { -webkit-backdrop-filter: blur(8px); backdrop-filter: blur(8px); }
    .modal-head h3 { letter-spacing: -0.01em; }
    .modal-section h4 { font-size: 15px; }
    .field { font-size: 12.5px; }
    .modal input, .modal select { border-radius: var(--r-ctl); min-height: 46px; padding: 0 14px; border-color: var(--line); box-shadow: inset 0 1px 2px rgba(0, 0, 0, 0.04); }
    .toast { border-radius: 999px; padding: 12px 20px; }
    footer { padding-bottom: calc(40px + env(safe-area-inset-bottom)); }
"""
H = rep(H, "Resident Assist v0.9 · Base44 Editorial Fluido", "Resident Assist v0.10 · Base44 Editorial Fluido", 1)
H = rep(H, '<span class="ver-pill">v0.9</span>', '<span class="ver-pill">v0.10</span>', 1)
H = rep(H, "(v0.9)<br/>", "(v0.10)<br/>", 1)
H = rep(H, "\n  </style>", CSS.rstrip("\n") + "\n  </style>", 1)
S = rep(S, 'const CACHE_NAME = "resident-assist-hub-v0.9";', 'const CACHE_NAME = "resident-assist-hub-v0.10";', 1)
save(R + r"\index.html", H); save(R + r"\sw.js", S)
print("ok hub v0.10")
