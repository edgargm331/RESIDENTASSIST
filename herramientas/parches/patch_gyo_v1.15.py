# GyO Assist v1.14 -> v1.15: DECISIONES-MEDICO fila 68 (AINE desde la semana 20 / contraindicado tras la 30; ectópico MTX con masa < 3.5 cm;
# SGB con cultivo + siempre; HTA grave ACOG CO 767 2019; sepsis bolo 1-2 L con reevaluación) y fila 72 (guía y año en cada protocolo;
# claves GPC no confirmadas -> POR PRECISAR). 61 -> 65 pruebas. Claves nuevas de localStorage: ninguna.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import rd, wr, rep, eol, bump, ROOT
H = os.path.join(ROOT, "apps", "gyo", "index.html"); W = os.path.join(ROOT, "apps", "gyo", "sw.js")
s = rd(H); CR = "\r\n" in s; s = s.replace("\r\n", "\n")
NL = "\\n"  # salto de línea literal dentro de cadenas JS

# --- fila 68: AINE
s = rep(s, "tiene riesgo de cierre prematuro del conducto arterioso y oligohidramnios.\");",
        "tiene riesgo de cierre prematuro del conducto arterioso y oligohidramnios. Contraindicado después de la semana 30 (FDA 2020).\");\n"
        "          if (d.aine && isEmb && sdg >= 20 && sdg < 30) warns.push(\"⚠️ AINE desde la semana 20: \" + d.gen + \" puede causar oligohidramnios y disfunción renal fetal (FDA 2020); usar el menor tiempo posible. Contraindicado después de la semana 30.\");")
s = rep(s, "AINEs en 3er trimestre (&ge;30–32 SDG)", "AINEs (aviso desde la semana 20; contraindicados después de la 30)")
s = rep(s, "evita AINEs &ge;30 SDG", "avisa de AINEs desde la semana 20 y los evita &ge;30 SDG")
# --- ectópico: masa < 3.5 cm (ACOG PB 193, 2018)
s = rep(s, "(Number.isFinite(cm) && cm > 4)", "(Number.isFinite(cm) && cm >= 3.5)")
s = rep(s, "(β-hCG &gt;5,000, masa &gt;4 cm o latido fetal)", "(β-hCG &gt;5,000, masa &ge;3.5 cm o latido fetal; ACOG PB 193, 2018)")
s = rep(s, "ACOG PB 193: Metotrexato 50 mg/m² IM dosis única si estable, sin rotura, idealmente β-hCG &le;5,000, masa &lt;3.5–4 cm",
        "ACOG PB 193 (2018): Metotrexato 50 mg/m² IM dosis única si estable, sin rotura, idealmente β-hCG &le;5,000, masa &lt;3.5 cm")
# --- SGB: cultivo positivo -> profilaxis siempre
s = rep(s, "• Profilaxis SGB (RPM ≥18 h o cultivo +): Penicilina G",
        "• Profilaxis SGB intraparto (ACOG CO 797, 2020): SIEMPRE con cultivo SGB + (no depende de las horas de RPM); con cultivo desconocido, si RPM ≥18 h. Penicilina G")
s = rep(s, "<strong>profilaxis SGB</strong> si &ge;18 h de evolución (\" + hrs + \" h).",
        "<strong>profilaxis SGB intraparto</strong>: siempre si el cultivo SGB es positivo (ACOG CO 797, 2020); con cultivo desconocido, si &ge;18 h de evolución (\" + hrs + \" h).")
s = rep(s, "profilaxis SGB si &ge;18 h de RPM.", "profilaxis SGB intraparto siempre si el cultivo es positivo (ACOG CO 797, 2020); con cultivo desconocido, si &ge;18 h de RPM.")
# --- HTA grave: ACOG CO 767 (2019)
s = rep(s, "  - Hidralazina 5 mg IV bolo (repetir 5–10 mg c/20 min; máx. 30 mg) O" + NL + "  - Labetalol 20 mg IV → 40 mg → 80 mg c/10–20 min.",
        "  - Hidralazina 5–10 mg IV c/20 min; si no responde tras 20 mg, cambiar de fármaco (ACOG CO 767, 2019) O" + NL + "  - Labetalol 20 mg IV → 40 mg → 80 mg c/10 min; máx. acumulado 300 mg (ACOG CO 767, 2019).")
