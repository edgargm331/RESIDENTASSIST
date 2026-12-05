#!/usr/bin/env python3
"""Parche Hub v0.13: Biblioteca CIE-10 offline compartida (#modal-cie10, #btn-cie10 y búsqueda)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INDEX = ROOT / "index.html"
SW = ROOT / "sw.js"


def rep(src: str, old: str, new: str, count: int = 1) -> str:
    n = src.count(old)
    if n != count:
        raise AssertionError(f"Se esperaba count={count} pero se encontró {n} para:\n{old[:140]}")
    return src.replace(old, new, count)


def patch_index():
    s = INDEX.read_text(encoding="utf-8")

    # 1. Versiones visibles v0.12 -> v0.13
    s = rep(s, '<span class="ver-pill">v0.12</span>', '<span class="ver-pill">v0.13</span>')
    s = rep(s, 'Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.12</span>', 'Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.13</span>')

    # 2. CSS para #btn-cie10, responsivo <=480px y estilos del modal CIE-10
    s = rep(
        s,
        """    @media (max-width: 420px) {
      .domain-lbl { font-size: 9px; letter-spacing: 0.055em; }
      .ver-pill { font-size: 9px; padding: 2px 6px; }
      .hbtn#btn-settings span { display: none; }
      .hbtn#btn-settings { padding: 0; width: 42px; }
      .hero-kicker { font-size: 9.5px; letter-spacing: 0.07em; }
    }""",
        """    @media (max-width: 480px) {
      .brand { gap: 8px; }
      .brand-mark { width: 32px; height: 32px; border-radius: 9px; }
      .brand-name { font-size: 18px; }
      .domain-lbl { font-size: 9px; letter-spacing: 0.05em; }
      .ver-pill { font-size: 9px; padding: 2px 6px; }
      .header-actions { gap: 5px; }
      .hbtn { height: 36px; }
      .hbtn-round { width: 36px; }
      .hbtn#btn-settings span { display: none; }
      .hbtn#btn-settings { padding: 0; width: 36px; }
      .hbtn#btn-cie10 { padding: 0 10px; font-size: 11.5px; gap: 5px; }
      .hero-kicker { font-size: 9.5px; letter-spacing: 0.07em; }
    }""",
    )

    s = rep(
        s,
        "    .rv-keys { font-size: 11.5px; color: var(--muted); line-height: 1.4; margin-top: 6px; word-break: break-word; }",
        """    .rv-keys { font-size: 11.5px; color: var(--muted); line-height: 1.4; margin-top: 6px; word-break: break-word; }

    /* Biblioteca CIE-10 */
    .cie-pill-dot { width: 7px; height: 7px; border-radius: 50%; background: var(--gold); flex: none; }
    .cie-toolbar { display: grid; grid-template-columns: minmax(0,1fr); gap: 8px; margin-top: 10px; }
    @media (min-width: 560px) { .cie-toolbar { grid-template-columns: minmax(0,1.35fr) minmax(0,0.9fr); } }
    .cie-input-wrap { position: relative; display: flex; align-items: center; }
    .cie-input-wrap input { padding-right: 38px; }
    .cie-clear-btn { position: absolute; right: 6px; background: none; border: none; color: var(--muted); width: 32px; height: 32px; display: inline-flex; align-items: center; justify-content: center; border-radius: 8px; }
    .cie-clear-btn:hover { color: var(--text); background: var(--tint-2); }
    #cie10-chapter { padding-right: 28px; text-overflow: ellipsis; }
    .cie-meta { font-family: var(--mono); font-size: 11.5px; color: var(--muted); margin: 8px 0 6px; }
    .cie-list { display: flex; flex-direction: column; gap: 8px; max-height: 52vh; overflow-y: auto; padding-right: 2px; }
    .cie-row { display: flex; align-items: flex-start; justify-content: space-between; gap: 10px; padding: 10px 12px; border-radius: 14px; border: 1px solid var(--line); background: var(--tint-1); }
    .cie-row:hover { border-color: var(--gold-line); background: var(--card-2); }
    .cie-row-main { min-width: 0; flex: 1; }
    .cie-code { display: inline-block; font-family: var(--mono); font-size: 12px; font-weight: 700; padding: 2px 8px; border-radius: 999px; background: var(--gold-soft); border: 1px solid var(--gold-line); color: var(--gold-text); margin-bottom: 4px; font-variant-numeric: tabular-nums; }
    .cie-desc { font-size: 13.5px; font-weight: 600; color: var(--text); line-height: 1.35; }
    .cie-chap { font-size: 11.5px; color: var(--muted); margin-top: 2px; }
    .cie-row-actions { display: flex; flex-direction: column; gap: 5px; flex: none; }
    .cie-mini-btn { min-height: 28px; padding: 0 10px; border-radius: 999px; border: 1px solid var(--line-2); background: var(--card); color: var(--text-2); font-size: 11.5px; font-weight: 600; white-space: nowrap; }
    .cie-mini-btn:hover { border-color: var(--gold-line); color: var(--gold-text); }
    .search-sep { padding: 6px 12px 4px; font-family: var(--mono); font-size: 10px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: var(--gold-text); border-top: 1px solid var(--line); margin-top: 4px; }""",
    )

    # 3. Header y footer accesos CIE-10
    s = rep(
        s,
        """      <nav class="header-nav" aria-label="Secciones principales">
        <a href="#sec-especialidades">Especialidades</a>
        <a href="#sec-nucleo">Núcleo Core</a>
        <button type="button" id="nav-open-settings">Ajustes</button>
      </nav>
      <div class="header-actions">
        <button type="button" class="hbtn" id="btn-install-pwa" style="display:none">Instalar</button>
        <button type="button" class="hbtn hbtn-round" id="btn-theme" aria-label="Cambiar tema"><svg class="ic"><use href="#i-sun"/></svg></button>
        <button type="button" class="hbtn" id="btn-settings"><svg class="ic gold"><use href="#i-settings"/></svg><span>Ajustes</span></button>
      </div>""",
        """      <nav class="header-nav" aria-label="Secciones principales">
        <a href="#sec-especialidades">Especialidades</a>
        <button type="button" id="nav-open-cie10">CIE-10</button>
        <a href="#sec-nucleo">Núcleo Core</a>
        <button type="button" id="nav-open-settings">Ajustes</button>
      </nav>
      <div class="header-actions">
        <button type="button" class="hbtn" id="btn-install-pwa" style="display:none">Instalar</button>
        <button type="button" class="hbtn" id="btn-cie10" aria-label="Biblioteca CIE-10"><span class="cie-pill-dot" aria-hidden="true"></span><span>CIE-10</span></button>
        <button type="button" class="hbtn hbtn-round" id="btn-theme" aria-label="Cambiar tema"><svg class="ic"><use href="#i-sun"/></svg></button>
        <button type="button" class="hbtn" id="btn-settings"><svg class="ic gold"><use href="#i-settings"/></svg><span>Ajustes</span></button>
      </div>""",
    )

    s = rep(
        s,
        """      <div class="foot-links">
        <a href="#sec-especialidades">Directorio de especialidades (17)</a>
        <a href="#sec-nucleo">Arquitectura y seguridad</a>
        <button type="button" id="foot-open-settings">Ajustes globales y respaldo</button>
      </div>""",
        """      <div class="foot-links">
        <a href="#sec-especialidades">Directorio de especialidades (17)</a>
        <button type="button" id="foot-open-cie10">Biblioteca de diagnósticos CIE-10</button>
        <a href="#sec-nucleo">Arquitectura y seguridad</a>
        <button type="button" id="foot-open-settings">Ajustes globales y respaldo</button>
      </div>""",
    )

    # 4. Placeholder de búsqueda global y Modal CIE-10
    s = rep(
        s,
        'placeholder="Buscar especialidad, escala o protocolo (ej. Alvarado, NEWS2)..."',
        'placeholder="Buscar especialidad, escala o diagnóstico CIE-10 (ej. Alvarado, HTA, J03.9)..."',
    )

    s = rep(
        s,
        """  <div class="toast" id="toast" role="status" aria-live="polite"></div>

  <script>""",
        """  <div class="modal-backdrop" id="modal-cie10">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="cie10-title">
      <div class="modal-grab"></div>
      <div class="modal-head">
        <div style="display:flex;align-items:center;gap:8px;min-width:0">
          <h3 id="cie10-title">Biblioteca CIE-10</h3>
          <span class="ver-pill">OMS · Offline</span>
        </div>
        <button type="button" class="hbtn hbtn-round" id="btn-close-cie10" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button>
      </div>
      <p class="cfg-help">Escribe un diagnóstico, código con o sin punto, o sigla clínica frecuente (HTA, DM2, IVU, EPOC, CAP. XXII).</p>
      <div class="cie-toolbar">
        <div class="cie-input-wrap">
          <input type="text" id="cie10-search" placeholder="Escribe diagnóstico, código o sigla (HTA, DM2, IVU, J03.9)..." autocomplete="off" />
          <button type="button" id="btn-cie10-clear" class="cie-clear-btn hidden" aria-label="Limpiar búsqueda CIE-10"><svg class="ic"><use href="#i-x"/></svg></button>
        </div>
        <select id="cie10-chapter" aria-label="Filtrar por capítulo OMS">
          <option value="">Todos los capítulos</option>
        </select>
      </div>
      <div class="cie-meta" id="cie10-meta"></div>
      <div class="cie-list" id="cie10-results"></div>
    </div>
  </div>

  <div class="toast" id="toast" role="status" aria-live="polite"></div>

  <script src="./core/ra-cie10-1.0.js"></script>
  <script>""",
    )

    # 5. Actualizar SPECIALTIES para mg y receta
    s = rep(
        s,
        """          id: "mg",
          name: "Medicina General",
          appName: "MG Assist",
          version: "v1.6.2",
          status: "live",
          group: "live",
          href: "./apps/mg/",
          icon: "./apps/mg/icon.svg",
          desc: "Primer contacto y consulta externa: 16 escalas (NEWS2, qSOFA, CURB-65, HEART, CHA₂DS₂-VASc, HAS-BLED, Centor, FINDRISC, Wells, Glasgow, EVC, Crisis HTA, OMS/Holliday-Segar) y dosis pediátricas. Historia clínica NOM-004.",
          tags: ["16 escalas", "Schwartz ped.", "Art. 29-30 RIS", "Historia clínica NOM-004", "Anonimizado estricto IA", "90 pruebas"],""",
        """          id: "mg",
          name: "Medicina General",
          appName: "MG Assist",
          version: "v1.6.3",
          status: "live",
          group: "live",
          href: "./apps/mg/",
          icon: "./apps/mg/icon.svg",
          desc: "Primer contacto y consulta externa: 16 escalas (NEWS2, qSOFA, CURB-65, HEART, CHA₂DS₂-VASc, HAS-BLED, Centor, FINDRISC, Wells, Glasgow, EVC, Crisis HTA, OMS/Holliday-Segar) y dosis pediátricas. Historia clínica NOM-004 con CIE-10.",
          tags: ["16 escalas", "Schwartz ped.", "Art. 29-30 RIS", "Historia clínica NOM-004", "CIE-10 offline", "91 pruebas"],""",
    )

    s = rep(
        s,
        """          id: "receta",
          name: "Recetario",
          appName: "Recetario",
          version: "v1.19",
          status: "live",
          group: "spec",
          href: "./apps/receta/",
          icon: "./apps/receta/icon.svg",
          desc: "Recetario médico offline con inicio de sesión por PIN o Face ID/huella (todo cifrado en el teléfono), firma, logo, sello y marca de agua cifrados, catálogo de 402 genéricos (sin dosis sugeridas), alertas RIS art. 29–30 / COFEPRIS, solicitud de estudios, hoja de referencia (NOM-004), agenda de citas cifrada y PDF en el dispositivo. Sin IA.",
          tags: ["402 genéricos", "Plantillas por padecimiento", "Captura en pocos toques", "Inicio de sesión con PIN/Face ID", "Estudios · Referencia", "Agenda de citas", "Recibe recetas de las apps", "97 pruebas"],""",
        """          id: "receta",
          name: "Recetario",
          appName: "Recetario",
          version: "v1.20",
          status: "live",
          group: "spec",
          href: "./apps/receta/",
          icon: "./apps/receta/icon.svg",
          desc: "Recetario médico offline con inicio de sesión por PIN o Face ID/huella (todo cifrado en el teléfono), firma, logo, sello y marca de agua cifrados, catálogo de 402 genéricos (sin dosis sugeridas), autocompletado CIE-10 OMS, alertas RIS art. 29–30 / COFEPRIS, solicitud de estudios, hoja de referencia (NOM-004), agenda de citas cifrada y PDF en el dispositivo. Sin IA.",
          tags: ["402 genéricos", "CIE-10 offline", "Plantillas por padecimiento", "Inicio de sesión con PIN/Face ID", "Estudios · Referencia", "Agenda de citas", "Recibe recetas de las apps", "98 pruebas"],""",
    )

    # 6. Buscador global + lógica del Modal CIE-10
    s = rep(
        s,
        """      /* ---------- Buscador global ---------- */
      $("global-search").addEventListener("input", () => {
        const q = $("global-search").value.toLowerCase().trim();
        $("btn-search-clear").classList.toggle("hidden", !q);
        const menu = $("search-menu");
        if (!q) { menu.classList.add("hidden"); return; }
        const hits = SPECIALTIES.filter((s) =>
          s.name.toLowerCase().includes(q) ||
          s.appName.toLowerCase().includes(q) ||
          s.desc.toLowerCase().includes(q) ||
          s.keywords.some((k) => k.includes(q))
        );
        menu.innerHTML = hits.map((s) =>
          s.status === "live"
            ? '<a class="search-item" href="' + s.href + '" data-launch="' + s.id + '"><span><strong>' + escapeHtml(s.appName) + '</strong> — ' + escapeHtml(s.name) + '</span><small>Abrir →</small></a>'
            : '<div class="search-item" style="opacity:0.7"><span><strong>' + escapeHtml(s.appName) + '</strong> — ' + escapeHtml(s.name) + '</span><small>Próximo</small></div>'
        ).join("") || '<div style="padding:10px;color:var(--muted);font-size:13px">Sin coincidencias.</div>';
        menu.classList.remove("hidden");
      });
      $("search-menu").addEventListener("click", (e) => {
        const a = e.target.closest("[data-launch]");
        if (a) rememberLaunch(a.dataset.launch);
      });
      $("btn-search-clear").addEventListener("click", () => {
        $("global-search").value = ""; $("search-menu").classList.add("hidden"); $("btn-search-clear").classList.add("hidden");
      });
      $("global-search").addEventListener("keydown", (e) => {
        if (e.key === "Escape") { $("btn-search-clear").click(); $("global-search").blur(); }
        else if (e.key === "Enter") {
          const first = $("search-menu").querySelector("a[data-launch]");
          if (first) { e.preventDefault(); rememberLaunch(first.dataset.launch); location.href = first.getAttribute("href"); }
        }
      });""",
        """      /* ---------- Biblioteca CIE-10 ---------- */
      function copyTextOffline(text, toastMsg) {
        const fallback = () => {
          try {
            const ta = document.createElement("textarea");
            ta.value = text;
            ta.style.position = "fixed";
            ta.style.opacity = "0";
            document.body.appendChild(ta);
            ta.select();
            document.execCommand("copy");
            document.body.removeChild(ta);
            showToast(toastMsg || "Copiado al portapapeles.");
          } catch {
            showToast("No se pudo copiar en este navegador.");
          }
        };
        if (navigator.clipboard && typeof navigator.clipboard.writeText === "function") {
          navigator.clipboard.writeText(text).then(() => showToast(toastMsg || "Copiado al portapapeles."), fallback);
        } else {
          fallback();
        }
      }

      function populateCieChapters() {
        const sel = $("cie10-chapter");
        if (!sel || sel.options.length > 1 || !window.RACIE10 || !Array.isArray(window.RACIE10.chapters)) return;
        window.RACIE10.chapters.forEach((ch) => {
          const opt = document.createElement("option");
          opt.value = ch.id;
          opt.textContent = ch.id + " (" + ch.range + ") · " + ch.title;
          sel.appendChild(opt);
        });
      }

      function renderCieResults() {
        const listEl = $("cie10-results");
        const metaEl = $("cie10-meta");
        const qEl = $("cie10-search");
        const chEl = $("cie10-chapter");
        const clr = $("btn-cie10-clear");
        if (!listEl || !metaEl || !qEl) return;
        const q = qEl.value.trim();
        const ch = chEl ? chEl.value : "";
        if (clr) clr.classList.toggle("hidden", !q);
        if (!window.RACIE10) {
          metaEl.textContent = "Catálogo CIE-10 no disponible.";
          listEl.innerHTML = '<div class="alert">Recarga con internet una vez para almacenar el catálogo CIE-10 sin conexión.</div>';
          return;
        }
        populateCieChapters();
        const total = window.RACIE10.count();
        if (!q && !ch) {
          const sample = window.RACIE10.search("hipertension", { limit: 8 }).concat(
            window.RACIE10.search("DM2", { limit: 4 }),
            window.RACIE10.search("IVU", { limit: 3 })
          );
          const seen = new Set();
          const featured = sample.filter((it) => (seen.has(it.c) ? false : (seen.add(it.c), true))).slice(0, 12);
          metaEl.textContent = total.toLocaleString("es-MX") + " códigos CIE-10 OMS · 100 % offline (frecuentes)";
          listEl.innerHTML = featured.map(cieRowHtml).join("");
          return;
        }
        const hits = window.RACIE10.search(q, { limit: 60, chapter: ch });
        metaEl.textContent = hits.length
          ? hits.length + (hits.length === 60 ? "+ " : " ") + (hits.length === 1 ? "coincidencia" : "coincidencias") + (q ? " para «" + q + "»" : "") + " · " + total.toLocaleString("es-MX") + " códigos"
          : "Sin coincidencias" + (q ? " para «" + q + "»" : "") + ". Prueba con otra palabra o sigla (HTA, DM2, IVU, fx femur).";
        listEl.innerHTML = hits.map(cieRowHtml).join("");
      }

      function cieRowHtml(it) {
        const ch = it.chapter ? ("Cap. " + it.chapter.id + " (" + it.chapter.range + ") · " + it.chapter.title) : "CIE-10 OMS";
        return '<div class="cie-row">' +
          '<div class="cie-row-main">' +
            '<span class="cie-code">' + escapeHtml(it.c) + '</span>' +
            '<div class="cie-desc">' + escapeHtml(it.d) + '</div>' +
            '<div class="cie-chap">' + escapeHtml(ch) + '</div>' +
          '</div>' +
          '<div class="cie-row-actions">' +
            '<button type="button" class="cie-mini-btn" data-cie-copy="' + escapeHtml(it.c + " — " + it.d) + '">Copiar</button>' +
            '<button type="button" class="cie-mini-btn" data-cie-copy="' + escapeHtml(it.c) + '">Código</button>' +
          '</div>' +
        '</div>';
      }

      function openCieModal(initialQuery) {
        populateCieChapters();
        $("modal-cie10").classList.add("open");
        if (typeof initialQuery === "string") $("cie10-search").value = initialQuery;
        renderCieResults();
        setTimeout(() => { try { $("cie10-search").focus(); } catch {} }, 60);
      }

      if ($("btn-cie10")) $("btn-cie10").addEventListener("click", () => openCieModal());
      if ($("nav-open-cie10")) $("nav-open-cie10").addEventListener("click", () => openCieModal());
      if ($("foot-open-cie10")) $("foot-open-cie10").addEventListener("click", () => openCieModal());
      if ($("btn-close-cie10")) $("btn-close-cie10").addEventListener("click", () => $("modal-cie10").classList.remove("open"));
      if ($("modal-cie10")) $("modal-cie10").addEventListener("click", (e) => { if (e.target === $("modal-cie10")) $("modal-cie10").classList.remove("open"); });
      if ($("cie10-search")) $("cie10-search").addEventListener("input", renderCieResults);
      if ($("cie10-chapter")) $("cie10-chapter").addEventListener("change", renderCieResults);
      if ($("btn-cie10-clear")) $("btn-cie10-clear").addEventListener("click", () => { $("cie10-search").value = ""; renderCieResults(); $("cie10-search").focus(); });
      if ($("cie10-results")) $("cie10-results").addEventListener("click", (e) => {
        const b = e.target.closest("[data-cie-copy]");
        if (!b) return;
        const txt = b.getAttribute("data-cie-copy");
        copyTextOffline(txt, "Copiado: " + (txt.length > 44 ? txt.slice(0, 44) + "…" : txt));
      });

      /* ---------- Buscador global ---------- */
      $("global-search").addEventListener("input", () => {
        const raw = $("global-search").value.trim();
        const q = raw.toLowerCase();
        $("btn-search-clear").classList.toggle("hidden", !q);
        const menu = $("search-menu");
        if (!q) { menu.classList.add("hidden"); return; }
        const hits = SPECIALTIES.filter((s) =>
          s.name.toLowerCase().includes(q) ||
          s.appName.toLowerCase().includes(q) ||
          s.desc.toLowerCase().includes(q) ||
          s.keywords.some((k) => k.includes(q))
        );
        let html = hits.map((s) =>
          s.status === "live"
            ? '<a class="search-item" href="' + s.href + '" data-launch="' + s.id + '"><span><strong>' + escapeHtml(s.appName) + '</strong> — ' + escapeHtml(s.name) + '</span><small>Abrir →</small></a>'
            : '<div class="search-item" style="opacity:0.7"><span><strong>' + escapeHtml(s.appName) + '</strong> — ' + escapeHtml(s.name) + '</span><small>Próximo</small></div>'
        ).join("");
        const cieHits = (q.length >= 2 && window.RACIE10) ? window.RACIE10.search(raw, { limit: 4 }) : [];
        if (cieHits.length) {
          html += '<div class="search-sep">Biblioteca CIE-10</div>' + cieHits.map((c) =>
            '<button type="button" class="search-item" style="width:100%;background:none;border:none;color:inherit;text-align:left" data-cie-open="' + escapeHtml(c.c) + '"><span><strong>' + escapeHtml(c.c) + '</strong> — ' + escapeHtml(c.d) + '</span><small>CIE-10 →</small></button>'
          ).join("");
        }
        menu.innerHTML = html || '<div style="padding:10px;color:var(--muted);font-size:13px">Sin coincidencias.</div>';
        menu.classList.remove("hidden");
      });
      $("search-menu").addEventListener("click", (e) => {
        const a = e.target.closest("[data-launch]");
        if (a) { rememberLaunch(a.dataset.launch); return; }
        const c = e.target.closest("[data-cie-open]");
        if (c) {
          const q = $("global-search").value.trim() || c.getAttribute("data-cie-open");
          $("search-menu").classList.add("hidden");
          openCieModal(q);
        }
      });
      $("btn-search-clear").addEventListener("click", () => {
        $("global-search").value = ""; $("search-menu").classList.add("hidden"); $("btn-search-clear").classList.add("hidden");
      });
      $("global-search").addEventListener("keydown", (e) => {
        if (e.key === "Escape") { $("btn-search-clear").click(); $("global-search").blur(); }
        else if (e.key === "Enter") {
          const first = $("search-menu").querySelector("a[data-launch]");
          if (first) { e.preventDefault(); rememberLaunch(first.dataset.launch); location.href = first.getAttribute("href"); return; }
          const firstCie = $("search-menu").querySelector("[data-cie-open]");
          if (firstCie) { e.preventDefault(); const q = $("global-search").value.trim(); $("search-menu").classList.add("hidden"); openCieModal(q); }
        }
      });""",
    )

    INDEX.write_text(s, encoding="utf-8", newline="\n")
    print("OK: index.html actualizado a v0.13 (Biblioteca CIE-10)")


def patch_sw():
    s = SW.read_text(encoding="utf-8")
    s = rep(s, 'const CACHE_NAME = "resident-assist-hub-v0.12";', 'const CACHE_NAME = "resident-assist-hub-v0.13";')
    s = rep(
        s,
        'const OPTIONAL_ASSETS = ["./manifest.json", "./icon.svg", "./img/tyo.svg", "./fonts/crimson-pro.woff2", "./fonts/commissioner.woff2", "./core/ra-ds-1.0.css"];',
        'const OPTIONAL_ASSETS = ["./manifest.json", "./icon.svg", "./img/tyo.svg", "./fonts/crimson-pro.woff2", "./fonts/commissioner.woff2", "./core/ra-ds-1.0.css", "./core/ra-cie10-1.0.js"];',
    )
    SW.write_text(s, encoding="utf-8", newline="\n")
    print("OK: sw.js actualizado a resident-assist-hub-v0.13")


if __name__ == "__main__":
    patch_index()
    patch_sw()
