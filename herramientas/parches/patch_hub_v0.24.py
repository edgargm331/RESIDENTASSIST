# -*- coding: utf-8 -*-
"""
Parche determinístico para Hub v0.24 (resident-assist-hub-v0.24):
- Precachea e integra RAFhirR4 (1.0.1), RANom151 (1.0.0), RARagSearch (1.0.1),
  RARagCalc (1.0.0) y corpus-study-approved-v1.json en sw.js e index.html.
- Actualiza tarjetas del Hub: Recetario v1.33, Study v1.7, USMLE v1.5 (aprobado)
  y MIR v1.2 (aprobado).
- Añade #modal-fase4 (3 pestañas: RAG + Calculadoras, HL7 FHIR R4, NOM-151)
  sin modificar el header móvil ni escribir localStorage al cargar.
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]


def rep_once(text: str, old: str, new: str, label: str) -> str:
    n = text.count(old)
    if n != 1:
        raise RuntimeError(f"[{label}] se esperaba 1 coincidencia, encontradas {n}")
    return text.replace(old, new, 1)


def patch_sw():
    p = ROOT / "sw.js"
    s = p.read_text(encoding="utf-8")
    s = rep_once(
        s,
        'const CACHE_NAME = "resident-assist-hub-v0.23";',
        'const CACHE_NAME = "resident-assist-hub-v0.24";',
        "sw CACHE_NAME",
    )
    s = rep_once(
        s,
        '"./core/ra-dgis-1.0.js"];',
        '"./core/ra-dgis-1.0.js", "./core/ra-fhir-r4-1.0.js", "./core/ra-nom151-1.0.js", "./core/ra-rag-search-1.0.js", "./core/ra-rag-calc-1.0.js", "./herramientas/rag/corpus-study-approved-v1.json"];',
        "sw OPTIONAL_ASSETS",
    )
    p.write_text(s, encoding="utf-8")


CSS_BLOCK = r"""    .modal input, .modal select { border-radius: var(--r-ctl); min-height: 46px; padding: 0 14px; border-color: var(--line); box-shadow: inset 0 1px 2px rgba(0, 0, 0, 0.04); }
    .modal textarea { width: 100%; min-height: 74px; padding: 10px 14px; border-radius: var(--r-ctl); border: 1px solid var(--line); background: var(--inset); color: var(--text); font-family: inherit; font-size: 14px; line-height: 1.45; resize: vertical; outline: none; box-sizing: border-box; }
    .modal textarea:focus { border-color: var(--gold-line); box-shadow: 0 0 0 3px var(--gold-soft); }
    .f4-pre { margin-top: 10px; padding: 11px 13px; border-radius: 14px; border: 1px solid var(--line); background: var(--inset); color: var(--text); font-family: var(--mono); font-size: 11.5px; line-height: 1.45; max-height: 230px; overflow: auto; white-space: pre-wrap; word-break: break-word; max-width: 100%; }
    .toast { border-radius: 999px; padding: 12px 20px; }"""

MODAL_FASE4_HTML = """  <!-- MODAL FASE 4 · RAG APROBADO + CALCULADORAS, HL7 FHIR R4 (NOM-024) E INMUTABILIDAD NOM-151 -->
  <div class="modal-backdrop" id="modal-fase4">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="f4-title">
      <div class="modal-grab"></div>
      <div class="modal-head">
        <div style="display:flex;align-items:center;gap:8px;min-width:0;flex-wrap:wrap">
          <h3 id="f4-title">Fase 4 · Interoperabilidad y Evidencia</h3>
          <span class="ver-pill">FHIR R4 · RAG · NOM-151</span>
        </div>
        <button type="button" class="hbtn hbtn-round" id="btn-close-fase4" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button>
      </div>
      <p class="cfg-help">Motor 100 % local sin escrituras automáticas en almacenamiento ni envíos clínicos a red. Anclaje opcional en nube únicamente mediante hashes SHA-256.</p>

      <div class="cloud-tabs" role="tablist">
        <button type="button" class="pill active" data-f4-tab="rag">1. RAG + Calculadoras</button>
        <button type="button" class="pill" data-f4-tab="fhir">2. HL7 FHIR R4 (NOM-024)</button>
        <button type="button" class="pill" data-f4-tab="nom151">3. Inmutabilidad NOM-151</button>
      </div>

      <div class="cloud-panel active" id="f4-panel-rag">
        <div class="modal-section" style="margin-top:8px;padding-top:10px">
          <h4>Búsqueda trazable en corpus Study aprobado (120 temas · 1,045 fragmentos)</h4>
          <p class="cfg-help">Solo recupera fichas aprobadas con huella SHA-256 verificada; si falta evidencia suficiente, el motor se abstiene.</p>
          <div class="cie-toolbar">
            <input type="text" id="f4-rag-q" placeholder="Ej. crisis asmatica pediatrica, cetoacidosis potasio..." autocomplete="off" />
            <button type="button" class="btn btn-primary btn-sm" id="btn-f4-rag-search">Buscar evidencia</button>
          </div>
          <div id="f4-rag-status" class="alert"></div>
          <div id="f4-rag-results" class="cie-list" style="margin-top:8px"></div>
        </div>
        <div class="modal-section">
          <h4>Calculadoras determinísticas + Prompt trazable</h4>
          <p class="cfg-help">Regla clínica: el código determinístico calcula todas las cifras y dosis canónicas; la IA únicamente cita fragmentos aprobados.</p>
          <label class="field">Calculadora auditada
            <select id="f4-calc-sel"></select>
          </label>
          <div id="f4-calc-fields" class="grid-2" style="margin-top:10px"></div>
          <div class="btn-row">
            <button type="button" class="btn btn-primary btn-sm" id="btn-f4-calc-run">Calcular y armar prompt trazable</button>
          </div>
          <div id="f4-calc-status" class="alert"></div>
          <pre id="f4-prompt-out" class="f4-pre hidden"></pre>
        </div>
      </div>

      <div class="cloud-panel" id="f4-panel-fhir">
        <div class="modal-section" style="margin-top:8px;padding-top:10px">
          <h4>Exportador local HL7 FHIR R4 (Bundle / document)</h4>
          <p class="cfg-help">Genera Bundle R4 técnicamente válido (Composition, Patient, Practitioner, Encounter, Condition CIE-10 y Observation LOINC) con <code>core/ra-fhir-r4-1.0.js</code>. No constituye certificación oficial DGIS/NOM-024 mientras no exista perfil nacional publicado.</p>
          <div class="grid-2">
            <label class="field">Paciente (sintético/demo)<input type="text" id="f4-fhir-pac" value="Paciente Demo Prueba" autocomplete="off" /></label>
            <label class="field">Médico responsable<input type="text" id="f4-fhir-med" value="Dr(a). Demo Resident Assist" autocomplete="off" /></label>
            <label class="field">CIE-10<input type="text" id="f4-fhir-cie10" value="J45.9" autocomplete="off" /></label>
            <label class="field">Diagnóstico<input type="text" id="f4-fhir-dx" value="Asma no especificada" autocomplete="off" /></label>
            <label class="field">TA (mmHg)<input type="text" id="f4-fhir-ta" value="118/76" autocomplete="off" /></label>
            <label class="field">FC (lpm)<input type="text" id="f4-fhir-fc" value="88" autocomplete="off" /></label>
          </div>
          <label class="field" style="margin-top:10px">Plan terapéutico<input type="text" id="f4-fhir-plan" value="Rescate broncodilatador y vigilancia clínica." autocomplete="off" /></label>
          <div class="btn-row">
            <button type="button" class="btn btn-primary btn-sm" id="btn-f4-fhir-gen">Generar Bundle FHIR R4</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-f4-fhir-copy">Copiar JSON</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-f4-fhir-dl">Descargar .fhir.json</button>
          </div>
          <div id="f4-fhir-status" class="alert"></div>
          <pre id="f4-fhir-out" class="f4-pre hidden"></pre>
        </div>
      </div>

      <div class="cloud-panel" id="f4-panel-nom151">
        <div class="modal-section" style="margin-top:8px;padding-top:10px">
          <h4>Sello criptográfico SHA-256 y cadena append-only</h4>
          <p class="cfg-help" id="f4-n151-legal"></p>
          <div class="grid-2">
            <label class="field">ID documento<input type="text" id="f4-n151-id" value="nota-f4-demo-001" autocomplete="off" /></label>
            <label class="field">Tipo documento
              <select id="f4-n151-type">
                <option value="nota">Nota clínica</option>
                <option value="hc">Historia clínica</option>
                <option value="receta">Receta médica</option>
                <option value="consentimiento">Consentimiento informado</option>
              </select>
            </label>
          </div>
          <label class="field" style="margin-top:10px">Documento clínico base (inmutable tras sellar)<textarea id="f4-n151-text" rows="2">Nota clínica emitida: paciente estable sin datos de alarma.</textarea></label>
          <label class="field" style="margin-top:10px">Adenda posterior (se anexa sin alterar el documento raíz)<textarea id="f4-n151-addendum" rows="2" placeholder="Ej. Adenda 14:30 h: egreso con signos vitales estables."></textarea></label>
          <div class="btn-row">
            <button type="button" class="btn btn-primary btn-sm" id="btn-f4-n151-seal">1. Sellar SHA-256</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-f4-n151-add">2. Anexar adenda</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-f4-n151-verify">3. Verificar cadena</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-f4-n151-anchor">Anclar hashes en nube</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-f4-n151-stamp">Solicitar sello PSC NOM-151</button>
          </div>
          <div id="f4-n151-status" class="alert"></div>
          <pre id="f4-n151-out" class="f4-pre hidden"></pre>
        </div>
      </div>
    </div>
  </div>
