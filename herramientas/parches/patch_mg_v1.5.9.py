# MG Assist v1.5.9: metocarbamol en lumbalgia igual que el Recetario v1.13 (decisión escrita del médico, 4 dic 2026):
# 1,500 mg (3 tabletas de 500 mg) c/6 h x 3 días. Máximo diario del fármaco 4,000 -> 6,000 mg (ficha técnica:
# 1,500 mg 4 veces al día las primeras 48-72 h), para que la dosis aprobada no dispare el bloqueo. 63 -> 64 pruebas.
import io
base = r"C:\Users\52445\residentassist\apps\mg"
def load(p):
    with io.open(p, encoding="utf-8", newline="") as f: return f.read()
def save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
H = load(base + r"\index.html"); S = load(base + r"\sw.js")
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)
H = rep(H, 'MG Assist v1.5.8 · Tema "Base44"', 'MG Assist v1.5.9 · Tema "Base44"', 1)
H = rep(H, '<span class="spec-pill">MG · v1.5.8</span>', '<span class="spec-pill">MG · v1.5.9</span>', 1)
H = rep(H, "<strong>MG Assist v1.5.8</strong>", "<strong>MG Assist v1.5.9</strong>", 1)
H = rep(H, "Ajustes · MG Assist v1.5.8", "Ajustes · MG Assist v1.5.9", 1)
H = rep(H, 'version: "1.5.8", prefix: "ra_v1_" };', 'version: "1.5.9", prefix: "ra_v1_" };', 1)
H = rep(H, "Autodiagnóstico determinístico (63 pruebas)", "Autodiagnóstico determinístico (64 pruebas)", 1)
H = rep(H, "Ejecutar pruebas (63)", "Ejecutar pruebas (64)", 1)
H = rep(H, "// 63 Pruebas Determinísticas Reales", "// 64 Pruebas Determinísticas Reales", 1)
S = rep(S, "MG Assist v1.5.8", "MG Assist v1.5.9", 1)
S = rep(S, 'const CACHE_NAME = "mg-assist-v1.5.8";', 'const CACHE_NAME = "mg-assist-v1.5.9";', 1)
H = rep(H, 'metocarbamol: { gen: "Metocarbamol", pres: "tabletas de 500 mg", mg: 500, uni: "tableta", via: "oral", max: 4000 },',
           'metocarbamol: { gen: "Metocarbamol", pres: "tabletas de 500 mg", mg: 500, uni: "tableta", via: "oral", max: 6000 },', 1)
H = rep(H, 'items.push(it("metocarbamol", 1, 8, 3, "solo si espasmo muscular; puede causar somnolencia"));',
           'items.push(it("metocarbamol", 3, 6, 3, "solo si espasmo muscular; puede causar somnolencia")); // v1.5.9 · 1,500 mg c/6 h x 3 días (criterio del médico, 4 dic 2026)', 1)
H = rep(H, '''          }]
        ];
        let ok = 0; const fails = [];''', '''          }],
          ["v1.5.9: lumbalgia con metocarbamol 1,500 mg c/6 h x 3 días (36 tabletas) sin bloqueo de dosis máxima", () => {
            const ctx = { edad: 40, peso: 70, tfg: 90, redflags: 0 };
            const d = buildProtocolData("lumbalgia", ctx);
            const m = d.items.find((i) => i.key === "metocarbamol");
            const fx = formatRxItem(m);
            const w = validateReceta(d.items, ctx);
            const warns = Array.isArray(w) ? w : (w && w.warns) || [];
            return !!m && m.cant === 3 && m.freq === 6 && m.dias === 3 && fx.dailyMg === 6000 && MG_DRUGS.metocarbamol.max === 6000 &&
              !warns.some((x) => /Metocarbamol/.test(x) && /⛔/.test(x));
          }]
        ];
        let ok = 0; const fails = [];''', 1)
save(base + r"\index.html", H); save(base + r"\sw.js", S)
print("ok mg v1.5.9")
