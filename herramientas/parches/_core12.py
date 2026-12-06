# Ayudante de la migración a RACore 1.2 (6 dic 2026, PLAN-MAESTRO Fase 4, DECISIONES-MEDICO fila 49).
# Por app: <script> y CORE_ASSETS del sw.js pasan de ra-core-1.1.js a ra-core-1.2.js; la prueba que verifica el <script> cambia a 1.2;
# el aviso de la vista previa menciona la cama; una prueba nueva (ES5) comprueba que «cama 12» sale como [CAMA] y que
# «reposo en cama 24 horas» no cambia. Sin cambios de dosis, criterios ni claves de localStorage.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol, bump

EXPR = ('!!RAC && RAC.version === "1.2.0" && (function () { var r = aiPrepare(["Paciente en cama 12. Reposo en cama 24 horas."]); '
        'return !!r && r.ok === true && r.text[0] === "Paciente en cama [CAMA]. Reposo en cama 24 horas." && '
        'r.redactions.some(function (z) { return z.tipo === "cama" && z.count === 1; }); })()')


def label(vn):
    return "v%s RACore 1.2: el número de cama no viaja a la IA («cama 12» → [CAMA]); «reposo en cama 24 horas» no cambia" % vn


def migrate(app, vn, pairs, sw_pairs, test_mode, num=None):
    H = os.path.join(ROOT, "apps", app, "index.html"); W = os.path.join(ROOT, "apps", app, "sw.js")
    s = rd(H)
    s = rep(s, '<script src="../../core/ra-core-1.1.js"></script>', '<script src="../../core/ra-core-1.2.js"></script>')
    s = rep(s, "/core\\/ra-core-1\\.1\\.js$/", "/core\\/ra-core-1\\.2\\.js$/")
    viejo = "el nombre, el folio y la línea «Elabora» no viajan."
    if s.count(viejo) == 1:
        s = rep(s, viejo, "el nombre, el folio, el número de cama y la línea «Elabora» no viajan.")
    lb = ("%s. " % num if num else "") + label(vn)
    if test_mode == "a":      # plantilla A: const tests = [ con 8 espacios
        a = eol(s, "        const tests = [\n"); s = rep(s, a, a + eol(s, '          ["%s", () => %s],\n' % (lb, EXPR)))
    elif test_mode == "b":    # Psiq y Geri: const tests = [ con 6 espacios
        a = eol(s, "      const tests = [\n"); s = rep(s, a, a + eol(s, '        ["%s", () => %s],\n' % (lb, EXPR)))
    elif test_mode == "urg":  # ES5, check(nombre, ok, detalle)
        a = eol(s, "\n    var passed = results.filter(function (r) { return r.pass; }).length;\n")
        s = rep(s, a, eol(s, '\n    check("%s", (function () { try { return %s; } catch (e) { return false; } })(), "");\n' % (lb, EXPR)) + a)
    elif test_mode == "anest":  # t(nombre, ok)
        a = eol(s, "\n    return res;\n  }\n\n  let activeGView")
        s = rep(s, a, eol(s, '\n    t("%s", (function () { try { return %s; } catch (e) { return false; } })());\n' % (lb, EXPR)) + a)
    else:
        raise ValueError(test_mode)
    s = bump(s, pairs)
    wr(H, s)
    w = rd(W)
    w = rep(w, '"../../core/ra-core-1.1.js"', '"../../core/ra-core-1.2.js"')
    w = bump(w, sw_pairs)
    wr(W, w)
    print("ok %s v%s" % (app, vn))
