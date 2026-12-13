# -*- coding: utf-8 -*-
"""Nota segura (plantilla A): nada de la ficha ni de la receta entra a la nota sin verse.

Corrige el hallazgo del médico (12 dic 2026, MG): la nota salía con diagnóstico, plan y
tratamiento de otra patología.
  1. PLAN / INDICACIONES ya no copia sola la receta (que Recetas precarga del protocolo abierto):
     solo entra si se marca «Agregar receta al plan», que muestra qué medicamentos son.
  2. DIAGNÓSTICO ya no cae escondido a la ficha: se precarga a la vista en su campo al elegir
     paciente (y se vacía si la ficha no lo trae, para no arrastrar el del anterior).
  3. Al cambiar de un paciente a otro se limpian dictado, signos, campos NOM-004 y receta; la nota
     anterior queda en memoria (solo esta sesión) con el botón «Recuperar nota anterior».
  4. Un recuadro muestra paciente activo (iniciales) y alergias.
Sin claves nuevas de localStorage, sin cambiar dosis ni criterios clínicos.
"""
from _inicio_minimal import run, Doc  # noqa: F401  (Doc lo usan los parches por app)

CSS_NOTA = '''    /* ---------- v%(new)s · Nota segura: lo que viene de la ficha o de la receta se ve antes de entrar ---------- */
    .nota-origen { margin: 12px 0 2px; padding: 11px 13px; border-radius: 14px; border: 1px dashed var(--gold-line); background: var(--gold-soft); font-size: 13px; color: var(--text-2); display: grid; gap: 7px; }
    .nota-origen strong { color: var(--text); }
    .nota-origen .check-pill { align-items: flex-start; white-space: normal; line-height: 1.35; }
    .nota-origen .nota-origen-sub { color: var(--muted); font-size: 12.5px; }
    .nota-origen .btn { justify-self: start; }
'''

CAMPOS_BASE = ["nota-input", "nota-output", "nv-ta", "nv-fc", "nv-fr", "nv-temp", "nv-spo2", "nv-glu",
               "nota-edadsexo", "nota-folio", "nota-dx", "nota-pron", "nota-ref-envia", "nota-ref-recibe"]

RX_TITULO_STD = "formatRxItem(i).title"
RX_LINEA_STD = 'formatRxItem(i).title + " — " + formatRxItem(i).line'

_JS_CABEZA = '''      /* v%(new)s · Nota segura: nada de la ficha ni de la receta entra a la nota sin verse en #nota-origen. */
      var raNotaRx = false, raNotaPrev = null; /* var: renderReceta puede correr antes de esta línea */
      const RA_NOTA_CAMPOS = [@CAMPOS@];
      const RA_NOTA_FICHA = [@FICHA@]; /* datos que la ficha alimenta (peso, edad, TFG…): se vacían al cambiar de paciente */
      const RA_NOTA_CHECKS = "@CHECKS@";
'''

_JS_RX = '''      function raNotaRxTitulo(i) { return @TITULO@; }
      function raNotaRxLinea(i) { return @LINEA@; }
      function raNotaUsaRx() { return raNotaRx && !rxState.blocked && rxState.items.length > 0; }
      function raNotaPlan(sep) { return raNotaUsaRx() ? rxState.items.map(raNotaRxLinea).filter(Boolean).join(sep) : ""; }
'''

_JS_SIN_RX = '''      function raNotaUsaRx() { return false; }
      function raNotaPlan() { return ""; }
'''

_JS_RENDER_A = '''      function raNotaOrigenRender() {
        const box = $("nota-origen"); if (!box) return;
        const f = getActiveFicha();
        const out = [];
        out.push(f
          ? "<div><strong>Paciente activo:</strong> " + escapeHtml(initialsOf(f.nombre)) + " · <strong>Alergias:</strong> " + escapeHtml(f.alergias || "sin capturar") + "</div>"
          : "<div><strong>Sin paciente activo.</strong> La nota usa solo lo que escribas aquí.</div>");
'''

