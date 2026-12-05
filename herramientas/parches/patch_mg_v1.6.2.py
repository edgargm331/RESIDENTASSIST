#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MG Assist v1.6.2: regla renal de estatinas (KDIGO 2013) como bloqueo y metas de glucosa
del adulto mayor (ADA 2026, Tabla 13.1). Aprobado por escrito por el medico el 5 dic 2026.
Uso: patch_mg_v1.6.2.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
p = root / "apps" / "mg" / "index.html"
h = p.read_text(encoding="utf-8")
assert "\r" not in h


def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, "conteo %d != %d para: %s" % (c, count, old[:90])
    h = h.replace(old, new)


# --- version y contador
rep("MG Assist v1.6.1 · Tema", "MG Assist v1.6.2 · Tema")
rep('MG · v1.6.1</span>', 'MG · v1.6.2</span>')
rep("<strong>MG Assist v1.6.1</strong>", "<strong>MG Assist v1.6.2</strong>")
rep("Ajustes · MG Assist v1.6.1", "Ajustes · MG Assist v1.6.2")
rep('version: "1.6.1", prefix', 'version: "1.6.2", prefix')
rep("(88 pruebas)", "(90 pruebas)")
rep("Ejecutar pruebas (88)", "Ejecutar pruebas (90)")
rep("& 88 PRUEBAS", "& 90 PRUEBAS")
rep("// 88 Pruebas Determinísticas Reales", "// 90 Pruebas Determinísticas Reales")

# --- regla renal: datos
rep('tfgAviso: { tfg: 30, max: 20, txt: "KDIGO 2013 sugiere 20 mg en ERC G3a–G5; ACC/AHA 2026 pide alta intensidad con ECV: decisión del médico" }, pregAvoid',
    'tfgTope: { tfg: 30, max: 20, txt: "KDIGO 2013: 20 mg en ERC con TFG < 30 (criterio del médico)" }, pregAvoid')
rep('{ tfg: 60, max: 20, src: "ficha técnica UE" }], tfgAviso: { tfg: 60, max: 10, txt: "KDIGO 2013 sugiere máximo 10 mg con TFG < 60" }, pregAvoid',
    '{ tfg: 60, max: 10, txt: "KDIGO 2013: máximo 10 mg con TFG < 60" }], pregAvoid')
rep('if (tt) { tope = true; warns.push("⛔ " + d.gen + " con TFG < " + tt.tfg + ": máximo " + tt.max.toLocaleString("en-US") + " mg/día" + (tt.src ? " (" + tt.src + ")" : "")); }',
    'if (tt) { tope = true; warns.push("⛔ " + (tt.txt || d.gen + " con TFG < " + tt.tfg + ": máximo " + tt.max.toLocaleString("en-US") + " mg/día" + (tt.src ? " (" + tt.src + ")" : ""))); }')

# --- protocolo y textos
rep('KDIGO 2013 sugiere atorvastatina 20 mg: decisión del médico (POR PRECISAR).";', 'KDIGO 2013 sugiere atorvastatina 20 mg (criterio del médico).";')
rep(' Rosuvastatina con TFG &lt; 60: máximo 20 mg/día (ficha técnica UE); KDIGO 2013 sugiere máximo 10 mg; con TFG &lt; 30, iniciar 5 mg y máximo 10 mg/día (ficha técnica UE; POR PRECISAR cotejo).',
    ' Rosuvastatina con TFG &lt; 60: máximo 10 mg/día (KDIGO 2013); con TFG &lt; 30, iniciar 5 mg (ficha técnica UE).')
rep('const mg = est === "atorvastatina" ? (kdigo ? 20 : niv === "alta" ? 40 : 20) : rosuRenal ? 5 : (niv === "alta" ? 20 : 10);',
    'const mg = est === "atorvastatina" ? (kdigo ? 20 : niv === "alta" ? 40 : 20) : rosuRenal ? 5 : t60 ? 10 : (niv === "alta" ? 20 : 10);')
rep('guide += "• TFG < 60: rosuvastatina máximo 20 mg/día (ficha técnica UE); KDIGO 2013 sugiere máximo 10 mg; con TFG < 30, iniciar 5 mg y máximo 10 mg/día (ficha técnica UE; POR PRECISAR cotejo).\\n";',
    'guide += "• TFG < 60: rosuvastatina máximo 10 mg/día (KDIGO 2013); con TFG < 30, iniciar 5 mg (ficha técnica UE).\\n";')

