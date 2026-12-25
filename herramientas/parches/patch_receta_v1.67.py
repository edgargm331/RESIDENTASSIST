# -*- coding: utf-8 -*-
"""Recetario v1.67 + MG Assist v1.28 · Ampliación masiva de plantillas de recetas (65 -> 222 en 15 especialidades).

Integra las 29 plantillas pendientes de la fila 125 (20 dic 2026: Oftalmo +4, ORL +4, MI +4, Cx +4,
Psiq +4, Geri +4 y Pediatría +5) y añade 128 plantillas nuevas basadas en guías clínicas vigentes y
protocolos de Urgencias, Medicina General, Pediatría (por peso), Medicina Interna, Gastroenterología,
Neurología, Urología, Ginecología y Obstetricia, Dermatología, ORL, Oftalmología, Traumatología y
Ortopedia, Cirugía General, Psiquiatría y Geriatría.

Resultado final en apps/receta/plantillas.js (compartido por Recetario y MG Assist):
  - 15 especialidades (11 existentes + Urgencias [egreso], Gastroenterología, Neurología y Urología)
  - 222 plantillas totales (194 de adulto + 28 pediátricas calculadas por peso)
  - 0 fármacos Grupo I, 0 sobredosis ni duplicidad AINE/anticoagulante en paciente sin factores de riesgo,
    dosis canónicas de docs/DOSIS-CANONICAS.md conservadas sin alteración.

Sube versión de Recetario (v1.66 -> v1.67, 175 pruebas, caché receta-assist-v1.67 con huellas SHA-256)
y de MG Assist (v1.27 -> v1.28, 164 pruebas, caché mg-assist-v1.28).

Uso:  python herramientas/parches/patch_receta_v1.67.py
"""
import hashlib
import io
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, ROOT


def sha12(rel):
    raw = io.open(os.path.join(ROOT, rel), "r", encoding="utf-8", newline="").read()
    raw = raw.replace("\r\n", "\n")
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12]


def fmt_js_item(it):
    parts = []
    for k in ("catId", "pres", "via", "dosis", "uni", "mgToma", "freqH", "dias", "cant", "ind", "ped"):
        if k in it:
            parts.append("%s: %s" % (k, json.dumps(it[k], ensure_ascii=False)))
    return "{ " + ", ".join(parts) + " }"


def fmt_js_tpl(t):
    head = []
    for k in ("id", "esp", "ped", "minAgeMonths", "nombre", "grupo", "tags"):
        if k in t:
            head.append("%s: %s" % (k, json.dumps(t[k], ensure_ascii=False)))
    lines = ["    { " + ", ".join(head) + ","]
    lines.append(
        "      diag: %s, cie10: %s, pob: %s,"
        % (
            json.dumps(t["diag"], ensure_ascii=False),
            json.dumps(t["cie10"], ensure_ascii=False),
            json.dumps(t["pob"], ensure_ascii=False),
        )
    )
    lines.append("      fuente: %s," % json.dumps(t["fuente"], ensure_ascii=False))
    if len(t["items"]) == 1:
        lines.append("      items: [%s]," % fmt_js_item(t["items"][0]))
    else:
        lines.append("      items: [")
        for idx, it in enumerate(t["items"]):
            comma = "," if idx < len(t["items"]) - 1 else ""
            lines.append("        %s%s" % (fmt_js_item(it), comma))
        lines.append("      ],")
    if t.get("opc"):
        if len(t["opc"]) == 1:
            lines.append("      opc: [%s]," % fmt_js_item(t["opc"][0]))
        else:
            lines.append("      opc: [")
            for idx, it in enumerate(t["opc"]):
                comma = "," if idx < len(t["opc"]) - 1 else ""
                lines.append("        %s%s" % (fmt_js_item(it), comma))
            lines.append("      ],")
    lines.append("      indic: %s }" % json.dumps(t["indic"], ensure_ascii=False))
    return "\n".join(lines)


# ---------- 1. apps/receta/plantillas.js ----------
with io.open(os.path.join(ROOT, "herramientas/parches/plantillas_v1.67_datos.json"), "r", encoding="utf-8") as f:
    DATOS = json.load(f)

p = Doc("apps/receta/plantillas.js")
p.rep(
    """/* Plantillas por padecimiento y especialidad para Recetario Resident Assist (v1.23).
   100 % offline. Las plantillas integradas copian esquemas ya existentes en MG, Pedi, ORL,
   Derma, Oftalmo, GyO, TyO, MI, Cx, Psiq y Geri Assist (docs/DECISIONES-MEDICO.md).
   Se cargan como borrador editable; Recetario recalcula alergias, TFG, embarazo y topes. */""",
    """/* Plantillas por padecimiento y especialidad para Recetario Resident Assist (v1.67).
   100 % offline (compartido con MG Assist). 15 especialidades · 222 plantillas (194 adulto + 28 pediátricas).
   Conserva las 65 plantillas base + las 29 de la fila 125 (20 dic 2026) + 128 nuevas basadas en guías
   clínicas vigentes y protocolos de Urgencias (docs/DECISIONES-MEDICO.md filas 125 y 127).
   Se cargan como borrador editable; Recetario recalcula alergias, TFG, embarazo y topes. */""",
    1,
)

