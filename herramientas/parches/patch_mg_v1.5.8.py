# MG Assist v1.5.8: corrige la cita de HTA («ACC/AHA & ESC 2024» no existe como guía conjunta).
# Queda: ACC/AHA 2017 (actualización AHA/ACC 2025); ESC 2024; GPC IMSS-076-08. Sin cambios de dosis ni criterios. 62 -> 63 pruebas.
import io
base = r"C:\Users\52445\residentassist\apps\mg"
def load(p):
    with io.open(p, encoding="utf-8", newline="") as f: return f.read()
def save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
H = load(base + r"\index.html"); S = load(base + r"\sw.js")
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)
H = rep(H, 'MG Assist v1.5.7 · Tema "Base44"', 'MG Assist v1.5.8 · Tema "Base44"', 1)
H = rep(H, '<span class="spec-pill">MG · v1.5.7</span>', '<span class="spec-pill">MG · v1.5.8</span>', 1)
H = rep(H, "<strong>MG Assist v1.5.7</strong>", "<strong>MG Assist v1.5.8</strong>", 1)
H = rep(H, "Ajustes · MG Assist v1.5.7", "Ajustes · MG Assist v1.5.8", 1)
H = rep(H, 'version: "1.5.7", prefix: "ra_v1_" };', 'version: "1.5.8", prefix: "ra_v1_" };', 1)
S = rep(S, "MG Assist v1.5.7", "MG Assist v1.5.8", 1)
S = rep(S, 'const CACHE_NAME = "mg-assist-v1.5.7";', 'const CACHE_NAME = "mg-assist-v1.5.8";', 1)
H = rep(H, '<div class="ref-text">ACC/AHA &amp; ESC 2024; GPC IMSS-076-08 Hipertensión Arterial Sistémica.</div>',
           '<div class="ref-text" id="hta-ref">ACC/AHA 2017 (actualización AHA/ACC 2025); ESC 2024; GPC IMSS-076-08 Hipertensión Arterial Sistémica.</div>', 1)
H = rep(H, '''          }]
        ];
        let ok = 0; const fails = [];''', '''          }],
          ["v1.5.8: cita de HTA corregida (ACC/AHA 2017 y ESC 2024 por separado; sin «ACC/AHA & ESC 2024»)", () => {
            const r = $("hta-ref");
            return !!r && /ACC\\/AHA 2017/.test(r.textContent) && /ESC 2024/.test(r.textContent) && !/&\\s*ESC/.test(r.textContent);
          }]
        ];
        let ok = 0; const fails = [];''', 1)
save(base + r"\index.html", H); save(base + r"\sw.js", S)
print("ok mg v1.5.8")