# --- metas de glucosa del adulto mayor
rep('const base = { ayuno: null, pp: null, pendiente: false, nota: "Glucosas de ayuno y posprandial: individualizar (POR PRECISAR)." };',
    'const base = { ayuno: null, pp: null, pendiente: false, nota: "Glucosa posprandial: individualizar (POR PRECISAR)." };')
rep('grupo: "adulto mayor sano", a1cTxt', 'grupo: "adulto mayor sano", ayuno: "80–130 mg/dL", a1cTxt')
rep('grupo: "adulto mayor complejo / intermedio", a1cTxt', 'grupo: "adulto mayor complejo / intermedio", ayuno: "90–150 mg/dL", a1cTxt')
rep('grupo: "adulto mayor muy complejo / mala salud", a1cTxt', 'grupo: "adulto mayor muy complejo / mala salud", ayuno: "100–180 mg/dL", a1cTxt')
rep('(m.ayuno ? " · ayuno " + m.ayuno + " · posprandial " + m.pp : "")',
    '(m.ayuno ? " · ayuno " + m.ayuno : "") + (m.pp ? " · posprandial " + m.pp : "")')

# --- pruebas existentes
rep('["v1.6.1 Lípidos: rosuvastatina 40 mg con TFG 50 da ⛔ (tope 20) y 20 mg no;', '["v1.6.2 Lípidos: rosuvastatina 20 mg con TFG 50 da ⛔ (tope 10) y 10 mg no;')
rep('tt[1].tfg === 60 && tt[1].max === 20 &&', 'tt[1].tfg === 60 && tt[1].max === 10 &&')
rep('r40.some((x) => x.startsWith("⛔") && /TFG < 60: máximo 20 mg\\/día/.test(x)) && !r20.some((x) => x.startsWith("⛔")) &&',
    'r40.some((x) => x.startsWith("⛔") && /KDIGO 2013: máximo 10 mg con TFG < 60/.test(x)) && !w("rosuvastatina", 1, 50, 10).some((x) => x.startsWith("⛔")) &&')
rep('m.items[0].mgTab === 5 && /POR PRECISAR cotejo/.test(m.guide) &&',
    'm.items[0].mgTab === 5 && !/POR PRECISAR cotejo/.test(m.guide) && /rosuvastatina máximo 10 mg\/día \(KDIGO 2013\)/.test(m.guide) &&')
rep('TFG 45 deja rosuvastatina 20 mg sin ⛔;', 'TFG 45 con rosuvastatina baja a 10 mg sin ⛔;')
rep('/KDIGO 2013 sugiere atorvastatina 20 mg: decisión del médico \\(POR PRECISAR\\)/.test(a.guide)', '/KDIGO 2013 sugiere atorvastatina 20 mg \\(criterio del médico\\)/.test(a.guide)')
rep('c.items[0].key === "rosuvastatina" && c.items[0].mgTab === 20 &&', 'c.items[0].key === "rosuvastatina" && c.items[0].mgTab === 10 &&')
rep('["v1.6.1 Lípidos: renal conservador (rosuvastatina > 20 mg y TFG < 60 ⛔ ficha técnica UE; > 10 mg ⚠️ KDIGO; atorvastatina > 20 mg y TFG < 30 ⚠️) y diálisis',
    '["v1.6.2 Lípidos: renal KDIGO 2013 (rosuvastatina > 10 mg y TFG < 60 ⛔; atorvastatina > 20 mg y TFG < 30 ⛔) y diálisis')
rep('return r40.some((x) => x.startsWith("⛔") && /\\(ficha técnica UE\\)/.test(x)) && !r40.some((x) => x.startsWith("⚠️")) &&\n              !r20.some((x) => x.startsWith("⛔")) && r20.some((x) => x.startsWith("⚠️") && /KDIGO 2013 sugiere máximo 10 mg con TFG < 60/.test(x)) && r10.length === 0 &&',
    'return r40.some((x) => x.startsWith("⛔") && /KDIGO 2013: máximo 10 mg con TFG < 60/.test(x)) && !r40.some((x) => x.startsWith("⚠️")) &&\n              r20.some((x) => x.startsWith("⛔") && /KDIGO 2013: máximo 10 mg con TFG < 60/.test(x)) && r10.length === 0 &&')
