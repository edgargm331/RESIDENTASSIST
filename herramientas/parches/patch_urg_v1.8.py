# Urg v1.7 -> v1.8: tramadol en Grupo II (LGS art. 226 y 245, DOF 15 ene 2026).
# Decisión escrita del médico: docs/DECISIONES-MEDICO.md fila 31 (5 dic 2026, «Sí, Urg a Grupo II»).
# La receta de Grupo II ya existe en Urg (vigencia 30 días, receta retenida); solo cambia el grupo del tramadol y el título del protocolo.
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:70], c, n); return s.replace(a, b)
H = os.path.join(ROOT, "apps", "urg", "index.html"); W = os.path.join(ROOT, "apps", "urg", "sw.js")
s = rd(H)
s = rep(s, 'title: "7. Dolor Agudo Severo (Controlado Grupo III)",', 'title: "7. Dolor Agudo Severo (Controlado Grupo II)",')
s = rep(s, '{ name: "Tramadol 50 mg cápsulas", group: "III",', '{ name: "Tramadol 50 mg cápsulas", group: "II",')
# versión
s = rep(s, "<strong>Urg Assist v1.7 · Motor determinístico offline</strong>", "<strong>Urg Assist v1.8 · Motor determinístico offline</strong>")
s = rep(s, "<div><strong>Urg Assist v1.7</strong> · Resident Assist", "<div><strong>Urg Assist v1.8</strong> · Resident Assist")
s = rep(s, '<span class="ver-chip">Urg v1.7</span>', '<span class="ver-chip">Urg v1.8</span>')
s = rep(s, 'var APP_VERSION = "1.7.0";', 'var APP_VERSION = "1.8.0";')
# contador
s = rep(s, "<!-- Suite de 59 pruebas determinísticas -->", "<!-- Suite de 60 pruebas determinísticas -->")
s = rep(s, "Autodiagnóstico Clínico Determinístico (59 pruebas)", "Autodiagnóstico Clínico Determinístico (60 pruebas)")
# prueba 60
ancla = "    var passed = results.filter(function (r) { return r.pass; }).length;\n"
nueva = ('    /* 60: v1.8 · tramadol en Grupo II (LGS art. 226; DECISIONES-MEDICO fila 31) (ES5) */\n'
         '    var ok60 = false, d60 = "";\n'
         '    try {\n'
         '      var p60 = null, i60;\n'
         '      for (i60 = 0; i60 < URG_PROTOCOLS.length; i60++) { if (URG_PROTOCOLS[i60].id === "proto-dolor-ctrl") p60 = URG_PROTOCOLS[i60]; }\n'
         '      var t60 = null;\n'
         '      if (p60) { for (i60 = 0; i60 < p60.items.length; i60++) { if (/^Tramadol/.test(p60.items[i60].name)) t60 = p60.items[i60]; } }\n'
         '      ok60 = !!p60 && !!t60 && t60.group === "II" && p60.title.indexOf("Grupo II)") !== -1 && p60.title.indexOf("Grupo III") === -1;\n'
         '      d60 = p60 ? (p60.title + " · tramadol grupo " + (t60 ? t60.group : "sin tramadol")) : "sin protocolo de dolor controlado";\n'
         '    } catch (e60) { d60 = String(e60 && e60.message || e60); }\n'
         '    check("60. v1.8: tramadol en Grupo II (receta retenida, vigencia 30 días; LGS art. 226, DOF 15 ene 2026)", ok60, d60);\n\n')
s = rep(s, ancla, nueva + ancla)
wr(H, s)
w = rd(W)
w = rep(w, "Urg Assist v1.7 — Service Worker", "Urg Assist v1.8 — Service Worker")
w = rep(w, 'const CACHE_NAME = "urg-assist-v1.7";', 'const CACHE_NAME = "urg-assist-v1.8";')
wr(W, w)
print("ok urg v1.8")