_JS_RENDER_RX = '''        if (rxState.blocked) out.push('<div class="nota-origen-sub">Plan: la receta está bloqueada por banderas rojas; no se agrega.</div>');
        else if (rxState.items.length) out.push('<label class="check-pill"><input type="checkbox" id="nota-incluir-rx"' + (raNotaRx ? " checked" : "") + " /> Agregar receta al plan: " + escapeHtml(rxState.items.map(raNotaRxTitulo).filter(Boolean).join(", ")) + "</label>");
        else out.push('<div class="nota-origen-sub">Plan: sin receta; escríbelo en el dictado o ármala en Recetas.</div>');
'''

_JS_RENDER_B = '''        if (raNotaPrev) out.push('<button type="button" class="btn btn-secondary btn-sm" id="btn-nota-recuperar">Recuperar nota anterior (' + escapeHtml(raNotaPrev.px) + ")</button>");
        box.innerHTML = out.join("");
      }
      function raNotaVaciar(el) { if (el.tagName === "SELECT") el.selectedIndex = 0; else el.value = ""; }
      function raNotaChecks() { return RA_NOTA_CHECKS ? Array.from(document.querySelectorAll(RA_NOTA_CHECKS)) : []; }
      function raNotaReset(guardar) {
        const snap = {}; let lleno = false;
        RA_NOTA_CAMPOS.forEach((id) => { const el = $(id); if (el) { snap[id] = el.value; if (String(el.value || "").trim()) lleno = true; } });
        const chk = raNotaChecks();
        if (chk.some((el) => el.checked)) lleno = true;
        const f = getActiveFicha();
        raNotaPrev = guardar !== false && lleno ? { px: f ? initialsOf(f.nombre) : "sin paciente", campos: snap, checks: chk.map((el) => el.checked)@RXSNAP@ } : null;
        RA_NOTA_CAMPOS.forEach((id) => { const el = $(id); if (el) raNotaVaciar(el); });
        chk.forEach((el) => { el.checked = false; });
        RA_NOTA_FICHA.forEach((id) => { const el = $(id); if (el) el.value = ""; });
'''

_JS_RESET_RX = '''        /* edited = true: el protocolo abierto para el paciente anterior no vuelve a llenar la receta; se recarga solo al elegir protocolo */
        raNotaRx = false; rxState.items = []; rxState.diag = ""; rxState.indic = ""; rxState.edited = true;
        renderReceta();
'''

_JS_RESET_SIN_RX = '''        raNotaRx = false;
'''

_JS_COLA = '''        try { $("nota-input").dispatchEvent(new Event("input")); } catch (_) {}
        raNotaOrigenRender();
      }
      /* Fin de guardia / borrar fichas: se limpia sin dejar copia para recuperar (LFPDPPP). */
      function raNotaPurgar() { raNotaReset(false); raNotaOrigenRender(); }
      document.addEventListener("change", (e) => { if (e.target && e.target.id === "nota-incluir-rx") raNotaRx = e.target.checked; });
      document.addEventListener("click", (e) => {
        if (!e.target.closest || !e.target.closest("#btn-nota-recuperar") || !raNotaPrev) return;
        Object.entries(raNotaPrev.campos).forEach(([id, v]) => { const el = $(id); if (el) el.value = v; });
        raNotaChecks().forEach((el, k) => { if (raNotaPrev.checks && k < raNotaPrev.checks.length) el.checked = raNotaPrev.checks[k]; });@RXREST@
        raNotaPrev = null;
        try { $("nota-input").dispatchEvent(new Event("input")); } catch (_) {}
        raNotaOrigenRender(); showToast("Nota anterior recuperada. Revisa que sea del paciente correcto.");
      });

      function buildNom004Note() {'''


