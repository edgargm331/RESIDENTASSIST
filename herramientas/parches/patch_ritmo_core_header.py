# core/ra-ritmo-1.0.js: encabezado compacto en teléfono (<= 430 px).
# El botón de Ritmo (Antigravity) le quitó 48 px al nombre de la app y la etiqueta de versión se cortaba («MG», «G»).
# En pantallas angostas: botones redondos de 32 px, separación de 4 px en la fila, 6 px en el encabezado
# y 8 px de relleno lateral en el botón de paciente. En pantallas anchas no cambia nada. Sin cambios de datos ni de claves.
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:70], c, n); return s.replace(a, b)
P = os.path.join(ROOT, "core", "ra-ritmo-1.0.js"); s = rd(P)
s = rep(s, '      ".ra-r-actions{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}"\n',
           '      ".ra-r-actions{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}",\n'
           '      "@media(max-width:430px){.ra-r-hdr{gap:6px!important}.ra-r-hrow{gap:4px!important}'
           '.ra-r-hrow>.ra-r-sq{width:32px!important;height:32px!important;min-width:32px!important;padding:0!important}'
           '.ra-r-hrow>.ra-r-sq svg{width:18px;height:18px}'
           '.ra-r-hrow>button:not(.ra-r-sq){padding-left:8px!important;padding-right:8px!important}}"\n')
s = rep(s, '      themeBtn.parentNode.insertBefore(b, themeBtn);\n',
           '      themeBtn.parentNode.insertBefore(b, themeBtn);\n'
           '      // Encabezado compacto en teléfono (<= 430 px): la fila y su encabezado reciben clases; el CSS vive en injectStyles.\n'
           '      var row = themeBtn.parentNode, kids = row.children, cls = themeBtn.className;\n'
           '      row.className += " ra-r-hrow";\n'
           '      if (row.parentNode && row.parentNode.classList) row.parentNode.classList.add("ra-r-hdr");\n'
           '      for (var i = 0; i < kids.length; i++) { if (kids[i].tagName === "BUTTON" && kids[i].className === cls) kids[i].className += " ra-r-sq"; }\n')
wr(P, s)
print("ok ritmo core header")