p.rep(
    """  var ESPECIALIDADES = [
    { id: "mg", nombre: "Medicina General", corto: "MG" },
    { id: "pedi", nombre: "Pediatría (por peso)", corto: "Pediatría" },
    { id: "orl", nombre: "Otorrinolaringología", corto: "ORL" },
    { id: "derma", nombre: "Dermatología", corto: "Derma" },
    { id: "oftalmo", nombre: "Oftalmología", corto: "Oftalmo" },
    { id: "gyo", nombre: "Ginecología y Obstetricia", corto: "GyO" },
    { id: "tyo", nombre: "Traumatología y Ortopedia", corto: "TyO" },
    { id: "mi", nombre: "Medicina Interna", corto: "MI" },
    { id: "cx", nombre: "Cirugía General", corto: "Cirugía" },
    { id: "psiq", nombre: "Psiquiatría", corto: "Psiq" },
    { id: "geri", nombre: "Geriatría", corto: "Geriatría" }
  ];""",
    """  var ESPECIALIDADES = [
    { id: "mg", nombre: "Medicina General", corto: "MG" },
    { id: "pedi", nombre: "Pediatría (por peso)", corto: "Pediatría" },
    { id: "urg", nombre: "Urgencias (egreso)", corto: "Urgencias" },
    { id: "mi", nombre: "Medicina Interna", corto: "MI" },
    { id: "gastro", nombre: "Gastroenterología", corto: "Gastro" },
    { id: "neuro", nombre: "Neurología", corto: "Neuro" },
    { id: "uro", nombre: "Urología", corto: "Urología" },
    { id: "gyo", nombre: "Ginecología y Obstetricia", corto: "GyO" },
    { id: "derma", nombre: "Dermatología", corto: "Derma" },
    { id: "orl", nombre: "Otorrinolaringología", corto: "ORL" },
    { id: "oftalmo", nombre: "Oftalmología", corto: "Oftalmo" },
    { id: "tyo", nombre: "Traumatología y Ortopedia", corto: "TyO" },
    { id: "cx", nombre: "Cirugía General", corto: "Cirugía" },
    { id: "psiq", nombre: "Psiquiatría", corto: "Psiq" },
    { id: "geri", nombre: "Geriatría", corto: "Geriatría" }
  ];""",
    1,
)

extra_ad = (
    "\n\n    /* ===================== AMPLIACIÓN FILA 125 (24 adulto) ===================== */\n"
    + ",\n".join(fmt_js_tpl(t) for t in DATOS["fila125_adulto"])
    + ",\n\n    /* ===================== AMPLIACIÓN v1.67 · FILA 127 (114 adulto · 14 esp.) ===================== */\n"
    + ",\n".join(fmt_js_tpl(t) for t in DATOS["v167_adulto"])
)

p.rep(
    """      indic: "Fisioterapia suave y calor local; no combinar con analgésicos de venta libre que contengan paracetamol o AINEs.\\nAcudir a Urgencias si: dolor súbito incapacitante, debilidad nueva, fiebre o sangre en evacuaciones." }
  ];""",
    """      indic: "Fisioterapia suave y calor local; no combinar con analgésicos de venta libre que contengan paracetamol o AINEs.\\nAcudir a Urgencias si: dolor súbito incapacitante, debilidad nueva, fiebre o sangre en evacuaciones." },"""
    + extra_ad
    + "\n  ];",
    1,
)

p.rep(
    "  /* v1.12 · Plantillas pediátricas por peso (exactamente 9; dosis de Pedi Assist). */",
    "  /* v1.12 -> v1.67 · Plantillas pediátricas por peso (28; dosis de Pedi Assist y guías vigentes). */",
    1,
)

extra_ped = (
    "\n\n    /* v1.24 · ampliación (fila 125): 5 plantillas pediátricas más */\n"
    + ",\n".join(fmt_js_tpl(t) for t in DATOS["fila125_ped"])
    + ",\n\n    /* v1.67 · ampliación (fila 127): 14 plantillas pediátricas más */\n"
    + ",\n".join(fmt_js_tpl(t) for t in DATOS["v167_ped"])
)

p.rep(
    """      indic: "Evitar humo y alérgenos; usar siempre aerocámara.\\nAcudir a Urgencias si: respira muy rápido o con esfuerzo, se le hunden las costillas, no puede hablar o comer, labios morados o el salbutamol no le alivia cada 4 h." }
  ];""",
    """      indic: "Evitar humo y alérgenos; usar siempre aerocámara.\\nAcudir a Urgencias si: respira muy rápido o con esfuerzo, se le hunden las costillas, no puede hablar o comer, labios morados o el salbutamol no le alivia cada 4 h." },"""
    + extra_ped
    + "\n  ];",
    1,
)
p.save()

# ---------- 2. apps/receta/index.html ----------
rh = Doc("apps/receta/index.html")
rh.rep('<h1>Recetario <span class="spec-pill">v1.66</span></h1>', '<h1>Recetario <span class="spec-pill">v1.67</span></h1>', 1)
rh.rep("Autodiagnóstico determinístico (174 pruebas)", "Autodiagnóstico determinístico (175 pruebas)", 1)
rh.rep("Ejecutar pruebas (174)</button>", "Ejecutar pruebas (175)</button>", 1)
rh.rep('  <script src="./catalogo.js?v=1.66"></script>\n  <script src="./plantillas.js?v=1.66"></script>',
       '  <script src="./catalogo.js?v=1.67"></script>\n  <script src="./plantillas.js?v=1.67"></script>', 1)
