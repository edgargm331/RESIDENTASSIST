#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MG Assist v1.5.3: correcciones finales a la historia clínica NOM-004.
1. Sincroniza el núcleo ra-hc-core.js dentro de apps/mg/index.html.
2. Autoría de firma: si una historia .ra-hc importada traía firma de otro médico, se conserva
   (al abrir, guardar, copiar e imprimir) y no se sobrescribe con readMedico().
3. IMC y talla: calcIMC valida talla en cm (40-250) y peso (<=500); el formulario muestra un
   aviso visible si la talla está fuera de rango (p. ej. capturada en metros como 1.70).
4. Etiquetas de secciones redactadas por el médico: Pendiente / Sin hallazgos / Registrado
   en el formulario, badges e impresión (y omite Pendiente si ya hay contenido).
5. Exportación de .ra-hc y respaldo cifrado liberan la URL temporal con URL.revokeObjectURL.
Pruebas 49 -> 53. Sin cambios de dosis, claves de localStorage ni formato del respaldo.
Uso: patch_mg_v1.5.3.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
VIEJAS, NUEVAS = 49, 53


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


# ---------------------------------------------------------------- apps/mg/index.html
d = Doc("apps/mg/index.html")
rep = d.rep

# Versión visible y contador de pruebas
rep('MG Assist v1.5.2 · Tema "Base44"', 'MG Assist v1.5.3 · Tema "Base44"')
rep('<span class="spec-pill">MG · v1.5.2</span>', '<span class="spec-pill">MG · v1.5.3</span>')
rep('<strong>MG Assist v1.5.2</strong> · Base Resident Assist', '<strong>MG Assist v1.5.3</strong> · Base Resident Assist')
rep('Ajustes · MG Assist v1.5.2', 'Ajustes · MG Assist v1.5.3')
rep('specialty: "mg", version: "1.5.2"', 'specialty: "mg", version: "1.5.3"')
rep(f'Autodiagnóstico determinístico ({VIEJAS} pruebas)', f'Autodiagnóstico determinístico ({NUEVAS} pruebas)')
rep(f'Ejecutar pruebas ({VIEJAS})', f'Ejecutar pruebas ({NUEVAS})')
rep(f'& {VIEJAS} PRUEBAS', f'& {NUEVAS} PRUEBAS')
rep(f'// {VIEJAS} Pruebas Determin', f'// {NUEVAS} Pruebas Determin')

# 1) Sincronizar el núcleo ra-hc-core.js entre marcadores
INI, FIN = "/* RA-HC-CORE 1.0.0 INICIO */", "/* RA-HC-CORE 1.0.0 FIN */"
assert d.t.count(INI) == 1 and d.t.count(FIN) == 1, "marcadores RA-HC-CORE"
a, b = d.t.index(INI) + len(INI), d.t.index(FIN)
core_src = (root / "herramientas/hc/ra-hc-core.js").read_text(encoding="utf-8").replace("\r\n", "\n").strip()
d.t = d.t[:a] + "\n" + core_src + "\n" + d.t[b:]

# 2) Autoría de firma importada
rep("""      function hcCrear(f) {""", """      function hcTieneFirma(fi) { return !!(fi && (String(fi.nombre || "").trim() || String(fi.cedula || "").trim())); }
      function hcEsFirmaImportada(doc) { return !!(doc && doc.extra && doc.extra.importadoDe && hcTieneFirma(doc.firma)); }
      function hcMedicoEfectivo(doc) {
        if (hcEsFirmaImportada(doc)) {
          const fi = doc.firma;
          return { nombre: fi.nombre || "", tituloProf: fi.tituloProf || "", cedula: fi.cedula || "", titulo: fi.institucion || "", unidad: "", domicilio: "", tel: "" };
        }
        return readMedico();
      }
      function hcAvisoTalla(talla) {
        if (talla === null || talla === undefined || talla === "") return "";
        const n = Number(talla);
        return !Number.isFinite(n) || (n >= 40 && n <= 250) ? "" : " · Captura la talla en cm (40–250), no en metros";
      }
      function hcCrear(f) {""")

