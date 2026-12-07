# MG Assist v1.6.13 fix1: raScribeWrite respeta `modo` (insertar no pisa valores), avisos legibles,
# purge al restaurar respaldo, comentario del contador, prueba nueva. 113 -> 114 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import rd, wr, rep, eol, bump, ROOT
H = os.path.join(ROOT, "apps", "mg", "index.html")
s = rd(H)
def E(t): return eol(s, t)

s = rep(s, E(r'''        let v = t;
        if (id === "nv-ta") {
          const mt = /(\d{2,3})\s*\/\s*(\d{2,3})/.exec(t);
          if (!mt) { showToast("TA no válida; no se escribió."); return; }
          v = mt[1] + "/" + mt[2];
        } else if (e.type === "number") {
          const n = parseFloat(t.replace(",", "."));
          if (!isFinite(n)) { showToast("Cifra no válida en " + id + "; no se escribió."); return; }
          v = String(n);
        }
        e.value = v;'''), E(r'''        const NOM = { "nv-ta": "TA", "nv-fc": "FC", "nv-fr": "FR", "nv-temp": "Temp", "nv-spo2": "SpO₂" }, nom = NOM[id] || id;
        const previo = String(e.value || "").trim(), agregar = modo !== "reemplazar" && !!previo;
        let v = t;
        if (id === "nv-ta") {
          const mt = /(\d{2,3})\s*\/\s*(\d{2,3})/.exec(t);
          if (!mt) { showToast("TA no válida; no se escribió."); return; }
          v = mt[1] + "/" + mt[2];
        } else if (e.type === "number") {
          const n = parseFloat(t.replace(",", "."));
          if (!isFinite(n)) { showToast("Cifra no válida en " + nom + "; no se escribió."); return; }
          v = String(n);
        }
        if (agregar) { /* «Agregar al final» nunca pisa un valor: texto se concatena; cifras no se escriben */
          if (id === "nota-pron") v = previo + "; " + t;
          else { showToast(nom + " ya tiene valor; usa «Reemplazar» para cambiarlo."); return; }
        }
        e.value = v;'''))

s = rep(s, '          loadFichas(); hcPurgar(); loadHistory(); loadRol(); loadModules();',
        '          raScribePurge(); loadFichas(); hcPurgar(); loadHistory(); loadRol(); loadModules();')
s = rep(s, '// 106 Pruebas Determinísticas Reales', '// 114 Pruebas Determinísticas Reales')
s = rep(s, E('''            try {
              box.value = "Dolor abdominal de 2 días.";'''), E('''            try {
              fc.value = ""; ta.value = "";
              box.value = "Dolor abdominal de 2 días.";'''))

T = r'''          ["v1.6.13 Escriba: «Agregar al final» no pisa valores (FC conserva 90; Pronóstico concatena) y «Reemplazar» sí sustituye", () => {
            const fc = $("nv-fc"), pr = $("nota-pron"), pFc = fc.value, pPr = pr.value;
            try {
              fc.value = "90"; raScribeWrite("nv-fc", "78", "insertar"); const a = fc.value;
              raScribeWrite("nv-fc", "78", "reemplazar"); const b = fc.value;
              pr.value = "Bueno"; raScribeWrite("nota-pron", "Reservado", "insertar"); const c = pr.value;
              raScribeWrite("nota-pron", "Malo", "reemplazar"); const d = pr.value;
              pr.value = ""; raScribeWrite("nota-pron", "Bueno", "insertar"); const e2 = pr.value;
              return a === "90" && b === "78" && c === "Bueno; Reservado" && d === "Malo" && e2 === "Bueno";
            } finally { fc.value = pFc; pr.value = pPr; }
          }],
'''
a = E("        const tests = [\n")
s = rep(s, a, a + E(T))
s = bump(s, [('Autodiagnóstico determinístico (113 pruebas)', 'Autodiagnóstico determinístico (114 pruebas)'), ('Ejecutar pruebas (113)', 'Ejecutar pruebas (114)')])
wr(H, s)
print("ok fix1 (114 pruebas)")