def js_nota(new, campos_extra=(), con_rx=True, rx_titulo=RX_TITULO_STD, rx_linea=RX_LINEA_STD, ficha_ids=(), checks=""):
    """Funciones de la nota segura. Sin receta (UCI) no toca rxState."""
    campos = ", ".join('"%s"' % c for c in list(CAMPOS_BASE) + list(campos_extra))
    ficha = ", ".join('"%s"' % c for c in ficha_ids)
    out = _JS_CABEZA.replace("%(new)s", new).replace("@CAMPOS@", campos).replace("@FICHA@", ficha).replace("@CHECKS@", checks)
    out += _JS_RX.replace("@TITULO@", rx_titulo).replace("@LINEA@", rx_linea) if con_rx else _JS_SIN_RX
    out += _JS_RENDER_A + (_JS_RENDER_RX if con_rx else "") + _JS_RENDER_B
    out += (_JS_RESET_RX if con_rx else _JS_RESET_SIN_RX) + _JS_COLA
    if con_rx:
        out = out.replace("@RXSNAP@", ", rx: rxState.edited && rxState.items.length ? { items: rxState.items, diag: rxState.diag, indic: rxState.indic, edited: true, incluir: raNotaRx } : null")
        out = out.replace("@RXREST@", "\n        if (raNotaPrev.rx) { Object.assign(rxState, { items: raNotaPrev.rx.items, diag: raNotaPrev.rx.diag, indic: raNotaPrev.rx.indic, edited: true }); raNotaRx = raNotaPrev.rx.incluir; renderReceta(); }")
    else:
        out = out.replace("@RXSNAP@", "").replace("@RXREST@", "")
    return out


_TEST = '''}],
          ["v%(new)s Nota segura: @NOMBRE@", () => {
            const ids = RA_NOTA_CAMPOS.concat(RA_NOTA_FICHA).filter((i) => $(i)), prev = ids.map((i) => $(i).value);
            const chk = raNotaChecks(), prevChk = chk.map((el) => el.checked);
            const sF = fichas, sA = activeFichaId, sRx = raNotaRx, sPrev = raNotaPrev;@RX_SAVE@
            try {
              fichas = [{ id: "ra-test-ns", nombre: "Zz Prueba", edad: "50", sexo: "M", dx: "Dx de prueba ficha" }]; activeFichaId = "ra-test-ns";
              $("nota-dx").value = ""; $("nota-input").value = "Paciente refiere cefalea."; raNotaRx = false;
              const sinDxFicha = !/Dx de prueba ficha/.test(buildNom004Note());
@RX_PRUEBA@              raNotaReset();@RX_RELLENO@
              const limpio = $("nota-input").value === "" && $("nota-dx").value === "" && raNotaRx === false && !!raNotaPrev && chk.every((el) => !el.checked);
              raNotaPurgar();
              const purga = raNotaPrev === null;
              return sinDxFicha && @RX_OK@limpio && purga && !!$("nota-origen");
            } finally {
              ids.forEach((i, k) => { $(i).value = prev[k]; });
              chk.forEach((el, k) => { el.checked = prevChk[k]; });
              fichas = sF; activeFichaId = sA; raNotaRx = sRx; raNotaPrev = sPrev;@RX_REST@
              raNotaOrigenRender();
            }
          }]
        ];
        let ok = 0; const fails = [];'''


def test_nota(drugs=None, item=None):
    """Plantilla de la prueba (run() le aplica %(new)s). `drugs`: catálogo de la app; None = sin receta."""
    if drugs:
        item = item or '{ key: Object.keys(%s)[0], cant: 1, freq: 8, dias: 5, nota: "" }' % drugs
        rep = {
            "@NOMBRE@": "sin «Agregar receta al plan» el plan no copia la receta, el diagnóstico no cae a la ficha, cambiar de paciente limpia sin que el protocolo anterior rellene la receta y Fin de guardia no deja copia",
            "@RX_SAVE@": " const sRxS = { items: rxState.items, diag: rxState.diag, indic: rxState.indic, edited: rxState.edited };",
            "@RX_PRUEBA@": ("              rxState.items = [" + item + "]; rxState.edited = false;\n"
                            '              const sinRx = raNotaPlan("; ") === "";\n'
                            "              raNotaRx = true;\n"
                            '              const conRx = raNotaPlan("; ").length > 0;\n'
                            "              raNotaRx = false;\n"),
            "@RX_RELLENO@": "\n              renderProtocol();\n              const sinRelleno = rxState.items.length === 0;",
            "@RX_OK@": "sinRx && conRx && sinRelleno && ",
            "@RX_REST@": " Object.assign(rxState, sRxS); renderProtocol();",
        }
    else:
        rep = {"@NOMBRE@": "el diagnóstico no cae a la ficha, cambiar de paciente limpia y permite recuperar y Fin de guardia no deja copia",
               "@RX_SAVE@": "", "@RX_PRUEBA@": "", "@RX_RELLENO@": "", "@RX_OK@": "", "@RX_REST@": ""}
    out = _TEST
    for k, v in rep.items():
        out = out.replace(k, v)
    assert "%" not in out.replace("%(new)s", "")
    return out