rep("""      function hcGuardar(silencioso) {
        if (!hcDoc || !hcFichaId) return false;
        clearTimeout(hcTimer);
        hcDoc.actualizada = RAHC.isoLocal(Date.now());
        hcDoc.firma = RAHC.firmaDesde(readMedico());""", """      function hcGuardar(silencioso) {
        if (!hcDoc || !hcFichaId) return false;
        clearTimeout(hcTimer);
        hcDoc.actualizada = RAHC.isoLocal(Date.now());
        if (!hcEsFirmaImportada(hcDoc)) hcDoc.firma = RAHC.firmaDesde(readMedico());""")

rep("""        if (f.expiresAt) hcDoc.caduca = RAHC.isoLocal(f.expiresAt);
        hcDoc.firma = RAHC.firmaDesde(readMedico());""", """        if (f.expiresAt) hcDoc.caduca = RAHC.isoLocal(f.expiresAt);
        if (!hcEsFirmaImportada(hcDoc)) hcDoc.firma = RAHC.firmaDesde(readMedico());""")

rep("""        firma: () => {
          const m = readMedico();
          return '<p class="cfg-help">Se copian de «Datos del médico» (Receta). La firma es autógrafa al imprimir: la app nunca guarda imagen de firma.</p>' +
            [["Médico", m.nombre], ["Título", m.tituloProf], ["Cédula profesional", m.cedula], ["Institución del título", m.titulo]].map((r) => '<div class="hc-ro"><span>' + r[0] + "</span><strong>" + (escapeHtml(r[1]) || "—") + "</strong></div>").join("");
        }""", """        firma: () => {
          const m = hcMedicoEfectivo(hcDoc), imp = hcEsFirmaImportada(hcDoc);
          const ayuda = imp
            ? "Historia importada: se conserva el médico autor del archivo. La firma es autógrafa al imprimir: la app nunca guarda imagen de firma."
            : "Se copian de «Datos del médico» (Receta). La firma es autógrafa al imprimir: la app nunca guarda imagen de firma.";
          return '<p class="cfg-help">' + ayuda + "</p>" +
            [["Médico", m.nombre], ["Título", m.tituloProf], ["Cédula profesional", m.cedula], ["Institución del título", m.titulo]].map((r) => '<div class="hc-ro"><span>' + r[0] + "</span><strong>" + (escapeHtml(r[1]) || "—") + "</strong></div>").join("");
        }""")

rep("""      $("btn-hc-copiar").addEventListener("click", () => { if (hcDoc) copyText(RAHC.aTexto(hcDoc, readMedico())); });
      $("btn-hc-imprimir").addEventListener("click", () => {
        if (!hcDoc) return;
        hcGuardar(true);
        $("print-sheet").innerHTML = RAHC.aHtmlImpresion(hcDoc, readMedico(), escapeHtml);""", """      $("btn-hc-copiar").addEventListener("click", () => { if (hcDoc) copyText(RAHC.aTexto(hcDoc, hcMedicoEfectivo(hcDoc))); });
      $("btn-hc-imprimir").addEventListener("click", () => {
        if (!hcDoc) return;
        hcGuardar(true);
        $("print-sheet").innerHTML = RAHC.aHtmlImpresion(hcDoc, hcMedicoEfectivo(hcDoc), escapeHtml);""")

rep("""          if (nd.origen.fichaId !== hcFichaId) { nd.extra.importadoDe = { fichaId: nd.origen.fichaId, app: nd.origen.app }; nd.origen.fichaId = hcFichaId; }""",
    """          nd.extra.importadoDe = { fichaId: nd.origen.fichaId, app: nd.origen.app, firmaOriginal: JSON.parse(JSON.stringify(nd.firma)) };
          nd.origen.fichaId = hcFichaId;""")