rep('a40.some((x) => x.startsWith("⚠️") && /KDIGO 2013 sugiere 20 mg en ERC G3a–G5; ACC\\/AHA 2026 pide alta intensidad con ECV: decisión del médico/.test(x)) && !a40.some((x) => x.startsWith("⛔")) &&',
    'a40.some((x) => x.startsWith("⛔") && /KDIGO 2013: 20 mg en ERC con TFG < 30 \\(criterio del médico\\)/.test(x)) && !a40.some((x) => x.startsWith("⚠️")) &&')

# --- pruebas nuevas (antes de la prueba de tile en Crónicos)
nuevas = '''          ["v1.6.2 Renal estatinas: rosuvastatina 20 mg con TFG 50 ⛔ y 10 mg sin ⛔; atorvastatina 40 mg con TFG 25 ⛔ y 20 mg sin ⛔; protocolo con rosuvastatina y TFG 45 nunca pasa de 10 mg", () => {
            const w = (key, cant, tfg, mgTab) => validateReceta([{ key, cant, freq: 24, dias: 30, nota: "", mgTab }], { tfg });
            const r20 = w("rosuvastatina", 1, 50, 20), r10 = w("rosuvastatina", 1, 50, 10), a40 = w("atorvastatina", 1, 25, 40), a20 = w("atorvastatina", 1, 25, 20);
            const p = buildProtocolData("lipidos", { edad: 55, peso: 80, tfg: 45, redflags: 0, lipInt: "alta", lipEst: "rosuvastatina" });
            return r20.some((x) => x.startsWith("⛔") && /KDIGO 2013: máximo 10 mg con TFG < 60/.test(x)) && !r10.some((x) => x.startsWith("⛔")) &&
              a40.some((x) => x.startsWith("⛔") && /KDIGO 2013: 20 mg en ERC con TFG < 30 \\(criterio del médico\\)/.test(x)) && !a20.some((x) => x.startsWith("⛔")) &&
              p.items[0].key === "rosuvastatina" && p.items[0].mgTab === 10 && validateReceta(p.items, { tfg: 45 }).length === 0;
          }],
          ["v1.6.2 DM2 adulto mayor: metas de ayuno ADA 2026 Tabla 13.1 (sano 80–130, complejo 90–150, muy complejo 100–180) sin POR PRECISAR en la glucosa de ayuno", () => {
            const s = dm2Meta(70, "sano"), c = dm2Meta(70, "complejo"), m = dm2Meta(80, "muy_complejo");
            return s.ayuno === "80–130 mg/dL" && c.ayuno === "90–150 mg/dL" && m.ayuno === "100–180 mg/dL" && [s, c, m].every((x) => !/ayuno/i.test(x.nota)) && dm2Meta(70, "").ayuno === null;
          }],
'''
rep('          ["v1.6.1 Lípidos: tile en Crónicos, panel #calc-lipidos,', nuevas + '          ["v1.6.1 Lípidos: tile en Crónicos, panel #calc-lipidos,')

p.write_text(h, encoding="utf-8", newline="\n")

# --- sw.js
s = root / "apps" / "mg" / "sw.js"
t = s.read_text(encoding="utf-8")
assert t.count("v1.6.1") == 2
s.write_text(t.replace("v1.6.1", "v1.6.2"), encoding="utf-8", newline="\n")

# --- documento de propuesta
d = root / "docs" / "PROPUESTA-MG-v1.6.1-ACC2026.md"
dt = d.read_text(encoding="utf-8")
old = "decisión renal conservadora por defecto pendiente de confirmar.**"
assert dt.count(old) == 1
dt = dt.replace(old, "regla renal (KDIGO 2013) confirmada por el médico el 5 dic 2026: rosuvastatina máximo 10 mg con TFG < 60 y atorvastatina máximo 20 mg con TFG < 30, ambas como ⛔ (MG v1.6.2). Metas de ayuno del adulto mayor (ADA 2026, Tabla 13.1) también confirmadas.**")

old2 = "- **Pendiente del médico (5 dic 2026):** la regla renal quedó en su versión conservadora, por confirmar: avisos ⚠️ (KDIGO 2013) y ⛔ solo por ficha técnica UE; en diálisis no se agrega la estatina de forma automática."
assert dt.count(old2) == 1
dt = dt.replace(old2, "- **Confirmado por el médico (5 dic 2026):** regla renal KDIGO 2013 como bloqueo ⛔ (rosuvastatina > 10 mg con TFG < 60; atorvastatina > 20 mg con TFG < 30); en diálisis no se inicia estatina. Implementado en MG v1.6.2.")
d.write_text(dt, encoding="utf-8", newline="\n")
print("OK")