PLAN_LINEA_STD = '''"PLAN / INDICACIONES: " + (rxState.items.length ? rxState.items.map((i) => formatRxItem(i).title + " — " + formatRxItem(i).line).join(" | ") : "[NO REFERIDO]"),'''
PLAN_MULTI_MG = '''        const plan = rxState.items.length
          ? rxState.items.map((i) => formatRxItem(i).title + " — " + formatRxItem(i).line).join("; ")
          : "";'''
PLAN_UNA_STD = '''        const plan = rxState.items.length ? rxState.items.map((i) => formatRxItem(i).title + " — " + formatRxItem(i).line).join("; ") : "";'''
NUEVO_PLAN_LINEA = '''"PLAN / INDICACIONES: " + (raNotaPlan(" | ") || "[NO REFERIDO]"),'''
NUEVO_PLAN_INBOX = '''        const plan = raNotaPlan("; ");'''

EDADSEXO = '''
        const raEdadSexo = [f.sexo === "F" ? "Femenino" : f.sexo === "M" ? "Masculino" : "", f.edad ? f.edad + " años" : ""].filter(Boolean).join(", ");
        if (raEdadSexo && !$("nota-edadsexo").value) $("nota-edadsexo").value = raEdadSexo;'''

SELECTS_NO = ("-sexo", "-estado")


def ficha_ids_de(app_id):
    """Ids que syncFichaToApp llena desde la ficha (peso, edad, talla, Cr, SDG…), sin listas desplegables."""
    import re, subprocess
    src = subprocess.run(["git", "show", "HEAD:apps/%s/index.html" % app_id], capture_output=True, check=True).stdout.decode("utf-8")
    i = src.index("      function syncFichaToApp(f) {")
    j = src.index("\n      }\n", i)
    ids = re.findall(r'\$\("([a-z0-9-]+)"\)\.value = f\.', src[i:j])
    ids += re.findall(r'"([a-z0-9-]+)"', "".join(re.findall(r'\[([^\]]+)\]\.forEach\(\(id\) => set\(id, f\.', src[i:j])))
    out = []
    for x in ids + ["rx-tfg"]:
        if x.startswith("nota-") or x.endswith(SELECTS_NO) or x in out:
            continue
        if ('id="%s"' % x) in src:
            out.append(x)
    return out