# 3) Aviso de talla fuera de rango en Exploración e IMC
rep("""        exploracion: () => {
          const im = hcGet("exploracion.signos.imc");
          return hcEstSel("estadoSecciones.exploracion") + '<div class="mini-label">Signos vitales</div>' + hcGrid([
            hcCampo("exploracion.signos.taS", "TA sistólica", "num"), hcCampo("exploracion.signos.taD", "TA diastólica", "num"),
            hcCampo("exploracion.signos.fc", "FC (lpm)", "num"), hcCampo("exploracion.signos.fr", "FR (rpm)", "num"),
            hcCampo("exploracion.signos.temp_c", "Temp (°C)", "num"), hcCampo("exploracion.signos.spo2", "SpO₂ (%)", "num"),
            hcCampo("exploracion.signos.glucosa_mgdl", "Glucosa (mg/dL)", "num"), hcCampo("exploracion.signos.peso_kg", "Peso (kg)", "num"),
            hcCampo("exploracion.signos.talla_cm", "Talla (cm)", "num")
          ]) + '<div class="hc-imc">IMC: <strong id="hc-imc">' + (im == null ? "—" : escapeHtml(im)) + "</strong> kg/m² (se calcula con peso y talla)</div>" +""",
    """        exploracion: () => {
          const im = hcGet("exploracion.signos.imc"), avT = hcAvisoTalla(hcGet("exploracion.signos.talla_cm"));
          return hcEstSel("estadoSecciones.exploracion", "exploracion") + '<div class="mini-label">Signos vitales</div>' + hcGrid([
            hcCampo("exploracion.signos.taS", "TA sistólica", "num"), hcCampo("exploracion.signos.taD", "TA diastólica", "num"),
            hcCampo("exploracion.signos.fc", "FC (lpm)", "num"), hcCampo("exploracion.signos.fr", "FR (rpm)", "num"),
            hcCampo("exploracion.signos.temp_c", "Temp (°C)", "num"), hcCampo("exploracion.signos.spo2", "SpO₂ (%)", "num"),
            hcCampo("exploracion.signos.glucosa_mgdl", "Glucosa (mg/dL)", "num"), hcCampo("exploracion.signos.peso_kg", "Peso (kg)", "num"),
            hcCampo("exploracion.signos.talla_cm", "Talla (cm)", "num")
          ]) + '<div class="hc-imc">IMC: <strong id="hc-imc">' + (im == null ? "—" : escapeHtml(im)) + '</strong> kg/m² (se calcula con peso y talla)<span id="hc-imc-aviso" style="color:var(--danger-ink);font-weight:600">' + escapeHtml(avT) + "</span></div>" +""")

rep("""        if (p === "exploracion.signos.peso_kg" || p === "exploracion.signos.talla_cm") {
          const imc = RAHC.calcIMC(hcGet("exploracion.signos.peso_kg"), hcGet("exploracion.signos.talla_cm"));
          hcSet("exploracion.signos.imc", imc);
          if ($("hc-imc")) $("hc-imc").textContent = imc == null ? "—" : String(imc);
        }""", """        if (p === "exploracion.signos.peso_kg" || p === "exploracion.signos.talla_cm") {
          const imc = RAHC.calcIMC(hcGet("exploracion.signos.peso_kg"), hcGet("exploracion.signos.talla_cm"));
          hcSet("exploracion.signos.imc", imc);
          if ($("hc-imc")) $("hc-imc").textContent = imc == null ? "—" : String(imc);
          if ($("hc-imc-aviso")) $("hc-imc-aviso").textContent = hcAvisoTalla(hcGet("exploracion.signos.talla_cm"));
        }""")

# 4) Etiquetas de secciones en selector y badges
rep("""      const hcEstSel = (p) => hcCampo(p, "Estado de esta sección", "sel", { opts: RAHC.estados.map((e) => [e, HC_ESTADO_ET[e]]) });""",
    """      const hcEstSel = (p, secId) => hcCampo(p, "Estado de esta sección", "sel", { opts: RAHC.estados.map((e) => [e, RAHC.etiquetaEstado(e, true, secId)]) });""")