s = rep(s, "Hidralazina 5 mg IV o Labetalol IV; meta 140–150/90–100)",
        "Hidralazina 5–10 mg IV c/20 min, si no responde tras 20 mg cambiar de fármaco, o Labetalol 20 → 40 → 80 mg IV c/10 min, máx. acumulado 300 mg; ACOG CO 767, 2019; meta 140–150/90–100)")
# --- sepsis: bolo 1–2 L con reevaluación
s = rep(s, "cristaloides 30 mL/kg si hipotensión/lactato &ge;4 y vigilancia fetal.",
        "bolo inicial de cristaloide 1–2 L con reevaluación (no 30 mL/kg fijo; SMFM Consult 47, 2019) y vigilancia fetal.")
# --- fila 72: claves GPC no confirmadas
s = rep(s, "IADPSG / ADA / GPC IMSS-320-10 (", "IADPSG / ADA / GPC IMSS-320-10 (clave y año POR PRECISAR) (")
s = rep(s, "ACOG PB 222; GPC IMSS-020-08 / Código Mater:", "ACOG PB 222 (2020); GPC IMSS-020-08 (clave y año POR PRECISAR) / Código Mater:")
s = rep(s, "ACOG PB 234 &amp; GPC IMSS-063-08:", "ACOG PB 234 (2021) &amp; GPC IMSS-063-08 (clave y año POR PRECISAR):")
s = rep(s, "ACOG PB 217 (RPM):", "ACOG PB 217 (RPM, 2020):")
# --- fila 72: fuente con guía y año en cada protocolo (envoltura; el texto base no cambia)
s = rep(s, "      function buildProtocolData(proto, c) {\n", '''      const PROTO_FUENTES = {
        pree: "ACOG PB 222 (2020); ACOG CO 767 (2019); GPC IMSS-020-08 (clave y año POR PRECISAR).",
        hpp: "OMS (2012, actualización 2023); FIGO (2022); WOMAN Trial (2017).",
        app: "ACOG PB 234 (2021); GPC IMSS-063-08 (clave y año POR PRECISAR).",
        rpm: "ACOG PB 217 (2020); ACOG CO 797 (2020, SGB); ACOG CO 712 (2017, infección intraamniótica).",
        ivu: "IDSA (2019, bacteriuria asintomática); ACOG CO 717 (2017, nitrofurantoína); GPC IMSS (clave y año POR PRECISAR).",
        vv: "CDC (2021, guía de tratamiento de ITS).",
        cesarea: "ACOG PB 199 (2018, antibióticos profilácticos en el parto y la cesárea).",
        puerperio: "ACOG CO 736 (2018, atención posparto); FDA (2017, codeína y tramadol en lactancia)."
      };
      function buildProtocolData(proto, c) {
        const d = buildProtocolDataBase(proto, c), f = PROTO_FUENTES[proto] || PROTO_FUENTES.puerperio;
        if (d && d.guide && !d.guide.includes("\\nFuente:")) d.guide += "\\nFuente: " + f;
        return d;
      }

      function buildProtocolDataBase(proto, c) {
''')

