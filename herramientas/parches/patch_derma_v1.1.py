#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Derma Assist v1.1: mometasona 0.1 % en dermatitis moderada (>= 2 anos) y tope de adrenalina IM 0.3 mg en < 12 anos confirmado.
Decisiones del medico (5 dic 2026). Solo toca apps/derma/index.html y apps/derma/sw.js. Cada rep() afirma su conteo."""
import pathlib, sys
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
PI = root / "apps" / "derma" / "index.html"
PS = root / "apps" / "derma" / "sw.js"
H = PI.read_text(encoding="utf-8")
S = PS.read_text(encoding="utf-8")


def rep(old, new, n=1):
    global H
    c = H.count(old)
    assert c == n, f"index.html: se esperaban {n} y hay {c}: {old[:90]!r}"
    H = H.replace(old, new)


# --- version y contador ---
rep("Derma Assist v1.0 · Tema", "Derma Assist v1.1 · Tema")
rep('<span class="spec-pill">v1.0</span>', '<span class="spec-pill">v1.1</span>')
rep("<strong>Derma Assist v1.0</strong>", "<strong>Derma Assist v1.1</strong>")
rep("Ajustes · Derma Assist v1.0", "Ajustes · Derma Assist v1.1")
rep('specialty: "dermatologia", version: "1.0"', 'specialty: "dermatologia", version: "1.1"')
rep("Autodiagnóstico determinístico (75 pruebas)", "Autodiagnóstico determinístico (77 pruebas)")
rep("Ejecutar pruebas (75)", "Ejecutar pruebas (77)")
rep("& 75 PRUEBAS", "& 77 PRUEBAS")
rep("// 75 Pruebas Determinísticas Reales", "// 77 Pruebas Determinísticas Reales")
assert S.count("Derma Assist v1.0") == 1 and S.count('"derma-assist-v1.0"') == 1
S = S.replace("Derma Assist v1.0", "Derma Assist v1.1").replace('"derma-assist-v1.0"', '"derma-assist-v1.1"')

# --- mometasona (potencia media) ---
rep('<p class="cfg-help">4 potencias: baja, media (POR PRECISAR), alta y muy alta.', '<p class="cfg-help">4 potencias: baja, media (mometasona 0.1 %, desde los 2 años), alta y muy alta.')
rep("// Potencia: 1 baja, 2 media (POR PRECISAR: sin fármaco puro en el catálogo), 3 alta, 4 muy alta", "// Potencia: 1 baja, 2 media (mometasona furoato 0.1 %, solo ≥ 2 años), 3 alta, 4 muy alta")
rep('const CT_FARMACO = { 1: "hidrocortisona_topica", 3:', 'const CT_FARMACO = { 1: "hidrocortisona_topica", 2: "mometasona", 3:')
rep("betametasona_topica: 3, mometasona_topica: 3, clobetasol: 4 };", "betametasona_topica: 3, mometasona: 2, clobetasol: 4 };")
rep("// < 12 años: moderada = baja (media: POR PRECISAR). < 1 año: tope en baja.", "// Moderada = mometasona (media) desde los 2 años; < 2 años: baja (criterio del médico, 5 dic 2026). < 1 año: tope en baja.")
rep("// La potencia media no tiene fármaco puro en el catálogo del Recetario: se propone el grupo bajo y decide el médico.\n", "// Mometasona (catId «mometasona») c/24 h; 2–11 años: cara y pliegues máx. 5–7 días.\n")
rep('        if (pot === 2) { pot = 1; notas.push("Gravedad moderada = potencia media, que no tiene fármaco puro en el catálogo del Recetario; se propone baja (potencia media: POR PRECISAR (decisión del médico))."); }',
    '        if (pot === 2 && Number.isFinite(edad) && edad < 2) { pot = 1; notas.push("Gravedad moderada en menor de 2 años: no se usa mometasona; se queda en potencia baja (GPC IMSS-706-14 (2014); criterio del médico, 5 dic 2026)."); }\n'
    '        else if (pot === 2) notas.push("Gravedad moderada = potencia media: mometasona furoato 0.1 % crema c/24 h, solo desde los 2 años (GPC IMSS-706-14 (2014); criterio del médico, 5 dic 2026)." + (ped ? " De 2 a 11 años, cara y pliegues: máx. 5–7 días." : ""));')
rep('"mometasona_topica", "clobetasol", "tacrolimus_topico"', '"mometasona", "clobetasol", "tacrolimus_topico"')
rep('mometasona_topica: { gen: "Furoato de mometasona (tópico)", pres: "crema 0.1 %", uni: "aplicación", via: "tópica", tipo: "top", pot: 3, maxTxt: "capa fina; duración limitada (POR PRECISAR)", surtirUni: "tubo" },',
    'mometasona: { gen: "Furoato de mometasona (tópico)", pres: "crema 0.1 %", uni: "aplicación", via: "tópica", tipo: "top", pot: 2, minEdad: 2, maxTxt: "capa fina c/24 h; solo en ≥ 2 años; 2–11 años en cara y pliegues máx. 5–7 días", surtirUni: "tubo" },')
rep("(leve baja, moderada media, grave alta; < 12 años: moderada baja; < 1 año: tope en baja;", "(leve baja, moderada media = mometasona furoato 0.1 % c/24 h solo desde los 2 años, criterio del médico, 5 dic 2026, grave alta; < 2 años: moderada baja; < 1 año: tope en baja;")
rep("potencias en 4 grupos (la potencia media no tiene fármaco puro en el catálogo del Recetario: POR PRECISAR).", "potencias en 4 grupos (media: mometasona furoato 0.1 %, catálogo del Recetario).")

# --- adrenalina ---
rep("tope pediátrico 0.3 mg pendiente de confirmar por el médico; Urg usa 0.5;", "tope pediátrico 0.3 mg (WAO 2020; criterio del médico, 5 dic 2026);")
rep('const URT_ADR_NOTA = "Tope pediátrico 0.3 mg pendiente de confirmar por el médico; Urg usa 0.5.";', 'const URT_ADR_NOTA = "Tope pediátrico 0.3 mg (WAO 2020; criterio del médico, 5 dic 2026).";')

# --- pruebas existentes ---
rep('/pendiente de confirmar por el médico; Urg usa 0\\.5/.test(URT_ADR_NOTA)', '/WAO 2020; criterio del médico, 5 dic 2026/.test(URT_ADR_NOTA)')
rep("moderada media (sin fármaco puro: se propone baja), grave alta; < 12 años moderada baja; < 1 año tope baja", "moderada media (mometasona), grave alta; < 2 años moderada baja; < 1 año tope baja")
rep('m.want === 2 && m.pot === 1 && m.notas.some((x) => x.indexOf("potencia media: POR PRECISAR (decisión del médico)") !== -1) && mp.pot === 1 && mp.notas.length >= 1 &&',
    'm.want === 2 && m.pot === 2 && m.notas.some((x) => x.indexOf("criterio del médico, 5 dic 2026") !== -1) && mp.pot === 2 && mp.notas.length >= 1 &&')

# --- pruebas nuevas (76 y 77) ---
NEW = """          ["Dermatitis moderada: adulto mometasona c/24 h; 1 año baja; 5 años mometasona con aviso de cara y pliegues (GPC IMSS-706-14; criterio del médico)", () => {
            const cx = (edad) => ({ edad, peso: 20, tfg: 90, ct: { zona: "tronco_ext", sev: "moderada", regs: ["tronco_ant"] } });
            const a = buildProtocolData("ctop", cx(35)), n1 = buildProtocolData("ctop", cx(1)), n5 = buildProtocolData("ctop", cx(5));
            const dA = ctDecide("tronco_ext", "moderada", 35), d5 = ctDecide("tronco_ext", "moderada", 5);
            return dA.pot === 2 && CT_FARMACO[2] === "mometasona" && a.items[0].key === "mometasona" && a.items[0].freq === 24 && !dA.notas.some((x) => x.indexOf("5–7 días") !== -1) &&
              ctDecide("tronco_ext", "moderada", 1).pot === 1 && n1.items[0].key === "hidrocortisona_topica" && d5.pot === 2 && n5.items[0].key === "mometasona" && n5.items[0].freq === 24 &&
              d5.notas.some((x) => x.indexOf("cara y pliegues: máx. 5–7 días") !== -1) && ctDecide("tronco_ext", "moderada", 14).pot === 2 && ctDecide("cara_pliegues", "moderada", 35).pot === 1 &&
              DERMA_CAT_IDS.indexOf("mometasona") !== -1 && validateReceta([{ key: "mometasona", cant: 1, freq: 24, dias: 7 }], { edad: 1 }).some((x) => x.indexOf("EDAD") !== -1);
          }],
          ["Adrenalina IM: tope 0.3 mg en < 12 años confirmado, sin textos «pendiente» ni «Urg usa»", () =>
            !/pendiente|Urg usa/i.test(URT_ADR_NOTA) && /WAO 2020; criterio del médico, 5 dic 2026/.test(URT_ADR_NOTA) && !/pendiente|Urg usa/i.test(DERMA_TOPICS.urt.fuente) && /criterio del médico, 5 dic 2026/.test(DERMA_TOPICS.urt.fuente) && epinefrinaDosis(40, 8).tope === 0.3],
"""
rep('          ["Corticoide a surtir: tubos = ceil', NEW + '          ["Corticoide a surtir: tubos = ceil')

PI.write_text(H, encoding="utf-8")
PS.write_text(S, encoding="utf-8")
print("OK")