rh.rep('          s.src = "./selftest.js?v=1.66";', '          s.src = "./selftest.js?v=1.67";', 1)
rh.save()

# ---------- 3. apps/receta/selftest.js ----------
rs = Doc("apps/receta/selftest.js")
rs.rep(
    "          return RX_PLANTILLAS_PED.length === 9 && RX_PLANTILLAS_PED.every((P) => {",
    "          return RX_PLANTILLAS_PED.length === 28 && RX_PLANTILLAS_PED.every((P) => {",
    1,
)
rs.rep(
    '''        t("101. v1.23: plantillas.js carga 11 especialidades y 65 plantillas totales (56 adulto + 9 ped) con campo esp válido", () => {
          const todas = RX_PLANTILLAS.concat(RX_PLANTILLAS_PED);
          const ids = new Set(todas.map((x) => x.id));
          return RX_ESPECIALIDADES.length === 11 && RX_PLANTILLAS.length === 56 && RX_PLANTILLAS_PED.length === 9 &&
            ids.size === 65 && todas.every((x) => RX_ESP_MAP.has(x.esp));
        });

        t("102. v1.23: selector de especialidad (#rx-tpl-esp) filtra Dermatología, GyO, TyO y Pediatría sin mezclar", () => {
          const prevK = tplKind, prevE = tplEsp, prevQ = $("rx-tpl-q").value;
          try {
            $("rx-tpl-q").value = ""; tplKind = "todas";
            tplEsp = "derma"; renderTplList();
            const nDerma = $("rx-tpl-list").querySelectorAll(".cat-row").length;
            const hayHead = $("rx-tpl-list").querySelectorAll(".tpl-esp-head").length;
            tplEsp = "tyo"; renderTplList();
            const nTyo = $("rx-tpl-list").querySelectorAll(".cat-row").length;
            tplEsp = "pedi"; tplKind = "ped"; renderTplList();
            const nPed = $("rx-tpl-list").querySelectorAll(".cat-row").length;
            tplEsp = "todas"; tplKind = "todas"; renderTplList();
            const nAllHead = $("rx-tpl-list").querySelectorAll(".tpl-esp-head").length;
            return nDerma === 7 && hayHead === 0 && nTyo === 7 && nPed === 9 && nAllHead === 11 && $("rx-tpl-esp").options.length === 12;
          } finally { $("rx-tpl-q").value = prevQ; tplKind = prevK; tplEsp = prevE; renderTplList(); }
        });''',
    '''        t("101. v1.23/v1.67: plantillas.js carga 15 especialidades y 222 plantillas totales (194 adulto + 28 ped) con campo esp válido", () => {
          const todas = RX_PLANTILLAS.concat(RX_PLANTILLAS_PED);
          const ids = new Set(todas.map((x) => x.id));
          return RX_ESPECIALIDADES.length === 15 && RX_PLANTILLAS.length === 194 && RX_PLANTILLAS_PED.length === 28 &&
            ids.size === 222 && todas.every((x) => RX_ESP_MAP.has(x.esp));
        });

        t("102. v1.23/v1.67: selector de especialidad (#rx-tpl-esp) filtra Dermatología, TyO, Urgencias, Gastro, Neuro, Uro y Pediatría sin mezclar", () => {
          const prevK = tplKind, prevE = tplEsp, prevQ = $("rx-tpl-q").value;
          try {
            $("rx-tpl-q").value = ""; tplKind = "todas";
            tplEsp = "derma"; renderTplList();
            const nDerma = $("rx-tpl-list").querySelectorAll(".cat-row").length;
            const hayHead = $("rx-tpl-list").querySelectorAll(".tpl-esp-head").length;
            tplEsp = "tyo"; renderTplList();
            const nTyo = $("rx-tpl-list").querySelectorAll(".cat-row").length;
            tplEsp = "urg"; renderTplList();
            const nUrg = $("rx-tpl-list").querySelectorAll(".cat-row").length;
            tplEsp = "pedi"; tplKind = "ped"; renderTplList();
            const nPed = $("rx-tpl-list").querySelectorAll(".cat-row").length;
            tplEsp = "todas"; tplKind = "todas"; renderTplList();
            const nAllHead = $("rx-tpl-list").querySelectorAll(".tpl-esp-head").length;
            return nDerma === 15 && hayHead === 0 && nTyo === 13 && nUrg === 12 && nPed === 28 && nAllHead === 15 && $("rx-tpl-esp").options.length === 16;
          } finally { $("rx-tpl-q").value = prevQ; tplKind = prevK; tplEsp = prevE; renderTplList(); }
        });''',
    1,
)
rs.rep(
    '''        t("174. v1.66 Marca 2.1: una sola voz, sin letra de máquina ni mayúsculas forzadas", () => { const s = getComputedStyle(document.body).getPropertyValue("--mono"), m = document.querySelector(".mini-label, .metric-label, .tag"); return /Commissioner/.test(s) && (!m || getComputedStyle(m).textTransform === "none"); });''',
    '''        t("174. v1.66 Marca 2.1: una sola voz, sin letra de máquina ni mayúsculas forzadas", () => { const s = getComputedStyle(document.body).getPropertyValue("--mono"), m = document.querySelector(".mini-label, .metric-label, .tag"); return /Commissioner/.test(s) && (!m || getComputedStyle(m).textTransform === "none"); });
        t("175. v1.67 Ampliación plantillas: 222 plantillas en 15 especialidades (incluye Urgencias, Gastro, Neuro y Urología) sin alertas rojas en paciente sano", () => {
          const pxAd = { edad: 40, peso: 70, alergiasClases: [], alergiasTexto: "" };
          const pxPed = { edad: 3, peso: 12, alergiasClases: [], alergiasTexto: "" };
          const nuevasEsp = ["urg", "gastro", "neuro", "uro"].every((id) => RX_ESP_MAP.has(id) && RX_PLANTILLAS.filter((x) => x.esp === id).length >= 10);
          const adSinRojo = RX_PLANTILLAS.every((tp) => {
            const base = tplItems(tp);
            if (base.omitidos.length || evalRecetaAlerts(base.items, pxAd).red.length) return false;
            if (tp.opc && tp.opc.length) {
              const con = tplItems(tplConOpc(tp, tp.opc.map((_, i) => i)));
              if (con.omitidos.length || evalRecetaAlerts(con.items, pxAd).red.length) return false;
            }
            return true;
          });
          const pedSinRojo = RX_PLANTILLAS_PED.every((tp) => {
            const m = tplPedMaterializar(tp, 12, 36);
            if (!m) return false;
            const r = tplItems(m);
            return r.omitidos.length === 0 && evalRecetaAlerts(r.items, pxPed).red.length === 0;
          });
          return nuevasEsp && adSinRojo && pedSinRojo;
        });''',
    1,
)
rs.save()

