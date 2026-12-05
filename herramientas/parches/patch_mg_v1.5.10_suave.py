# MG Assist v1.5.10: estilo «Suave» (pedido del médico con referencias visuales, 4 dic 2026): misma paleta Base44 y mismas fuentes;
# tarjetas de 26 px con relieve suave, controles y botones en píldora, números grandes y barra inferior como cápsula oscura flotante.
# Solo CSS (herramientas/parches/estilo_suave_A.css) + 1 prueba. Sin cambios de datos ni de lógica. 64 -> 65 pruebas.
import io
R = r"C:\Users\52445\residentassist"
base = R + r"\apps\mg"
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
H = rep(H, 'MG Assist v1.5.9 · Tema "Base44"', 'MG Assist v1.5.10 · Tema "Base44"', 1)
H = rep(H, 'MG · v1.5.9', 'MG · v1.5.10', 1)
H = rep(H, '<strong>MG Assist v1.5.9</strong>', '<strong>MG Assist v1.5.10</strong>', 1)
H = rep(H, 'Ajustes · MG Assist v1.5.9', 'Ajustes · MG Assist v1.5.10', 1)
H = rep(H, 'version: "1.5.9", prefix: "ra_v1_"', 'version: "1.5.10", prefix: "ra_v1_"', 1)
H = rep(H, 'Autodiagnóstico determinístico (64 pruebas)', 'Autodiagnóstico determinístico (65 pruebas)', 1)
H = rep(H, 'Ejecutar pruebas (64)', 'Ejecutar pruebas (65)', 1)
H = rep(H, '// 64 Pruebas Determinísticas Reales', '// 65 Pruebas Determinísticas Reales', 1)
H = rep(H, '& 60 PRUEBAS', '& 65 PRUEBAS', 1)
S = rep(S, 'Service Worker Offline-First para MG Assist v1.5.9', 'Service Worker Offline-First para MG Assist v1.5.10', 1)
S = rep(S, 'const CACHE_NAME = "mg-assist-v1.5.9";', 'const CACHE_NAME = "mg-assist-v1.5.10";', 1)
H = rep(H, "\n  </style>", "\n" + CSS.rstrip("\n") + "\n  </style>", 1)
H = rep(H, """
        ];
        let ok = 0; const fails = [];""", """,
          ["Estilo «Suave»: tarjetas redondeadas, barra inferior flotante y botones en píldora sin cambiar la paleta (v1.5.10)", () => {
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
print("ok mg v1.5.10")
