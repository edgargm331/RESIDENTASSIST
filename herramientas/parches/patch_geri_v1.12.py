# Geri Assist v1.11 -> v1.12: privacidad de la IA (DECISIONES-MEDICO fila 63, 6 dic 2026).
# aiKnown() pasa el nombre capturado en la receta (rx-px-nombre) como known.nombre al filtro de RACore antes de la IA.
# El aviso obligatorio de recorte/privacidad antes de mandar una foto ya existe en Geri (modal-vision-crop con
# .vision-warn, candado vis-no-pii y recorte obligatorio); una prueba nueva lo fija. Sin cambios clínicos
# ni claves nuevas de localStorage. 57 -> 58 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol, bump
H = os.path.join(ROOT, "apps", "geri", "index.html"); W = os.path.join(ROOT, "apps", "geri", "sw.js")
s = rd(H)


def R(a, b, n=1):
    global s
    s = rep(s, eol(s, a), eol(s, b), n)


R('''    function aiKnown() {
      return { nombre: [], apellidos: [], folio: [], fnac: [], telefono: [], curp: [], extra: [] };
    }''',
'''    /* v1.12: el nombre capturado en la receta se pasa como dato conocido al filtro antes de la IA. */
    function raAiKnownFrom(nombre) {
      const n = String(nombre == null ? "" : nombre).trim();
      const vacio = !n || n === "[NO REFERIDO]";
      return { nombre: vacio ? [] : [n], apellidos: [], folio: [], fnac: [], telefono: [], curp: [], extra: [] };
    }
    function aiKnown() {
      const el = document.getElementById("rx-px-nombre");
      return raAiKnownFrom(el ? el.value : "");
    }''')

ancho = '''            !!a && !!b && a.textContent.indexOf("Verifique la TFG") === 0 && b.textContent.indexOf("valor de relleno") > 0;
        }]
      ];'''
R(ancho, '''            !!a && !!b && a.textContent.indexOf("Verifique la TFG") === 0 && b.textContent.indexOf("valor de relleno") > 0;
        }],
        ["58. v1.12 (fila 63): el nombre capturado se pasa como dato conocido al filtro de la IA (sale como iniciales) y la foto exige el aviso de recorte/privacidad antes de enviarse", () => {
          const k = raAiKnownFrom("Juan Pérez García"), k0 = raAiKnownFrom("[NO REFERIDO]"), k1 = raAiKnownFrom("  ");
          const r = RAC.pii.prepareForAi(["Paciente Juan Pérez García con caídas recurrentes."], { profile: "ra-estricto", known: k });
          const m = $("modal-vision-crop"), w = m && m.querySelector(".vision-warn");
          return k.nombre.length === 1 && k.nombre[0] === "Juan Pérez García" && k0.nombre.length === 0 && k1.nombre.length === 0 &&
            r.ok === true && r.text[0].indexOf("Pérez") === -1 && r.text[0].indexOf("Juan") === -1 && r.text[0].indexOf("caídas recurrentes") > 0 &&
            !!w && /Antes de enviar/.test(w.textContent) && /nombre, expediente, CURP/.test(w.textContent) &&
            !!$("vis-no-pii") && $("btn-vis-run").hasAttribute("disabled");
        }]
      ];''')

s = bump(s, [
    ("Geri Assist v1.11 · Arquitectura Base44 (Resident Assist)", "Geri Assist v1.12 · Arquitectura Base44 (Resident Assist)"),
    ('<span class="pill-pre">GERI · </span>v1.11</span>', '<span class="pill-pre">GERI · </span>v1.12</span>'),
    ("Geri Assist v1.11 · Resident Assist (residentassist.app)", "Geri Assist v1.12 · Resident Assist (residentassist.app)"),
    ('const RA_APP_VERSION = "1.11";', 'const RA_APP_VERSION = "1.12";'),
    (eol(s, 'app: "geri-assist",\n        version: "1.11",'), eol(s, 'app: "geri-assist",\n        version: "1.12",')),
    ("Autodiagnóstico Clínico Determinístico (57 pruebas)", "Autodiagnóstico Clínico Determinístico (58 pruebas)"),
    ("Ejecutar 57 pruebas determinísticas", "Ejecutar 58 pruebas determinísticas"),
    ("// 14. SUITE DE 56 PRUEBAS DETERMINÍSTICAS OFFLINE", "// 14. SUITE DE 58 PRUEBAS DETERMINÍSTICAS OFFLINE"),
])
wr(H, s)
w = rd(W)
w = rep(w, "Geri Assist v1.11", "Geri Assist v1.12")
w = rep(w, 'const CACHE_NAME = "geri-assist-v1.11";', 'const CACHE_NAME = "geri-assist-v1.12";')
wr(W, w)
print("ok geri v1.12 (58 pruebas)")
