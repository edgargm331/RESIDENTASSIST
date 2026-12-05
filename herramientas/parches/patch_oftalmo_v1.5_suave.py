# Oftalmo Assist v1.5: estilo «Suave» (pedido del médico con referencias visuales, 4 dic 2026): misma paleta Base44 y mismas fuentes;
# tarjetas de 26 px con relieve suave, controles y botones en píldora, números grandes y barra inferior como cápsula oscura flotante.
# Solo CSS (herramientas/parches/estilo_suave_A.css) + 1 prueba. Sin cambios de datos ni de lógica. 68 -> 69 pruebas.
import io
R = r"C:\Users\52445\residentassist"
base = R + r"\apps\oftalmo"
def load(p):
    with io.open(p, encoding="utf-8", newline="") as f: return f.read()
def save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
H = load(base + r"\index.html"); S = load(base + r"\sw.js")
HC = "\r\n" in H; SC = "\r\n" in S
H = H.replace("\r\n", "\n"); S = S.replace("\r\n", "\n")
CSS = load(R + r"\herramientas\parches\estilo_suave_A.css")
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)
H = rep(H, 'Oftalmo Assist v1.4 · Tema "Base44"', 'Oftalmo Assist v1.5 · Tema "Base44"', 1)
H = rep(H, '<span class="spec-pill">v1.4</span>', '<span class="spec-pill">v1.5</span>', 1)
H = rep(H, '<strong>Oftalmo Assist v1.4</strong>', '<strong>Oftalmo Assist v1.5</strong>', 1)
H = rep(H, 'Ajustes · Oftalmo Assist v1.4', 'Ajustes · Oftalmo Assist v1.5', 1)
H = rep(H, 'version: "1.4", prefix: "ra_v1_"', 'version: "1.5", prefix: "ra_v1_"', 1)
H = rep(H, 'Autodiagnóstico determinístico (68 pruebas)', 'Autodiagnóstico determinístico (69 pruebas)', 1)
H = rep(H, 'Ejecutar pruebas (68)', 'Ejecutar pruebas (69)', 1)
H = rep(H, '// Autodiagnóstico determinístico (68 pruebas reales)', '// Autodiagnóstico determinístico (69 pruebas reales)', 1)
H = rep(H, '& 68 PRUEBAS', '& 69 PRUEBAS', 1)
H = rep(H, 'Versión 1.4 y contador de pruebas coherente', 'Versión 1.5 y contador de pruebas coherente', 1)
H = rep(H, 'APP_META.version === "1.4" && APP_META.id', 'APP_META.version === "1.5" && APP_META.id', 1)
H = rep(H, 'indexOf("v1.4")', 'indexOf("v1.5")', 2)
S = rep(S, 'Service Worker Offline-First para Oftalmo Assist v1.4', 'Service Worker Offline-First para Oftalmo Assist v1.5', 1)
S = rep(S, 'const CACHE_NAME = "oftalmo-assist-v1.4";', 'const CACHE_NAME = "oftalmo-assist-v1.5";', 1)
H = rep(H, "\n  </style>", "\n" + CSS.rstrip("\n") + "\n  </style>", 1)
H = rep(H, """
        ];
        let ok = 0; const fails = [];""", """,
          ["Estilo «Suave»: tarjetas redondeadas, barra inferior flotante y botones en píldora sin cambiar la paleta (v1.5)", () => {
            const cs = (sel) => { const el = document.querySelector(sel); return el ? getComputedStyle(el) : null; };
            const card = cs(".card"), nav = cs(".bottom-nav"), btn = cs(".btn");
            const gold = getComputedStyle(document.body).getPropertyValue("--gold").trim();
            const wide = window.innerWidth >= 1080;
            return !!card && parseFloat(card.borderTopLeftRadius) >= 24 && !!btn && parseFloat(btn.borderTopLeftRadius) >= 20 &&
              (wide || (!!nav && parseFloat(nav.borderTopLeftRadius) >= 24 && parseFloat(nav.bottom) >= 10)) &&
              gold === (document.body.classList.contains("dark") ? "#d6a540" : "#b7862c");
          }]
        ];
        let ok = 0; const fails = [];""", 1)
if HC: H = H.replace("\n", "\r\n")
if SC: S = S.replace("\n", "\r\n")
save(base + r"\index.html", H); save(base + r"\sw.js", S)
print("ok oftalmo v1.5")
