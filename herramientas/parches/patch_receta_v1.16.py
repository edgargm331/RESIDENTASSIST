# Recetario v1.16: estilo «Suave» (pedido del médico con referencias visuales, 4 dic 2026): misma paleta Base44 y mismas fuentes;
# tarjetas más redondeadas con relieve suave, píldoras, números grandes y barra inferior como cápsula oscura flotante.
# Solo CSS (herramientas/parches/estilo_suave.css). Sin cambios de datos ni de lógica. 93 -> 94 pruebas.
import io
R = r"C:\Users\52445\residentassist"
base = R + r"\apps\receta"
def load(p):
    with io.open(p, encoding="utf-8", newline="") as f: return f.read()
def save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
H = load(base + r"\index.html"); S = load(base + r"\sw.js"); CSS = load(R + r"\herramientas\parches\estilo_suave.css")
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)
H = rep(H, "/* Recetario v1.15 · Tema Base44", "/* Recetario v1.16 · Tema Base44", 1)
H = rep(H, '<span class="spec-pill">v1.15</span>', '<span class="spec-pill">v1.16</span>', 1)
H = rep(H, 'const VERSION = "1.15";', 'const VERSION = "1.16";', 1)
H = rep(H, "Autodiagnóstico determinístico (93 pruebas)", "Autodiagnóstico determinístico (94 pruebas)", 1)
H = rep(H, "Ejecutar pruebas (93)", "Ejecutar pruebas (94)", 1)
H = rep(H, "/* --------------------------------------------------- 93 Pruebas determinísticas */", "/* --------------------------------------------------- 94 Pruebas determinísticas */", 1)
S = rep(S, "Recetario v1.15", "Recetario v1.16", 1)
S = rep(S, 'const CACHE_NAME = "receta-assist-v1.15";', 'const CACHE_NAME = "receta-assist-v1.16";', 1)
H = rep(H, "\n  </style>", "\n" + CSS.rstrip("\n") + "\n  </style>", 1)
H = rep(H, '''
        const passCount = res.filter((x) => x.pass).length;''', '''
        t("94. Estilo «Suave»: tarjetas redondeadas, botones en píldora y barra inferior flotante sin cambiar la paleta (v1.16)", () => {
          const cs = (sel) => { const el = document.querySelector(sel); return el ? getComputedStyle(el) : null; };
          const card = cs(".card"), nav = cs(".nav-bar"), btn = cs(".btn");
          const gold = getComputedStyle(document.body).getPropertyValue("--gold").trim();
          return !!card && parseFloat(card.borderTopLeftRadius) >= 24 && !!nav && parseFloat(nav.borderTopLeftRadius) >= 24 && parseFloat(nav.bottom) >= 10 &&
            !!btn && parseFloat(btn.borderTopLeftRadius) >= 20 && (gold === "#d6a540" || gold === "#b7862c");
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
save(base + r"\index.html", H); save(base + r"\sw.js", S)
print("ok v1.16")