# ---------- 4. apps/receta/sw.js (con huellas SHA-256 reales) ----------
H = {f: sha12("apps/receta/" + f) for f in ("catalogo.js", "plantillas.js", "selftest.js")}
rsw = Doc("apps/receta/sw.js")
rsw.rep("// sw.js — Service Worker Offline-First para Recetario v1.66 (residentassist.app/apps/receta/)",
        "// sw.js — Service Worker Offline-First para Recetario v1.67 (residentassist.app/apps/receta/)", 1)
rsw.rep('const CACHE_NAME = "receta-assist-v1.66";', 'const CACHE_NAME = "receta-assist-v1.67";', 1)
rsw.rep('const V = "?v=1.66";', 'const V = "?v=1.67";', 1)
rsw.rep("// catalogo.js c28ceeb6383e · plantillas.js 6cc670f3014e · selftest.js 057b5d7042fe",
        "// catalogo.js %(catalogo.js)s · plantillas.js %(plantillas.js)s · selftest.js %(selftest.js)s" % H, 1)
rsw.save()

# ---------- 5. apps/mg/index.html ----------
mh = Doc("apps/mg/index.html")
mh.rep("MG Assist v1.27", "MG Assist v1.28", 3)
mh.rep('<span class="spec-pill">MG · v1.27</span>', '<span class="spec-pill">MG · v1.28</span>', 1)
mh.rep('version: "1.27", prefix:', 'version: "1.28", prefix:', 1)
mh.rep("(163 pruebas)", "(164 pruebas)", 1)
mh.rep("Ejecutar pruebas (163)", "Ejecutar pruebas (164)", 1)
mh.save()

