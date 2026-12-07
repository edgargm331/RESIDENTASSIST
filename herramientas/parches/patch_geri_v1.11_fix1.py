# Geri v1.11 fix1: nota junto al campo TFG (ficha y receta) cuando el valor viene de una ficha guardada. +1 prueba (56 -> 57). Sin tocar claves.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import rep, rd, wr, eol, ROOT
P = os.path.join(ROOT, "apps", "geri", "index.html")
s = rd(P)
E = lambda t: eol(s, t)
NOTA = "Verifique la TFG: las fichas creadas antes de v1.11 pudieron guardar un valor de relleno"

# HTML: notas ocultas
s = rep(s, E('''<input type="number" id="rx-px-tfg" min="5" max="140" placeholder="Capture la TFG" /></label>
            </div>
'''), E('''<input type="number" id="rx-px-tfg" min="5" max="140" placeholder="Capture la TFG" /></label>
            </div>
            <p class="cfg-help" id="rx-px-tfg-nota" style="display:none;">''' + NOTA + '''</p>
'''), 1)
s = rep(s, E('''<input type="number" id="px-in-tfg" min="5" max="140" placeholder="Capture la TFG" /></label>
        </div>
'''), E('''<input type="number" id="px-in-tfg" min="5" max="140" placeholder="Capture la TFG" /></label>
        </div>
        <p class="cfg-help" id="px-in-tfg-nota" style="display:none;">''' + NOTA + '''</p>
'''), 1)

# helpers
s = rep(s, E('''    function raTfgTxt(v) { const n = raTfgOk(v); return n === null ? "sin capturar" : String(n); }
'''), E('''    function raTfgTxt(v) { const n = raTfgOk(v); return n === null ? "sin capturar" : String(n); }
    /* v1.11 fix1: la nota «Verifique la TFG» aparece solo si el valor viene de una ficha guardada y es un número válido. */
    function raTfgNotaVisible(deFicha, v) { return !!deFicha && raTfgOk(v) !== null; }
    function raTfgNota(id, deFicha, v) { const e = $(id); if (e) e.style.display = raTfgNotaVisible(deFicha, v) ? "" : "none"; }
'''), 1)

# mostrar al cargar ficha
s = rep(s, '      $("rx-px-tfg").value = raTfgOk(px.tfg) === null ? "" : px.tfg;',
        '      $("rx-px-tfg").value = raTfgOk(px.tfg) === null ? "" : px.tfg;\n      raTfgNota("rx-px-tfg-nota", true, px.tfg);'.replace("\n", E("\n")), 1)
s = rep(s, '        $("px-in-parkinson").checked = Boolean(act.parkinson);',
        '        $("px-in-parkinson").checked = Boolean(act.parkinson);\n        raTfgNota("px-in-tfg-nota", true, act.tfg);'.replace("\n", E("\n")), 1)
# ocultar al reiniciar, aplicar TFG calculada o editar a mano
s = rep(s, '        $("px-in-tfg").value = "";', '        $("px-in-tfg").value = "";\n        raTfgNota("px-in-tfg-nota", false, "");'.replace("\n", E("\n")), 1)
s = rep(s, '          $("orto-tfg").value = state.lastScores.tfgNum;',
        '          $("orto-tfg").value = state.lastScores.tfgNum;\n          raTfgNota("rx-px-tfg-nota", false, "");'.replace("\n", E("\n")), 1)
s = rep(s, '''      ["rx-px-nombre", "rx-px-edad", "rx-px-peso", "rx-px-tfg",''',
        '''      $("rx-px-tfg").addEventListener("input", () => raTfgNota("rx-px-tfg-nota", false, ""));
      $("px-in-tfg").addEventListener("input", () => raTfgNota("px-in-tfg-nota", false, ""));
      ["rx-px-nombre", "rx-px-edad", "rx-px-peso", "rx-px-tfg",'''.replace("\n", E("\n")), 1)

# prueba 57
test = '''        ["57. v1.11 fix1: la nota «Verifique la TFG» aparece solo con TFG de ficha guardada y válida (no con vacío, 0 ni captura manual) y existe junto a los campos de ficha y receta", () => {
          const a = $("rx-px-tfg-nota"), b = $("px-in-tfg-nota");
          return raTfgNotaVisible(true, 60) === true && raTfgNotaVisible(true, "") === false && raTfgNotaVisible(true, 0) === false && raTfgNotaVisible(false, 60) === false &&
            !!a && !!b && a.textContent.indexOf("Verifique la TFG") === 0 && b.textContent.indexOf("valor de relleno") > 0;
        }]
'''
s = rep(s, E('''o3.tvp.includes("40 mg");
        }]
      ];'''), E('''o3.tvp.includes("40 mg");
        }],
''' + test + '''      ];'''), 1)
s = rep(s, "(56 pruebas)", "(57 pruebas)", 1)
s = rep(s, "Ejecutar 56 pruebas", "Ejecutar 57 pruebas", 1)
wr(P, s)
print("ok")