# --- pruebas
a = "        const tests = [\n"
s = rep(s, a, a + '''          ["v1.15 AINE: aviso desde la semana 20, bloqueo ⛔ desde la 30, sin aviso antes de la 20", () => { const w = (n) => validateReceta([{ key: "ibuprofeno", cant: 1, freq: 8, dias: 3 }], { estado: "emb", sdg: n }); return w(24).some((x) => x.includes("desde la semana 20")) && !w(24).some((x) => x.startsWith("⛔")) && w(32).some((x) => x.startsWith("⛔") && x.includes("3ER TRIMESTRE") && x.includes("semana 30")) && !w(16).some((x) => x.includes("semana 20")); }],
          ["v1.15 Ectópico: masa < 3.5 cm candidata a MTX; ≥ 3.5 cm prefiere cirugía (ACOG PB 193, 2018)", () => { const h = $("ec-hcg"), m = $("ec-cm"), ph = h.value, pm = m.value; h.value = "2000"; m.value = "3.0"; calcEctop(); const a1 = $("ect-badge").textContent; m.value = "3.6"; calcEctop(); const a2 = $("ect-badge").textContent, t2 = $("ect-res").textContent; h.value = ph; m.value = pm; calcEctop(); return a1 === "Candidata MTX" && a2 === "Preferir Qx" && t2.includes("3.5 cm"); }],
          ["v1.15 HTA grave (ACOG CO 767, 2019): labetalol 20→40→80 c/10 min máx. 300 mg; hidralazina 5–10 mg c/20 min y cambiar tras 20 mg; SGB + siempre; sepsis 1–2 L sin 30 mL/kg fijo", () => { const g = buildProtocolData("pree", { estado: "emb", sdg: 34, tfg: 100 }).guide, r = buildProtocolData("rpm", { estado: "emb", sdg: 34 }).guide; const ids = document.querySelectorAll(".sep-in"); const prev = Array.from(ids).map((e) => e.checked); ids.forEach((e, i) => { e.checked = i < 2; }); calcSepsis(); const st = $("sep-res").textContent; ids.forEach((e, i) => { e.checked = prev[i]; }); calcSepsis(); return g.includes("máx. acumulado 300 mg") && g.includes("c/10 min") && g.includes("5–10 mg IV c/20 min") && g.includes("tras 20 mg") && r.includes("SIEMPRE con cultivo SGB +") && st.includes("1–2 L") && !/30 mL\/kg si/.test(st) && !g.includes("máx. 30 mg"); }],
          ["v1.15 Cada protocolo cita guía y año; claves GPC sin confirmar dicen POR PRECISAR", () => ["pree", "hpp", "app", "rpm", "ivu", "vv", "cesarea", "puerperio"].every((p) => { const g = buildProtocolData(p, { estado: "emb", sdg: 30, tfg: 100, peso: 70, rh: "pos", vvTipo: "candida" }).guide; const m = /\\nFuente: (.*)$/.exec(g); return !!m && /\\b(19|20)\\d\\d\\b/.test(m[1]); }) && PROTO_FUENTES.pree.includes("POR PRECISAR") && PROTO_FUENTES.app.includes("POR PRECISAR")],
''')
s = bump(s, [
 ('GyO Assist v1.14 · Tema "Base44"', 'GyO Assist v1.15 · Tema "Base44"'), ('<span class="spec-pill">GyO · v1.14</span>', '<span class="spec-pill">GyO · v1.15</span>'),
 ("<strong>GyO Assist v1.14</strong>", "<strong>GyO Assist v1.15</strong>"), ("Ajustes · GyO Assist v1.14", "Ajustes · GyO Assist v1.15"),
 ('version: "1.14", prefix: "ra_v1_"', 'version: "1.15", prefix: "ra_v1_"'),
 ("Autodiagnóstico determinístico (61 pruebas)", "Autodiagnóstico determinístico (65 pruebas)"), ("Ejecutar pruebas (61)", "Ejecutar pruebas (65)"),
 ("// 61 Pruebas Determinísticas Obstétricas", "// 65 Pruebas Determinísticas Obstétricas"), ("& 61 PRUEBAS", "& 65 PRUEBAS")])
wr(H, s.replace("\n", "\r\n") if CR else s)
w = rd(W)
w = bump(w, [("GyO Assist v1.14 (Núcleo", "GyO Assist v1.15 (Núcleo"), ('const CACHE_NAME = "gyo-assist-v1.14";', 'const CACHE_NAME = "gyo-assist-v1.15";')])
wr(W, w)
print("ok gyo v1.15 (65 pruebas)")
