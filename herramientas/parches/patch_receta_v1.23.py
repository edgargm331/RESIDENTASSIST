#!/usr/bin/env python3
"""
Parche reproducible: Recetario v1.22 -> v1.23 (65 plantillas separadas en 11 especialidades vía plantillas.js)
Actualiza apps/receta/sw.js, apps/receta/index.html, index.html (Hub), pruebas/e2e_ra.cjs, CLAUDE.md y README.md.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def rep(src: str, old: str, new: str, count: int, label: str) -> str:
    n = src.count(old)
    if n != count:
        raise AssertionError(f"[{label}] esperaba {count} ocurrencias, encontre {n}:\n{old[:140]}")
    return src.replace(old, new)


def patch_sw():
    p = ROOT / "apps" / "receta" / "sw.js"
    s = p.read_text(encoding="utf-8")
    s = rep(s, "Recetario v1.22", "Recetario v1.23", 1, "sw comment")
    s = rep(s, 'const CACHE_NAME = "receta-assist-v1.22";', 'const CACHE_NAME = "receta-assist-v1.23";', 1, "sw CACHE_NAME")
    s = rep(
        s,
        '  "./catalogo.js",\n  "./jspdf.umd.min.js",',
        '  "./catalogo.js",\n  "./plantillas.js",\n  "./jspdf.umd.min.js",',
        1,
        "sw CORE_ASSETS plantillas.js",
    )
    p.write_text(s, encoding="utf-8")
    print("OK apps/receta/sw.js -> receta-assist-v1.23")


def patch_receta_html():
    p = ROOT / "apps" / "receta" / "index.html"
    s = p.read_text(encoding="utf-8")

    # 1. Versiones y contadores de pruebas
    s = rep(s, "/* Recetario v1.22 ·", "/* Recetario v1.23 ·", 1, "css version comment")
    s = rep(s, '<h1>Recetario <span class="spec-pill">v1.22</span></h1>', '<h1>Recetario <span class="spec-pill">v1.23</span></h1>', 1, "header pill")
    s = rep(s, "<h3>Autodiagnóstico determinístico (100 pruebas)</h3>", "<h3>Autodiagnóstico determinístico (104 pruebas)</h3>", 1, "selftest title")
    s = rep(s, "Ejecutar pruebas (100)</button>", "Ejecutar pruebas (104)</button>", 1, "selftest button")
    s = rep(s, 'const VERSION = "1.22";', 'const VERSION = "1.23";', 1, "JS VERSION")

    # 2. CSS para encabezados por especialidad
    s = rep(
        s,
        '    .tpl-src { font-size: 12px; line-height: 1.45; color: var(--muted); padding: 8px 12px; border-radius: 12px; background: var(--inset, rgba(127,127,127,0.06)); border: 1px solid var(--line); margin: 0; }\n  </style>',
        '''    .tpl-src { font-size: 12px; line-height: 1.45; color: var(--muted); padding: 8px 12px; border-radius: 12px; background: var(--inset, rgba(127,127,127,0.06)); border: 1px solid var(--line); margin: 0; }
    .tpl-esp-head { display: flex; align-items: center; justify-content: space-between; gap: 8px; padding: 10px 2px 4px; margin-top: 4px; border-top: 1px solid var(--line); font-size: 11.5px; font-weight: 800; letter-spacing: 0.08em; text-transform: uppercase; color: var(--gold-text); }
    .tpl-esp-head:first-child { border-top: none; padding-top: 2px; margin-top: 0; }
  </style>''',
        1,
        "CSS tpl-esp-head",
    )

    # 3. Tarjeta #rx-tpl-card: buscador + selector de especialidad (#rx-tpl-esp)
    s = rep(
        s,
        '''          <input type="text" id="rx-tpl-q" placeholder="Buscar padecimiento o fármaco (ej. faringitis, IVU, lumbalgia)..." autocomplete="off" />
          <div class="pill-wrap" id="rx-tpl-kind">
            <button type="button" class="pill active" data-kind="todas">Todas</button>
            <button type="button" class="pill" data-kind="base">Integradas</button>
            <button type="button" class="pill" data-kind="mias">Mis plantillas</button>
            <button type="button" class="pill" data-kind="ped">Pediatría</button>
          </div>
          <div class="cat-list" id="rx-tpl-list"></div>
          <p class="muted" style="font-size:12px;margin:0">Esquemas de adulto copiados de los protocolos de MG, ORL y GyO (guía citada en cada una). Se cargan editables: revisa alergias, embarazo y función renal; las alertas se recalculan. Pediatría: dosis calculadas por peso con los esquemas de Pedi Assist.</p>''',
        '''          <div class="grid-2">
            <input type="text" id="rx-tpl-q" placeholder="Buscar padecimiento, especialidad o fármaco..." autocomplete="off" />
            <select id="rx-tpl-esp" aria-label="Filtrar por especialidad"><option value="todas">Todas las especialidades</option></select>
          </div>
          <div class="pill-wrap" id="rx-tpl-kind">
            <button type="button" class="pill active" data-kind="todas">Todas</button>
            <button type="button" class="pill" data-kind="base">Integradas</button>
            <button type="button" class="pill" data-kind="mias">Mis plantillas</button>
            <button type="button" class="pill" data-kind="ped">Pediatría</button>
          </div>
          <div class="cat-list" id="rx-tpl-list"></div>
          <p class="muted" style="font-size:12px;margin:0">Esquemas separados por especialidad y copiados de las apps de Resident Assist (MG, Pedi, ORL, Derma, Oftalmo, GyO, TyO, MI, Cx, Psiq y Geri; guía citada en cada una). Se cargan editables: revisa alergias, embarazo y TFG; las alertas se recalculan.</p>''',
        1,
        "HTML rx-tpl-card",
    )

    # 4. Incluir ./plantillas.js
    s = rep(
        s,
        '  <script src="./catalogo.js"></script>\n  <script src="./jspdf.umd.min.js"></script>',
        '  <script src="./catalogo.js"></script>\n  <script src="./plantillas.js"></script>\n  <script src="./jspdf.umd.min.js"></script>',
        1,
        "script src plantillas.js",
    )

    # 5. Reemplazar arrays en línea por referencias a plantillas.js
    start_marker = "      const RX_PLANTILLAS = ["
    end_marker = "      /* Cálculo mg/kg -> mL (mismo de Pedi Assist). spec: mgKgDay | mgKgDose, freqH, concMg, concMl, maxDoseMg, maxDayMg, maxDayMgLt50, gotasPerMl */"
    i0 = s.index(start_marker)
    i1 = s.index(end_marker)
    assert i1 > i0, "no se encontro bloque de plantillas"
    replacement_block = '''      const RX_ESPECIALIDADES = Array.isArray(window.RECETA_ESPECIALIDADES) ? window.RECETA_ESPECIALIDADES : [];
      const RX_ESP_MAP = new Map(RX_ESPECIALIDADES.map((e) => [e.id, e]));
      const RX_PLANTILLAS = Array.isArray(window.RECETA_PLANTILLAS) ? window.RECETA_PLANTILLAS : [];
      const RX_PLANTILLAS_PED = Array.isArray(window.RECETA_PLANTILLAS_PED) ? window.RECETA_PLANTILLAS_PED : [];
'''
    s = s[:i0] + replacement_block + s[i1:]
    print("OK bloque inline RX_PLANTILLAS movido a plantillas.js")

    # 6. Estado tplEsp, población de #rx-tpl-esp, renderTplList agrupado por especialidad y eventos
    s = rep(
        s,
        '''      let tplKind = "todas";
      let tplSel = null; // { t, propia }''',
        '''      let tplKind = "todas";
      let tplEsp = "todas";
      let tplSel = null; // { t, propia }''',
        1,
        "tplEsp state",
    )

    s = rep(
        s,
        '''      function tplMatches(t, q) {
        if (!q) return true;
        const h = tplNorm([t.nombre, t.tags, t.diag, t.cie10, t.grupo].join(" ") + " " + (t.items || []).map(tplGen).join(" "));
        return q.split(/\\s+/).every((w) => h.indexOf(w) >= 0);
      }
      function renderTplList() {
        const host = $("rx-tpl-list");
        if (!host) return;
        const q = tplNorm($("rx-tpl-q").value.trim());
        document.querySelectorAll("#rx-tpl-kind .pill").forEach((b) => b.classList.toggle("active", b.dataset.kind === tplKind));
        const propias = vaultDek ? statePlantillas.items.slice().sort((a, b) => (Number(b.usos) || 0) - (Number(a.usos) || 0)) : [];
        const list = [];
        if (tplKind !== "base" && tplKind !== "ped") propias.filter((t) => tplMatches(t, q)).forEach((t) => list.push({ t, propia: true }));
        if (tplKind !== "mias" && tplKind !== "ped") RX_PLANTILLAS.filter((t) => tplMatches(t, q)).forEach((t) => list.push({ t, propia: false }));
        if (tplKind === "todas" || tplKind === "ped") RX_PLANTILLAS_PED.filter((t) => tplMatches(t, q)).forEach((t) => list.push({ t, propia: false }));
        $("rx-tpl-count").textContent = String(list.length);
        host.innerHTML = list.length ? "" : '<p class="muted">' + (tplKind === "mias" && !propias.length ? "Aún no tienes plantillas propias: arma una receta y toca «Guardar como plantilla»." : "Sin coincidencias.") + "</p>";
        list.forEach(({ t, propia }) => {
          const b = document.createElement("button");
          b.type = "button"; b.className = "cat-row";
          b.innerHTML = `<div class="cat-top"><span class="cat-name">${esc(t.nombre)}</span><div style="display:flex;gap:4px">${t.ped ? '<span class="badge gold">Por peso</span>' : ""}${propia ? '<span class="badge gold">Mía</span>' : `<span class="badge">${esc(t.grupo)}</span>`}${t.cie10 ? `<span class="badge">${esc(t.cie10)}</span>` : ""}</div></div>
            <div class="muted">${esc((t.items || []).map(tplGen).join(" · "))}</div>`;
          b.onclick = () => openTplSheet(t, propia);
          host.appendChild(b);
        });
      }''',
        '''      function populateTplEspSelect() {
        const sel = $("rx-tpl-esp");
        if (!sel) return;
        const todas = RX_PLANTILLAS.concat(RX_PLANTILLAS_PED);
        let h = `<option value="todas">Todas las especialidades (${todas.length})</option>`;
        RX_ESPECIALIDADES.forEach((e) => {
          const n = todas.filter((t) => t.esp === e.id).length;
          if (n) h += `<option value="${esc(e.id)}">${esc(e.nombre)} (${n})</option>`;
        });
        sel.innerHTML = h;
        sel.value = tplEsp;
      }
      function tplMatches(t, q) {
        if (!q) return true;
        const eObj = t.esp ? RX_ESP_MAP.get(t.esp) : null;
        const h = tplNorm([t.nombre, t.tags, t.diag, t.cie10, t.grupo, t.esp, eObj ? eObj.nombre : ""].join(" ") + " " + (t.items || []).map(tplGen).join(" "));
        return q.split(/\\s+/).every((w) => h.indexOf(w) >= 0);
      }
      function renderTplRow(host, t, propia) {
        const b = document.createElement("button");
        b.type = "button"; b.className = "cat-row";
        const eObj = t.esp ? RX_ESP_MAP.get(t.esp) : null;
        const tag = propia ? '<span class="badge gold">Mía</span>' : (t.ped ? '<span class="badge gold">Por peso</span>' : `<span class="badge">${esc(eObj ? eObj.corto : (t.grupo || ""))}</span>`);
        b.innerHTML = `<div class="cat-top"><span class="cat-name">${esc(t.nombre)}</span><div style="display:flex;gap:4px;flex-wrap:wrap;justify-content:flex-end">${tag}${!propia && t.grupo && (!eObj || t.grupo !== eObj.corto) ? `<span class="badge">${esc(t.grupo)}</span>` : ""}${t.cie10 ? `<span class="badge">${esc(t.cie10)}</span>` : ""}</div></div>
          <div class="muted">${esc((t.items || []).map(tplGen).join(" · "))}</div>`;
        b.onclick = () => openTplSheet(t, propia);
        host.appendChild(b);
      }
      function renderTplList() {
        const host = $("rx-tpl-list");
        if (!host) return;
        const sel = $("rx-tpl-esp");
        if (sel && sel.options.length <= 1) populateTplEspSelect();
        if (sel && sel.value !== tplEsp) sel.value = tplEsp;
        const q = tplNorm($("rx-tpl-q").value.trim());
        document.querySelectorAll("#rx-tpl-kind .pill").forEach((b) => b.classList.toggle("active", b.dataset.kind === tplKind));
        const propias = vaultDek ? statePlantillas.items.slice().sort((a, b) => (Number(b.usos) || 0) - (Number(a.usos) || 0)) : [];
        const matchEsp = (t) => tplEsp === "todas" || t.esp === tplEsp;
        const miasFilt = (tplKind !== "base" && tplKind !== "ped" && tplEsp === "todas") ? propias.filter((t) => tplMatches(t, q)) : [];
        const adFilt = (tplKind !== "mias" && tplKind !== "ped") ? RX_PLANTILLAS.filter((t) => matchEsp(t) && tplMatches(t, q)) : [];
        const pedFilt = (tplKind === "todas" || tplKind === "ped" || tplEsp === "pedi") && tplKind !== "mias" && (tplKind === "ped" || matchEsp({ esp: "pedi" })) ? RX_PLANTILLAS_PED.filter((t) => matchEsp(t) && tplMatches(t, q)) : [];
        const total = miasFilt.length + adFilt.length + pedFilt.length;
        $("rx-tpl-count").textContent = String(total);
        host.innerHTML = total ? "" : '<p class="muted">' + (tplKind === "mias" && !propias.length ? "Aún no tienes plantillas propias: arma una receta y toca «Guardar como plantilla»." : "Sin coincidencias.") + "</p>";
        if (!total) return;

        if (miasFilt.length) {
          if (adFilt.length + pedFilt.length > 0) {
            const hd = document.createElement("div"); hd.className = "tpl-esp-head";
            hd.innerHTML = `<span>Mis plantillas</span><span class="badge gold">${miasFilt.length}</span>`;
            host.appendChild(hd);
          }
          miasFilt.forEach((t) => renderTplRow(host, t, true));
        }

        const integradas = adFilt.concat(pedFilt);
        if (!integradas.length) return;
        const gruposEsp = new Map();
        integradas.forEach((t) => {
          const eid = t.esp || "otras";
          if (!gruposEsp.has(eid)) gruposEsp.set(eid, []);
          gruposEsp.get(eid).push(t);
        });
        const usarEncabezados = tplEsp === "todas" && gruposEsp.size > 1;
        RX_ESPECIALIDADES.forEach((e) => {
          const arr = gruposEsp.get(e.id);
          if (!arr || !arr.length) return;
          if (usarEncabezados) {
            const hd = document.createElement("div"); hd.className = "tpl-esp-head";
            hd.innerHTML = `<span>${esc(e.nombre)}</span><span class="badge">${arr.length}</span>`;
            host.appendChild(hd);
          }
          arr.forEach((t) => renderTplRow(host, t, false));
          gruposEsp.delete(e.id);
        });
        gruposEsp.forEach((arr) => arr.forEach((t) => renderTplRow(host, t, false)));
      }
      populateTplEspSelect();''',
        1,
        "renderTplList por especialidad",
    )

    # Limpiar TPL_PARA / TPL_IBU no usados dentro de index.html si sobran -> verificar si quedaron arriba
    s = rep(
        s,
        '''      const TPL_PARA = { catId: "paracetamol", pres: "tabletas de 500 mg", via: "oral", dosis: "2 tabletas (1,000 mg)", uni: 2, mgToma: 1000, freqH: 8, dias: 5, ind: "si hay dolor o fiebre (1 tableta si pesa menos de 50 kg o hay hepatopatía)" };
      const TPL_IBU = { catId: "ibuprofeno", pres: "tabletas de 400 mg", via: "oral", dosis: "1 tableta (400 mg)", uni: 1, mgToma: 400, freqH: 8, dias: 3, ind: "con alimentos" };
      const RX_ESPECIALIDADES''',
        '''      const RX_ESPECIALIDADES''',
        1,
        "remove unused TPL_PARA/TPL_IBU in index.html",
    )

    # Sincronizar #rx-tpl-esp con #rx-tpl-kind
    s = rep(
        s,
        '''      document.querySelectorAll("#rx-tpl-kind .pill").forEach((b) => b.addEventListener("click", () => { tplKind = b.dataset.kind; renderTplList(); }));''',
        '''      document.querySelectorAll("#rx-tpl-kind .pill").forEach((b) => b.addEventListener("click", () => {
        tplKind = b.dataset.kind;
        if (tplKind === "ped") tplEsp = "pedi";
        else if (tplEsp === "pedi" || tplKind === "mias") tplEsp = "todas";
        renderTplList();
      }));
      if ($("rx-tpl-esp")) $("rx-tpl-esp").addEventListener("change", () => {
        tplEsp = $("rx-tpl-esp").value || "todas";
        if (tplEsp === "pedi") tplKind = "ped";
        else if (tplKind === "ped" || tplKind === "mias") tplKind = "todas";
        renderTplList();
      });''',
        1,
        "rx-tpl-esp listeners",
    )

    # 7. Actualizar prueba 85 y agregar pruebas 101-104
    s = rep(
        s,
        '''        t("85. Pediatría: buscar «otitis» encuentra ped_oma y las plantillas de adulto siguen siendo 16 (v1.12)", () =>
          catSearchTemplates("otitis", 20).some((x) => x.t.id === "ped_oma") && RX_PLANTILLAS.length === 16 && RX_PLANTILLAS_PED.every((x) => /^ped_/.test(x.id) && x.ped === true));''',
        '''        t("85. Pediatría: buscar «otitis» encuentra ped_oma y coexisten con las plantillas integradas de adulto (v1.23)", () =>
          catSearchTemplates("otitis", 20).some((x) => x.t.id === "ped_oma") && RX_PLANTILLAS.length >= 50 && RX_PLANTILLAS_PED.every((x) => /^ped_/.test(x.id) && x.ped === true));''',
        1,
        "test 85 update",
    )

    s = rep(
        s,
        '''            d2.querySelectorAll(".tpl-chip").length === 4 && d2.querySelector(".tpl-med-gen").textContent.indexOf("Opcional: ") === 0;
        });

        const passCount = res.filter((x) => x.pass).length;''',
        '''            d2.querySelectorAll(".tpl-chip").length === 4 && d2.querySelector(".tpl-med-gen").textContent.indexOf("Opcional: ") === 0;
        });

        t("101. v1.23: plantillas.js carga 11 especialidades y 65 plantillas totales (56 adulto + 9 ped) con campo esp válido", () => {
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
        });

        t("103. v1.23: todos los opcionales (opc) existen en catalogo.js, ninguno es Grupo I y clonazepam en TAG va solo como opcional", () => {
          const tag = RX_PLANTILLAS.find((x) => x.id === "psiq_tag");
          const opcOk = RX_PLANTILLAS.every((tp) => (tp.opc || []).every((x) => {
            const cat = CAT_MAP.get(x.catId);
            const r = tplItems({ items: [x] });
            return !!cat && cat.frac !== "I" && r.omitidos.length === 0 && r.items.length === 1 && r.items[0].cant > 0 && r.items[0].cant <= 999;
          }));
          return opcOk && !!tag && !tag.items.some((x) => x.catId === "clonazepam") && tag.opc.some((x) => x.catId === "clonazepam");
        });

        t("104. v1.23: dosis canónicas en plantillas nuevas (AAS 150 mg preeclampsia, labetalol HTA emb, metocarbamol cervicalgia TyO, mometasona DA)", () => {
          const find = (id) => RX_PLANTILLAS.find((x) => x.id === id);
          return find("gyo_pree_aas").items[0].mgToma === 150 &&
            find("mg_hta_emb").items[0].catId === "labetalol" && find("mg_hta_emb").items[0].mgToma === 100 &&
            find("tyo_cervicalgia").items.find((i) => i.catId === "metocarbamol").mgToma === 500 &&
            find("derma_atopia").items[0].catId === "mometasona";
        });

        const passCount = res.filter((x) => x.pass).length;''',
        1,
        "tests 101-104",
    )

    p.write_text(s, encoding="utf-8")
    print("OK apps/receta/index.html -> v1.23 (104 pruebas)")


def patch_hub():
    p = ROOT / "index.html"
    s = p.read_text(encoding="utf-8")
    s = rep(
        s,
        '''        {
          id: "receta",
          name: "Recetario",
          appName: "Recetario",
          version: "v1.22",
          status: "live",
          group: "spec",
          href: "./apps/receta/",
          icon: "./apps/receta/icon.svg",
          desc: "Recetario médico offline con inicio de sesión por PIN o Face ID/huella (todo cifrado en el teléfono), firma, logo, sello y marca de agua cifrados, catálogo de 403 genéricos (sin dosis sugeridas), autocompletado CIE-10 OMS, alertas RIS art. 29–30 / COFEPRIS, solicitud de estudios, hoja de referencia (NOM-004), agenda de citas cifrada y PDF en el dispositivo. Sin IA.",
          tags: ["403 genéricos", "CIE-10 offline", "Plantillas por padecimiento", "Inicio de sesión con PIN/Face ID", "Estudios · Referencia", "Agenda de citas", "Recibe recetas de las apps", "100 pruebas"],
          keywords: ["recetario", "receta", "prescripcion", "plantillas", "medicamentos", "cofepris", "controlados", "pdf", "ris", "alergias"]
        }''',
        '''        {
          id: "receta",
          name: "Recetario",
          appName: "Recetario",
          version: "v1.23",
          status: "live",
          group: "spec",
          href: "./apps/receta/",
          icon: "./apps/receta/icon.svg",
          desc: "Recetario médico offline con inicio de sesión por PIN o Face ID/huella (todo cifrado en el teléfono), firma, logo, sello y marca de agua cifrados, catálogo de 403 genéricos (sin dosis sugeridas), 65 plantillas por padecimiento en 11 especialidades (adulto y pediatría por peso), autocompletado CIE-10 OMS, alertas RIS art. 29–30 / COFEPRIS, solicitud de estudios, hoja de referencia (NOM-004), agenda cifrada y PDF en el dispositivo. Sin IA.",
          tags: ["403 genéricos", "65 plantillas · 11 esp.", "CIE-10 offline", "PIN / Face ID", "Estudios · Referencia", "Agenda · Recibe recetas", "104 pruebas"],
          keywords: ["recetario", "receta", "prescripcion", "plantillas", "especialidades", "medicamentos", "cofepris", "controlados", "pdf", "ris", "alergias"]
        }''',
        1,
        "Hub receta card",
    )
    p.write_text(s, encoding="utf-8")
    print("OK index.html (Hub) -> receta v1.23")


def patch_e2e():
    p = ROOT / "pruebas" / "e2e_ra.cjs"
    s = p.read_text(encoding="utf-8")
    s = rep(
        s,
        '''  await recPage.reload(); await recPage.waitForTimeout(800);
  const recCacheKeys = await recPage.evaluate(async () => { try { return (await (await caches.open('receta-assist-v1.22')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
  ok('Recetario: caché receta-assist-v1.21 contiene ra-core-1.1, ra-cie10-1.0, catalogo.js y jspdf', ['/core/ra-core-1.1.js', '/core/ra-cie10-1.0.js', '/apps/receta/catalogo.js', '/apps/receta/jspdf.umd.min.js'].every((p) => recCacheKeys.includes(p)), recCacheKeys.join(', '));
  await ctx.setOffline(true);
  let recOff = 'sin datos';
  try { await recPage.reload(); await recPage.waitForTimeout(600); recOff = await recPage.evaluate(() => typeof window.RACore + ' ' + (window.RACore && window.RACore.version) + ' ' + (window.RECETA_CATALOGO && window.RECETA_CATALOGO.length) + ' ' + Boolean(window.jspdf && window.jspdf.jsPDF)); } catch (x) { recOff = 'error: ' + x.message; }
  await ctx.setOffline(false);
  ok('Recetario sin red: recarga con RACore 1.1, 403 genéricos y jsPDF', /^object 1\\.1\\..* 403 true$/.test(recOff), recOff);''',
        '''  await recPage.selectOption('#rx-tpl-esp', 'derma');
  await recPage.waitForTimeout(150);
  const tplDermaN = await recPage.evaluate(() => ({ esp: document.getElementById('rx-tpl-esp').value, n: document.querySelectorAll('#rx-tpl-list .cat-row').length }));
  await recPage.selectOption('#rx-tpl-esp', 'tyo');
  await recPage.waitForTimeout(150);
  const tplTyoN = await recPage.evaluate(() => ({ esp: document.getElementById('rx-tpl-esp').value, n: document.querySelectorAll('#rx-tpl-list .cat-row').length }));
  await recPage.selectOption('#rx-tpl-esp', 'todas');
  const recSelf = await recPage.evaluate(() => { document.querySelector('[data-tab="perfil"]').click(); document.getElementById('btn-run-selftest').click(); });
  await recPage.waitForFunction(() => /\\d+\\/\\d+ pruebas aprobadas/.test((document.getElementById('selftest-output') || {}).textContent || ''), { timeout: 15000 }).catch(() => {});
  const recSelfTxt = await recPage.evaluate(() => (document.getElementById('selftest-output') || {}).textContent || '');
  ok('Recetario v1.23: 65 plantillas en 11 especialidades, filtro #rx-tpl-esp (Derma 7, TyO 7) y 104/104 pruebas', tplDermaN.n === 7 && tplTyoN.n === 7 && /104\\/104 pruebas aprobadas/.test(recSelfTxt), JSON.stringify({ tplDermaN, tplTyoN, recSelfTxt: recSelfTxt.slice(0, 80) }));
  await recPage.reload(); await recPage.waitForTimeout(800);
  const recCacheKeys = await recPage.evaluate(async () => { try { return (await (await caches.open('receta-assist-v1.23')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
  ok('Recetario: caché receta-assist-v1.23 contiene ra-core-1.1, ra-cie10-1.0, catalogo.js, plantillas.js y jspdf', ['/core/ra-core-1.1.js', '/core/ra-cie10-1.0.js', '/apps/receta/catalogo.js', '/apps/receta/plantillas.js', '/apps/receta/jspdf.umd.min.js'].every((p) => recCacheKeys.includes(p)), recCacheKeys.join(', '));
  await ctx.setOffline(true);
  let recOff = 'sin datos';
  try { await recPage.reload(); await recPage.waitForTimeout(600); recOff = await recPage.evaluate(() => typeof window.RACore + ' ' + (window.RACore && window.RACore.version) + ' ' + (window.RECETA_CATALOGO && window.RECETA_CATALOGO.length) + ' ' + (window.RECETA_PLANTILLAS && window.RECETA_PLANTILLAS.length) + ' ' + Boolean(window.jspdf && window.jspdf.jsPDF)); } catch (x) { recOff = 'error: ' + x.message; }
  await ctx.setOffline(false);
  ok('Recetario sin red: recarga con RACore 1.1, 403 genéricos, 56 plantillas adulto y jsPDF', /^object 1\\.1\\..* 403 56 true$/.test(recOff), recOff);''',
        1,
        "e2e receta v1.23 cache & selftest",
    )
    s = rep(
        s,
        "!(await caches.keys()).includes('receta-assist-v1.22')",
        "!(await caches.keys()).includes('receta-assist-v1.23')",
        1,
        "e2e receta atomic cache v1.23",
    )
    p.write_text(s, encoding="utf-8")
    print("OK pruebas/e2e_ra.cjs -> receta v1.23")


def patch_docs():
    c = ROOT / "CLAUDE.md"
    sc = c.read_text(encoding="utf-8")
    sc = rep(
        sc,
        "| receta | Recetario | v1.22 | 100 | Propia offline (`ra_v1_receta_*` cifrada, plantillas por padecimiento y «Mis plantillas» cifradas, firma/logo/sello/marca, estudios, referencia, agenda de citas, autocompletado CIE-10 OMS y recepción de recetas de las especialidades por `sessionStorage[\"ra_v1_receta_inbox\"]` (10 min), RACore 1.1, RACIE10 1.0, jsPDF; sin IA) |",
        "| receta | Recetario | v1.23 | 104 | Propia offline (`ra_v1_receta_*` cifrada, 65 plantillas por padecimiento en 11 especialidades vía `plantillas.js` + «Mis plantillas» cifradas, firma/logo/sello/marca, estudios, referencia, agenda de citas, autocompletado CIE-10 OMS y recepción de recetas de las especialidades por `sessionStorage[\"ra_v1_receta_inbox\"]` (10 min), RACore 1.1, RACIE10 1.0, jsPDF; sin IA) |",
        1,
        "CLAUDE.md receta row",
    )
    c.write_text(sc, encoding="utf-8")

    r = ROOT / "README.md"
    sr = r.read_text(encoding="utf-8")
    sr = rep(
        sr,
        "    ├── receta/ Recetario v1.22     (100 pruebas, bóveda cifrada, 16 plantillas por padecimiento + «Mis plantillas», autocompletado CIE-10 OMS, recibe recetas de las especialidades, agenda de citas, estudios y referencia, logo/sello/marca en PDF, 403 genéricos, sin IA)",
        "    ├── receta/ Recetario v1.23     (104 pruebas, bóveda cifrada, 65 plantillas por padecimiento en 11 especialidades vía plantillas.js + «Mis plantillas», autocompletado CIE-10 OMS, recibe recetas de las especialidades, agenda de citas, estudios y referencia, logo/sello/marca en PDF, 403 genéricos, sin IA)",
        1,
        "README.md receta line",
    )
    r.write_text(sr, encoding="utf-8")
    print("OK CLAUDE.md y README.md -> Recetario v1.23")


if __name__ == "__main__":
    patch_sw()
    patch_receta_html()
    patch_hub()
    patch_e2e()
    patch_docs()
    print("PATCH RECETARIO v1.23 COMPLETO")
