# Ajustes de la auditoría clínica (4 dic 2026) sobre Recetario v1.11 y MG v1.5.8 (sin cambio de dosis ni de versión):
# - Cita HTA: AHA/ACC 2025 sustituye a ACC/AHA 2017 (MG y plantilla HTA del Recetario iguales).
# - Fuente de faringo/faringo_alergia: criterio Centor >= 4 del médico.
# - Opcionales: el índice de la casilla corresponde a t.opc (no a la lista filtrada).
# - MG: contador de pruebas visible 60 -> 63.
import io
R = r"C:\Users\52445\residentassist\apps\receta\index.html"; M = r"C:\Users\52445\residentassist\apps\mg\index.html"
def load(p):
    with io.open(p, encoding="utf-8", newline="") as f: return f.read()
def save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)
H = load(R); G = load(M)
H = rep(H, 'fuente: "MG Assist · HTA (ACC/AHA 2017, actualización AHA/ACC 2025 POR PRECISAR; ESC 2024; marco nacional GPC IMSS-076-08, año POR PRECISAR)"',
           'fuente: "MG Assist · HTA (AHA/ACC 2025, sustituye a ACC/AHA 2017; ESC 2024; marco nacional GPC IMSS-076-08, año POR PRECISAR)"', 1)
H = rep(H, 'fuente: "MG y ORL Assist · Faringoamigdalitis (IDSA 2012; marco nacional GPC IMSS-073-08)"',
           'fuente: "MG y ORL Assist · Faringoamigdalitis (criterio Centor/McIsaac ≥ 4 del médico, 4 dic 2026; IDSA 2012; marco nacional GPC IMSS-073-08)"', 1)
H = rep(H, 'fuente: "ORL Assist · Faringoamigdalitis (IDSA 2012)"',
           'fuente: "ORL Assist · Faringoamigdalitis (criterio Centor/McIsaac ≥ 4 del médico, 4 dic 2026; IDSA 2012)"', 1)
H = rep(H, '''        const ro = tplItems({ items: Array.isArray(t.opc) ? t.opc : [] }).items;
        ro.forEach((it, i) => { h +=''', '''        (Array.isArray(t.opc) ? t.opc : []).forEach((x, i) => { const it = tplItems({ items: [x] }).items[0]; if (!it) return; h +=''', 1)
G = rep(G, '<div class="ref-text" id="hta-ref">ACC/AHA 2017 (actualización AHA/ACC 2025); ESC 2024;',
           '<div class="ref-text" id="hta-ref">AHA/ACC 2025 (sustituye a ACC/AHA 2017); ESC 2024;', 1)
G = rep(G, "Autodiagnóstico determinístico (60 pruebas)", "Autodiagnóstico determinístico (63 pruebas)", 1)
G = rep(G, "Ejecutar pruebas (60)", "Ejecutar pruebas (63)", 1)
G = rep(G, "// 60 Pruebas Determinísticas Reales", "// 63 Pruebas Determinísticas Reales", 1)
G = rep(G, "/ACC\\/AHA 2017/.test(r.textContent)", "/AHA\\/ACC 2025/.test(r.textContent)", 1)
save(R, H); save(M, G)
print("ok fix1")