# ---------- 6. apps/mg/selftest.js ----------
ms = Doc("apps/mg/selftest.js")
ms.rep(
    '''          ["v1.6.12 Plantillas: carga 65 plantillas en 11 especialidades (56 adulto + 9 pediatría), #mg-tpl-esp con 12 opciones (Derma 7, TyO 7) y entradas en JUMP_ITEMS", () => {
            const sel = $("mg-tpl-esp");
            if (!sel || sel.options.length !== 12 || MG_TPL_ESPS.length !== 11 || MG_TPL_ADULTO.length !== 56 || MG_TPL_PED.length !== 9) return false;
            sel.value = "derma"; mgRenderPlantillas();
            const dermaN = document.querySelectorAll("#mg-tpl-list .mg-tpl-row").length;
            sel.value = "tyo"; mgRenderPlantillas();
            const tyoN = document.querySelectorAll("#mg-tpl-list .mg-tpl-row").length;
            sel.value = "todas"; mgRenderPlantillas();
            return dermaN === 7 && tyoN === 7 && JUMP_ITEMS.some((x) => /Acné leve a moderado/i.test(x.lbl));
          }],''',
    '''          ["v1.6.12/v1.28 Plantillas: carga 222 plantillas en 15 especialidades (194 adulto + 28 pediatría), #mg-tpl-esp con 16 opciones (Derma 15, TyO 13) y entradas en JUMP_ITEMS", () => {
            const sel = $("mg-tpl-esp");
            if (!sel || sel.options.length !== 16 || MG_TPL_ESPS.length !== 15 || MG_TPL_ADULTO.length !== 194 || MG_TPL_PED.length !== 28) return false;
            sel.value = "derma"; mgRenderPlantillas();
            const dermaN = document.querySelectorAll("#mg-tpl-list .mg-tpl-row").length;
            sel.value = "tyo"; mgRenderPlantillas();
            const tyoN = document.querySelectorAll("#mg-tpl-list .mg-tpl-row").length;
            sel.value = "todas"; mgRenderPlantillas();
            return dermaN === 15 && tyoN === 13 && JUMP_ITEMS.some((x) => /Acné leve a moderado/i.test(x.lbl));
          }],''',
    1,
)
ms.rep(
    '''          ["v1.27 Marca 2.1: una sola voz, sin letra de máquina ni mayúsculas forzadas", () => { const s = getComputedStyle(document.body).getPropertyValue("--mono"), m = document.querySelector(".mini-label, .metric-label, .tag"); return /Commissioner/.test(s) && (!m || getComputedStyle(m).textTransform === "none"); }]
        ];''',
    '''          ["v1.27 Marca 2.1: una sola voz, sin letra de máquina ni mayúsculas forzadas", () => { const s = getComputedStyle(document.body).getPropertyValue("--mono"), m = document.querySelector(".mini-label, .metric-label, .tag"); return /Commissioner/.test(s) && (!m || getComputedStyle(m).textTransform === "none"); }],
          ["v1.28 Plantillas ampliadas: #mg-tpl-esp filtra las 4 especialidades nuevas (Urgencias, Gastro, Neuro y Urología) y carga borrador", () => {
            const sel = $("mg-tpl-esp");
            if (!sel) return false;
            const prev = sel.value;
            try {
              const cnts = {};
              ["urg", "gastro", "neuro", "uro"].forEach((e) => { sel.value = e; mgRenderPlantillas(); cnts[e] = document.querySelectorAll("#mg-tpl-list .mg-tpl-row").length; });
              return cnts.urg === 12 && cnts.gastro === 12 && cnts.neuro === 11 && cnts.uro === 10 &&
                JUMP_ITEMS.some((x) => /Cólico nefrítico/i.test(x.lbl)) && JUMP_ITEMS.some((x) => /Helicobacter pylori/i.test(x.lbl));
            } finally { sel.value = prev; mgRenderPlantillas(); }
          }]
        ];''',
    1,
)
ms.save()

# ---------- 7. apps/mg/sw.js ----------
msw = Doc("apps/mg/sw.js")
msw.rep('const CACHE_NAME = "mg-assist-v1.27";', 'const CACHE_NAME = "mg-assist-v1.28";', 1)
msw.rep("MG Assist v1.27", "MG Assist v1.28", 1)
msw.save()

# ---------- 8. index.html (Hub SPECIALTIES cards) ----------
hub = Doc("index.html")
i = hub.txt.index('          id: "mg",')
j = hub.txt.index("\n        {\n          id:", i)
blk_mg = hub.txt[i:j]
assert blk_mg.count('version: "v1.27"') == 1 and blk_mg.count('"65 plantillas · 11 esp."') == 1 and blk_mg.count('"163 pruebas"') == 1
hub.txt = (
    hub.txt[:i]
    + blk_mg.replace('version: "v1.27"', 'version: "v1.28"')
    .replace('"65 plantillas · 11 esp."', '"222 plantillas · 15 esp."')
    .replace('"163 pruebas"', '"164 pruebas"')
    + hub.txt[j:]
)
i = hub.txt.index('          id: "receta",')
j = hub.txt.index("\n        {\n          id:", i)
blk_rx = hub.txt[i:j]
assert blk_rx.count('version: "v1.66"') == 1 and blk_rx.count("65 plantillas por padecimiento en 11 especialidades") == 1 and blk_rx.count('"65 plantillas · 11 esp."') == 1 and blk_rx.count('"174 pruebas"') == 1
hub.txt = (
    hub.txt[:i]
    + blk_rx.replace('version: "v1.66"', 'version: "v1.67"')
    .replace("65 plantillas por padecimiento en 11 especialidades", "222 plantillas por padecimiento en 15 especialidades")
    .replace('"65 plantillas · 11 esp."', '"222 plantillas · 15 esp."')
    .replace('"174 pruebas"', '"175 pruebas"')
    + hub.txt[j:]
)
hub.save()

