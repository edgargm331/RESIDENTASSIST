# -*- coding: utf-8 -*-
"""Recetario v1.74 · Botón (+) de Nuevo ingreso en la página principal para las 15 especialidades (26 dic 2026, fila 132).

Pedido directo del médico: «EL BOTON + QUE APARECE EN TYO DEBE DE APARECER EN LA PAGINA PRINCIPAL INDEPENDIENTEMENTE
DE LA ESPECIALIDAD QUE TENGA ESCOGIDA EL USUARIO, PARA HACER INGRESO, DE MANERA FLUIDA Y SIN ERRORES».

Qué hace:
- Botón circular (+) abajo a la derecha (#pr-fab-ingreso) visible en Inicio, Pacientes, Estudio y Más de la página
  principal para las 15 especialidades y los 3 perfiles (en Estudiante crea un caso de práctica marcado).
- Abre la hoja «Nuevo ingreso» (#pr-ingreso) con «Escríbelo todo junto» (core/ra-captura-1.0.js, sin IA ni internet),
  ficha completa, alergias conectadas a las clases RIS, antecedentes, signos vitales con IMC en vivo, exploración
  física, estudios, diagnóstico CIE-10, plan y pronóstico.
- Guarda al paciente y su Historia clínica NOM-004 cifrados en el Expediente (saveHcRecord), con dos salidas:
  «Guardar ingreso» (abre el Expediente listo para PDF/receta) y «Guardar y abrir <App>» (abre la especialidad
  elegida con el paciente ya cargado).
- Sin cambios de dosis, criterios clínicos ni claves nuevas de almacenamiento.
- Recalcula las 5 huellas SHA-256 en apps/receta/sw.js.

Uso:  python herramientas/parches/patch_receta_v1.74.py
"""
import hashlib
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, ROOT

VIEJA, NUEVA = "1.73", "1.74"

# 1. apps/receta/index.html
d = Doc("apps/receta/index.html")
if ("v%s</span></h1>" % VIEJA) in d.txt:
    d.rep("v%s</span></h1>" % VIEJA, "v%s</span></h1>" % NUEVA, 1)
    d.rep("Autodiagnóstico determinístico (191 pruebas)", "Autodiagnóstico determinístico (192 pruebas)", 1)
    d.rep("Ejecutar pruebas (191)</button>", "Ejecutar pruebas (192)</button>", 1)
    n = d.txt.count("?v=" + VIEJA)
    assert n == 8, n
    d.rep("?v=" + VIEJA, "?v=" + NUEVA, n)
    d.rep(
        '  <link rel="preload" as="script" href="../../core/ra-qr-1.0.js" />\n',
        '  <link rel="preload" as="script" href="../../core/ra-qr-1.0.js" />\n  <link rel="preload" as="script" href="../../core/ra-captura-1.0.js" />\n',
        1,
    )
    d.rep(
        '  <script src="../../core/ra-qr-1.0.js"></script>\n',
        '  <script src="../../core/ra-qr-1.0.js"></script>\n  <script src="../../core/ra-captura-1.0.js"></script>\n',
        1,
    )
    d.rep(
        '          edad: r.edad === "" || r.edad == null ? "" : String(r.edad),\n',
        '          edad: r.edad === "" || r.edad == null ? "" : String(r.edad),\n          ...(r.edadMeses !== "" && r.edadMeses != null ? { edadMeses: String(r.edadMeses) } : {}),\n',
        1,
    )
    d.rep(
        '          return rec;\n        },\n        sembrar:',
        '          return rec;\n        },\n        guardarHc: async (pxId, docInput) => {\n          const px = statePacientes.find((p) => p.id === pxId);\n          if (!px) throw new Error("Selecciona un paciente.");\n          const saved = await saveHcRecord(px, docInput);\n          activePxId = px.id; renderAll();\n          return saved;\n        },\n        sembrar:',
        1,
    )
    d.save()

