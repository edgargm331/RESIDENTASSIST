# Genera los 13 parches de la migración a RACore 1.2 (uno por app). Se corre una vez; los parches quedan en el repo.
import io, os
D = os.path.dirname(os.path.abspath(__file__))
HEAD = '''# {name} v{vo} -> v{vn}: usa RACore 1.2 (core/ra-core-1.2.js): el número de cama no viaja a la IA («cama 12» -> «cama [CAMA]»).
# PLAN-MAESTRO Fase 4; DECISIONES-MEDICO fila 49 («Sí, empieza» y «Sí, sigue», 6 dic 2026). Sin cambios de dosis, criterios ni claves. {po} -> {pn} pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _core12 import migrate
'''
P = {}
P[("cx", "Cx Assist", "1.11", "1.12", 53, 54)] = '''migrate("cx", "1.12", [
    ("<strong>Cx Assist v1.11</strong>", "<strong>Cx Assist v1.12</strong>"), ('Cx Assist v1.11 · Tema "Base44"', 'Cx Assist v1.12 · Tema "Base44"'),
    ("Ajustes · Cx Assist v1.11", "Ajustes · Cx Assist v1.12"), ('<span class="spec-pill">CX · v1.11</span>', '<span class="spec-pill">CX · v1.12</span>'),
    ('version: "1.11", prefix: "ra_v1_"', 'version: "1.12", prefix: "ra_v1_"'),
    ("Autodiagnóstico determinístico (53 pruebas)", "Autodiagnóstico determinístico (54 pruebas)"), ("Ejecutar pruebas (53)", "Ejecutar pruebas (54)"),
    ("& 53 PRUEBAS", "& 54 PRUEBAS"), ("// 53 Pruebas Determinísticas", "// 54 Pruebas Determinísticas"),
], [("Cx Assist v1.11 (Núcleo", "Cx Assist v1.12 (Núcleo"), ('const CACHE_NAME = "cx-assist-v1.11";', 'const CACHE_NAME = "cx-assist-v1.12";')], "a")
'''
P[("gyo", "GyO Assist", "1.11", "1.12", 55, 56)] = '''migrate("gyo", "1.12", [
    ('GyO Assist v1.11 · Tema "Base44"', 'GyO Assist v1.12 · Tema "Base44"'), ('<span class="spec-pill">GyO · v1.11</span>', '<span class="spec-pill">GyO · v1.12</span>'),
    ("<strong>GyO Assist v1.11</strong>", "<strong>GyO Assist v1.12</strong>"), ("Ajustes · GyO Assist v1.11", "Ajustes · GyO Assist v1.12"),
    ('version: "1.11", prefix: "ra_v1_"', 'version: "1.12", prefix: "ra_v1_"'),
    ("Autodiagnóstico determinístico (55 pruebas)", "Autodiagnóstico determinístico (56 pruebas)"), ("Ejecutar pruebas (55)", "Ejecutar pruebas (56)"),
    ("// 55 Pruebas Determinísticas Obstétricas", "// 56 Pruebas Determinísticas Obstétricas"), ("& 55 PRUEBAS", "& 56 PRUEBAS"),
], [("GyO Assist v1.11 (Núcleo", "GyO Assist v1.12 (Núcleo"), ('const CACHE_NAME = "gyo-assist-v1.11";', 'const CACHE_NAME = "gyo-assist-v1.12";')], "a")
'''
P[("mi", "MI Assist", "1.11", "1.12", 57, 58)] = '''migrate("mi", "1.12", [
    ("<strong>MI Assist v1.11</strong>", "<strong>MI Assist v1.12</strong>"), ('MI Assist v1.11 · Tema "Base44"', 'MI Assist v1.12 · Tema "Base44"'),
    ("Ajustes · MI Assist v1.11", "Ajustes · MI Assist v1.12"), ('<span class="spec-pill">MI · v1.11</span>', '<span class="spec-pill">MI · v1.12</span>'),
    ('version: "1.11", prefix: "ra_v1_"', 'version: "1.12", prefix: "ra_v1_"'),
    ("Autodiagnóstico determinístico (57 pruebas)", "Autodiagnóstico determinístico (58 pruebas)"), ("Ejecutar pruebas (57)", "Ejecutar pruebas (58)"),
    ("& 57 PRUEBAS", "& 58 PRUEBAS"), ("// 57 Pruebas Determinísticas", "// 58 Pruebas Determinísticas"),
], [("MI Assist v1.11 (Núcleo", "MI Assist v1.12 (Núcleo"), ('const CACHE_NAME = "mi-assist-v1.11";', 'const CACHE_NAME = "mi-assist-v1.12";')], "a")
'''
P[("pedi", "Pedi Assist", "1.13", "1.14", 61, 62)] = '''migrate("pedi", "1.14", [
    ("<strong>Pedi Assist v1.13</strong>", "<strong>Pedi Assist v1.14</strong>"), ('Pedi Assist v1.13 · Tema "Base44"', 'Pedi Assist v1.14 · Tema "Base44"'),
    ("Ajustes · Pedi Assist v1.13", "Ajustes · Pedi Assist v1.14"), ('<span class="pill-pre">PEDI · </span>v1.13</span>', '<span class="pill-pre">PEDI · </span>v1.14</span>'),
    ('version: "1.13", prefix: "ra_v1_"', 'version: "1.14", prefix: "ra_v1_"'),
    ("Autodiagnóstico determinístico (61 pruebas)", "Autodiagnóstico determinístico (62 pruebas)"), ("Ejecutar pruebas (61)", "Ejecutar pruebas (62)"),
    ("// 61 Pruebas Determinísticas", "// 62 Pruebas Determinísticas"), ("& 61 PRUEBAS", "& 62 PRUEBAS"),
], [("Pedi Assist v1.13 (Núcleo", "Pedi Assist v1.14 (Núcleo"), ('const CACHE_NAME = "pedi-assist-v1.13";', 'const CACHE_NAME = "pedi-assist-v1.14";')], "a")
'''
P[("orl", "ORL Assist", "1.9", "1.10", 75, 76)] = '''migrate("orl", "1.10", [
    ('ORL Assist v1.9 · Tema "Base44"', 'ORL Assist v1.10 · Tema "Base44"'), ("ORL · v1.9</span>", "ORL · v1.10</span>"),
    ("<strong>ORL Assist v1.9</strong>", "<strong>ORL Assist v1.10</strong>"), ("Ajustes · ORL Assist v1.9", "Ajustes · ORL Assist v1.10"),
    ('version: "1.9", prefix', 'version: "1.10", prefix'),
    ("Autodiagnóstico determinístico (75 pruebas)", "Autodiagnóstico determinístico (76 pruebas)"), ("Ejecutar pruebas (75)", "Ejecutar pruebas (76)"),
    ("// 75 Pruebas Determinísticas Reales", "// 76 Pruebas Determinísticas Reales"),
], [("ORL Assist v1.9 (Núcleo", "ORL Assist v1.10 (Núcleo"), ('const CACHE_NAME = "orl-assist-v1.9";', 'const CACHE_NAME = "orl-assist-v1.10";')], "a")
'''
P[("oftalmo", "Oftalmo Assist", "1.9", "1.10", 73, 74)] = '''migrate("oftalmo", "1.10", [
    ('Oftalmo Assist v1.9 · Tema "Base44"', 'Oftalmo Assist v1.10 · Tema "Base44"'), ('<span class="spec-pill">v1.9</span>', '<span class="spec-pill">v1.10</span>'),
    ("<strong>Oftalmo Assist v1.9</strong>", "<strong>Oftalmo Assist v1.10</strong>"), ("Ajustes · Oftalmo Assist v1.9", "Ajustes · Oftalmo Assist v1.10"),
    ('version: "1.9", prefix: "ra_v1_"', 'version: "1.10", prefix: "ra_v1_"'),
    ("Autodiagnóstico determinístico (73 pruebas)</h4>", "Autodiagnóstico determinístico (74 pruebas)</h4>"),
    ("// Autodiagnóstico determinístico (73 pruebas reales)", "// Autodiagnóstico determinístico (74 pruebas reales)"),
    ("Ejecutar pruebas (73)", "Ejecutar pruebas (74)"), ("& 73 PRUEBAS", "& 74 PRUEBAS"),
    ('["Versión 1.9 y contador de pruebas coherente', '["Versión 1.10 y contador de pruebas coherente'),
    ('return APP_META.version === "1.9" && APP_META.id === "oftalmo-assist"', 'return APP_META.version === "1.10" && APP_META.id === "oftalmo-assist"'),
    ('$("cfg-title").textContent.indexOf("v1.9") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.9") !== -1',
     '$("cfg-title").textContent.indexOf("v1.10") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.10") !== -1'),
], [("Oftalmo Assist v1.9 (Núcleo", "Oftalmo Assist v1.10 (Núcleo"), ('const CACHE_NAME = "oftalmo-assist-v1.9";', 'const CACHE_NAME = "oftalmo-assist-v1.10";')], "a")
'''
P[("radio", "Radio Assist", "1.6", "1.7", 56, 57)] = '''migrate("radio", "1.7", [
    ('Radio Assist v1.6 · Tema "Base44"', 'Radio Assist v1.7 · Tema "Base44"'), ("<strong>Radio Assist v1.6</strong>", "<strong>Radio Assist v1.7</strong>"),
    ("Ajustes · Radio Assist v1.6", "Ajustes · Radio Assist v1.7"), ('version: "1.6", prefix', 'version: "1.7", prefix'),
    ('<span class="pill-pre">RAD · </span>v1.6</span>', '<span class="pill-pre">RAD · </span>v1.7</span>'),
    ("Autodiagnóstico determinístico (56 pruebas)", "Autodiagnóstico determinístico (57 pruebas)"), ("Ejecutar pruebas (56)", "Ejecutar pruebas (57)"),
    ("// 56 Pruebas Determinísticas Reales", "// 57 Pruebas Determinísticas Reales"), ("& 56 PRUEBAS", "& 57 PRUEBAS"),
], [("Radio Assist v1.6 (Núcleo", "Radio Assist v1.7 (Núcleo"), ('const CACHE_NAME = "radio-assist-v1.6";', 'const CACHE_NAME = "radio-assist-v1.7";')], "a")
'''
P[("derma", "Derma Assist", "1.2", "1.3", 78, 79)] = '''migrate("derma", "1.3", [
    ("<strong>Derma Assist v1.2</strong>", "<strong>Derma Assist v1.3</strong>"), ('Derma Assist v1.2 · Tema "Base44"', 'Derma Assist v1.3 · Tema "Base44"'),
    ("Ajustes · Derma Assist v1.2", "Ajustes · Derma Assist v1.3"), ('<span class="spec-pill">v1.2</span>', '<span class="spec-pill">v1.3</span>'),
    ('version: "1.2", prefix: "ra_v1_"', 'version: "1.3", prefix: "ra_v1_"'),
    ("Autodiagnóstico determinístico (78 pruebas)", "Autodiagnóstico determinístico (79 pruebas)"), ("Ejecutar pruebas (78)", "Ejecutar pruebas (79)"),
    ("& 78 PRUEBAS", "& 79 PRUEBAS"), ("// 78 Pruebas Determinísticas", "// 79 Pruebas Determinísticas"),
], [("Derma Assist v1.2 (Núcleo", "Derma Assist v1.3 (Núcleo"), ('const CACHE_NAME = "derma-assist-v1.2";', 'const CACHE_NAME = "derma-assist-v1.3";')], "a")
'''
P[("uci", "UCI Assist", "1.2", "1.3", 77, 78)] = '''migrate("uci", "1.3", [
    ('UCI Assist v1.2 · Tema "Base44"', 'UCI Assist v1.3 · Tema "Base44"'), ("UCI · v1.2</span>", "UCI · v1.3</span>"),
    ("<strong>UCI Assist v1.2</strong>", "<strong>UCI Assist v1.3</strong>"), ('version: "1.2", prefix', 'version: "1.3", prefix'),
    ("Autodiagnóstico determinístico (77 pruebas)", "Autodiagnóstico determinístico (78 pruebas)"), ("Ejecutar pruebas (77)", "Ejecutar pruebas (78)"),
    ("// 77 pruebas determinísticas reales", "// 78 pruebas determinísticas reales"),
], [("UCI Assist v1.2 (Núcleo", "UCI Assist v1.3 (Núcleo"), ('const CACHE_NAME = "uci-assist-v1.2";', 'const CACHE_NAME = "uci-assist-v1.3";')], "a")
'''
P[("psiq", "Psiq Assist", "1.11", "1.12", 55, 56)] = '''from _rx_pv import ROOT, rd, eol
s0 = rd(os.path.join(ROOT, "apps", "psiq", "index.html"))
migrate("psiq", "1.12", [
    ("Psiq Assist v1.11 · Extensiones mínimas compatibles Base44", "Psiq Assist v1.12 · Extensiones mínimas compatibles Base44"),
    ('<span class="pill-pre">PSIQ · </span>v1.11</span>', '<span class="pill-pre">PSIQ · </span>v1.12</span>'),
    ("Psiq Assist v1.11 · Resident Assist Ecosystem", "Psiq Assist v1.12 · Resident Assist Ecosystem"),
    ('const RA_PSIQ_VERSION = "1.11";', 'const RA_PSIQ_VERSION = "1.12";'),
    (eol(s0, 'app: "psiq-assist",\\n          version: "1.11",'), eol(s0, 'app: "psiq-assist",\\n          version: "1.12",')),
    ("4. Suite de 55 Pruebas Determinísticas", "4. Suite de 56 Pruebas Determinísticas"), ("Ejecutar 55 pruebas determinísticas", "Ejecutar 56 pruebas determinísticas"),
    ("// 14. SUITE DE 55 PRUEBAS DETERMINÍSTICAS OFFLINE", "// 14. SUITE DE 56 PRUEBAS DETERMINÍSTICAS OFFLINE"),
], [("Psiq Assist v1.11", "Psiq Assist v1.12"), ('const CACHE_NAME = "psiq-assist-v1.11";', 'const CACHE_NAME = "psiq-assist-v1.12";')], "b", 56)
'''
P[("geri", "Geri Assist", "1.9", "1.10", 54, 55)] = '''from _rx_pv import ROOT, rd, eol
s0 = rd(os.path.join(ROOT, "apps", "geri", "index.html"))
migrate("geri", "1.10", [
    ("Geri Assist v1.9 · Arquitectura Base44 (Resident Assist)", "Geri Assist v1.10 · Arquitectura Base44 (Resident Assist)"),
    ('<span class="pill-pre">GERI · </span>v1.9</span>', '<span class="pill-pre">GERI · </span>v1.10</span>'),
    ("Geri Assist v1.9 · Resident Assist (residentassist.app)", "Geri Assist v1.10 · Resident Assist (residentassist.app)"),
    ('const RA_APP_VERSION = "1.9";', 'const RA_APP_VERSION = "1.10";'),
    (eol(s0, 'app: "geri-assist",\\n        version: "1.9",'), eol(s0, 'app: "geri-assist",\\n        version: "1.10",')),
    ("Autodiagnóstico Clínico Determinístico (54 pruebas)", "Autodiagnóstico Clínico Determinístico (55 pruebas)"),
    ("Ejecutar 54 pruebas determinísticas", "Ejecutar 55 pruebas determinísticas"),
    ("// 14. SUITE DE 54 PRUEBAS DETERMINÍSTICAS OFFLINE", "// 14. SUITE DE 55 PRUEBAS DETERMINÍSTICAS OFFLINE"),
], [("Geri Assist v1.9", "Geri Assist v1.10"), ('const CACHE_NAME = "geri-assist-v1.9";', 'const CACHE_NAME = "geri-assist-v1.10";')], "b", 55)
'''
P[("urg", "Urg Assist", "1.10", "1.11", 62, 63)] = '''migrate("urg", "1.11", [
    ("<strong>Urg Assist v1.10 · Motor determinístico offline</strong>", "<strong>Urg Assist v1.11 · Motor determinístico offline</strong>"),
    ("<div><strong>Urg Assist v1.10</strong> · Resident Assist", "<div><strong>Urg Assist v1.11</strong> · Resident Assist"),
    ('<span class="ver-chip">Urg v1.10</span>', '<span class="ver-chip">Urg v1.11</span>'),
    ("<!-- Suite de 62 pruebas determinísticas -->", "<!-- Suite de 63 pruebas determinísticas -->"),
    ("Autodiagnóstico Clínico Determinístico (62 pruebas)", "Autodiagnóstico Clínico Determinístico (63 pruebas)"),
], [("Urg Assist v1.10", "Urg Assist v1.11"), ('const CACHE_NAME = "urg-assist-v1.10";', 'const CACHE_NAME = "urg-assist-v1.11";')], "urg", 63)
'''
P[("anest", "Anest Assist", "1.9", "1.10", 59, 60)] = '''migrate("anest", "1.10", [
    ("<title>Anest Assist v1.9 —", "<title>Anest Assist v1.10 —"), ('/* Anest Assist v1.9 · Tema "Base44"', '/* Anest Assist v1.10 · Tema "Base44"'),
    ('<span class="badge accent">v1.9</span>', '<span class="badge accent">v1.10</span>'),
    ("Autodiagnóstico (59 pruebas).</p>", "Autodiagnóstico (60 pruebas).</p>"), ('data-gview="tests">Pruebas (59)</button>', 'data-gview="tests">Pruebas (60)</button>'),
    ("Anest Assist v1.9 · Anestesiología (México) · Caché <code>anest-assist-v1.9</code>", "Anest Assist v1.10 · Anestesiología (México) · Caché <code>anest-assist-v1.10</code>"),
    ('    version: "1.9",', '    version: "1.10",'), ('cacheName: "anest-assist-v1.9",', 'cacheName: "anest-assist-v1.10",'),
    ("· ROL · 59 PRUEBAS", "· ROL · 60 PRUEBAS"), ("PRODID:-//Anest Assist v1.9//ES-MX//EN", "PRODID:-//Anest Assist v1.10//ES-MX//EN"),
    ("DETERMINÍSTICO (59 PRUEBAS)", "DETERMINÍSTICO (60 PRUEBAS)"),
    ("t(\\"01. CACHE_NAME === 'anest-assist-v1.9'\\", ANEST_CFG.cacheName === \\"anest-assist-v1.9\\");", "t(\\"01. CACHE_NAME === 'anest-assist-v1.10'\\", ANEST_CFG.cacheName === \\"anest-assist-v1.10\\");"),
    ('ANEST_CFG.version === "1.9");', 'ANEST_CFG.version === "1.10");'),
], [("Anest Assist v1.9", "Anest Assist v1.10"), ('const CACHE_NAME = "anest-assist-v1.9";', 'const CACHE_NAME = "anest-assist-v1.10";')], "anest", 60)
'''
for (app, name, vo, vn, po, pn), body in P.items():
    f = os.path.join(D, "patch_%s_v%s.py" % (app, vn))
    assert not os.path.exists(f), f
    io.open(f, "w", encoding="utf-8", newline="\n").write(HEAD.format(name=name, vo=vo, vn=vn, po=po, pn=pn) + body)
    print("escrito", os.path.basename(f))