# ---------- 9. pruebas/receta-plantillas.test.cjs ----------
ut = Doc("pruebas/receta-plantillas.test.cjs")
ut.rep(
    '''test("plantillas: 11 especialidades, 56 de adulto + 9 pediátricas = 65 con IDs únicos", () => {
  const { esps, adulto, ped } = loadRecetaData();
  assert.strictEqual(esps.length, 11);
  assert.strictEqual(adulto.length, 56);
  assert.strictEqual(ped.length, 9);
  const todas = adulto.concat(ped);
  assert.strictEqual(todas.length, 65);
  const espIds = new Set(esps.map((e) => e.id));
  const tplIds = new Set(todas.map((t) => t.id));
  assert.strictEqual(tplIds.size, 65);
  todas.forEach((t) => {
    assert.ok(espIds.has(t.esp), "especialidad inválida en " + t.id + ": " + t.esp);
  });
  esps.forEach((e) => {
    const n = todas.filter((t) => t.esp === e.id).length;
    assert.ok(n >= 3, "especialidad con pocas plantillas (" + e.id + "): " + n);
  });
});''',
    '''test("plantillas: 15 especialidades, 194 de adulto + 28 pediátricas = 222 con IDs únicos", () => {
  const { esps, adulto, ped } = loadRecetaData();
  assert.strictEqual(esps.length, 15);
  assert.strictEqual(adulto.length, 194);
  assert.strictEqual(ped.length, 28);
  const todas = adulto.concat(ped);
  assert.strictEqual(todas.length, 222);
  const espIds = new Set(esps.map((e) => e.id));
  const tplIds = new Set(todas.map((t) => t.id));
  assert.strictEqual(tplIds.size, 222);
  for (const nueva of ["urg", "gastro", "neuro", "uro"]) {
    assert.ok(espIds.has(nueva), "falta especialidad nueva: " + nueva);
  }
  todas.forEach((t) => {
    assert.ok(espIds.has(t.esp), "especialidad inválida en " + t.id + ": " + t.esp);
  });
  esps.forEach((e) => {
    const n = todas.filter((t) => t.esp === e.id).length;
    assert.ok(n >= 10, "especialidad con pocas plantillas (" + e.id + "): " + n);
  });
});''',
    1,
)
ut.rep(
    '''  assert.ok(!find("psiq_tag").items.some((i) => i.catId === "clonazepam"));
  assert.ok(find("psiq_tag").opc.some((i) => i.catId === "clonazepam"));
});''',
    '''  assert.ok(!find("psiq_tag").items.some((i) => i.catId === "clonazepam"));
  assert.ok(find("psiq_tag").opc.some((i) => i.catId === "clonazepam"));
});

test("plantillas: sin sobredosis diarias, sin AINE sistémico duplicado, sin doble anticoagulante ni nitrato+PDE5", () => {
  const { cat, adulto, ped } = loadRecetaData();
  const map = new Map(cat.map((m) => [m.id, m]));
  const parseTope = (t) => {
    if (!t) return null;
    const s = String(t).replace(/,/g, "");
    let m = s.match(/(\\d+(?:\\.\\d+)?)\\s*g\\/d[ií]a/i);
    if (m) return Number(m[1]) * 1000;
    m = s.match(/(\\d+(?:\\.\\d+)?)\\s*mg\\/d[ií]a/i);
    return m ? Number(m[1]) : null;
  };
  const NIT = new Set(["isosorbida_dinitrato", "isosorbida_mononitrato"]);
  const PDE = new Set(["sildenafil", "tadalafil"]);
  const AC = new Set(["enoxaparina", "heparina", "rivaroxaban", "apixaban", "dabigatran", "acenocumarol", "warfarina"]);
  const checkSet = (id, items) => {
    let ainesSys = 0, paraDia = 0;
    const nit = [], pde = [], ac = [];
    items.forEach((it) => {
      const c = map.get(it.catId);
      const isSys = /\\b(oral|im|iv|rectal|sublingual|sc)\\b/i.test(c.vias);
      if ((c.al || []).includes("aine") && isSys) ainesSys++;
      if (NIT.has(c.id)) nit.push(c.id);
      if (PDE.has(c.id)) pde.push(c.id);
      if (AC.has(c.id) && !ac.includes(c.id)) ac.push(c.id);
      const mgDia = Number(it.mgToma) > 0 ? Number(it.mgToma) * (24 / Number(it.freqH)) : 0;
      if (c.id === "paracetamol") paraDia += mgDia;
      const tope = c.id === "amoxiclav" ? 3000 : parseTope(c.tope);
      if (tope && mgDia > tope && c.id !== "paracetamol") {
        assert.fail(id + " rebasa tope diario de " + c.id + ": " + mgDia + " > " + tope);
      }
      const cant = Number(it.cant) > 0 ? Math.round(Number(it.cant)) : Math.ceil((Number(it.uni) || 1) * (24 / it.freqH) * it.dias - 1e-9);
      assert.ok(cant >= 1 && cant <= 999, id + " cant fuera de rango: " + cant);
    });
    assert.ok(ainesSys <= 1, id + " duplica AINE sistémico");
    assert.ok(paraDia <= 4000, id + " rebasa 4 g/día paracetamol: " + paraDia);
    assert.ok(!(nit.length && pde.length), id + " combina nitrato + PDE5");
    assert.ok(ac.length <= 1, id + " combina doble anticoagulante");
  };
  adulto.forEach((t) => {
    checkSet(t.id, t.items);
    if (t.opc && t.opc.length) checkSet(t.id + "+opc", t.items.concat(t.opc));
  });
  ped.forEach((t) => {
    assert.ok(!t.minAgeMonths || t.minAgeMonths <= 36, t.id + " minAgeMonths > 36");
  });
});''',
    1,
)
ut.save()