def reps_template_a(con_rx=True, plan_linea=PLAN_LINEA_STD, plan_inbox=PLAN_MULTI_MG, con_edadsexo=True):
    """Reemplazos comunes de la plantilla A (MG y derivadas). Cada uno se exige 1 vez.
    plan_linea / plan_inbox = None: la app no tiene ese texto (no se toca)."""
    r = [
        # recuadro visible antes de los botones de estructurar
        ('''          <div class="btn-duo no-print">
            <button type="button" class="btn btn-primary btn-lg" id="btn-format-local">''',
         '''          <div class="nota-origen no-print" id="nota-origen" aria-live="polite"></div>

          <div class="btn-duo no-print">
            <button type="button" class="btn btn-primary btn-lg" id="btn-format-local">''', 1),
        # funciones nuevas justo antes de la nota (se sustituye en aplicar())
        ("      function buildNom004Note() {", None, 1),
        # sin caídas escondidas a la ficha
        ('''const dx = $("nota-dx").value.trim() || f?.dx || "[NO REFERIDO]";''',
         '''const dx = $("nota-dx").value.trim() || "[NO REFERIDO]";''', 1),
        ('''const rawDx = v("nota-dx") || (f && f.dx ? String(f.dx).trim() : "");''',
         '''const rawDx = v("nota-dx");''', 1),
        # la ficha llena a la vista dx y folio, sin pisar lo que el médico ya escribió
        # (al cambiar de paciente raNotaReset ya los dejó vacíos)
        ('''        if (f.dx) $("nota-dx").value = f.dx;
        if (f.folio) $("nota-folio").value = f.folio;''',
         '''        if (f.dx && !$("nota-dx").value) $("nota-dx").value = f.dx;
        if (f.folio && !$("nota-folio").value) $("nota-folio").value = f.folio;''' + (EDADSEXO if con_edadsexo else "")
         + ('''
        if (f.dx && !rxState.diag) rxState.diag = f.dx;''' if con_rx else "") + '''
        raNotaOrigenRender();''', 1),
        # al cambiar de un paciente a otro, se limpia (con recuperación en memoria)
        ('''        if (activeFichaId !== b.dataset.fid) raScribePurge();''',
         '''        if (activeFichaId !== b.dataset.fid) { raScribePurge(); if (activeFichaId) raNotaReset(); }''', 1),
        ('''      $("btn-ficha-nuevo").addEventListener("click", () => { raScribePurge(); activeFichaId = null;''',
         '''      $("btn-ficha-nuevo").addEventListener("click", () => { raScribePurge(); if (activeFichaId) raNotaReset(); activeFichaId = null;''', 1),
        ('''        if (activeFichaId !== obj.id) raScribePurge();''',
         '''        if (activeFichaId !== obj.id) { raScribePurge(); if (activeFichaId) raNotaReset(); }''', 1),
        # borrar fichas y Fin de guardia: limpieza sin copia
        ('''raScribePurge(); fichas = []; activeFichaId = null;''',
         '''raScribePurge(); raNotaPurgar(); fichas = []; activeFichaId = null;''', 1),
        ('''raScribePurge(); historyItems = []; fichas = []; activeFichaId = null;''',
         '''raScribePurge(); raNotaPurgar(); historyItems = []; fichas = []; activeFichaId = null;''', 1),
    ]
    if con_rx:
        # plan solo con la receta marcada
        if plan_linea:
            r.append((plan_linea, NUEVO_PLAN_LINEA, 1))
        if plan_inbox:
            r.append((plan_inbox, NUEVO_PLAN_INBOX, 1))
        # el recuadro se actualiza con la receta
        r.append(('''      function renderReceta() {
        const ctx = getRxCtx();''',
                  '''      function renderReceta() {
        raNotaOrigenRender();
        const ctx = getRxCtx();''', 1))
    return r


def aplicar(new, extra_reps=(), campos_extra=(), con_rx=True, rx_titulo=RX_TITULO_STD, rx_linea=RX_LINEA_STD,
            plan_linea=PLAN_LINEA_STD, plan_inbox=PLAN_MULTI_MG, con_edadsexo=True, app_id=None, ficha_ids=None, checks=""):
    """Devuelve la lista `extra` para run(): reemplazos de plantilla A + JS + los propios de la app."""
    if ficha_ids is None:
        ficha_ids = ficha_ids_de(app_id) if app_id else []
    out = []
    for old, nuevo, n in reps_template_a(con_rx, plan_linea, plan_inbox, con_edadsexo):
        if nuevo is None:
            nuevo = js_nota(new, campos_extra, con_rx, rx_titulo, rx_linea, ficha_ids, checks)
        out.append((old, nuevo, n))
    out.extend(extra_reps)
    return out


# Compatibilidad con patch_mg_v1.16.py
TEST_NOTA = test_nota("MG_DRUGS")
