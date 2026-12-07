# Geri Assist v1.10 -> v1.11: sin TFG capturada no se usa valor supuesto (auditoría Fase 4, A9 y A10).
# DECISIONES-MEDICO filas 58 y 59 (6 dic 2026). A9: el campo TFG de la receta va vacío; los candados renales avisan
# «candado renal no evaluado: capture la TFG» y la receta no imprime «TFG:». A10: ortogeriatría sin TFG no propone
# dosis de enoxaparina. Sin cambios de dosis ni cortes (TFG <30 sigue en 20 mg). Sin claves nuevas ni renombradas;
# una TFG ya guardada en las fichas se respeta. 55 -> 56 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol, bump
H = os.path.join(ROOT, "apps", "geri", "index.html"); W = os.path.join(ROOT, "apps", "geri", "sw.js")
s = rd(H)


def R(a, b, n=1):
    global s
    s = rep(s, eol(s, a), eol(s, b), n)


# --- HTML: campos vacíos con aviso ---
R('<small id="rx-px-summary">TFG: 65 mL/min · Fragilidad', '<small id="rx-px-summary">TFG: sin capturar · Fragilidad')
R('id="rx-px-tfg" min="5" max="140" value="65" />', 'id="rx-px-tfg" min="5" max="140" placeholder="Capture la TFG" />')
R('id="orto-tfg" class="ag-orto" min="5" max="140" value="55" />', 'id="orto-tfg" class="ag-orto" min="5" max="140" placeholder="Capture la TFG" />')
R('id="orto-tvp-val" style="font-size:16px;">Enoxaparina 40mg</div><div class="metric-sub" id="orto-tvp-sub">Ajustada a TFG</div>',
  'id="orto-tvp-val" style="font-size:16px;">Capture la TFG</div><div class="metric-sub" id="orto-tvp-sub">Capture la TFG para calcular la dosis</div>')
R('id="px-in-tfg" min="5" max="140" value="60" />', 'id="px-in-tfg" min="5" max="140" placeholder="Capture la TFG" />')

# --- Ayudantes puros (junto a numVal) ---
R('''    function numVal(id, defVal) {''',
'''    /* v1.11: TFG sin valor supuesto. Solo cuenta una TFG capturada (>0); si no, null. */
    function raTfgOk(v) { const n = Number(v); return Number.isFinite(n) && n > 0 ? n : null; }
    function raTfgLinea(v) { const n = raTfgOk(v); return n === null ? "" : " | TFG: " + n + " mL/min"; }
    function raTfgTxt(v) { const n = raTfgOk(v); return n === null ? "sin capturar" : String(n); }

    function numVal(id, defVal) {''')

# --- A10: ortogeriatría ---
R('''        const g = Number(tfg) || 55;''', '''        const g = raTfgOk(tfg);''')
R('''        let tvp = "Enoxaparina 40 mg SC c/24h";
        let tvpSub = "TFG >=30 mL/min (suspender 12h antes de Qx)";
        if (g < 30) {''',
'''        let tvp = "Enoxaparina 40 mg SC c/24h";
        let tvpSub = "TFG >=30 mL/min (suspender 12h antes de Qx)";
        if (g === null) {
          tvp = "Capture la TFG para calcular la dosis de enoxaparina";
          tvpSub = "Capture la TFG para calcular la dosis";
        } else if (g < 30) {''')
R('numVal("orto-tfg", 55),', 'numVal("orto-tfg", null),')

# --- A9: candados renales ---
R('''        const tfg = Number(px.tfg) || 65;''', '''        const tfg = raTfgOk(px.tfg);''')
R('''          if (d.tfgBlock && tfg < d.tfgBlock) {''',
'''          if ((d.tfgBlock || d.tfgCaution) && tfg === null) {
            it._warn.push("candado renal no evaluado: capture la TFG.");
          } else if (d.tfgBlock && tfg < d.tfgBlock) {''')
R('tfg: numVal("rx-px-tfg", 65),', 'tfg: numVal("rx-px-tfg", null),')
R('$("rx-px-summary").textContent = "TFG: " + px.tfg + " mL/min · Fragilidad',
  '$("rx-px-summary").textContent = "TFG: " + (raTfgOk(px.tfg) === null ? "sin capturar" : px.tfg + " mL/min") + " · Fragilidad')
R('''" kg | TFG: " + px.tfg + " mL/min",''', '''" kg" + raTfgLinea(px.tfg),''')

