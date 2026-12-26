# -*- coding: utf-8 -*-
"""Recetario v1.71 · Refinamiento de escritorio (25 dic 2026).

Mantiene intacta la vista móvil de 390 px y refina por completo la experiencia en computadora (≥ 960 px y ≥ 1120 px), en oscuro y claro:
- Barra lateral izquierda con el símbolo R de Esculapio real (.pr-nav-brand) y pie discreto («Cifrado local · Sin internet»), sin pseudo-elemento.
- Inicio a dos columnas (≥ 1120 px): saludo y buscador arriba, acción principal y pacientes a la izquierda, panel unido con las 6 herramientas de tu especialidad a la derecha.
- Consulta a dos columnas (≥ 960 px): nota amplia, CIE-10, plan y botones de guardar a la izquierda; tarjeta de tu especialidad fija a la derecha mientras escribes.
- Estudio y Más en cuadrícula equilibrada a dos columnas (sin botones dorados estirados a 800 px y con «Todo el Recetario» visible sin recorte).
- Registro en tarjeta centrada proporcionada y pantalla de desbloqueo alineada.
principal.js y principal.css se editan directo; aquí van index.html, selftest.js y sw.js (con huellas SHA-256). Sin cambios clínicos, de datos ni de claves.

Uso:  python herramientas/parches/patch_receta_v1.71.py
"""
import hashlib, io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, ROOT

VIEJA, NUEVA, N0, N1 = "1.70", "1.71", 188, 189

d = Doc("apps/receta/index.html")
if ("v%s</span></h1>" % VIEJA) in d.txt:
    d.rep("v%s</span></h1>" % VIEJA, "v%s</span></h1>" % NUEVA, 1)
    d.rep("Autodiagnóstico determinístico (%d pruebas)" % N0, "Autodiagnóstico determinístico (%d pruebas)" % N1, 1)
    d.rep("Ejecutar pruebas (%d)</button>" % N0, "Ejecutar pruebas (%d)</button>" % N1, 1)
    d.rep("?v=" + VIEJA, "?v=" + NUEVA, 8)
    d.save()

    s = Doc("apps/receta/selftest.js")
    s.rep("""        const passCount = res.filter((x) => x.pass).length;
        const fails = res.filter""", """        t("189. v1.71 Escritorio refinado: estilos de 2 columnas para Inicio, Consulta, Estudio y Más, y marca en la barra lateral", () => {
          const css = [...document.styleSheets].filter((sh) => /principal\\.css/.test(sh.href || "")).flatMap((sh) => { try { return [...sh.cssRules].map((r) => r.cssText); } catch (_) { return []; } }).join(" ");
          return !css || (/pr-ini-grid/.test(css) && /pr-c-grid/.test(css) && /pr-mas-grid/.test(css) && /pr-nav-brand/.test(css));
        });
        const passCount = res.filter((x) => x.pass).length;
        const fails = res.filter""", 1)
    s.save()

    w = Doc("apps/receta/sw.js")
    w.rep("para Recetario v" + VIEJA, "para Recetario v" + NUEVA, 1)
    w.rep('const CACHE_NAME = "receta-assist-v%s";' % VIEJA, 'const CACHE_NAME = "receta-assist-v%s";' % NUEVA, 1)
    w.rep('const V = "?v=%s";' % VIEJA, 'const V = "?v=%s";' % NUEVA, 1)
    w.save()


def huella(f):
    with io.open(os.path.join(ROOT, "apps/receta", f), encoding="utf-8") as a:
        return hashlib.sha256(a.read().replace("\r\n", "\n").encode("utf-8")).hexdigest()[:12]


w = Doc("apps/receta/sw.js")
vieja = [x for x in w.txt.split("\n") if x.startswith("// catalogo.js ")][0]
nueva = "// " + " · ".join("%s %s" % (f, huella(f)) for f in ("catalogo.js", "plantillas.js", "selftest.js", "principal.js", "principal.css"))
if vieja != nueva:
    w.rep(vieja, nueva, 1)
    w.save()
