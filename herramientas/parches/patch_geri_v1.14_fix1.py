# Geri v1.14 fix1: tramadolLimite con edad/TFG vacías, textos de guía. Sin subir versión; 60 -> 61 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import rd, wr, rep, eol, ROOT
H = os.path.join(ROOT, "apps", "geri", "index.html")
s = rd(H)
s = rep(s, '''        const t = raTfgOk(tfg), e = Number(edad);
        if (t !== null && t < 30) return { maxDia: 200, cada12h: true, msg: "TFG < 30 mL/min: c/12 h, máx. 200 mg/día." };
        if (Number.isFinite(e) && e > 75) return { maxDia: 300, cada12h: false, msg: "> 75 años: máx. 300 mg/día." };
        return { maxDia: 400, cada12h: false, msg: "máx. 400 mg/día." };'''.replace("\n", "\r\n"),
'''        const t = raTfgOk(tfg), eOk = edad !== null && edad !== undefined && String(edad).trim() !== "" && Number.isFinite(Number(edad)) && Number(edad) > 0, e = Number(edad);
        /* v1.14 fix1: con edad o TFG vacías no se afirma un límite «en este paciente»: se pide capturar ambas. */
        const falta = !eOk || t === null, aviso = "Capture edad y TFG: > 75 años máx. 300 mg/día; TFG < 30 c/12 h máx. 200 mg/día.";
        if (t !== null && t < 30) return { maxDia: 200, cada12h: true, msg: falta ? aviso : "TFG < 30 mL/min: c/12 h, máx. 200 mg/día." };
        if (eOk && e > 75) return { maxDia: 300, cada12h: false, msg: falta ? aviso : "> 75 años: máx. 300 mg/día." };
        return { maxDia: 400, cada12h: false, msg: falta ? aviso : "máx. 400 mg/día." };'''.replace("\n", "\r\n"))
s = rep(s, 'upp: " · NPIAP (año: POR PRECISAR)"', 'upp: " · EPUAP/NPIAP/PPPIA, guía internacional 4.ª ed. (2025)"')
s = rep(s, "(60 pruebas)", "(61 pruebas)")
s = rep(s, "Ejecutar 60 pruebas", "Ejecutar 61 pruebas")
anchor = "            /HELP \(Inouye, 1999\)/.test(PROTOCOLS.delirium.text) && cen.length >= 1 && cen.every((e) => /POR PRECISAR/.test(e.textContent));\n        }]\n"
new = anchor.replace("        }]\n", '''        }],
        ["61. v1.14 fix1: tramadolLimite con edad o TFG vacías pide capturar (no dice «máx. 400 mg/día» en este paciente); protocolo UPP cita EPUAP/NPIAP/PPPIA 2025", () => {
          const L = (e, t) => GERI.tramadolLimite(e, t).msg;
          const vac = [L("", 60), L(null, 60), L(70, ""), L(70, null), L("", ""), L(undefined, undefined)];
          const msg = (px) => GERI.evalRxSafety([{ key: "tramadol" }], px).alerts.map((a) => a.msg).join(" | ");
          return vac.every((m) => /^Capture edad y TFG: > 75 años máx\. 300 mg\/día; TFG < 30 c\/12 h máx\. 200 mg\/día\.$/.test(m)) &&
            L(70, 60) === "máx. 400 mg/día." && L(80, 60) === "> 75 años: máx. 300 mg/día." && /^TFG < 30/.test(L(70, 25)) &&
            /En este paciente: Capture edad y TFG/.test(msg({ edad: "", tfg: 60, peso: 65 })) && !/En este paciente: máx\. 400/.test(msg({ edad: "", tfg: 60, peso: 65 })) &&
            /EPUAP\/NPIAP\/PPPIA, guía internacional 4\.ª ed\. \(2025\)/.test(PROTOCOLS.upp.text) && !/NPIAP \(año/.test(PROTOCOLS.upp.text);
        }]
''')
s = rep(s, eol(s, anchor), eol(s, new))
wr(H, s); print("ok geri 61")