# ---------- 10. pruebas/e2e_ra.cjs ----------
e = Doc("pruebas/e2e_ra.cjs")
e.rep(
    "ok('MG v1.6.12: 65 plantillas en 11 especialidades (#mg-tpl-esp Derma 7, TyO 7) y carga a receta con envío al Recetario', mgDermaN === 7 && mgTyoN === 7 && mgTplRes.selOpts === 12 && mgTplRes.items >= 1 && !mgTplRes.btnDis, JSON.stringify({ mgDermaN, mgTyoN, mgTplRes }));",
    "ok('MG v1.28: 222 plantillas en 15 especialidades (#mg-tpl-esp Derma 15, TyO 13) y carga a receta con envío al Recetario', mgDermaN === 15 && mgTyoN === 13 && mgTplRes.selOpts === 16 && mgTplRes.items >= 1 && !mgTplRes.btnDis, JSON.stringify({ mgDermaN, mgTyoN, mgTplRes }));",
    1,
)
e.rep("'mg-assist-v1.27'", "'mg-assist-v1.28'", 2)
e.rep(
    "ok('MG sin red: recarga con RACore 1.2 y 65 plantillas (56 adulto + 9 pediatría)', /^object 1\\..* 56 9 MG Assist/.test(mgOff), mgOff);",
    "ok('MG sin red: recarga con RACore 1.2 y 222 plantillas (194 adulto + 28 pediatría)', /^object 1\\..* 194 28 MG Assist/.test(mgOff), mgOff);",
    1,
)
e.rep(
    "ok('Recetario v1.66: 65 plantillas, Expediente Fase 1–4 (#modal-resultado) y 174/174 pruebas (Consultorio Lite/R1/PDE5/dosis canónicas)', recFase4Ui && tplDermaN.n === 7 && tplTyoN.n === 7 && /174\\/174 pruebas aprobadas/.test(recSelfTxt), JSON.stringify({ recFase4Ui, tplDermaN, tplTyoN, recSelfTxt: recSelfTxt.slice(0, 80) }));",
    "ok('Recetario v1.67: 222 plantillas en 15 esp., Expediente Fase 1–4 (#modal-resultado) y 175/175 pruebas (Consultorio Lite/R1/PDE5/dosis canónicas)', recFase4Ui && tplDermaN.n === 15 && tplTyoN.n === 13 && /175\\/175 pruebas aprobadas/.test(recSelfTxt), JSON.stringify({ recFase4Ui, tplDermaN, tplTyoN, recSelfTxt: recSelfTxt.slice(0, 80) }));",
    1,
)
e.rep("caches.open('receta-assist-v1.66')", "caches.open('receta-assist-v1.67')", 1)
e.rep(
    "ok('Recetario v1.62 sin red: recarga con RACore 1.1, RAHC 1.0, 403 genéricos y 56 plantillas adulto; abre sin esperar jsPDF ni CIE-10 y ambos cargan sin red desde la caché', /^object 1\\.1\\..* object 403 56 true true true$/.test(recOff), recOff);",
    "ok('Recetario v1.67 sin red: recarga con RACore 1.1, RAHC 1.0, 403 genéricos y 194 plantillas adulto; abre sin esperar jsPDF ni CIE-10 y ambos cargan sin red desde la caché', /^object 1\\.1\\..* object 403 194 true true true$/.test(recOff), recOff);",
    1,
)
e.save()

# ---------- 11. docs/DECISIONES-MEDICO.md ----------
dm = Doc("docs/DECISIONES-MEDICO.md")
dm.rep(
    "| 126 | 22 dic 2026 | MIR Assist v1.6 |",
    "| 125 | 20 dic 2026 | Recetario (`plantillas.js`, compartido con MG) · Oftalmo, ORL, MI, Cx, Psiq, Geri y Pediatría | ¿Ampliamos las plantillas de recetas? Opciones: «Las 6 más flacas + Pediatría (Recomendado)», «Solo las 6 más flacas», «Otra combinación» y, sobre dosis, «Solo de las apps ya aprobadas» | «Las 6 más flacas + Pediatría (Recomendado)» · «Solo de las apps ya aprobadas»: se agregan **29 plantillas nuevas** —Oftalmo +4, ORL +4, MI +4, Cx +4, Psiq +4, Geri +4 y Pediatría +5— para un total de **94** (`80` de adulto + `14` pediátricas por peso). Cada plantilla copia el esquema de la app ya aprobada que cita en `fuente` (Oftalmo, ORL, MI, Cx, Psiq, Geri o Pedi Assist); sin dosis nuevas sin respaldo y lo no sustentado queda fuera o marcado `POR PRECISAR`. Se publica integrada junto con la ampliación mayor de la fila 127. | `plantillas.js` · Recetario v1.67 / MG v1.28 | Sesión 20 dic 2026 |\n"
    "| 126 | 22 dic 2026 | MIR Assist v1.6 |",
    1,
)
dm.rep(
    "\n## Pendientes de decisión (no aplicar hasta que haya fila arriba)",
    "| 127 | 25 dic 2026 | Recetario `v1.67` + MG Assist `v1.28` (`apps/receta/plantillas.js`) · 15 especialidades | «NECESITAMOS AMPLIAR MUCHO MAS LAS PLANTILLAS DE LAS RECETAS» · elección del médico: «Ampliación grande (~200–220 plantillas) en las 11 especialidades + sumar Urgencias (egreso), Neurología, Gastroenterología y Urología» | Se publican las **29** plantillas de la fila 125 más **128** plantillas nuevas (**157** nuevas sobre las 65 publicadas) para llegar a **222 plantillas totales** (`194` de adulto + `28` pediátricas calculadas por peso) en **15 especialidades**: MG (`24`), Pediatría por peso (`28`), Urgencias egreso (`12`), Medicina Interna (`20`), Gastroenterología (`12`), Neurología (`11`), Urología (`10`), GyO (`15`), Dermatología (`15`), ORL (`14`), Oftalmología (`12`), TyO (`13`), Cirugía General (`12`), Psiquiatría (`12`) y Geriatría (`12`). Las 65 plantillas previas y todas las dosis canónicas de `docs/DOSIS-CANONICAS.md` quedan intactas; las nuevas se basan en protocolos de `Urg Assist`, `Pedi Assist`, `ORL Assist`, `Geri Assist` y guías clínicas vigentes citadas por nombre y año (sin Grupo I; con topes diarios, ajustes renales/embarazo/Beers y signos de alarma; todos los esquemas se cargan como borrador editable sujeto a las alertas RIS del Recetario). No se documenta revisión individual línea por línea de las 128 plantillas nuevas. | Recetario `v1.67` (`receta-assist-v1.67`, `175` pruebas) · MG `v1.28` (`mg-assist-v1.28`, `164` pruebas) | Sesión 25 dic 2026; `herramientas/parches/patch_receta_v1.67.py`; `pruebas/receta-plantillas.test.cjs` |\n\n## Pendientes de decisión (no aplicar hasta que haya fila arriba)",
    1,
)
dm.save()

