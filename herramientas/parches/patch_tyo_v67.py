# TyO Assist v66 -> v67: indicación/receta de Recetas legible (RA_PV 1.1). Solo presentación. 81 -> 82 pruebas.
# Pedido del médico (5 y 6 dic 2026): «se ve muy tosca» y «en todas las que tengan recetas». Diseño aprobado el 5 dic 2026.
# - Encabezado «INDICACIONES — …» / «RECETA DE ALTA — …» como chip; «⛔ BLOQUEO …» en rojo; sin líneas separadoras;
#   pasos numerados en tarjetas y viñetas sangradas como subpasos; «Parámetros: …» en recuadro tenue.
# - «Ver indicación completa» pliega ahora la vista nueva (mismo alto). Copiar, Nota, Historial y PDF siguen usando el texto original.
# Sin cambios de dosis, criterios, textos clínicos ni claves (tyo_*).
# Aplica el mismo parche a tyoassist y a residentassist/apps/tyo (respeta LF/CRLF).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol, add_pv, bump

T = r"C:\Users\52445\tyoassist"


def patch_html(p):
    s = rd(p)
    E = lambda t: eol(s, t)
    s = add_pv(s, ['"rx-output"'])
    s = rep(s, E('        const box = $("rx-output");\n        const btn = $("btn-rx-output-toggle");\n'),
               E('        const box = $("rx-output-pv") || $("rx-output"); /* v67: se pliega la vista legible (RA_PV) */\n        const btn = $("btn-rx-output-toggle");\n'))
    s = rep(s, "new MutationObserver(() => syncRxOutputToggle()).observe(box,",
               "new MutationObserver(() => requestAnimationFrame(syncRxOutputToggle)).observe(box,")
    s = rep(s, E('        addTest("81. v66: tramadol y tramadol con paracetamol en Grupo II (ninguno en Grupo III)", ok81, det81);\n'), E(
        '        addTest("81. v66: tramadol y tramadol con paracetamol en Grupo II (ninguno en Grupo III)", ok81, det81);\n'
        '\n'
        '        // 82. v67: indicación de Recetas legible (RA_PV 1.1); el texto original para Copiar, Nota y PDF no cambia\n'
        '        let ok82 = false, det82 = "";\n'
        '        try {\n'
        '          ok82 = !!window.RA_PV && window.RA_PV.version === "1.1" && window.RA_PV.selfTest("rx-output");\n'
        '          det82 = "RA_PV " + (window.RA_PV ? window.RA_PV.version : "ausente");\n'
        '        } catch (e) { det82 = "Error: " + e.message; }\n'
        '        addTest("82. v67: indicación de Recetas legible (pasos en tarjetas, ⛔ en rojo, subpasos); el texto original no cambia", ok82, det82);\n'))
    s = bump(s, [
        ('TyO Assist v66 · Tema', 'TyO Assist v67 · Tema'),
        ('<span id="foot-version">v66 Intuitiva</span>', '<span id="foot-version">v67 Intuitiva</span>'),
        ('<span class="ver-chip">v66</span>', '<span class="ver-chip">v67</span>'),
        ('CONFIGURACIÓN CENTRAL (v66 ·', 'CONFIGURACIÓN CENTRAL (v67 ·'),
        ('version: "66",', 'version: "67",'),
        ('versionLabel: "v66 Intuitiva"', 'versionLabel: "v67 Intuitiva"'),
        ('determinístico (81 pruebas)', 'determinístico (82 pruebas)'),
        ('Ejecutar pruebas (81)', 'Ejecutar pruebas (82)'),
    ])
    wr(p, s)


def patch_sw(p):
    s = rd(p)
    s = rep(s, 'tyo-assist-v66', 'tyo-assist-v67', 1)
    wr(p, s)


for base in (T, os.path.join(ROOT, "apps", "tyo")):
    patch_html(os.path.join(base, "index.html"))
    patch_sw(os.path.join(base, "sw.js"))
print("ok tyo v67 (82 pruebas)")
