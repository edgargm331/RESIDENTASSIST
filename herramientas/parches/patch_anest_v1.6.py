#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Anest Assist v1.6: clasificacion regulatoria de controlados (LGS art. 226). Sin cambios de dosis.
Uso: patch_anest_v1.6.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")


class Doc:
    def __init__(self, rel):
        self.p = root / rel
        with open(self.p, encoding="utf-8", newline="") as f:
            self.t = f.read()
        CR, LF = chr(13), chr(10)
        self.crlf = (CR + LF) in self.t
        self.t = self.t.replace(CR + LF, LF)
        self.rel = rel

    def rep(self, old, new, count=1):
        c = self.t.count(old)
        assert c == count, f"{self.rel}: se esperaban {count} y hay {c}: {old[:90]!r}"
        self.t = self.t.replace(old, new)

    def save(self):
        with open(self.p, "w", encoding="utf-8", newline="") as f:
            f.write(self.t.replace(chr(10), chr(13) + chr(10)) if self.crlf else self.t)


d = Doc("apps/anest/index.html")
rep = d.rep

rep('<title>Anest Assist v1.5 — Guardia', '<title>Anest Assist v1.6 — Guardia')
rep('/* Anest Assist v1.5 · Tema "Base44"', '/* Anest Assist v1.6 · Tema "Base44"')
rep('<div class="brand-title">Anest Assist <span class="badge accent">v1.5</span></div>', '<div class="brand-title">Anest Assist <span class="badge accent">v1.6</span></div>')
rep('Autodiagnóstico (54 pruebas).', 'Autodiagnóstico (55 pruebas).')
rep('data-gview="tests">Pruebas (54)</button>', 'data-gview="tests">Pruebas (55)</button>')
rep('Anest Assist v1.5 · Anestesiología (México) · Caché <code>anest-assist-v1.5</code>', 'Anest Assist v1.6 · Anestesiología (México) · Caché <code>anest-assist-v1.6</code>')
rep('    version: "1.5",', '    version: "1.6",')
rep('cacheName: "anest-assist-v1.5",', 'cacheName: "anest-assist-v1.6",')
rep('PESTAÑA 5: LABS/GASO · VISION IA · SBAR · HISTORIAL · ROL · 54 PRUEBAS', 'PESTAÑA 5: LABS/GASO · VISION IA · SBAR · HISTORIAL · ROL · 55 PRUEBAS')
rep('"PRODID:-//Anest Assist v1.5//ES-MX//EN"', '"PRODID:-//Anest Assist v1.6//ES-MX//EN"')
rep('BATERÍA DE AUTODIAGNÓSTICO DETERMINÍSTICO (54 PRUEBAS)', 'BATERÍA DE AUTODIAGNÓSTICO DETERMINÍSTICO (55 PRUEBAS)')
rep('''t("01. CACHE_NAME === 'anest-assist-v1.5'", ANEST_CFG.cacheName === "anest-assist-v1.5");''', '''t("01. CACHE_NAME === 'anest-assist-v1.6'", ANEST_CFG.cacheName === "anest-assist-v1.6");''')
rep('ANEST_CFG.version === "1.5");', 'ANEST_CFG.version === "1.6");')

# Clasificacion (art. 226 LGS)
rep('nombre: "Buprenorfina tabletas SL 0.2 mg (Grupo II)", grupo: "II",', 'nombre: "Buprenorfina tabletas SL 0.2 mg (Estupefaciente Grupo I — COFEPRIS)", grupo: "I",')
rep('nombre: "Clonazepam tabletas 0.5 mg (Psicotrópico Grupo III)", grupo: "III",', 'nombre: "Clonazepam tabletas 0.5 mg (Psicotrópico Grupo II)", grupo: "II",')
rep('controlados Grupo II/III (cantidad en letra).</p>', 'controlados Grupo I y II (cantidad en letra).</p>')
rep('RECETA SEPARADA — CONTROLADOS GRUPO II / III (LGS Art. 226 · Vigencia 30 días)', 'RECETA SEPARADA — CONTROLADOS (LGS Art. 226 · Grupo II: receta retenida, máx. 2 presentaciones, vigencia 30 días)')
rep('t("33. Controlados Grupo II/III separados', 't("33. Controlados Grupo II separados')
rep('t("35. Texto de receta incluye bloque separado Grupo II/III con DOS"', 't("35. Texto de receta incluye bloque separado de controlados con DOS"')

rep('''    return res;
  }''', '''    t("55. v1.6: clasificación LGS art. 226 — clonazepam y tramadol Grupo II; buprenorfina y morfina Grupo I (recetario especial COFEPRIS)", (() => {
      const g = (id) => RX_CATALOG.find((m) => m.id === id);
      const rxB = validateRxSelection({ selectedItems: [{ id: "buprenorfina", qty: 1 }] });
      return g("clonazepam").grupo === "II" && g("tramadol").grupo === "II" && g("diazepam").grupo === "II" &&
        g("buprenorfina").grupo === "I" && g("morfina_vo").grupo === "I" &&
        rxB.alerts.some((a) => a.msg.includes("COFEPRIS")) && rxB.controlados.length === 1;
    })());

    return res;
  }''')
d.save()

s = Doc("apps/anest/sw.js")
s.rep("Anest Assist v1.5\n", "Anest Assist v1.6\n")
s.rep('const CACHE_NAME = "anest-assist-v1.5";', 'const CACHE_NAME = "anest-assist-v1.6";')
s.save()
print("anest v1.6 aplicado")