# 2. apps/receta/selftest.js
s = Doc("apps/receta/selftest.js")
if "192. v1.74" not in s.txt:
    s.rep(
        '        t("188. v1.70 La página adelanta la descarga de sus 10 archivos, con la misma dirección que los pide", () => {\n          const pide = [...document.querySelectorAll("script[src]")].map((x) => x.getAttribute("src")), antes = [...document.querySelectorAll(\'link[rel="preload"][as="script"]\')].map((x) => x.getAttribute("href"));\n          return antes.length === 10 && antes.every((x) => pide.includes(x)) && document.documentElement.dataset.pr !== "espera";\n        });',
        '        t("188. v1.70 La página adelanta la descarga de sus 11 archivos, con la misma dirección que los pide", () => {\n          const pide = [...document.querySelectorAll("script[src]")].map((x) => x.getAttribute("src")), antes = [...document.querySelectorAll(\'link[rel="preload"][as="script"]\')].map((x) => x.getAttribute("href"));\n          return antes.length === 11 && antes.every((x) => pide.includes(x)) && document.documentElement.dataset.pr !== "espera";\n        });',
        1,
    )
    s.rep(
        '        const passCount = res.filter((x) => x.pass).length;\n        const fails = res.filter',
        '''        t("192. v1.74 Botón (+) de Nuevo ingreso en la página principal: valida rangos, mapea alergias RIS y arma HC NOM-004 válida", () => {
          const U = window.RAPrincipal && window.RAPrincipal.util;
          if (!U || !window.RACaptura || !$("pr-fab-ingreso") || !$("pr-ingreso")) return false;
          const al = U.mapAlergiasIngreso(window.RACaptura.leer("Rosa Pérez 61 F 58 kg alergia penicilina y látex neumonía"));
          const eVacio = U.validarIngreso({ nombres: "", apellidos: "" });
          const eRango = U.validarIngreso({ nombres: "Ana", apellidos: "Ruiz", peso: "999", ta: "mal", alergiaEstado: "si", alergiasClases: [], alergiasTexto: "" });
          const fOk = { nombres: "Rosa", apellidos: "Pérez López", edad: "61", edadUnidad: "a", sexo: "F", peso: "58", talla: "155", cama: "Cama 4", servicio: "Medicina Interna", motivo: "Disnea", pa: "3 días de evolución", alergiaEstado: "si", alergiasClases: ["betalactamico_penicilina"], alergiasTexto: "látex", cronicas: ["HAS"], ta: "130/80", fc: "92", fr: "22", temp: "38.1", spo2: "93", dx: "Neumonía", cie10: "J18.9", plan: "Ceftriaxona y oxígeno", pron: "Reservado a evolución", negResto: true, efOk: true };
          const hc = window.RAHC.normalizar(Object.assign(window.RAHC.nuevo({ app: "receta", appVersion: "1.74", fichaId: "px_ni", nombre: "Rosa Pérez López", iniciales: "RPL", edad: 61, sexo: "F", folio: "HC-000192" }), U.armarHcIngreso(fOk, "2026-12-26", "mi", ALLERGY_CLASSES)));
          return al.estado === "si" && al.clases.includes("betalactamico_penicilina") && /látex/i.test(al.texto) &&
            eVacio.length === 1 && eRango.length === 3 && U.validarIngreso(fOk).length === 0 &&
            window.RAHC.validar(hc).ok && hc.app.alergias.estado === "positivo" && hc.exploracion.signos.imc === 24.1 && hc.diagnosticos[0].cie10.codigo === "J18.9" && hc.sistemas.cardiovascular.estado === "negado";
        });
        const passCount = res.filter((x) => x.pass).length;
        const fails = res.filter''',
        1,
    )
    s.save()

# 3. apps/receta/sw.js (versión, CORE_ASSETS y huellas)
w = Doc("apps/receta/sw.js")
if ("para Recetario v" + VIEJA) in w.txt:
    w.rep("para Recetario v" + VIEJA, "para Recetario v" + NUEVA, 1)
    w.rep('const CACHE_NAME = "receta-assist-v%s";' % VIEJA, 'const CACHE_NAME = "receta-assist-v%s";' % NUEVA, 1)
    w.rep('const V = "?v=%s";' % VIEJA, 'const V = "?v=%s";' % NUEVA, 1)
    w.rep(
        '  "../../core/ra-qr-1.0.js"\n];',
        '  "../../core/ra-qr-1.0.js",\n  "../../core/ra-captura-1.0.js"\n];',
        1,
    )
    w.save()

# 4. index.html (Hub)
h = Doc("index.html")
if '          appName: "Recetario",\n          version: "v%s",' % VIEJA in h.txt:
    h.rep(
        '          appName: "Recetario",\n          version: "v%s",' % VIEJA,
        '          appName: "Recetario",\n          version: "v%s",' % NUEVA,
        1,
    )
    h.rep('"CIE-10 offline", "189 pruebas"', '"CIE-10 offline", "192 pruebas"', 1)
    h.save()

# 5. pruebas/e2e_ra.cjs
e2e = Doc("pruebas/e2e_ra.cjs")
if "receta-assist-v" + VIEJA in e2e.txt:
    e2e.rep("Recetario v" + VIEJA, "Recetario v" + NUEVA, 2)
    e2e.rep("191/191 pruebas", "192/192 pruebas", 1)
    e2e.rep(r"191\/191 pruebas", r"192\/192 pruebas", 1)
    e2e.rep("receta-assist-v" + VIEJA, "receta-assist-v" + NUEVA, 1)
    e2e.save()

# 6. CLAUDE.md
cl = Doc("CLAUDE.md")
if "| receta | Recetario | v%s | 191 |" % VIEJA in cl.txt:
    cl.rep(
        "| receta | Recetario | v%s | 191 | Propia offline-first (" % VIEJA,
        "| receta | Recetario | v%s | 192 | Propia offline-first (**botón (+) de Nuevo ingreso en la página principal para las 15 especialidades** [v1.74: `#pr-fab-ingreso` + hoja `#pr-ingreso` con «Escríbelo todo junto» `RACaptura 1.0`, alergias RIS, signos vitales con IMC, CIE-10, guarda paciente e Historia clínica NOM-004 cifrados y abre Expediente o la app elegida; fila 132] + " % NUEVA,
        1,
    )
    cl.save()


def huella(f):
    with io.open(os.path.join(ROOT, "apps/receta", f), encoding="utf-8") as a:
        return hashlib.sha256(a.read().encode("utf-8")).hexdigest()[:12]


w = Doc("apps/receta/sw.js")
vieja = [x for x in w.txt.split("\n") if x.startswith("// catalogo.js ")][0]
nueva = "// " + " · ".join("%s %s" % (f, huella(f)) for f in ("catalogo.js", "plantillas.js", "selftest.js", "principal.js", "principal.css"))
if vieja != nueva:
    w.rep(vieja, nueva, 1)
    w.save()
print("ok Recetario v%s · huellas actualizadas" % NUEVA)
