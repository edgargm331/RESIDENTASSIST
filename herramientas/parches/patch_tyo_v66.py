# TyO Assist v66 — tramadol y tramadol/paracetamol pasan de Grupo III a Grupo II
# (LGS art. 226/245, reforma DOF 15 ene 2026, vigente 14 jul 2026).
# Decisión del médico: docs/DECISIONES-MEDICO.md fila 30 (5 dic 2026).
# Aplica el mismo parche a tyoassist y a residentassist/apps/tyo (respeta LF/CRLF).
import io, os

def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)

def rep(s, viejo, nuevo, veces=1):
    c = s.count(viejo)
    assert c == veces, (viejo[:70], c, veces)
    return s.replace(viejo, nuevo)

NEWTEST = ('        addTest("80. v65: avisos del rol en el Calendario", ok80, det80);\n'
 '\n'
 '        // 81. v66: tramadol y tramadol con paracetamol son Grupo II (LGS art. 226/245; DOF 15 ene 2026)\n'
 '        let ok81 = false, det81 = "";\n'
 '        try {\n'
 '          const c81 = rxCatalog();\n'
 '          const grupos81 = Object.keys(c81).filter((k) => c81[k].controlado).map((k) => k + "=" + c81[k].controlado);\n'
 '          ok81 = !!c81.tramadol && !!c81.tramadolparacetamol && c81.tramadol.controlado === "Grupo II" && c81.tramadolparacetamol.controlado === "Grupo II" && !Object.keys(c81).some((k) => c81[k].controlado === "Grupo III");\n'
 '          det81 = grupos81.join(", ");\n'
 '        } catch (e) { det81 = "Error: " + e.message; }\n'
 '        addTest("81. v66: tramadol y tramadol con paracetamol en Grupo II (ninguno en Grupo III)", ok81, det81);\n')

def patch_html(p):
    s = rd(p)
    s = rep(s, 'controlado: "Grupo III"', 'controlado: "Grupo II"', 2)
    s = rep(s, 't49.controlado === "Grupo III"', 't49.controlado === "Grupo II"', 1)
    s = rep(s, 'Tramadol: grupo III (art. 245 LGS) desde el 14 jul 2026; receta simple sellada y registrada (COFEPRIS)', 'Tramadol: Grupo II (arts. 226 y 245 LGS) desde el 14 jul 2026; receta retenida, vigencia 30 días, máx. 2 presentaciones', 1)
    s = rep(s, 'TyO Assist v65 · Tema', 'TyO Assist v66 · Tema', 1)
    s = rep(s, '<span id="foot-version">v65 Intuitiva</span>', '<span id="foot-version">v66 Intuitiva</span>', 1)
    s = rep(s, '<span class="ver-chip">v65</span>', '<span class="ver-chip">v66</span>', 1)
    s = rep(s, 'CONFIGURACIÓN CENTRAL (v65 ·', 'CONFIGURACIÓN CENTRAL (v66 ·', 1)
    s = rep(s, 'version: "65",', 'version: "66",', 1)
    s = rep(s, 'versionLabel: "v65 Intuitiva"', 'versionLabel: "v66 Intuitiva"', 1)
    s = rep(s, 'determinístico (80 pruebas)', 'determinístico (81 pruebas)', 1)
    s = rep(s, 'Ejecutar pruebas (80)', 'Ejecutar pruebas (81)', 1)
    nl = "\r\n" if "\r\n" in s else "\n"
    nt = NEWTEST.replace("\n", nl)
    s = rep(s, NEWTEST.split("\n")[0] + nl, nt, 1)
    wr(p, s)

def patch_sw(p):
    s = rd(p)
    s = rep(s, 'tyo-assist-v65', 'tyo-assist-v66', 1)
    wr(p, s)

R = r"C:\Users\52445\residentassist"
T = r"C:\Users\52445\tyoassist"
for base in (T, os.path.join(R, "apps", "tyo")):
    patch_html(os.path.join(base, "index.html"))
    patch_sw(os.path.join(base, "sw.js"))
print("ok")