"""

JS_FASE4 = r"""      /* ---------- Fase 4: RAG aprobado + Calculadoras, HL7 FHIR R4 e Inmutabilidad NOM-151 ---------- */
      let f4CorpusCache = null;
      let f4LastSearch = null;
      let f4LastFhirJson = "";
      let f4NomDoc = null;
      let f4NomChain = [];
      let f4NomAddenda = [];

      function setFase4Tab(tab) {
        document.querySelectorAll("[data-f4-tab]").forEach((b) => b.classList.toggle("active", b.dataset.f4Tab === tab));
        ["rag", "fhir", "nom151"].forEach((t) => {
          const p = $("f4-panel-" + t);
          if (p) p.classList.toggle("active", t === tab);
        });
      }
      function openFase4Modal(initialTab) {
        const m = $("modal-fase4");
        if (!m) return;
        if ($("modal-settings")) $("modal-settings").classList.remove("open");
        if ($("f4-n151-legal") && window.RANom151) $("f4-n151-legal").textContent = window.RANom151.LEGAL_NOTICE;
        setFase4Tab(initialTab || "rag");
        m.classList.add("open");
      }
      function closeFase4Modal() {
        if ($("modal-fase4")) $("modal-fase4").classList.remove("open");
      }
      if ($("btn-open-fase4")) $("btn-open-fase4").addEventListener("click", () => openFase4Modal("rag"));
      if ($("btn-open-fase4-cfg")) $("btn-open-fase4-cfg").addEventListener("click", () => openFase4Modal("rag"));
      if ($("foot-open-fase4")) $("foot-open-fase4").addEventListener("click", () => openFase4Modal("rag"));
      if ($("btn-close-fase4")) $("btn-close-fase4").addEventListener("click", closeFase4Modal);
      if ($("modal-fase4")) $("modal-fase4").addEventListener("click", (e) => { if (e.target === $("modal-fase4")) closeFase4Modal(); });
      document.querySelectorAll("[data-f4-tab]").forEach((b) => b.addEventListener("click", () => setFase4Tab(b.dataset.f4Tab)));

      async function loadApprovedStudyCorpus() {
        if (f4CorpusCache) return f4CorpusCache;
        const r = await fetch("./herramientas/rag/corpus-study-approved-v1.json", { cache: "no-cache" });
        if (!r.ok) throw new Error("No se pudo cargar el corpus Study aprobado.");
        const corpus = await r.json();
        if (!window.RARagSearch || !window.RARagSearch.validateCorpus(corpus)) {
          throw new Error("El corpus Study no superó la validación estructural.");
        }
        if (window.crypto && window.crypto.subtle && typeof TextEncoder !== "undefined" && corpus.corpusSha256) {
          const payload = {};
          Object.keys(corpus).forEach((k) => { if (k !== "corpusSha256") payload[k] = corpus[k]; });
          const digest = await window.crypto.subtle.digest("SHA-256", new TextEncoder().encode(JSON.stringify(payload)));
          const shaHex = Array.prototype.map.call(new Uint8Array(digest), (b) => b.toString(16).padStart(2, "0")).join("");
          if (shaHex !== corpus.corpusSha256) throw new Error("La huella SHA-256 del corpus no coincide.");
        }
        f4CorpusCache = corpus;
        return corpus;
      }

      if ($("btn-f4-rag-search")) {
        $("btn-f4-rag-search").addEventListener("click", async () => {
          const stEl = $("f4-rag-status"), resEl = $("f4-rag-results");
          try {
            const q = ($("f4-rag-q") && $("f4-rag-q").value.trim()) || "";
            if (!window.RARagSearch) throw new Error("RARagSearch no cargado.");
            const corpus = await loadApprovedStudyCorpus();
            const safeQ = window.RARagCalc ? window.RARagCalc.redactPii(q) : q;
            const out = window.RARagSearch.search(corpus, safeQ, { limit: 4 });
            f4LastSearch = out;
            if (out.abstained || !out.results.length) {
              stEl.className = "alert";
              stEl.textContent = "Abstención: no hay evidencia aprobada suficiente (" + (out.reason || "sin coincidencias") + ").";
              resEl.innerHTML = "";
              return;
            }
            stEl.className = "alert ok";
            stEl.textContent = out.results.length + " coincidencia(s) aprobada(s) en Study v1.7 (" + corpus.documentCount + " temas verificados).";
            resEl.innerHTML = out.results.map((it) =>
              '<div class="cie-row"><div class="cie-row-main">'
              + '<span class="cie-code">' + escapeHtml(it.moduleName || it.module) + " · " + escapeHtml(it.approvedOn) + "</span>"
              + '<div class="cie-desc">' + escapeHtml(it.title + " — " + it.section) + "</div>"
              + '<div class="cie-chap">' + escapeHtml(it.citation + " [" + it.sourcePointer + "]") + "</div>"
              + '<p class="cfg-help" style="margin:4px 0 0">' + escapeHtml(it.snippet) + "</p>"
              + '</div><div class="cie-row-actions"><a class="cie-mini-btn" href="./apps/study/#mod=' + encodeURIComponent(it.module) + "&tema=" + encodeURIComponent(it.slug) + '">Abrir Study</a></div></div>'
            ).join("");
          } catch (e) {
            stEl.className = "alert danger";
            stEl.textContent = e.message;
          }
        });
      }

      function renderFase4CalcFields() {
        const host = $("f4-calc-fields"), sel = $("f4-calc-sel");
        if (!host || !sel || !window.RARagCalc) return;
        const list = window.RARagCalc.listCalculators();
        const cur = list.find((c) => c.id === sel.value) || list[0];
        if (!cur) return;
        host.innerHTML = (cur.campos || []).map((f) =>
          '<label class="field">' + escapeHtml(f.label)
          + '<input type="text" data-f4-cfield="' + escapeHtml(f.key) + '" value="' + escapeHtml(f.def || "") + '" autocomplete="off" /></label>'
        ).join("");
      }
      if ($("f4-calc-sel") && window.RARagCalc) {
        $("f4-calc-sel").innerHTML = window.RARagCalc.listCalculators().map((c) =>
          '<option value="' + escapeHtml(c.id) + '">' + escapeHtml(c.nombre) + "</option>"
        ).join("");
        renderFase4CalcFields();
        $("f4-calc-sel").addEventListener("change", renderFase4CalcFields);
      }
      if ($("btn-f4-calc-run")) {
        $("btn-f4-calc-run").addEventListener("click", async () => {
          const stEl = $("f4-calc-status"), prEl = $("f4-prompt-out");
          try {
            if (!window.RARagCalc) throw new Error("RARagCalc no cargado.");
            const id = $("f4-calc-sel").value;
            const params = {};
            document.querySelectorAll("[data-f4-cfield]").forEach((inp) => {
              params[inp.getAttribute("data-f4-cfield")] = inp.value.trim();
            });
            const calcRes = window.RARagCalc.compute(id, params);
            if (!calcRes.ok) {
              stEl.className = "alert danger";
              stEl.textContent = calcRes.error;
              prEl.classList.add("hidden");
              return;
            }
            const q = ($("f4-rag-q") && $("f4-rag-q").value.trim()) || calcRes.titulo;
            const searchRes = f4LastSearch || { ok: false, abstained: true, reason: "busca-evidencia-primero", results: [] };
            const bundle = window.RARagCalc.buildGroundedPrompt(q, searchRes, calcRes);
            stEl.className = calcRes.bloqueo || calcRes.critica ? "alert danger" : "alert ok";
            stEl.textContent = calcRes.resumen + (calcRes.alertas && calcRes.alertas.length ? " · " + calcRes.alertas[0] : "") + " · Fuente: " + calcRes.fuente;
            prEl.textContent = bundle.prompt;
            prEl.classList.remove("hidden");
          } catch (e) {
            stEl.className = "alert danger";
            stEl.textContent = e.message;
          }
        });
      }

      if ($("btn-f4-fhir-gen")) {
        $("btn-f4-fhir-gen").addEventListener("click", () => {
          const stEl = $("f4-fhir-status"), outEl = $("f4-fhir-out");
          try {
            if (!window.RAFhirR4) throw new Error("RAFhirR4 no cargado.");
            const fullName = ($("f4-fhir-pac").value || "").trim().split(/\s+/);
            const note = {
              formato: "ra-nota",
              estado: "emitida",
              tipo: "evolucion",
              creada: new Date().toISOString(),
              paciente: { nombres: fullName.slice(0, 1).join(" ") || "Paciente", apellidos: fullName.slice(1).join(" ") || "Demo" },
              medico: { nombre: ($("f4-fhir-med").value || "").trim() },
              cie10: ($("f4-fhir-cie10").value || "").trim(),
              diagnostico: ($("f4-fhir-dx").value || "").trim(),
              plan: ($("f4-fhir-plan").value || "").trim(),
              signos: { ta: ($("f4-fhir-ta").value || "").trim(), fc: ($("f4-fhir-fc").value || "").trim() }
            };
            const bundle = window.RAFhirR4.buildDocument(note);
            const chk = window.RAFhirR4.validateDocument(bundle);
            f4LastFhirJson = JSON.stringify(bundle, null, 2);
            stEl.className = chk.ok ? "alert ok" : "alert danger";
            stEl.textContent = "Bundle FHIR R4 válido (" + bundle.entry.length + " recursos · ok=" + chk.ok + "). Interoperabilidad técnica HL7 R4 (no certificación oficial DGIS/NOM-024).";
            outEl.textContent = f4LastFhirJson;
            outEl.classList.remove("hidden");
          } catch (e) {
            stEl.className = "alert danger";
            stEl.textContent = e.message;
          }
        });
      }
      if ($("btn-f4-fhir-copy")) {
        $("btn-f4-fhir-copy").addEventListener("click", () => {
          if (!f4LastFhirJson) { showToast("Genera primero el Bundle FHIR R4."); return; }
          copyTextOffline(f4LastFhirJson, "Bundle HL7 FHIR R4 copiado.");
        });
      }
      if ($("btn-f4-fhir-dl")) {
        $("btn-f4-fhir-dl").addEventListener("click", () => {
          if (!f4LastFhirJson) { showToast("Genera primero el Bundle FHIR R4."); return; }
          const a = document.createElement("a");
          a.href = URL.createObjectURL(new Blob([f4LastFhirJson], { type: "application/fhir+json" }));
          a.download = "resident-assist-nota-fhir-r4.json";
          a.click();
          showToast("Bundle FHIR R4 descargado.");
        });
      }

      if ($("btn-f4-n151-seal")) {
        $("btn-f4-n151-seal").addEventListener("click", async () => {
          const stEl = $("f4-n151-status"), outEl = $("f4-n151-out");
          try {
            if (!window.RANom151) throw new Error("RANom151 no cargado.");
            const docId = ($("f4-n151-id").value || "").trim();
            const docType = $("f4-n151-type").value;
            const text = ($("f4-n151-text").value || "").trim();
            const doc = { id: docId, tipo: docType, contenido: text };
            const seal = await window.RANom151.createImmutableSeal(doc, { docId, docType });
            f4NomDoc = doc;
            f4NomChain = [seal];
            f4NomAddenda = [];
            stEl.className = "alert ok";
            stEl.textContent = "Sello SHA-256 raíz creado · estado=" + seal.nom151Status + " · docHash=" + seal.docHash.slice(0, 16) + "…";
            outEl.textContent = JSON.stringify({ chain: f4NomChain, anchorPayload: window.RANom151.buildAnchorPayload(seal) }, null, 2);
            outEl.classList.remove("hidden");
          } catch (e) {
            stEl.className = "alert danger";
            stEl.textContent = e.message;
          }
        });
      }
      if ($("btn-f4-n151-add")) {
        $("btn-f4-n151-add").addEventListener("click", async () => {
          const stEl = $("f4-n151-status"), outEl = $("f4-n151-out");
          try {
            if (!window.RANom151) throw new Error("RANom151 no cargado.");
            if (!f4NomDoc || !f4NomChain.length) throw new Error("Crea primero el sello raíz SHA-256.");
            const addTxt = ($("f4-n151-addendum").value || "").trim();
            const res = await window.RANom151.appendAddendum(f4NomDoc, f4NomChain, addTxt, { autor: "Médico residente" });
            f4NomChain = res.chain;
            f4NomAddenda.push(res.addendumPayload);
            stEl.className = "alert ok";
            stEl.textContent = "Adenda #" + res.entry.seq + " anexada sin modificar raíz · chainHash=" + res.entry.chainHash.slice(0, 16) + "…";
            outEl.textContent = JSON.stringify({ chain: f4NomChain, anchorPayload: window.RANom151.buildAnchorPayload(res.entry) }, null, 2);
            outEl.classList.remove("hidden");
          } catch (e) {
            stEl.className = "alert danger";
            stEl.textContent = e.message;
          }
        });
      }
      if ($("btn-f4-n151-verify")) {
        $("btn-f4-n151-verify").addEventListener("click", async () => {
          const stEl = $("f4-n151-status");
          try {
            if (!window.RANom151) throw new Error("RANom151 no cargado.");
            const currentDoc = { id: ($("f4-n151-id").value || "").trim(), tipo: $("f4-n151-type").value, contenido: ($("f4-n151-text").value || "").trim() };
            const chk = await window.RANom151.verifyChain(currentDoc, f4NomChain, f4NomAddenda);
            stEl.className = chk.ok ? "alert ok" : "alert danger";
            stEl.textContent = chk.ok
              ? "Cadena NOM-151 íntegra (" + chk.length + " eslabón(es) · cabeza " + chk.headHash.slice(0, 16) + "…)."
              : "Falla de integridad: " + chk.errors.join(" | ");
          } catch (e) {
            stEl.className = "alert danger";
            stEl.textContent = e.message;
          }
        });
      }
      if ($("btn-f4-n151-anchor")) {
        $("btn-f4-n151-anchor").addEventListener("click", async () => {
          const stEl = $("f4-n151-status"), outEl = $("f4-n151-out");
          try {
            ensureCloudClientUrl();
            if (!f4NomChain.length) throw new Error("Genera primero un sello SHA-256 local.");
            const latest = f4NomChain[f4NomChain.length - 1];
            const payload = window.RANom151.buildAnchorPayload(latest);
            const r = await cloudClient.anchorNom151(payload);
            stEl.className = "alert ok";
            stEl.textContent = "Hash anclado en nube (sin texto clínico): " + r.anchor.folio + " · pscCertified=" + r.anchor.pscCertified;
            outEl.textContent = JSON.stringify(r.anchor, null, 2);
            outEl.classList.remove("hidden");
          } catch (e) {
            stEl.className = "alert danger";
            stEl.textContent = e.message;
          }
        });
      }
      if ($("btn-f4-n151-stamp")) {
        $("btn-f4-n151-stamp").addEventListener("click", async () => {
          const stEl = $("f4-n151-status");
          try {
            ensureCloudClientUrl();
            const latest = f4NomChain[f4NomChain.length - 1];
            if (!latest) throw new Error("Genera primero un sello SHA-256 local.");
            await cloudClient.stampNom151(window.RANom151.buildAnchorPayload(latest));
          } catch (e) {
            stEl.className = "alert danger";
            stEl.textContent = e.message;
          }
        });
      }