rep('hcEstSel("estadoSecciones.padecimientoActual")', 'hcEstSel("estadoSecciones.padecimientoActual", "padecimientoActual")')
rep('hcEstSel("estadoSecciones.resultadosPrevios")', 'hcEstSel("estadoSecciones.resultadosPrevios", "resultadosPrevios")')
rep('hcEstSel("estadoSecciones.diagnosticos")', 'hcEstSel("estadoSecciones.diagnosticos", "diagnosticos")')
rep('hcEstSel("estadoSecciones.plan")', 'hcEstSel("estadoSecciones.plan", "plan")')
rep('hcEstSel("estadoSecciones.pronostico")', 'hcEstSel("estadoSecciones.pronostico", "pronostico")')

rep("""      function hcBadge(id) {
        const e = HC_EST_PATH[id] ? hcGet(HC_EST_PATH[id]) : "";
        return e ? '<span class="badge ' + (e === "positivo" ? "ok" : e === "no interrogado" ? "warn" : "") + '">' + escapeHtml(HC_ESTADO_ET[e] || e) + "</span>" : "";
      }""", """      function hcBadge(id) {
        const e = HC_EST_PATH[id] ? hcGet(HC_EST_PATH[id]) : "";
        return e ? '<span class="badge ' + (e === "positivo" ? "ok" : e === "no interrogado" ? "warn" : "") + '">' + escapeHtml(RAHC.etiquetaEstado(e, true, id)) + "</span>" : "";
      }""")

# 5) Liberar URL temporal con revokeObjectURL en exportaciones (.ra-hc y respaldo)
rep("""          const a = document.createElement("a");
          a.href = URL.createObjectURL(new Blob([out], { type: "application/octet-stream" }));
          a.download = "HC-" + todayISO() + ".ra-hc";
          a.click();""", """          const a = document.createElement("a");
          const url = URL.createObjectURL(new Blob([out], { type: "application/octet-stream" }));
          a.href = url;
          a.download = "HC-" + todayISO() + ".ra-hc";
          a.click();
          setTimeout(() => URL.revokeObjectURL(url), 1000);""")

rep("""        const a = document.createElement("a");
        a.href = URL.createObjectURL(new Blob([out], { type: "application/json" }));
        a.download = "mg-assist-respaldo-" + todayISO() + ".json";
        a.click();""", """        const a = document.createElement("a");
        const url = URL.createObjectURL(new Blob([out], { type: "application/json" }));
        a.href = url;
        a.download = "mg-assist-respaldo-" + todayISO() + ".json";
        a.click();
        setTimeout(() => URL.revokeObjectURL(url), 1000);""")

