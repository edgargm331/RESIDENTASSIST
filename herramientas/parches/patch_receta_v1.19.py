#!/usr/bin/env python3
"""Parche Recetario v1.19: versión escritorio / computadora (barra lateral flotante, 2 columnas y escala cómoda)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HTML = ROOT / "apps" / "receta" / "index.html"
SW = ROOT / "apps" / "receta" / "sw.js"


def replace_once(text: str, old: str, new: str, label: str) -> str:
    n = text.count(old)
    if n != 1:
        raise AssertionError(f"[{label}] se esperaba 1 coincidencia, se encontraron {n}")
    return text.replace(old, new, 1)


def main() -> None:
    html = HTML.read_text(encoding="utf-8")
    sw = SW.read_text(encoding="utf-8")

    # 1. Version bump 1.18 -> 1.19 y conteo 96 -> 97 pruebas
    for old, new, label in [
        ("/* Recetario v1.18 · Tema Base44", "/* Recetario v1.19 · Tema Base44", "css-hdr"),
        ('<span class="spec-pill">v1.18</span>', '<span class="spec-pill">v1.19</span>', "hdr-pill"),
        ("Autodiagnóstico determinístico (96 pruebas)", "Autodiagnóstico determinístico (97 pruebas)", "st-title"),
        ("Ejecutar pruebas (96)", "Ejecutar pruebas (97)", "st-btn"),
        ('const VERSION = "1.18";', 'const VERSION = "1.19";', "js-ver"),
        ("96 Pruebas determinísticas", "97 Pruebas determinísticas", "js-st-comment"),
    ]:
        html = replace_once(html, old, new, label)

    sw = replace_once(sw, "Recetario v1.18", "Recetario v1.19", "sw-comment")
    sw = replace_once(sw, 'const CACHE_NAME = "receta-assist-v1.18";', 'const CACHE_NAME = "receta-assist-v1.19";', "sw-cache")

    # 2. CSS Escritorio / Computadora (>= 960px y >= 1120px)
    old_css_end = """    .rx-dock { bottom: calc(88px + env(safe-area-inset-bottom)); border-radius: 999px; box-shadow: var(--soft-hi), var(--soft-sh); }
    body.has-rx-dock .toast { bottom: calc(156px + env(safe-area-inset-bottom)); }
  </style>"""

    new_css_end = """    .rx-dock { bottom: calc(88px + env(safe-area-inset-bottom)); border-radius: 999px; box-shadow: var(--soft-hi), var(--soft-sh); }
    body.has-rx-dock .toast { bottom: calc(156px + env(safe-area-inset-bottom)); }
    .rx-col, .pf-col { display: flex; flex-direction: column; gap: 14px; min-width: 0; }

    /* ---------- Versión Computadora / Escritorio (v1.19) ---------- */
    @media (min-width: 960px) {
      body {
        --gutter: max(28px, calc((100% - 1220px) / 2));
        padding-left: 248px;
        font-size: 16px;
        line-height: 1.5;
      }
      .app-header { padding: 14px var(--gutter); }
      .app-header .brand-title h1 { font-size: 24px; gap: 8px; }
      .brand-sub { font-size: 13px; }
      .spec-pill { font-size: 11.5px; padding: 3px 9px; }
      .back-hub, .icon-round { width: 42px; height: 42px; }
      .px-chip { max-width: 300px; font-size: 13.5px; padding: 8px 15px; min-height: 40px; }
      main { padding: 24px var(--gutter) 110px; gap: 20px; }
      .tab-pane { gap: 20px; }
      .card { padding: 24px 26px; gap: 16px; }
      .sec-head h2, .sec-head h3 { font-family: var(--font-display); font-weight: 600; font-size: 21px; }
      .mini-label { font-size: 13px; margin-bottom: 6px; }
      .muted { font-size: 14.5px; line-height: 1.5; }
      input[type="text"], input[type="password"], input[type="number"], input[type="date"], input[type="time"], input[type="tel"], select, textarea {
        font-size: 15.5px; min-height: 48px; padding: 11px 15px;
      }
      textarea { min-height: 100px; }
      .btn { font-size: 15px; min-height: 48px; padding: 11px 20px; }
      .btn-sm { font-size: 13.5px; min-height: 38px; padding: 7px 14px; }
      .badge { font-size: 12.5px; padding: 4px 11px; }
      .pill, .quick-pills .pill { font-size: 13.5px; min-height: 38px; padding: 0 15px; }
      .quick-pills { flex-wrap: wrap; overflow: visible; }
      .kpi { padding: 16px 18px; }
      .kpi .v { font-size: clamp(22px, 2vw, 30px); }
      .kpi .l { font-size: 13px; }
      .cat-list { max-height: 380px; gap: 8px; }
      .cat-row { padding: 13px 15px; }
      .cat-name { font-size: 15px; }
      canvas#sig-canvas { height: 190px; }
      #vault-create-card, #vault-unlock-card { max-width: 560px; width: 100%; margin: 28px auto; }
      .modal-backdrop { align-items: center; padding: 28px; }
      .modal { max-width: 680px; padding: 24px 26px; }
      .nav-bar {
        top: 16px; left: 16px; bottom: 16px; right: auto;
        width: 224px; border-radius: 26px; padding: 18px 12px;
        display: flex; flex-direction: column; justify-content: flex-start; gap: 6px;
      }
      .nav-bar::before {
        content: "RESIDENT ASSIST\\ARECETARIO";
        white-space: pre;
        font-size: 11px; font-weight: 700; letter-spacing: 0.08em; line-height: 1.5;
        color: var(--gold-2);
        padding: 4px 12px 14px; margin-bottom: 6px;
        border-bottom: 1px solid rgba(255, 255, 255, 0.09);
      }
      .nav-btn {
        flex-direction: row; justify-content: flex-start; gap: 12px;
        padding: 12px 14px; font-size: 15px; border-radius: 16px; min-height: 46px;
      }
      .nav-btn .ic { width: 20px; height: 20px; }
      .rx-dock {
        left: calc(248px + var(--gutter)); right: var(--gutter);
        bottom: 20px; max-width: 760px; margin: 0 auto; padding: 10px 12px 10px 20px;
      }
      .toast { left: calc(50% + 124px); bottom: 26px; font-size: 14.5px; padding: 12px 20px; }
      body.has-rx-dock .toast { bottom: 88px; }
    }

    @media (min-width: 1120px) {
      .rx-col, .pf-col { gap: 20px; }
      #vault-open-dash:not(.hidden) {
        display: grid !important; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px; align-items: start;
      }
      #inbox-aviso-open, #pin-promo-card { grid-column: 1 / -1; }
      #px-workspace:not(.hidden) {
        display: grid !important; grid-template-columns: minmax(0, 1.35fr) minmax(320px, 0.9fr); gap: 20px; align-items: start;
      }
      #px-workspace > .card:last-child { position: sticky; top: 88px; }
      #px-list { max-height: calc(100vh - 250px); overflow-y: auto; padding-right: 4px; }
      #rx-workspace:not(.hidden) {
        display: grid !important; grid-template-columns: minmax(0, 1.08fr) minmax(0, 0.92fr); gap: 20px; align-items: start;
      }
      #rx-origen-card, .rx-dock-spacer { grid-column: 1 / -1; }
      .rx-col-side { position: sticky; top: 88px; }
      #hist-list { display: grid !important; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }
      #tab-perfil.active {
        display: grid; grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr); gap: 20px; align-items: start;
      }
    }
  </style>"""

    html = replace_once(html, old_css_end, new_css_end, "css-desktop")

    # 3. Envolver columnas en #rx-workspace (mismo orden exacto en móvil; 2 columnas en escritorio)
    html = replace_once(
        html,
        '        <div class="hidden" id="rx-origen-card"></div>\n        <div class="card" id="rx-tpl-card">',
        '        <div class="hidden" id="rx-origen-card"></div>\n        <div class="rx-col rx-col-main">\n        <div class="card" id="rx-tpl-card">',
        "rx-col-main-open"
    )
    html = replace_once(
        html,
        '          <button type="button" class="btn btn-secondary btn-sm" id="btn-rx-free-med">+ Agregar medicamento libre (sin verificación de alertas)</button>\n        </div>\n\n        <div class="card hidden" id="rx-editor-card">',
        '          <button type="button" class="btn btn-secondary btn-sm" id="btn-rx-free-med">+ Agregar medicamento libre (sin verificación de alertas)</button>\n        </div>\n        </div>\n        <div class="rx-col rx-col-side">\n        <div class="card hidden" id="rx-editor-card">',
        "rx-col-split"
    )
    html = replace_once(
        html,
        '            <button type="button" class="btn btn-secondary" id="btn-rx-print">Imprimir (respaldo)</button>\n          </div>\n        </div>\n        <div class="rx-dock-spacer hidden" id="rx-dock-spacer"></div>',
        '            <button type="button" class="btn btn-secondary" id="btn-rx-print">Imprimir (respaldo)</button>\n          </div>\n        </div>\n        </div>\n        <div class="rx-dock-spacer hidden" id="rx-dock-spacer"></div>',
        "rx-col-side-close"
    )

    # 4. Envolver columnas en #tab-perfil (mismo orden exacto en móvil; 2 columnas equilibradas en escritorio)
    html = replace_once(
        html,
        '    <!-- TAB 5: PERFIL, FIRMA Y AUTODIAGNÓSTICO -->\n    <section class="tab-pane" id="tab-perfil" aria-label="Perfil, firma y pruebas">\n      <div class="card">',
        '    <!-- TAB 5: PERFIL, FIRMA Y AUTODIAGNÓSTICO -->\n    <section class="tab-pane" id="tab-perfil" aria-label="Perfil, firma y pruebas">\n      <div class="pf-col">\n      <div class="card">',
        "pf-col1-open"
    )
    html = replace_once(
        html,
        '        <button type="button" class="btn btn-primary" id="btn-med-save">Guardar perfil médico</button>\n      </div>\n\n      <div class="card">\n        <div class="sec-head">\n          <h3>Firma dibujada',
        '        <button type="button" class="btn btn-primary" id="btn-med-save">Guardar perfil médico</button>\n      </div>\n      </div>\n      <div class="pf-col">\n      <div class="card">\n        <div class="sec-head">\n          <h3>Firma dibujada',
        "pf-col-split"
    )
    html = replace_once(
        html,
        '        <div id="selftest-output"></div>\n      </div>\n    </section>',
        '        <div id="selftest-output"></div>\n      </div>\n      </div>\n    </section>',
        "pf-col2-close"
    )

    # 5. Prueba 97: layout de escritorio + integridad de columnas y prueba 94
    old_t96_tail = """          return !!c && c.vias === "tópica" && c.frac === "IV" && c.ab === false && /desde los 2 años/.test(c.notas) && /0\\.1 %/.test(c.pres) &&
            CATALOG.filter((m) => m.id === "mometasona").length === 1 && !!CATALOG.find((m) => m.id === "mometasona_topica") &&
            !!prep && prep.listos.length >= 1 && prep.listos[0].via === "catalogo";
        });"""

    new_t97_tail = """          return !!c && c.vias === "tópica" && c.frac === "IV" && c.ab === false && /desde los 2 años/.test(c.notas) && /0\\.1 %/.test(c.pres) &&
            CATALOG.filter((m) => m.id === "mometasona").length === 1 && !!CATALOG.find((m) => m.id === "mometasona_topica") &&
            !!prep && prep.listos.length >= 1 && prep.listos[0].via === "catalogo";
        });

        t("97. Escritorio responsivo (v1.19): columnas #rx-workspace / #tab-perfil intactas y barra lateral amplia >=960px", () => {
          const cssTxt = Array.from(document.querySelectorAll("style")).map((s) => s.textContent).join("\\n");
          const hasMq = /@media \\(min-width:\\s*960px\\)/.test(cssTxt) && /@media \\(min-width:\\s*1120px\\)/.test(cssTxt);
          const rxMain = document.querySelector("#rx-workspace .rx-col-main");
          const rxSide = document.querySelector("#rx-workspace .rx-col-side");
          const pfCols = document.querySelectorAll("#tab-perfil .pf-col");
          const okDom = !!rxMain && !!rxSide && pfCols.length === 2 &&
            !!rxMain.querySelector("#rx-diag") && !!rxMain.querySelector("#rx-cat-q") &&
            !!rxSide.querySelector("#rx-editor-card") && !!rxSide.querySelector("#btn-rx-emit-pdf") &&
            !!pfCols[0].querySelector("#m-nombre") && !!pfCols[1].querySelector("#sig-canvas");
          const isDesk = window.innerWidth >= 960;
          if (!isDesk) return hasMq && okDom;
          const navCs = getComputedStyle(document.querySelector(".nav-bar"));
          const bodyCs = getComputedStyle(document.body);
          return hasMq && okDom && parseFloat(navCs.width) <= 260 && parseFloat(bodyCs.paddingLeft) >= 220;
        });"""

    html = replace_once(html, old_t96_tail, new_t97_tail, "t97-insert")

    # Normalize any LF -> match original CRLF or keep LF cleanly
    HTML.write_text(html, encoding="utf-8", newline="")
    SW.write_text(sw, encoding="utf-8", newline="")
    print("OK: Recetario actualizado a v1.19 (escritorio responsivo, 97 pruebas).")


if __name__ == "__main__":
    main()