"""


def patch_index():
    p = ROOT / "index.html"
    h = p.read_text(encoding="utf-8")

    # CSS para textarea y pre dentro de modales
    h = rep_once(
        h,
        '    .modal input, .modal select { border-radius: var(--r-ctl); min-height: 46px; padding: 0 14px; border-color: var(--line); box-shadow: inset 0 1px 2px rgba(0, 0, 0, 0.04); }\n    .toast { border-radius: 999px; padding: 12px 20px; }',
        CSS_BLOCK,
        "CSS modal textarea/pre",
    )

    # Versiones visibles Hub v0.23 -> v0.24
    h = rep_once(
        h,
        '<h1><span class="brand-name">Resident Assist</span> <span class="ver-pill">v0.23</span></h1>',
        '<h1><span class="brand-name">Resident Assist</span> <span class="ver-pill">v0.24</span></h1>',
        "header ver-pill",
    )
    h = rep_once(
        h,
        '<div class="foot-brand">Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.23</span></div>',
        '<div class="foot-brand">Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.24</span></div>',
        "footer ver-pill",
    )

    # Botones Fase 4 en Núcleo, Ajustes y Footer (sin tocar header móvil)
    h = rep_once(
        h,
        '<button type="button" class="btn btn-secondary" id="btn-open-dgis"><svg class="ic gold"><use href="#i-search"/></svg>Catálogos DGIS</button>',
        '<button type="button" class="btn btn-secondary" id="btn-open-dgis"><svg class="ic gold"><use href="#i-search"/></svg>Catálogos DGIS</button>\n            <button type="button" class="btn btn-secondary" id="btn-open-fase4"><svg class="ic gold"><use href="#i-sparkles"/></svg>Fase 4 · FHIR · RAG · NOM-151</button>',
        "sec-nucleo btn-open-fase4",
    )
    h = rep_once(
        h,
        '<button type="button" class="btn btn-secondary btn-sm" id="btn-open-dgis-cfg">Catálogos DGIS offline</button>',
        '<button type="button" class="btn btn-secondary btn-sm" id="btn-open-dgis-cfg">Catálogos DGIS offline</button>\n          <button type="button" class="btn btn-secondary btn-sm" id="btn-open-fase4-cfg">RAG · FHIR R4 · NOM-151</button>',
        "sec-cloud-link btn-open-fase4-cfg",
    )
    h = rep_once(
        h,
        '<button type="button" id="foot-open-dgis">Catálogos DGIS (CIE-9-MC · CLUES · CNIS)</button>',
        '<button type="button" id="foot-open-dgis">Catálogos DGIS (CIE-9-MC · CLUES · CNIS)</button>\n        <button type="button" id="foot-open-fase4">Fase 4 · RAG, FHIR R4 y NOM-151</button>',
        "foot-open-fase4",
    )

    # Insertar Modal Fase 4 y cargar nuevos núcleos ES5
    h = rep_once(
        h,
        '  <div class="toast" id="toast" role="status" aria-live="polite"></div>\n\n  <script src="./core/ra-cie10-1.0.js"></script>',
        MODAL_FASE4_HTML + '\n  <div class="toast" id="toast" role="status" aria-live="polite"></div>\n\n  <script src="./core/ra-cie10-1.0.js"></script>',
        "modal-fase4 html",
    )
    h = rep_once(
        h,
        '  <script src="./core/ra-dgis-1.0.js"></script>',
        '  <script src="./core/ra-dgis-1.0.js"></script>\n  <script src="./core/ra-fhir-r4-1.0.js"></script>\n  <script src="./core/ra-nom151-1.0.js"></script>\n  <script src="./core/ra-rag-search-1.0.js"></script>\n  <script src="./core/ra-rag-calc-1.0.js"></script>',
        "scripts fase 4",
    )

    # Tarjetas actualizadas en SPECIALTIES
    h = rep_once(
        h,
        '          appName: "Recetario",\n          version: "v1.31",\n          status: "live",\n          group: "spec",\n          href: "./apps/receta/",\n          icon: "./apps/receta/icon.svg",\n          desc: "Recetario médico offline con inicio de sesión por PIN o Face ID/huella (todo cifrado en el teléfono), firma, logo, sello y marca de agua cifrados, catálogo de 403 genéricos (sin dosis sugeridas), 65 plantillas por padecimiento en 11 especialidades (adulto y pediatría por peso), autocompletado CIE-10 OMS, alertas RIS art. 29–30 / R1 / PDE5 / doble anticoagulante, solicitud de estudios, hoja de referencia (NOM-004), resultados cifrados (LAB), agenda cifrada y PDF en el dispositivo. Sin IA.",\n          tags: ["Expediente Fase 1–4", "Consultorio Lite", "Alertas R1 · PDE5 · Anticoag.", "403 genéricos", "65 plantillas · 11 esp.", "CIE-10 offline", "PIN / Face ID", "138 pruebas"],',
        '          appName: "Recetario",\n          version: "v1.33",\n          status: "live",\n          group: "spec",\n          href: "./apps/receta/",\n          icon: "./apps/receta/icon.svg",\n          desc: "Recetario médico offline con inicio de sesión por PIN o Face ID/huella (todo cifrado en el teléfono), firma, logo, sello y marca de agua cifrados, exportación local HL7 FHIR R4 (Bundle/document), catálogo de 403 genéricos (sin dosis sugeridas), 65 plantillas por padecimiento en 11 especialidades (adulto y pediatría por peso), autocompletado CIE-10 OMS, alertas RIS art. 29–30 / R1 / PDE5 / doble anticoagulante, solicitud de estudios, hoja de referencia (NOM-004), resultados cifrados (LAB), agenda cifrada y PDF en el dispositivo. Sin IA.",\n          tags: ["HL7 FHIR R4 local", "Expediente Fase 1–4", "Consultorio Lite", "Alertas R1 · PDE5 · Anticoag.", "403 genéricos", "65 plantillas · 11 esp.", "CIE-10 offline", "138 pruebas"],',
        "card receta",
    )
    h = rep_once(
        h,
        '          appName: "Resident Study",\n          version: "v1.6",\n          status: "live",\n          group: "spec",\n          href: "./apps/study/",\n          icon: "./apps/study/icon.svg",\n          desc: "Motor de estudio offline para residentes (R1–R4) y especialistas: audio offline del resumen, enlace directo por tema o especialidad (#mod=&tema=), plan de estudio de 14 días sincronizado con Ritmo, resúmenes con guías citadas, tarjetas SM-2, cuestionarios y casos interactivos. 15 especialidades · 120 temas.",\n          tags: ["15 especialidades · 120 temas", "Audio offline · Plan · Ritmo", "64 pruebas"],',
        '          appName: "Resident Study",\n          version: "v1.7",\n          status: "live",\n          group: "spec",\n          href: "./apps/study/",\n          icon: "./apps/study/icon.svg",\n          desc: "Motor de estudio offline para residentes (R1–R4) y especialistas: buscador RAG local trazable sobre los 120 temas aprobados, audio offline del resumen, enlace directo por tema o especialidad (#mod=&tema=), plan de estudio de 14 días sincronizado con Ritmo, resúmenes con guías citadas, tarjetas SM-2, cuestionarios y casos interactivos.",\n          tags: ["15 especialidades · 120 temas", "RAG aprobado offline", "Audio offline · Plan · Ritmo", "64 pruebas"],',
        "card study",
    )
    h = rep_once(
        h,
        '          appName: "USMLE Assist",\n          version: "v1.4",\n          status: "live",\n          group: "spec",\n          href: "./apps/usmle/",\n          icon: "./apps/usmle/icon.svg",\n          desc: "Preparación offline para USMLE Step 1 (Pass/Fail, 14 bloques de 30 min) y Step 2 CK (16 bloques de 30 min): plan de estudio de 14 días sincronizado con Ritmo, bloques con candado, bolsa de descanso, perlas SM-2 y diagnóstico por sistema y disciplina. No afiliado a la FSMB ni al NBME · banco en borrador.",',
        '          appName: "USMLE Assist",\n          version: "v1.5",\n          status: "live",\n          group: "spec",\n          href: "./apps/usmle/",\n          icon: "./apps/usmle/icon.svg",\n          desc: "Preparación offline para USMLE Step 1 (Pass/Fail, 14 bloques de 30 min) y Step 2 CK (16 bloques de 30 min): plan de estudio de 14 días sincronizado con Ritmo, bloques con candado, bolsa de descanso, perlas SM-2 y diagnóstico por sistema y disciplina. No afiliado a la FSMB ni al NBME · contenido clínico aprobado (0 POR PRECISAR).",',
        "card usmle",
    )
    h = rep_once(
        h,
        '          appName: "MIR Assist",\n          version: "v1.1",\n          status: "live",\n          group: "spec",\n          href: "./apps/mir/",\n          icon: "./apps/mir/icon.svg",\n          desc: "Preparación offline para el MIR con el formato de la convocatoria 2026: 200 preguntas + 10 de reserva, 4 opciones, 4 h 30 min y puntuación +3/−1 con netas; botón «Dejar en blanco», análisis «¿te convino arriesgar?», plan de estudio sincronizado con Ritmo, perlas SM-2 y diagnóstico por área y asignatura. No pertenece al Ministerio de Sanidad · banco en borrador.",',
        '          appName: "MIR Assist",\n          version: "v1.2",\n          status: "live",\n          group: "spec",\n          href: "./apps/mir/",\n          icon: "./apps/mir/icon.svg",\n          desc: "Preparación offline para el MIR con el formato de la convocatoria 2026: 200 preguntas + 10 de reserva, 4 opciones, 4 h 30 min y puntuación +3/−1 con netas; botón «Dejar en blanco», análisis «¿te convino arriesgar?», plan de estudio sincronizado con Ritmo, perlas SM-2 y diagnóstico por área y asignatura. No pertenece al Ministerio de Sanidad · contenido clínico aprobado (0 POR PRECISAR).",',
        "card mir",
    )

    # Escape + JS de Fase 4
    h = rep_once(
        h,
        '        if (e.key === "Escape" && $("modal-dgis") && $("modal-dgis").classList.contains("open")) {\n          closeDgisModal();\n        }',
        '        if (e.key === "Escape" && $("modal-dgis") && $("modal-dgis").classList.contains("open")) {\n          closeDgisModal();\n        }\n        if (e.key === "Escape" && $("modal-fase4") && $("modal-fase4").classList.contains("open")) {\n          closeFase4Modal();\n        }',
        "Escape modal-fase4",
    )
    h = rep_once(
        h,
        '      if ($("btn-cl-save-url")) {',
        JS_FASE4 + '\n      if ($("btn-cl-save-url")) {',
        "JS Fase 4",
    )

    p.write_text(h, encoding="utf-8")


def main():
    patch_sw()
    patch_index()
    print("OK: Hub v0.24 (resident-assist-hub-v0.24) actualizado correctamente.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