# ---------- 12. CLAUDE.md, README.md, docs/Resident-Assist-plan.md ----------
cl = Doc("CLAUDE.md")
cl.rep("| mg | MG Assist | v1.27 | 163 |", "| mg | MG Assist | v1.28 | 164 |", 1)
cl.rep("Marca 2.1 [una sola letra con ≥ → ₂ ⁺, casillas alineadas y etiquetas en minúsculas] (v1.27)) |",
       "Marca 2.1 [una sola letra con ≥ → ₂ ⁺, casillas alineadas y etiquetas en minúsculas] (v1.27) + 222 plantillas en 15 especialidades vía `plantillas.js` [Urgencias, Gastro, Neuro y Urología] (v1.28)) |", 1)
cl.rep("| receta | Recetario | v1.66 | 174 |", "| receta | Recetario | v1.67 | 175 |", 1)
cl.rep("65 plantillas en 11 especialidades vía `plantillas.js`", "222 plantillas en 15 especialidades vía `plantillas.js`", 1)
cl.rep("Marca 2.1 [una sola letra con ≥ → ₂ ⁺, casillas alineadas y etiquetas en minúsculas] (v1.66)) |",
       "Marca 2.1 [una sola letra con ≥ → ₂ ⁺, casillas alineadas y etiquetas en minúsculas] (v1.66) + ampliación masiva a 222 plantillas en 15 especialidades [194 adulto + 28 pediátricas; suma Urgencias, Gastroenterología, Neurología y Urología] (v1.67)) |", 1)
cl.save()

rm = Doc("README.md")
rm.rep("MG Assist v1.13    (149 pruebas · 65 plantillas ·", "MG Assist v1.28    (164 pruebas · 222 plantillas · 15 esp. ·", 1)
rm.rep("Recetario v1.64     (172 pruebas,", "Recetario v1.67     (175 pruebas · 222 plantillas en 15 esp.,", 1)
rm.save()

# docs/Resident-Assist-plan.md puede tener saltos mixtos: editar por bytes
plan_path = os.path.join(ROOT, "docs/Resident-Assist-plan.md")
pb = io.open(plan_path, "rb").read()
rep_bytes = [
    (
        "| MG | `residentassist.app/apps/mg/` | v1.17 (153 pruebas,".encode("utf-8"),
        "| MG | `residentassist.app/apps/mg/` | v1.28 (164 pruebas, 222 plantillas en 15 especialidades,".encode("utf-8"),
    ),
    (
        ", 65 plantillas, CIE-10 OMS,".encode("utf-8"),
        ", 222 plantillas en 15 esp., CIE-10 OMS,".encode("utf-8"),
    ),
    (
        "| Recetario | `apps/receta/` | v1.64 (172 pruebas,".encode("utf-8"),
        "| Recetario | `apps/receta/` | v1.67 (175 pruebas, 222 plantillas en 15 especialidades [194 adulto + 28 pediátricas],".encode("utf-8"),
    ),
    (
        "bóveda cifrada, 65 plantillas, 403 genéricos, sin IA) |".encode("utf-8"),
        "bóveda cifrada, 222 plantillas en 15 especialidades, 403 genéricos, sin IA) |".encode("utf-8"),
    ),
]
for old_b, new_b in rep_bytes:
    assert pb.count(old_b) == 1, "Plan no cuadra: %r (%d)" % (old_b, pb.count(old_b))
    pb = pb.replace(old_b, new_b)
io.open(plan_path, "wb").write(pb)
print("ok docs/Resident-Assist-plan.md")
print("HUELLAS Recetario v1.67:", H)