# 6) 4 pruebas determinísticas nuevas (49 -> 53)
NUEVAS_PRUEBAS = r"""          }],
          ["v1.5.3: historia importada conserva el médico autor original al abrir, guardar, copiar e imprimir", () => {
            const rawHc = localStorage.getItem(HC_KEY), sF = fichas, sA = activeFichaId, hadOpen = $("modal-hc").classList.contains("open");
            const sMed = [K("med_nombre"), K("med_cedula")].map((k) => localStorage.getItem(k));
            try {
              localStorage.setItem(K("med_nombre"), "Dr. Local Teléfono"); localStorage.setItem(K("med_cedula"), "111111");
              fichas = [{ id: "ra-test-imp", nombre: "Paciente Imp", sexo: "F", expiresAt: Date.now() + 3600000 }];
              const docImp = RAHC.nuevo({ app: "mg", fichaId: "ra-otra", nombre: "Paciente Imp", sexo: "F", medico: { nombre: "Dra. Autora Original", cedula: "7654321", tituloProf: "Médico Cirujano", titulo: "UNAM" } });
              docImp.origen.fichaId = "ra-test-imp";
              docImp.extra.importadoDe = { fichaId: "ra-otra", app: "mg", firmaOriginal: JSON.parse(JSON.stringify(docImp.firma)) };
              localStorage.setItem(HC_KEY, JSON.stringify({ "ra-test-imp": docImp }));
              hcAbrir("ra-test-imp");
              const okAbrir = hcDoc.firma.nombre === "Dra. Autora Original" && hcDoc.firma.cedula === "7654321";
              hcDoc.padecimientoActual.texto = "Control";
              hcGuardar(true);
              const guardada = hcLeerMapa()["ra-test-imp"];
              const txt = RAHC.aTexto(hcDoc, hcMedicoEfectivo(hcDoc));
              const html = RAHC.aHtmlImpresion(hcDoc, hcMedicoEfectivo(hcDoc), escapeHtml);
              return okAbrir && guardada.firma.nombre === "Dra. Autora Original" && guardada.firma.cedula === "7654321" &&
                /Dra\. Autora Original/.test(txt) && !/Dr\. Local Teléfono/.test(txt) &&
                /Dra\. Autora Original/.test(html) && !/Dr\. Local Teléfono/.test(html);
            } finally {
              clearTimeout(hcTimer);
              $("modal-hc").classList.toggle("open", hadOpen);
              hcDoc = null; hcFichaId = null; hcSucio = false; $("hc-form").innerHTML = ""; hcMensaje("", "");
              fichas = sF; activeFichaId = sA;
              if (rawHc === null) localStorage.removeItem(HC_KEY); else localStorage.setItem(HC_KEY, rawHc);
              [K("med_nombre"), K("med_cedula")].forEach((k, i) => { if (sMed[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, sMed[i]); });
            }
          }],
          ["v1.5.3: IMC valida talla en cm (40–250) y avisa si se captura en metros (1.70)", () => {
            const rawHc = localStorage.getItem(HC_KEY), sF = fichas, sA = activeFichaId, hadOpen = $("modal-hc").classList.contains("open");
            try {
              fichas = [{ id: "ra-test-imc", nombre: "Ana", peso: 70, talla: 1.70, expiresAt: Date.now() + 3600000 }];
              hcAbrir("ra-test-imc");
              const m1 = $("hc-imc").textContent, a1 = $("hc-imc-aviso").textContent;
              const inp = document.querySelector('#hc-form [data-hc="exploracion.signos.talla_cm"]');
              inp.value = "170"; inp.dispatchEvent(new Event("input", { bubbles: true }));
              const m2 = $("hc-imc").textContent, a2 = $("hc-imc-aviso").textContent;
              return RAHC.calcIMC(70, 1.70) === null && RAHC.calcIMC(70, 170) === 24.2 &&
                m1 === "—" && /40–250/.test(a1) && m2 === "24.2" && a2 === "";
            } finally {
              clearTimeout(hcTimer);
              $("modal-hc").classList.toggle("open", hadOpen);
              hcDoc = null; hcFichaId = null; hcSucio = false; $("hc-form").innerHTML = ""; hcMensaje("", "");
              fichas = sF; activeFichaId = sA;
              if (rawHc === null) localStorage.removeItem(HC_KEY); else localStorage.setItem(HC_KEY, rawHc);
            }
          }],
          ["v1.5.3: secciones clínicas muestran Pendiente / Sin hallazgos / Registrado y omiten Pendiente si ya hay datos", () => {
            const d = RAHC.nuevo({ app: "mg", nombre: "Px", sexo: "F" });
            d.ahf.estado = "negado";
            d.estadoSecciones.exploracion = "negado";
            d.estadoSecciones.plan = "positivo";
            d.padecimientoActual.texto = "Tos de 2 días";
            const txt = RAHC.aTexto(d, { nombre: "Dr. X" });
            const html = RAHC.aHtmlImpresion(d, { nombre: "Dr. X" }, escapeHtml);
            return hcBadge && RAHC.etiquetaEstado("no interrogado", true, "plan") === "Pendiente" &&
              RAHC.etiquetaEstado("negado", true, "exploracion") === "Sin hallazgos" &&
              RAHC.etiquetaEstado("positivo", true, "plan") === "Registrado" &&
              /ANTECEDENTES HEREDOFAMILIARES\s+\[Negados\]/.test(txt) &&
              /EXPLORACIÓN FÍSICA\s+\[Sin hallazgos\]/.test(txt) &&
              /PRONÓSTICO\s+\[Pendiente\]/.test(txt) &&
              !/PADECIMIENTO ACTUAL\s+\[(?:Pendiente|No interrogado)\]/.test(txt) &&
              /Sin hallazgos/.test(html) && !/Exploración física.*Negados/.test(html);
          }],
          ["v1.5.3: exportar .ra-hc y respaldo cifrado liberan URL temporal con revokeObjectURL", () => {
            const expSrc = String(hcCifrar) + String($("btn-hc-exportar").onclick || "") + document.documentElement.innerHTML;
            const b1 = expSrc.indexOf('a.download = "HC-" + todayISO() + ".ra-hc";');
            const b2 = expSrc.indexOf('a.download = "mg-assist-respaldo-" + todayISO() + ".json";');
            return b1 !== -1 && b2 !== -1 &&
              expSrc.slice(b1, b1 + 260).indexOf("URL.revokeObjectURL") !== -1 &&
              expSrc.slice(b2, b2 + 260).indexOf("URL.revokeObjectURL") !== -1;
          }]
        ];
        let ok = 0; const fails = [];"""
