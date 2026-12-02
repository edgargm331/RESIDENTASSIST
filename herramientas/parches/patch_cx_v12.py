# Cx Assist v1.1 -> v1.2 · ATLS: la clase sale de la tabla de signos (decisión del Dr. Garduño, 2 dic 2026: FC 128, PAS 85 = clase III).
# El índice de choque >= 1.4 ya no sube a clase IV; se muestra como aviso de transfusión masiva.
import sys, pathlib
ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")

def patch(rel, pairs):
    p = ROOT / rel
    s = p.read_text(encoding="utf-8")
    for old, new, n in pairs:
        c = s.count(old)
        if c != n:
            sys.exit(f"{rel}: se esperaban {n} de {old[:70]!r} y hay {c}")
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8")
    print("ok", rel)

patch("apps/cx/index.html", [
    ("Cx Assist v1.1", "Cx Assist v1.2", 3),
    ('<span class="spec-pill">CX · v1.1</span>', '<span class="spec-pill">CX · v1.2</span>', 1),
    ('version: "1.1", prefix: "ra_v1_" }', 'version: "1.2", prefix: "ra_v1_" }', 1),
    ("Autodiagnóstico determinístico (38 pruebas)", "Autodiagnóstico determinístico (39 pruebas)", 1),
    ("Ejecutar pruebas (38)", "Ejecutar pruebas (39)", 1),
    ("RESPALDO AES-GCM &amp; 38 PRUEBAS", "RESPALDO AES-GCM &amp; 39 PRUEBAS", 0),
    ("RESPALDO AES-GCM & 38 PRUEBAS", "RESPALDO AES-GCM & 39 PRUEBAS", 1),
    ("// 38 Pruebas Determinísticas Quirúrgicas", "// 39 Pruebas Determinísticas Quirúrgicas", 1),
    # Clase por tabla de signos ATLS; IC >= 1.4 solo avisa
    ('if (fc > 140 || pas < 70 || fr > 35 || men >= 4 || si >= 1.4) { clase = "IV";',
     'if (fc > 140 || pas < 70 || fr > 35 || men >= 4) { clase = "IV";', 1),
    ("return { si, clase, loss, cls, fast, under3h };",
     "// v1.2: la clase sale de la tabla de signos ATLS; IC >= 1.4 se avisa aparte (decisión clínica 2 dic 2026)\n"
     "        return { si, clase, loss, cls, fast, under3h, masiva: si >= 1.4 };", 1),
    ('if (r.under3h && (r.clase !== "I" || r.si >= 0.9))',
     'if (r.masiva && r.clase !== "IV") lines.push("<strong>Índice de choque " + r.si.toFixed(2) + " (&ge; 1.4):</strong> alto riesgo de requerir transfusión masiva aunque los signos sean de clase " + r.clase + ". Revalorar seguido.");\n'
     '        if (r.under3h && (r.clase !== "I" || r.si >= 0.9))', 1),
    ("ATLS 10ª ed. (ACS); CRASH-2", "ATLS 10ª ed. (ACS), clase por tabla de signos; IC &ge; 1.4 como aviso de transfusión masiva (Mutschler, Crit Care 2013); CRASH-2", 1),
    ('["ATLS Índice de Choque = FC/PAS",',
     '["v1.2: IC ≥ 1.4 avisa sin subir a clase IV si los signos son de clase III", () => { const r = computeAtls(128, 85, 32, 3, false, true); return r.clase === "III" && r.masiva === true && computeAtls(80, 120, 16, 1, false, false).masiva === false && computeAtls(150, 85, 32, 3, false, false).clase === "IV"; }],\n'
     '          ["ATLS Índice de Choque = FC/PAS",', 1),
])

patch("apps/cx/sw.js", [
    ("Cx Assist v1.1", "Cx Assist v1.2", 1),
    ('const CACHE_NAME = "cx-assist-v1.1";', 'const CACHE_NAME = "cx-assist-v1.2";', 1),
])

patch("index.html", [
    ('appName: "Cx Assist",\n          version: "v1.1",', 'appName: "Cx Assist",\n          version: "v1.2",', 1),
    ('"ERAS · ATLS", "38 pruebas"]', '"ERAS · ATLS", "39 pruebas"]', 1),
])

patch("README.md", [
    ("cx/    Cx Assist v1.1    (38 pruebas)", "cx/    Cx Assist v1.2    (39 pruebas)", 1),
])
