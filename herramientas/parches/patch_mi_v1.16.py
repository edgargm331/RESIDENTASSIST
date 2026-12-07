# MI Assist v1.15 -> v1.16: DECISIONES-MEDICO filas 73 (TEP sPESI 0 con VD + troponina = intermedio-alto) y 74 (gluconato de calcio 10 % 30 mL IV en 10 min, solo con cambios en el ECG).
# Sin cambios de claves de localStorage. 68 -> 69 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import rd, wr, rep, eol, ROOT
H = os.path.join(ROOT, "apps", "mi", "index.html"); W = os.path.join(ROOT, "apps", "mi", "sw.js")
s = rd(H)
def R(a, b, n=1):
    global s
    s = rep(s, eol(s, a), eol(s, b), n)

# versión visible y config
R('MI Assist v1.15 · Tema "Base44"', 'MI Assist v1.16 · Tema "Base44"')
R('<span class="spec-pill">MI · v1.15</span>', '<span class="spec-pill">MI · v1.16</span>')
R("<strong>MI Assist v1.15</strong>", "<strong>MI Assist v1.16</strong>")
R("Ajustes · MI Assist v1.15", "Ajustes · MI Assist v1.16")
R('version: "1.15"', 'version: "1.16"')
R("Autodiagnóstico determinístico (68 pruebas)", "Autodiagnóstico determinístico (69 pruebas)")
R("Ejecutar pruebas (68)", "Ejecutar pruebas (69)")
R("& 68 PRUEBAS", "& 69 PRUEBAS")
R("// 68 Pruebas Determinísticas", "// 69 Pruebas Determinísticas")

# fila 73: TEP
R('''        if (sp >= 1 && vd && trop) return "intermedio-alto";
        if (sp >= 1 || vd || trop) return "intermedio-bajo";
        return "bajo";
      }
''', '''        if (vd && trop) return "intermedio-alto"; /* v1.16 (fila 73): también con sPESI 0 (ESC 2019, nota tabla 8; PEITHO) */
        if (sp >= 1 || vd || trop) return "intermedio-bajo";
        return "bajo";
      }
      /* v1.16 (fila 73): aclaración visible cuando sPESI 0 con VD + troponina (pura). */
      function tepNota(sp, choque, vd, trop) {
        return (!choque && sp === 0 && vd && trop) ? "sPESI 0 con VD + troponina: manejo como intermedio-alto (ESC 2019, nota tabla 8; PEITHO)." : "";
      }
''')
R('''"<strong>TEP — " + cat + " (sPESI " + sp + " · ESC 2019)</strong><br>" + (ch ?''',
  '''"<strong>TEP — " + cat + " (sPESI " + sp + " · ESC 2019)</strong><br>" + (tepNota(sp, ch, vd, trop) ? "<em>" + tepNota(sp, ch, vd, trop) + "</em><br>" : "") + (ch ?''')
R("intermedio-alto = sPESI &ge;1 con VD y troponina (monitorización + HBPM/HNF)",
  "intermedio-alto = VD y troponina, también con sPESI 0 (ESC 2019, nota tabla 8; PEITHO; monitorización + HBPM/HNF)")
R('tepClase(0, false, true, true) === "intermedio-bajo"', 'tepClase(0, false, true, true) === "intermedio-alto" && tepNota(0, false, true, true).indexOf("manejo como intermedio-alto") > -1 && tepNota(1, false, true, true) === "" && tepClase(0, false, true, false) === "intermedio-bajo"')

# fila 74: gluconato de calcio
R('''      function calcElec() {''', '''      /* v1.16 (fila 74): gluconato de calcio en hiperkalemia solo con cambios en el ECG; 10 % 30 mL IV en 10 min (UKKA 2023, act. jul 2026) (pura). */
      function hiperKCalcio(ecg) {
        return ecg
          ? "1) <strong>Gluconato de calcio 10 % 30 mL IV en 10 minutos</strong>, solo con cambios en el ECG (UK Kidney Association 2023, act. jul 2026); con digoxina, más lento (velocidad POR PRECISAR); estabiliza membrana; "
          : "1) Sin cambios en el ECG: no se indica calcio (se indican las demás medidas); ";
      }
      function calcElec() {''')
R('''" + k + "):</strong> 1) <strong>Gluconato de calcio 10 % 30 mL IV</strong> (UK Kidney Association 2023; velocidad POR PRECISAR; estabiliza membrana); 2) Insulina''',
  '''" + k + "):</strong> " + hiperKCalcio(ecg) + "2) Insulina''')
R("Estabilización de membrana (si cambios ECG o K⁺ ≥6.5): Gluconato de calcio 10 % 30 mL IV (UK Kidney Association 2023; velocidad de infusión POR PRECISAR); repetir en 5 min si persisten los cambios en el ECG.",
  "Estabilización de membrana (solo con cambios en el ECG; con K⁺ ≥6.5 sin cambios en el ECG no se indica calcio): Gluconato de calcio 10 % 30 mL IV en 10 minutos (UK Kidney Association 2023, act. jul 2026); con digoxina, más lento (velocidad POR PRECISAR); repetir en 5 min si persisten los cambios en el ECG.")

# prueba nueva
R('''          ["v1.15 Fila 69: TEP en 4 clases''', '''          ["v1.16 Fila 74: gluconato de calcio 10 % 30 mL IV en 10 min solo con cambios en el ECG (con digoxina más lento, POR PRECISAR); K ≥ 6.5 sin cambios en el ECG no indica calcio y la guía del protocolo lo dice", () => { const a = hiperKCalcio(true), b = hiperKCalcio(false), g = buildProtocolData("hiperk", {}).guide; return a.indexOf("30 mL IV en 10 minutos") > -1 && a.indexOf("solo con cambios en el ECG") > -1 && a.indexOf("digoxina") > -1 && b.indexOf("Gluconato") === -1 && b.indexOf("no se indica calcio") > -1 && g.indexOf("en 10 minutos") > -1 && g.indexOf("sin cambios en el ECG no se indica calcio") > -1 && !!$("el-ecg"); }],
          ["v1.15 Fila 69: TEP en 4 clases''')
wr(H, s)

w = rd(W)
w = rep(w, "MI Assist v1.15", "MI Assist v1.16")
w = rep(w, 'const CACHE_NAME = "mi-assist-v1.15";', 'const CACHE_NAME = "mi-assist-v1.16";')
wr(W, w)
print("ok mi v1.16 (69 pruebas)")