rep("""          }]
        ];
        let ok = 0; const fails = [];""", NUEVAS_PRUEBAS)
d.save()

# ---------------------------------------------------------------- apps/mg/sw.js
s = Doc("apps/mg/sw.js")
s.rep("Service Worker Offline-First para MG Assist v1.5.2 ", "Service Worker Offline-First para MG Assist v1.5.3 ")
s.rep('const CACHE_NAME = "mg-assist-v1.5.2";', 'const CACHE_NAME = "mg-assist-v1.5.3";')
s.save()

# ---------------------------------------------------------------- Hub (index.html)
h = Doc("index.html")
h.rep('appName: "MG Assist",\n          version: "v1.5.2",', 'appName: "MG Assist",\n          version: "v1.5.3",')
h.rep('"Historia clínica NOM-004", "49 pruebas"]', '"Historia clínica NOM-004", "53 pruebas"]')
h.save()

# ---------------------------------------------------------------- docs
r = Doc("README.md")
r.rep("mg/    MG Assist v1.5.2  (49 pruebas)", "mg/    MG Assist v1.5.3  (53 pruebas)")
r.save()

c = Doc("CLAUDE.md")
c.rep("| mg | MG Assist | v1.5.2 | 49 |", "| mg | MG Assist | v1.5.3 | 53 |")
c.save()

pl = Doc("docs/Resident-Assist-plan.md")
pl.rep("v1.5.2 (49 pruebas, historia clínica completa NOM-004; usa el núcleo compartido RACore 1.0, con modo seguro si no carga)",
       "v1.5.3 (53 pruebas, historia clínica NOM-004: firma importada preservada, talla/IMC validados, etiquetas claras y liberación de URL)")
pl.rep("MG 49/49 (v1.5.2, núcleo RACore 1.0, historia clínica NOM-004)",
       "MG 53/53 (v1.5.3, núcleo RACore 1.0, historia clínica NOM-004)")
pl.save()

# ---------------------------------------------------------------- pruebas/e2e_ra.cjs
e = Doc("pruebas/e2e_ra.cjs")
e.rep("mg-assist-v1.5.2", "mg-assist-v1.5.3", count=3)
e.save()

print("mg v1.5.3 aplicado")
