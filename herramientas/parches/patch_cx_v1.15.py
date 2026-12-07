# Cx Assist v1.14 -> v1.15: cada protocolo lleva guía y año (DECISIONES-MEDICO fila 72, 6 dic 2026, paquete 4: citas).
# Solo texto de citas («Fuente: ...»); las claves de GPC mexicanas que no se pudieron confirmar quedan «POR PRECISAR».
# Sin cambios de dosis, criterios ni claves de localStorage. 60 -> 61 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol

H = os.path.join(ROOT, "apps", "cx", "index.html"); W = os.path.join(ROOT, "apps", "cx", "sw.js")
s = rd(H)

# 1) tabla de fuentes (antes de buildProtocolData)
a = "      function buildProtocolData(proto, c) {\n"
tabla = '''      // v1.15 (fila 72): guía y año por protocolo; clave de GPC mexicana no confirmada = POR PRECISAR
      const CX_FUENTES = {
        profilaxis: "\\nFuente: ASHP/IDSA/SIS/SHEA, Guías de profilaxis antimicrobiana quirúrgica (2013). GPC mexicana de profilaxis: POR PRECISAR.",
        iaa: "\\nFuente: SIS/IDSA, infección intraabdominal complicada (2010); WSES (2017); estudio STOP-IT (2015). GPC mexicana: POR PRECISAR.",
        biliar: "\\nFuente: Tokyo Guidelines 2018 (TG18). GPC mexicana: POR PRECISAR.",
        trombo: "\\nFuente: ACCP/CHEST, prevención de tromboembolia en cirugía no ortopédica (9.ª ed., 2012); puntaje de Caprini (2005). GPC mexicana: POR PRECISAR.",
        eras: "\\nFuente: ERAS Society, guía de cirugía colorrectal (2018); AGS Beers (2023) para ketorolaco y tramadol en mayores. GPC mexicana: POR PRECISAR.",
        alta: "\\nFuente: Escalera analgésica de la OMS (1986); AGS Beers (2023); NOM-004-SSA3-2012 (nota de egreso). GPC mexicana de alta quirúrgica: POR PRECISAR.",
        hda: "\\nFuente: ACG, hemorragia digestiva alta no variceal (2021); Baveno VII (2022). GPC mexicana: POR PRECISAR.",
        piediab: "\\nFuente: IWGDF/IDSA, infección del pie diabético (2023); IDSA, infecciones de piel y tejidos blandos (2014). GPC mexicana: POR PRECISAR."
      };

'''
s = rep(s, a, eol(s, tabla) + a, 1)

# 2) cada protocolo agrega su fuente
for viejo, nuevo in [
    ('title: "Profilaxis Antibiótica Quirúrgica", diag: "Profilaxis quirúrgica", guide: g, ', 'title: "Profilaxis Antibiótica Quirúrgica", diag: "Profilaxis quirúrgica", guide: g + CX_FUENTES.profilaxis, '),
    ('diag: "Infección intraabdominal postcontrol de foco", guide: g, ', 'diag: "Infección intraabdominal postcontrol de foco", guide: g + CX_FUENTES.iaa, '),
    ('diag: "Colecistitis / Colangitis aguda", guide: g, ', 'diag: "Colecistitis / Colangitis aguda", guide: g + CX_FUENTES.biliar, '),
    ('diag: "Profilaxis antitrombótica postoperatoria", guide: g, ', 'diag: "Profilaxis antitrombótica postoperatoria", guide: g + CX_FUENTES.trombo, '),
    ('diag: "Dolor agudo postoperatorio", guide: g, ', 'diag: "Dolor agudo postoperatorio", guide: g + CX_FUENTES.eras, '),
    ('diag: "Postoperado en evolución favorable (egreso)", guide: g, ', 'diag: "Postoperado en evolución favorable (egreso)", guide: g + CX_FUENTES.alta, '),
    ('diag: "Hemorragia digestiva alta", guide: g, ', 'diag: "Hemorragia digestiva alta", guide: g + CX_FUENTES.hda, '),
    ('diag: "Infección de pie diabético", guide: g, ', 'diag: "Infección de pie diabético", guide: g + CX_FUENTES.piediab, '),
]:
    s = rep(s, viejo, nuevo, 1)

# 3) prueba nueva
T = '''          ["v1.15 Cada protocolo lleva «Fuente:» con guía y año; la clave de GPC mexicana no confirmada dice POR PRECISAR (fila 72)", () => ["profilaxis", "iaa", "biliar", "trombo", "eras", "alta", "hda", "piediab"].every((p) => { const g = buildProtocolData(p, { peso: 70, tfg: 90 }).guide; return /\\nFuente: [^\\n]*\\b(19|20)\\d{2}\\b/.test(g) && g.includes("POR PRECISAR"); })],
'''
a = eol(s, "        const tests = [\n")
s = rep(s, a, a + eol(s, T), 1)

# 4) versión y contador
for x, y in [("<strong>Cx Assist v1.14</strong>", "<strong>Cx Assist v1.15</strong>"), ('Cx Assist v1.14 · Tema "Base44"', 'Cx Assist v1.15 · Tema "Base44"'),
             ("Ajustes · Cx Assist v1.14", "Ajustes · Cx Assist v1.15"), ('<span class="spec-pill">CX · v1.14</span>', '<span class="spec-pill">CX · v1.15</span>'),
             ('version: "1.14", prefix: "ra_v1_"', 'version: "1.15", prefix: "ra_v1_"'),
             ("Autodiagnóstico determinístico (60 pruebas)", "Autodiagnóstico determinístico (61 pruebas)"), ("Ejecutar pruebas (60)", "Ejecutar pruebas (61)"),
             ("& 60 PRUEBAS", "& 61 PRUEBAS"), ("// 60 Pruebas Determinísticas", "// 61 Pruebas Determinísticas")]:
    s = rep(s, x, y, 1)
wr(H, s)

w = rd(W)
w = rep(w, "Cx Assist v1.14 (Núcleo", "Cx Assist v1.15 (Núcleo", 1)
w = rep(w, 'const CACHE_NAME = "cx-assist-v1.14";', 'const CACHE_NAME = "cx-assist-v1.15";', 1)
wr(W, w)
print("ok cx v1.15 (61 pruebas)")
