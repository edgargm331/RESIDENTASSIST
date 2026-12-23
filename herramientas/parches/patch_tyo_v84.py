# -*- coding: utf-8 -*-
"""TyO Assist v84 · Atlas de clasificaciones: Garden I y Garden II ya no están intercambiadas.

La lámina rotulada «Garden I · Incompleta» mostraba el trazo de lado a lado, y la de «Garden II · Completa no desplazada» uno que
se detenía a medio cuello. Se corrigió el dibujo, no los textos (que siempre estuvieron bien):
- `garden-1.webp`: trazo incompleto, que nace en la cortical superior y se detiene antes de la inferior.
- `garden-2.webp`: trazo completo, prolongado bajo la arteria hasta la cortical inferior (calcar), sin desplazamiento.
- `garden-full.webp` («Comparar»): los dos recuadros de arriba, igual.
Mismos nombres y tamaños de archivo; la caché nueva los vuelve a pedir. Los esquemas SVG ya estaban bien. Sin claves nuevas ni
cambios de criterios, riesgos o tratamiento. Las tres láminas van aparte en el commit (se arman con `build_atlas_nb3.py --crop --ids garden`).
+1 prueba en la app (114) y `pruebas/tyo-atlas-garden.test.cjs`, que falla con las láminas anteriores; caché tyo-assist-v84, Hub, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_tyo_v84.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/tyo/index.html")
d.rep("v83 Intuitiva", "v84 Intuitiva", 2)
d.rep('      version: "83",\n      versionLabel: "v84 Intuitiva",', '      version: "84",\n      versionLabel: "v84 Intuitiva",', 1)
d.rep('<span class="ver-chip">v83</span>', '<span class="ver-chip">v84</span>', 1)
d.rep("Autodiagnóstico determinístico (113 pruebas)", "Autodiagnóstico determinístico (114 pruebas)", 1)
d.rep("Ejecutar pruebas (113)</button>", "Ejecutar pruebas (114)</button>", 1)
d.save()

d = Doc("apps/tyo/sw.js")
d.rep("para TyO Assist (v83)", "para TyO Assist (v84)", 1)
d.rep('const CACHE_NAME = "tyo-assist-v83";', 'const CACHE_NAME = "tyo-assist-v84";', 1)
d.save()

d = Doc("apps/tyo/selftest.js")
ANCLA = '''          "aria-label en #clf-search y #nota-output");
'''
d.rep(ANCLA, ANCLA + '''
        addTest("114. v84 Atlas: Garden I abre la lámina del trazo incompleto y Garden II la del trazo completo, con el mismo rótulo en «Comparar»",
          (() => {
            const c = FRACTURE_CLASSIFICATIONS.find((x) => x.id === "garden"), a = CLF_ANATOMY.garden;
            const par = (i, archivo, rotulo) => a.panels[i] === archivo && c.subtypes[i].svgKey === archivo && rotulo.test(a.captions[i]) && rotulo.test(c.subtypes[i].label) && clfAtlasSrc(c, c.subtypes[i]) === "./atlas/" + archivo + ".webp";
            return par(0, "garden-1", /^(Garden )?I · Incompleta/) && par(1, "garden-2", /^(Garden )?II · Completa/);
          })(),
          "I = garden-1 (incompleta) · II = garden-2 (completa)");
''', 1)
d.save()

d = Doc("index.html")
d.rep('''          appName: "TyO Assist",
          version: "v83",''', '''          appName: "TyO Assist",
          version: "v84",''', 1)
d.rep('"Compartimental", "113 pruebas"]', '"Compartimental", "114 pruebas"]', 1)
d.save()

d = Doc("pruebas/e2e_ra.cjs")
d.rep("tyo-assist-v83", "tyo-assist-v84", 2)
d.save()

d = Doc("CLAUDE.md")
d.rep("| tyo | TyO Assist | v83 | 113 |", "| tyo | TyO Assist | v84 | 114 |", 1)
d.rep("vista HD/Comparar/SVG y modal ampliado]", "vista HD/Comparar/SVG y modal ampliado; Garden I y II con su trazo correcto, v84]", 1)
d.save()
