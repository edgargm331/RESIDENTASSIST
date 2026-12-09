"""Parche idempotente para actualizar Hub index.html de v0.25 a v0.26:
- CSP connect-src restringido a dominios oficiales Resident Assist / Cloudflare Workers / localhost
- Lazy load bajo demanda de core/ra-cie10-1.0.js (983 KB fuera del arranque inicial)
- safeSetItem con aviso visible ante QuotaExceededError (sin catch {} silencioso)
- Barra de onboarding rapido de 1 clic (#wedge-focus-bar: Preparo ENARM / Estoy en guardia / Ver las 21 apps)
- Aviso honesto Proximamente para integraciones en disabled + tarjeta ENARM v1.14
Uso: python herramientas/parches/patch_hub_v0.26.py
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HTML_PATH = ROOT / "index.html"


def rep(src: str, old: str, new: str, count: int = 1) -> str:
    n = src.count(old)
    if n != count:
        raise AssertionError(f"Se esperaba count={count} para fragmento {old[:70]!r}, encontrado={n}")
    return src.replace(old, new, count)


def main() -> int:
    html = HTML_PATH.read_text(encoding="utf-8")

    if 'id="wedge-focus-bar"' in html and "ensureCie10Loaded" in html and "v0.26" in html:
        print("Hub ya esta en v0.26")
        return 0

    # 1. CSP estricto en connect-src
    old_csp = """connect-src 'self' https: http://localhost:* http://127.0.0.1:*;"""
    new_csp = """connect-src 'self' https://residentassist-cloud.edgargm331.workers.dev https://*.residentassist.app https://*.workers.dev http://localhost:* http://127.0.0.1:*;"""
    html = rep(html, old_csp, new_csp, 1)

    # 2. Versiones Hub v0.25 -> v0.26
    html = rep(html, '<span class="ver-pill">v0.25</span>', '<span class="ver-pill">v0.26</span>', 1)
    html = rep(
        html,
        '<div class="foot-brand">Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.25</span></div>',
        '<div class="foot-brand">Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.26</span></div>',
        1
    )

    # 3. CSS de .wedge-bar
    css_anchor = "    .plan-rec-chip img { width: 24px; height: 24px; border-radius: 50%; object-fit: cover; border: 1px solid var(--line); }"
    css_add = r"""
    .wedge-bar { display: flex; align-items: center; flex-wrap: wrap; gap: 8px; margin-bottom: 14px; min-width: 0; }
    .wedge-lbl { font-family: var(--mono); font-size: 10.5px; letter-spacing: 0.07em; text-transform: uppercase; color: var(--muted); font-weight: 700; }"""
    html = rep(html, css_anchor, css_anchor + css_add, 1)

    # 4. Honest copy in #cl-panel-plans
    html = rep(
        html,
        '<p class="cfg-help">El uso 100 % offline en un dispositivo es gratuito. Las suscripciones habilitan sincronización multi-dispositivo E2EE y Consultorio Lite.</p>',
        '<p class="cfg-help">El uso 100 % offline en un dispositivo es gratuito. Las suscripciones habilitan sincronización E2EE y Consultorio Lite. <strong>Próximamente:</strong> timbrado CFDI PAC, WhatsApp Cloud y constancia PSC NOM-151.</p>',
        1
    )

    # 5. Barra onboarding 1-clic #wedge-focus-bar
    spec_head_end = """      </div>
      <div class="spec-grid" id="spec-grid"></div>"""
    wedge_html = """      </div>
      <div class="wedge-bar" id="wedge-focus-bar" role="group" aria-label="Enfoque rápido">
        <span class="wedge-lbl">Tu enfoque:</span>
        <button type="button" class="pill" data-wedge-pick="wedge_enarm">Preparo ENARM</button>
        <button type="button" class="pill" data-wedge-pick="wedge_guardia">Estoy en guardia</button>
        <button type="button" class="pill active" data-wedge-pick="all">Ver las 21 apps</button>
      </div>
      <div class="spec-grid" id="spec-grid"></div>"""
    html = rep(html, spec_head_end, wedge_html, 1)

    # 6. Lazy-load CIE-10: quitar <script src="./core/ra-cie10-1.0.js"></script> del arranque inicial
    html = rep(html, '  <script src="./core/ra-cie10-1.0.js"></script>\n', '', 1)

    # 7. safeSetItem helper
    show_action_anchor = '        showToast._t = setTimeout(() => el.classList.remove("show", "act"), 10000);\n      }'
    safe_set_js = r"""
      function safeSetItem(k, v) {
        try {
          localStorage.setItem(k, v);
          return true;
        } catch (_) {
          showToast("Almacenamiento lleno: libera espacio o descarga un respaldo cifrado.");
          return false;
        }
      }"""
    html = rep(html, show_action_anchor, show_action_anchor + safe_set_js, 1)

    # 8. Actualizar tarjeta ENARM en SPECIALTIES
    html = rep(
        html,
        """          appName: "ENARM Assist",
          version: "v1.13",""",
        """          appName: "ENARM Assist",
          version: "v1.14",""",
        1
    )
    html = rep(
        html,
        '          tags: ["1,708 reactivos · Vol. 1–5", "Plan · Simulacros · SRS", "74 pruebas"],',
        '          tags: ["Base aprobada 280 · Vol. 1–5 Beta", "Plan · Simulacros · SRS", "75 pruebas"],',
        1
    )

    # 9. Usar safeSetItem en tema, favoritos, ultima app, perfil, proxy y cloud_url
    html = rep(
        html,
        """        try {
          localStorage.setItem(K("theme"), dark ? "dark" : "light");
          localStorage.setItem("tyo_theme_v2", dark ? "dark" : "light");
          localStorage.setItem("tyo_dark", dark ? "1" : "0");
        } catch {}""",
        """        safeSetItem(K("theme"), dark ? "dark" : "light");
        safeSetItem("tyo_theme_v2", dark ? "dark" : "light");
        safeSetItem("tyo_dark", dark ? "1" : "0");""",
        1
    )
    html = rep(html, 'try { localStorage.setItem(K("fav_specs"), JSON.stringify([...favs])); } catch {}', 'safeSetItem(K("fav_specs"), JSON.stringify([...favs]));', 1)
    html = rep(html, 'try { localStorage.setItem(K("last_app"), id); } catch {}', 'safeSetItem(K("last_app"), id);', 1)
    html = rep(html, 'try { localStorage.setItem(K("cloud_url"), official); } catch {}', 'safeSetItem(K("cloud_url"), official);', 1)
    html = rep(html, 'try { localStorage.setItem(K("cloud_url"), norm); } catch {}', 'safeSetItem(K("cloud_url"), norm);', 1)
    html = rep(html, 'try { localStorage.setItem(K(raKey), val); localStorage.setItem(tyoKey, val); } catch {}', 'safeSetItem(K(raKey), val); safeSetItem(tyoKey, val);', 1)
    html = rep(
        html,
        """        try {
          localStorage.setItem(K("conn_mode"), "proxy");
          localStorage.setItem(K("proxy_url"), url);
          localStorage.setItem(K("proxy_token"), tok);
          localStorage.setItem("tyo_conn_mode", "proxy");
          localStorage.setItem("tyo_proxy_url", url);
          localStorage.setItem("tyo_proxy_token", tok);
        } catch {}""",
        """        safeSetItem(K("conn_mode"), "proxy");
        safeSetItem(K("proxy_url"), url);
        safeSetItem(K("proxy_token"), tok);
        safeSetItem("tyo_conn_mode", "proxy");
        safeSetItem("tyo_proxy_url", url);
        safeSetItem("tyo_proxy_token", tok);""",
        1
    )

    # 10. Filtros wedge_enarm y wedge_guardia + sync #wedge-focus-bar
    old_grid_filter = """        const list = SPECIALTIES.filter((s) => {
          if (activeFilter === "live") return s.status === "live";
          if (activeFilter === "myplan") return !window.RAPlans || window.RAPlans.isAppRecommended(dispPlanForGrid, s.id);
          if (activeFilter === "pinned") return favs.has(s.id);
          if (activeFilter === "troncal") return s.group === "troncal";
          if (activeFilter === "spec") return s.group === "spec";
          return true;
        })"""
    new_grid_filter = """        const WEDGE_ENARM_IDS = ["enarm", "study", "ritmo"];
        const WEDGE_GUARDIA_IDS = ["mg", "urg", "pedi", "tyo", "mi", "cx", "gyo", "anest", "uci"];
        const list = SPECIALTIES.filter((s) => {
          if (activeFilter === "wedge_enarm") return WEDGE_ENARM_IDS.indexOf(s.id) !== -1;
          if (activeFilter === "wedge_guardia") return WEDGE_GUARDIA_IDS.indexOf(s.id) !== -1;
          if (activeFilter === "live") return s.status === "live";
          if (activeFilter === "myplan") return !window.RAPlans || window.RAPlans.isAppRecommended(dispPlanForGrid, s.id);
          if (activeFilter === "pinned") return favs.has(s.id);
          if (activeFilter === "troncal") return s.group === "troncal";
          if (activeFilter === "spec") return s.group === "spec";
          return true;
        })"""
    html = rep(html, old_grid_filter, new_grid_filter, 1)

    old_pills_bind = """      $("filter-pills").addEventListener("click", (e) => {
        const b = e.target.closest("[data-filter]"); if (!b) return;
        activeFilter = b.dataset.filter;
        $("filter-pills").querySelectorAll(".pill").forEach((p) => p.classList.toggle("active", p === b));
        renderGrid();
      });"""
    new_pills_bind = """      function syncFilterUi() {
        if ($("filter-pills")) {
          $("filter-pills").querySelectorAll(".pill").forEach((p) => p.classList.toggle("active", p.dataset.filter === activeFilter));
        }
        if ($("wedge-focus-bar")) {
          $("wedge-focus-bar").querySelectorAll("[data-wedge-pick]").forEach((p) => p.classList.toggle("active", p.dataset.wedgePick === activeFilter));
        }
      }
      $("filter-pills").addEventListener("click", (e) => {
        const b = e.target.closest("[data-filter]"); if (!b) return;
        activeFilter = b.dataset.filter;
        syncFilterUi();
        renderGrid();
      });
      if ($("wedge-focus-bar")) {
        $("wedge-focus-bar").addEventListener("click", (e) => {
          const b = e.target.closest("[data-wedge-pick]"); if (!b) return;
          activeFilter = b.dataset.wedgePick;
          syncFilterUi();
          renderGrid();
        });
      }"""
    html = rep(html, old_pills_bind, new_pills_bind, 1)

    # 11. Lazy loader ensureCie10Loaded() + openCieModal + #global-search trigger
    old_pop = """      function populateCieChapters() {"""
    new_pop = """      let cie10Promise = null;
      function ensureCie10Loaded() {
        if (window.RACIE10) return Promise.resolve(window.RACIE10);
        if (cie10Promise) return cie10Promise;
        cie10Promise = new Promise((resolve, reject) => {
          const sc = document.createElement("script");
          sc.src = "./core/ra-cie10-1.0.js";
          sc.async = true;
          sc.onload = () => window.RACIE10 ? resolve(window.RACIE10) : reject(new Error("RACIE10 no inicializó."));
          sc.onerror = () => { cie10Promise = null; reject(new Error("No se pudo cargar la biblioteca CIE-10.")); };
          document.head.appendChild(sc);
        });
        return cie10Promise;
      }
      function populateCieChapters() {"""
    html = rep(html, old_pop, new_pop, 1)

    old_open_cie = """      function openCieModal(initialQuery) {
        populateCieChapters();
        $("modal-cie10").classList.add("open");
        if (typeof initialQuery === "string") $("cie10-search").value = initialQuery;
        renderCieResults();
        setTimeout(() => { try { $("cie10-search").focus(); } catch {} }, 60);
      }"""
    new_open_cie = """      function openCieModal(initialQuery) {
        $("modal-cie10").classList.add("open");
        if (typeof initialQuery === "string") $("cie10-search").value = initialQuery;
        if (window.RACIE10) {
          populateCieChapters();
          renderCieResults();
        } else {
          if ($("cie10-meta")) $("cie10-meta").textContent = "Cargando biblioteca CIE-10 offline (14,259 códigos)…";
          if ($("cie10-results")) $("cie10-results").innerHTML = '<div class="alert">Preparando catálogo CIE-10 sin conexión…</div>';
          ensureCie10Loaded().then(() => {
            populateCieChapters();
            renderCieResults();
          }).catch(() => renderCieResults());
        }
        setTimeout(() => { try { $("cie10-search").focus(); } catch {} }, 60);
      }"""
    html = rep(html, old_open_cie, new_open_cie, 1)

    old_search_cie = """        const cieHits = (q.length >= 2 && window.RACIE10) ? window.RACIE10.search(raw, { limit: 4 }) : [];"""
    new_search_cie = """        if (q.length >= 2 && !window.RACIE10) {
          ensureCie10Loaded().then(() => {
            const cur = $("global-search") ? $("global-search").value.trim() : "";
            if (cur.length >= 2) $("global-search").dispatchEvent(new Event("input"));
          }).catch(() => {});
        }
        const cieHits = (q.length >= 2 && window.RACIE10) ? window.RACIE10.search(raw, { limit: 4 }) : [];"""
    html = rep(html, old_search_cie, new_search_cie, 1)

    HTML_PATH.write_text(html, encoding="utf-8")
    print("OK: Hub actualizado a v0.26 en", HTML_PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