# --- Fichas: sin 60 supuesto; una TFG guardada se respeta ---
R('''" | TFG basal: " + px.tfg + " mL/min" + (px.parkinson''', '''(raTfgOk(px.tfg) === null ? "" : " | TFG basal: " + px.tfg + " mL/min") + (px.parkinson''')
R('''"TFG " + px.tfg + " · CFS "''', '''"TFG " + raTfgTxt(px.tfg) + " · CFS "''')
R('''") · TFG " + p.tfg + "</span>"''', '''") · TFG " + raTfgTxt(p.tfg) + "</span>"''')
R('''"   TFG: " + p.tfg + " mL/min | CFS: "''', '''"   TFG: " + (raTfgOk(p.tfg) === null ? "sin capturar" : p.tfg + " mL/min") + " | CFS: "''')
R('$("px-in-tfg").value = act.tfg || 60;', '$("px-in-tfg").value = act.tfg || "";')
R('$("px-in-tfg").value = 60;', '$("px-in-tfg").value = "";')
R('tfg: numVal("px-in-tfg", 60),', 'tfg: numVal("px-in-tfg", null),')
R('$("orto-tfg").value = px.tfg;', '$("orto-tfg").value = raTfgOk(px.tfg) === null ? "" : px.tfg;')
R('$("rx-px-tfg").value = px.tfg;', '$("rx-px-tfg").value = raTfgOk(px.tfg) === null ? "" : px.tfg;')

# --- Prueba nueva ---
ancho = '''(gold === "#d6a540" || gold === "#b7862c");
        }]
      ];'''
R(ancho, '''(gold === "#d6a540" || gold === "#b7862c");
        }],
        ["56. v1.11: sin TFG capturada no hay candado renal verde («candado renal no evaluado»), la receta no imprime «TFG:» y ortogeriatría no propone 40 mg; con TFG 25 sigue 20 mg", () => {
          const px0 = { tfg: null, peso: 65, parkinson: false, fragil: false };
          const its = ["metformina", "gabapentina", "ibuprofeno", "alendronato", "memantina"].map((k) => ({ key: k }));
          const r0 = GERI.evalRxSafety(its, px0);
          const ren = r0.alerts.filter((a) => a.msg.includes("candado renal no evaluado: capture la TFG"));
          const r1 = GERI.evalRxSafety([{ key: "metformina" }, { key: "ibuprofeno" }], { tfg: 25, peso: 65, parkinson: false, fragil: false });
          const r2 = GERI.evalRxSafety([{ key: "metformina" }], { tfg: "", peso: 65, parkinson: false, fragil: false });
          const o0 = GERI.calcOrtoCadera(20, null, "Intertrocantérica", "Ninguna", true, false);
          const o1 = GERI.calcOrtoCadera(20, "", "Intertrocantérica", "Ninguna", true, false);
          const o2 = GERI.calcOrtoCadera(20, 25, "Intertrocantérica", "Ninguna", true, false);
          const o3 = GERI.calcOrtoCadera(20, 60, "Intertrocantérica", "Ninguna", true, false);
          return ren.length === 5 && ren.every((a) => a.lvl === "warn") && r0.blockedCount === 0 &&
            r1.blockedCount === 2 && r2.alerts.some((a) => a.msg.includes("no evaluado")) &&
            raTfgLinea(null) === "" && raTfgLinea("") === "" && raTfgLinea(0) === "" && raTfgLinea(45) === " | TFG: 45 mL/min" &&
            !/40 mg/.test(o0.tvp + o0.tvpSub + o0.notes.join(" ")) && o0.tvp.includes("Capture la TFG") && !/40 mg/.test(o1.tvp) &&
            o2.tvp.includes("20 mg") && o3.tvp.includes("40 mg");
        }]
      ];''')

# --- Versión y contadores ---
s = bump(s, [
    ("Geri Assist v1.10 · Arquitectura Base44 (Resident Assist)", "Geri Assist v1.11 · Arquitectura Base44 (Resident Assist)"),
    ('<span class="pill-pre">GERI · </span>v1.10</span>', '<span class="pill-pre">GERI · </span>v1.11</span>'),
    ("Geri Assist v1.10 · Resident Assist (residentassist.app)", "Geri Assist v1.11 · Resident Assist (residentassist.app)"),
    ('const RA_APP_VERSION = "1.10";', 'const RA_APP_VERSION = "1.11";'),
    (eol(s, 'app: "geri-assist",\n        version: "1.10",'), eol(s, 'app: "geri-assist",\n        version: "1.11",')),
    ("Autodiagnóstico Clínico Determinístico (55 pruebas)", "Autodiagnóstico Clínico Determinístico (56 pruebas)"),
    ("Ejecutar 55 pruebas determinísticas", "Ejecutar 56 pruebas determinísticas"),
    ("// 14. SUITE DE 55 PRUEBAS DETERMINÍSTICAS OFFLINE", "// 14. SUITE DE 56 PRUEBAS DETERMINÍSTICAS OFFLINE"),
])
wr(H, s)
w = rd(W)
w = rep(w, "Geri Assist v1.10", "Geri Assist v1.11")
w = rep(w, 'const CACHE_NAME = "geri-assist-v1.10";', 'const CACHE_NAME = "geri-assist-v1.11";')
wr(W, w)
print("ok geri v1.11 (56 pruebas)")
