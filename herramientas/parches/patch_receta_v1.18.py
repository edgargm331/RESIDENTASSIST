# Recetario v1.18: agrega mometasona furoato 0.1 % crema (id "mometasona", potencia media) al catalogo. Aprobado por escrito por el medico el 5 dic 2026.
# Cita: GPC IMSS-706-14 (2014); ficha tecnica. Se agrega la fila al capitulo 05 y se regenera catalogo.js con herramientas/receta/generar_catalogo.py. 402 -> 403 genericos; 95 -> 96 pruebas.
import io
base = r"C:\Users\52445\residentassist"
def load(p):
    with io.open(p, encoding="utf-8", newline="") as f: return f.read()
def save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)
A = base + r"\apps\receta"
H = load(A + r"\index.html"); S = load(A + r"\sw.js")
M = load(base + r"\docs\recetario-catalogo\05-derma-oftalmo-orl-otros.md")
P = load(base + r"\docs\PLAN-RECETARIO.md")
# --- catalogo (fuente md) ---
fila_ant = "| mometasona_topica | Furoato de mometasona (tópico)"
nueva = ("| mometasona | Furoato de mometasona 0.1 % (crema) | Crema 0.1 %, tubo 15 g / 30 g | tópica | IV | No | corticoide | "
         "Capa fina c/24 h; uso acotado | Sin ajuste en uso acotado | precaución | precaución | "
         "Corticoide tópico de potencia media; uso desde los 2 años; en cara y pliegues no más de 5–7 días salvo indicación; "
         "embarazo y lactancia: uso limitado y con precaución (POR PRECISAR). Fuente: GPC IMSS-706-14 (2014); ficha técnica |\n")
assert M.count(fila_ant) == 1
i = M.index(fila_ant); j = M.index("\n", i) + 1
M = M[:j] + nueva + M[j:]
# --- version ---
H = rep(H, "/* Recetario v1.17 · Tema Base44", "/* Recetario v1.18 · Tema Base44", 1)
H = rep(H, '<span class="spec-pill">v1.17</span>', '<span class="spec-pill">v1.18</span>', 1)
H = rep(H, 'const VERSION = "1.17";', 'const VERSION = "1.18";', 1)
H = rep(H, "Autodiagnóstico determinístico (95 pruebas)", "Autodiagnóstico determinístico (96 pruebas)", 1)
H = rep(H, "Ejecutar pruebas (95)", "Ejecutar pruebas (96)", 1)
H = rep(H, "/* --------------------------------------------------- 95 Pruebas determinísticas */", "/* --------------------------------------------------- 96 Pruebas determinísticas */", 1)
S = rep(S, "Recetario v1.17", "Recetario v1.18", 1)
S = rep(S, 'const CACHE_NAME = "receta-assist-v1.17";', 'const CACHE_NAME = "receta-assist-v1.18";', 1)
# --- conteo de genericos 402 -> 403 ---
H = rep(H, '<span class="badge ok" id="vault-cat-badge">402 genéricos listos</span>', '<span class="badge ok" id="vault-cat-badge">403 genéricos listos</span>', 1)
H = rep(H, "Catálogo (402 genéricos, sin dosis sugeridas)", "Catálogo (403 genéricos, sin dosis sugeridas)", 1)
H = rep(H, '<span class="badge" id="rx-cat-count">402</span>', '<span class="badge" id="rx-cat-count">403</span>', 1)
H = rep(H, 'Catálogo local con 402 genéricos en 5 capítulos", () => CATALOG.length === 402', 'Catálogo local con 403 genéricos en 5 capítulos", () => CATALOG.length === 403', 1)
H = rep(H, "return threw && CATALOG.length === 402;", "return threw && CATALOG.length === 403;", 1)
H = rep(H, "catálogo (402), alertas RIS", "catálogo (403), alertas RIS", 1)
# --- prueba 96 ---
H = rep(H, '''
        const passCount = res.filter((x) => x.pass).length;''', '''
        t("96. Mometasona 0.1 % crema (v1.18): existe en el catálogo con id «mometasona», es tópica, fracción IV, con uso desde los 2 años anotado, y un borrador de Derma con catId «mometasona» se mapea por catálogo", () => {
          const c = CATALOG.find((m) => m.id === "mometasona");
          const it = Object.assign({}, mkBorr().items[0], { origenKey: "mometasona", catId: "mometasona", gen: "Furoato de mometasona", pres: "crema 0.1 %", via: "tópica", dosis: "capa fina c/24 h", mgToma: 0, freqH: 24, dias: 7, cant: 1, unidad: "tubo" });
          const v = validateBorrador(mkBorr({ origen: { app: "derma", nombre: "Derma Assist", version: "1.0", protocolo: "" }, items: [it] }));
          const prep = v.ok ? prepararImportacion(v.b) : null;
          return !!c && c.vias === "tópica" && c.frac === "IV" && c.ab === false && /desde los 2 años/.test(c.notas) && /0\.1 %/.test(c.pres) &&
            CATALOG.filter((m) => m.id === "mometasona").length === 1 && !!CATALOG.find((m) => m.id === "mometasona_topica") &&
            !!prep && prep.listos.length >= 1 && prep.listos[0].via === "catalogo";
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
# --- plan ---
P = rep(P, "- **Siguiente sugerido:** MG v1.5.9", "- **v1.18:** ~~hecha~~ (5 dic 2026, aprobado por escrito por el médico: agrega «mometasona furoato 0.1 % crema» al catálogo con id `mometasona` (tópica, fracción IV, corticoide de potencia media, capa fina c/24 h, desde los 2 años, cara y pliegues máx. 5–7 días, embarazo y lactancia con precaución POR PRECISAR; cita GPC IMSS-706-14 (2014) y ficha técnica; el catálogo pasa de 402 a 403 genéricos; `mometasona_topica` se conserva; `receta-assist-v1.18`, 96 pruebas).\n- **Siguiente sugerido:** MG v1.5.9", 1)
save(A + r"\index.html", H); save(A + r"\sw.js", S)
save(base + r"\docs\recetario-catalogo\05-derma-oftalmo-orl-otros.md", M); save(base + r"\docs\PLAN-RECETARIO.md", P)
print("ok v1.18")
