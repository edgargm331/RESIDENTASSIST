# -*- coding: utf-8 -*-
"""TyO Assist v81 · Atlas Anatómico Neurovascular HD (Nano Banana 3 · 24 clasificaciones / 95 subtipos).

Mejora el Atlas Interactivo de Clasificación de Fracturas con:
  · 123 láminas anatómicas WebP generadas con Nano Banana 3 (95 subtipos + 4 paneles de referencia
    neurovascular íntegra + 24 placas comparativas completas) alojadas 100 % offline en apps/tyo/atlas/.
  · Selector de 3 vistas en el atlas y en el modal de ampliación:
      - «Lámina HD» (predeterminada): ilustración anatómica detallada del subtipo activo (hueso,
        cartílago, cápsula/ligamentos, arterias, venas y nervios en riesgo), con botón de referencia
        anatómica íntegra en las 4 escalas de 5 subtipos y clic directo para ampliar.
      - «Comparar»: placa comparativa completa (1×3, 2×2 o 2×3) con etiquetas limpias superpuestas y
        zonas interactivas para cambiar de subtipo con un toque.
      - «SVG»: esquema vectorial clásico (clfRenderSvg, también respaldo automático ante fallo offline).
  · Ficha estructurada «Referencias anatómicas y riesgo neurovascular» (reparos óseos, ligamentos/partes
    blandas, vasos en riesgo, nervios en riesgo y perla anatómica de guardia) en el panel y en el modal.
  · Leyenda ampliada (hueso, cartílago, trazo, arterias, venas y nervios).
  · Precaché opcional de las 123 láminas en sw.js (`tyo-assist-v81`), +1 prueba en selftest.js (111),
    tarjeta del Hub (`index.html`) y tabla en `CLAUDE.md`.

Modos:
  python herramientas/parches/patch_tyo_v81.py --dry-run   # valida todos los anclajes + sintaxis JS sin escribir
  python herramientas/parches/patch_tyo_v81.py             # verifica 123 WebP en apps/tyo/atlas/ y aplica parche
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, ROOT

SPEC_PATH = pathlib.Path(ROOT) / "herramientas" / "tyo" / "atlas_nb3_spec.json"


def load_spec() -> dict:
    return json.loads(SPEC_PATH.read_text(encoding="utf-8"))


def build_clf_anatomy_js(spec: dict) -> str:
    compact = {}
    for c in spec["classifications"]:
        a = c["anatomy"]
        has_ref = len(c["panels"]) > 0 and c["panels"][-1] == f"{c['id']}-ref"
        compact[c["id"]] = {
            "grid": c["grid"],
            "rows": c["rows"],
            "cols": c["cols"],
            "panels": c["panels"],
            "captions": c["subtypeCaptions"],
            "hasRef": has_ref,
            "view": a["view"],
            "bone": a["boneLandmarks"],
            "lig": a["ligaments"],
            "vessels": a["vessels"],
            "nerves": a["nerves"],
            "pearl": a["pearl"],
        }
    return json.dumps(compact, ensure_ascii=False, separators=(",", ":"))


def build_sw_atlas_assets(spec: dict) -> str:
    ext = spec.get("format", "webp")
    items = []
    for c in spec["classifications"]:
        items.append(f'"./atlas/{c["id"]}-full.{ext}"')
        for p in c["panels"]:
            items.append(f'"./atlas/{p}.{ext}"')
    return ", ".join(items)


def check_atlas_files(spec: dict) -> list[str]:
    out_dir = pathlib.Path(ROOT) / spec["outputDir"]
    ext = spec.get("format", "webp")
    missing = []
    for c in spec["classifications"]:
        for fname in [f"{c['id']}-full.{ext}"] + [f"{p}.{ext}" for p in c["panels"]]:
            p = out_dir / fname
            if not p.exists() or p.stat().st_size < 512:
                missing.append(fname)
    return missing


CSS_V81 = """    /* ---------- v81: Atlas Anatómico Neurovascular HD (Nano Banana 3) ---------- */
    .clf-svg-head {
      flex-wrap: wrap;
    }
    .clf-head-acts {
      display: flex; align-items: center; gap: 6px; flex-wrap: wrap;
    }
    .clf-vtabs {
      display: inline-flex; padding: 2px; border-radius: 999px;
      background: var(--tint-2); border: 1px solid var(--line);
    }
    .clf-vtab {
      min-height: 28px; padding: 0 10px; border: 0; border-radius: 999px;
      background: transparent; color: var(--muted);
      font-size: 11.5px; font-weight: 700; cursor: pointer; white-space: nowrap;
      transition: background 0.14s, color 0.14s;
    }
    .clf-vtab.active {
      background: var(--gold-soft); color: var(--gold-text);
      box-shadow: 0 0 0 1px var(--gold-line) inset;
    }
    .clf-nb-stage {
      position: relative; width: 100%; max-width: 560px; margin: 0 auto;
      border-radius: 14px; overflow: hidden;
      background: #0d1418; border: 1px solid rgba(214, 165, 64, 0.24);
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.22);
    }
    .clf-zoom-stage .clf-nb-stage { max-width: 640px; }
    .clf-nb-img {
      display: block; width: 100%; height: auto;
      background: #0d1418; cursor: zoom-in;
    }
    .clf-zoom-stage .clf-nb-img { cursor: default; }
    .clf-nb-bar {
      display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap;
      padding: 7px 11px; background: rgba(13, 20, 24, 0.94);
      border-top: 1px solid rgba(255, 255, 255, 0.08);
      font-size: 11.5px; color: #d7dde1;
    }
    .clf-nb-view {
      color: #b7c4cc; line-height: 1.3; flex: 1 1 180px; min-width: 0;
    }
    .clf-nb-code {
      flex: none; padding: 2px 8px; border-radius: 999px;
      background: rgba(214, 165, 64, 0.16); border: 1px solid rgba(214, 165, 64, 0.4);
      color: #f3d284; font-size: 11px; font-weight: 700; white-space: nowrap;
    }
    .clf-ref-toggle {
      margin-top: 8px; width: 100%; justify-content: center; font-size: 12px !important;
    }
    .clf-grid-stage {
      position: relative; width: 100%; max-width: 640px; margin: 0 auto;
      border-radius: 14px; overflow: hidden;
      background: #0d1418; border: 1px solid rgba(214, 165, 64, 0.24);
    }
    .clf-grid-img {
      display: block; width: 100%; height: auto; background: #0d1418;
    }
    .clf-grid-overlay {
      position: absolute; inset: 0; display: grid;
      grid-template-rows: repeat(var(--clf-rows, 2), minmax(0, 1fr));
      grid-template-columns: repeat(var(--clf-cols, 2), minmax(0, 1fr));
    }
    .clf-grid-cell {
      position: relative; display: flex; align-items: flex-end; justify-content: center;
      padding: 5px; border: 1px solid rgba(255, 255, 255, 0.07);
      background: transparent; cursor: pointer; text-align: center;
      transition: background 0.14s, box-shadow 0.14s;
    }
    .clf-grid-cell:hover {
      background: rgba(214, 165, 64, 0.08);
    }
    .clf-grid-cell.active {
      box-shadow: inset 0 0 0 2px rgba(214, 165, 64, 0.92);
      background: rgba(214, 165, 64, 0.07);
    }
    .clf-grid-pill {
      display: inline-block; max-width: 100%; padding: 2px 7px; border-radius: 999px;
      background: rgba(11, 16, 20, 0.86); border: 1px solid rgba(255, 255, 255, 0.16);
      color: #f3f1ee; font-size: 10.5px; font-weight: 700; line-height: 1.25;
      overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
    }
    .clf-grid-cell.active .clf-grid-pill {
      background: rgba(214, 165, 64, 0.94); border-color: #f3d284; color: #16130e;
    }
    .clf-sw.art { background: #e03131; }
    .clf-sw.vein { background: #2f74d0; }
    .clf-sw.nerv { background: #facc15; }
    .clf-nv-wrap {
      margin-top: 10px; padding: 11px 12px; border-radius: 14px;
      background: var(--card); border: 1px solid var(--line);
    }
    .clf-nv-title {
      font-size: 11px; font-weight: 800; letter-spacing: 0.06em;
      text-transform: uppercase; color: var(--gold-text); margin-bottom: 8px;
    }
    .clf-nv-grid {
      display: grid; grid-template-columns: minmax(0, 1fr); gap: 7px;
    }
    @media (min-width: 540px) {
      .clf-nv-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    }
    .clf-nv-card {
      padding: 8px 10px; border-radius: 11px;
      background: var(--inset); border: 1px solid var(--line);
      border-left: 3px solid var(--line-2);
      font-size: 12.5px; line-height: 1.42; color: var(--text-2);
    }
    .clf-nv-card.bone { border-left-color: var(--text-2); }
    .clf-nv-card.lig { border-left-color: var(--blue); }
    .clf-nv-card.art { border-left-color: #e03131; }
    .clf-nv-card.nerv { border-left-color: #eab308; }
    .clf-nv-lbl {
      display: flex; align-items: center; gap: 6px;
      font-size: 10.5px; font-weight: 800; text-transform: uppercase;
      letter-spacing: 0.05em; color: var(--text); margin-bottom: 3px;
    }
    .clf-nv-pearl {
      margin-top: 8px; padding: 8px 10px; border-radius: 10px;
      background: var(--gold-soft); border: 1px solid var(--gold-line);
      font-size: 12.5px; line-height: 1.42; color: var(--text);
    }
    .clf-nv-pearl strong { color: var(--gold-text); }
    .clf-zoom-nv {
      margin: 10px 0;
    }"""


def build_atlas_js_v81(anatomy_json: str) -> str:
    return f"""      const CLF_ANATOMY = {anatomy_json};

      const clfState = {{ region: "all", query: "", id: "garden", subIdx: 0, lat: "", view: "hd", showRef: false }};

      function clfGetAnatomy(clsId) {{
        return CLF_ANATOMY[clsId] || null;
      }}

      function clfAtlasSrc(cls, sub, opts) {{
        const o = opts || {{}};
        const anat = clfGetAnatomy(cls.id);
        if (!anat) return "";
        if (o.full) return "./atlas/" + cls.id + "-full.webp";
        if (o.ref && anat.hasRef) return "./atlas/" + cls.id + "-ref.webp";
        const key = (sub && sub.svgKey) || anat.panels[0] || "";
        return key ? "./atlas/" + key + ".webp" : "";
      }}

      function clfRenderNeurovasc(cls, compact) {{
        const a = clfGetAnatomy(cls && cls.id);
        if (!a) return "";
        if (compact) {{
          return '<div class="clf-nv-wrap clf-zoom-nv">' +
            '<div class="clf-nv-title">Referencias anatómicas · vasos y nervios</div>' +
            '<div class="clf-nv-grid">' +
              '<div class="clf-nv-card art"><div class="clf-nv-lbl"><span class="clf-sw art"></span>Vasos en riesgo</div>' + escapeHtml(a.vessels) + '</div>' +
              '<div class="clf-nv-card nerv"><div class="clf-nv-lbl"><span class="clf-sw nerv"></span>Nervios en riesgo</div>' + escapeHtml(a.nerves) + '</div>' +
            '</div>' +
            '<div class="clf-nv-pearl"><strong>Perla anatómica:</strong> ' + escapeHtml(a.pearl) + '</div>' +
          '</div>';
        }}
        return '<div class="clf-nv-wrap">' +
          '<div class="clf-nv-title">Referencias anatómicas · vasos y nervios en riesgo</div>' +
          '<div class="clf-nv-grid">' +
            '<div class="clf-nv-card bone"><div class="clf-nv-lbl"><span class="clf-sw bone"></span>Reparos óseos</div>' + escapeHtml(a.bone) + '</div>' +
            '<div class="clf-nv-card lig"><div class="clf-nv-lbl"><span class="clf-sw cart"></span>Ligamentos y partes blandas</div>' + escapeHtml(a.lig) + '</div>' +
            '<div class="clf-nv-card art"><div class="clf-nv-lbl"><span class="clf-sw art"></span>Vascularización en riesgo</div>' + escapeHtml(a.vessels) + '</div>' +
            '<div class="clf-nv-card nerv"><div class="clf-nv-lbl"><span class="clf-sw nerv"></span>Nervios en riesgo</div>' + escapeHtml(a.nerves) + '</div>' +
          '</div>' +
          '<div class="clf-nv-pearl"><strong>Perla anatómica en guardia:</strong> ' + escapeHtml(a.pearl) + '</div>' +
        '</div>';
      }}

      function clfRenderVisual(cls, sub, pfx) {{
        const mode = clfState.view || "hd";
        const anat = clfGetAnatomy(cls && cls.id);
        if (mode === "svg" || !anat) {{
          return clfRenderSvg(cls, sub, pfx);
        }}
        if (mode === "grid") {{
          const src = clfAtlasSrc(cls, sub, {{ full: true }});
          const cells = anat.panels.map((pk, idx) => {{
            const isRef = anat.hasRef && idx === anat.panels.length - 1;
            const isActive = isRef ? !!clfState.showRef : (!clfState.showRef && idx === clfState.subIdx);
            const cap = anat.captions[idx] || pk;
            const attr = isRef ? 'data-grid-ref="1"' : 'data-grid-sub="' + idx + '"';
            return '<button type="button" class="clf-grid-cell' + (isActive ? ' active' : '') + '" ' + attr + ' aria-label="' + escapeHtml(cap) + '"><span class="clf-grid-pill">' + escapeHtml(cap) + '</span></button>';
          }}).join("");
          return '<div class="clf-grid-stage" data-clf-fallback="' + escapeHtml(pfx) + '">' +
            '<img class="clf-grid-img" src="' + escapeHtml(src) + '" alt="' + escapeHtml(cls.name + " — comparativa anatómica completa") + '" decoding="async" />' +
            '<div class="clf-grid-overlay" style="--clf-rows:' + anat.rows + ';--clf-cols:' + anat.cols + '">' + cells + '</div>' +
          '</div>' +
          '<div class="clf-nb-bar" style="max-width:640px;margin:0 auto;border-radius:0 0 12px 12px">' +
            '<span class="clf-nb-view">' + escapeHtml(anat.view) + ' · Toca cualquier panel para seleccionarlo</span>' +
            '<span class="clf-nb-code">' + escapeHtml(anat.grid) + '</span>' +
          '</div>';
        }}
        const showRef = !!(clfState.showRef && anat.hasRef);
        const src = clfAtlasSrc(cls, sub, {{ ref: showRef }});
        const badgeTxt = showRef ? "Anatomía íntegra" : (sub ? sub.code : "");
        const altTxt = cls.name + " — " + (showRef ? "referencia neurovascular íntegra" : (sub ? sub.label : ""));
        const refBtn = anat.hasRef
          ? '<button type="button" class="btn btn-secondary btn-sm clf-ref-toggle" data-clf-reftoggle="1">' +
              (showRef ? "Volver al trazo de fractura (" + escapeHtml(sub.code) + ")" : "Ver anatomía neurovascular íntegra de referencia") +
            '</button>'
          : "";
        return '<div class="clf-nb-stage" data-clf-fallback="' + escapeHtml(pfx) + '">' +
          '<img class="clf-nb-img" src="' + escapeHtml(src) + '" alt="' + escapeHtml(altTxt) + '" decoding="async" data-clf-openzoom="' + (pfx === "m" ? "1" : "0") + '" />' +
          '<div class="clf-nb-bar">' +
            '<span class="clf-nb-view">' + escapeHtml(anat.view) + '</span>' +
            '<span class="clf-nb-code">' + escapeHtml(badgeTxt) + '</span>' +
          '</div>' +
        '</div>' + refBtn;
      }}

      function clfSyncViewTabs() {{
        const mode = clfState.view || "hd";
        document.querySelectorAll("[data-clf-view]").forEach((b) => {{
          const on = b.dataset.clfView === mode;
          b.classList.toggle("active", on);
          b.setAttribute("aria-pressed", on ? "true" : "false");
        }});
      }}"""


def patch_documents(spec: dict, dry_run: bool = False, skip_shared: bool = False) -> list[Doc]:
    anatomy_json = build_clf_anatomy_js(spec)
    sw_atlas_assets = build_sw_atlas_assets(spec)

    # 1. apps/tyo/index.html
    d = Doc("apps/tyo/index.html")
    d.rep('<span id="foot-version">v80 Intuitiva</span>', '<span id="foot-version">v81 Intuitiva</span>', 1)
    d.rep('<h3 id="cfg-title">Ajustes <span class="ver-chip">v80</span></h3>', '<h3 id="cfg-title">Ajustes <span class="ver-chip">v81</span></h3>', 1)
    d.rep('      version: "80",\n      versionLabel: "v80 Intuitiva",', '      version: "81",\n      versionLabel: "v81 Intuitiva",', 1)
    d.rep("Autodiagnóstico determinístico (110 pruebas)", "Autodiagnóstico determinístico (111 pruebas)", 1)
    d.rep("Ejecutar pruebas (110)", "Ejecutar pruebas (111)", 1)

    # CSS v81
    d.rep(
        "    .clf-empty {\n      padding: 16px; border-radius: 14px; border: 1px dashed var(--line-2);\n      text-align: center; font-size: 13.5px; color: var(--muted);\n    }",
        "    .clf-empty {\n      padding: 16px; border-radius: 14px; border: 1px dashed var(--line-2);\n      text-align: center; font-size: 13.5px; color: var(--muted);\n    }\n" + CSS_V81,
        1,
    )

    # Subtitle & Atlas viewer HTML
    d.rep(
        '<p class="card-sub">Esquemas SVG offline, equivalencia AO/OTA, criterios radiográficos, orientación clínica y envío directo a nota NOM-004.</p>',
        '<p class="card-sub">Atlas anatómico HD offline (hueso, cartílago, ligamentos, arterias, venas y nervios), comparativa de subtipos, equivalencia AO/OTA, criterios radiográficos y envío directo a nota NOM-004.</p>',
        1,
    )
    d.rep(
        '''              <div class="clf-svg-box">
                <div class="clf-svg-head">
                  <span class="clf-svg-cap" id="clf-svg-cap">Atlas anatómico offline</span>
                  <button type="button" class="btn btn-secondary btn-sm clf-zoom-btn" id="btn-clf-zoom" aria-label="Ampliar esquema anatómico"><svg class="ic"><use href="#i-scan"/></svg>Ampliar</button>
                </div>
                <div id="clf-svg-wrap"></div>
                <div class="clf-legend" id="clf-legend">
                  <span class="clf-lg"><span class="clf-sw bone"></span>Hueso / cortical</span>
                  <span class="clf-lg"><span class="clf-sw cart"></span>Cartílago / articulación</span>
                  <span class="clf-lg"><span class="clf-sw fx"></span>Trazo / lesión</span>
                  <span class="clf-lg"><span class="clf-sw ref"></span>Referencia / ligamento</span>
                </div>
              </div>''',
        '''              <div class="clf-svg-box">
                <div class="clf-svg-head">
                  <span class="clf-svg-cap" id="clf-svg-cap">Atlas anatómico HD offline</span>
                  <div class="clf-head-acts">
                    <div class="clf-vtabs" id="clf-view-tabs" role="group" aria-label="Modo de visualización del atlas">
                      <button type="button" class="clf-vtab active" data-clf-view="hd" aria-pressed="true">Lámina HD</button>
                      <button type="button" class="clf-vtab" data-clf-view="grid" aria-pressed="false">Comparar</button>
                      <button type="button" class="clf-vtab" data-clf-view="svg" aria-pressed="false">SVG</button>
                    </div>
                    <button type="button" class="btn btn-secondary btn-sm clf-zoom-btn" id="btn-clf-zoom" aria-label="Ampliar esquema anatómico"><svg class="ic"><use href="#i-scan"/></svg>Ampliar</button>
                  </div>
                </div>
                <div id="clf-svg-wrap"></div>
                <div class="clf-legend" id="clf-legend">
                  <span class="clf-lg"><span class="clf-sw bone"></span>Hueso / cortical</span>
                  <span class="clf-lg"><span class="clf-sw cart"></span>Cartílago / fisis</span>
                  <span class="clf-lg"><span class="clf-sw fx"></span>Trazo / lesión</span>
                  <span class="clf-lg"><span class="clf-sw art"></span>Arterias</span>
                  <span class="clf-lg"><span class="clf-sw vein"></span>Venas</span>
                  <span class="clf-lg"><span class="clf-sw nerv"></span>Nervios</span>
                </div>
                <div id="clf-neurovasc"></div>
              </div>''',
        1,
    )

    # Zoom modal HTML
    d.rep(
        '''      <div class="clf-zoom-meta">
        <span class="clf-ao" id="clf-zoom-ao">--</span>
        <span class="clf-zoom-sub" id="clf-zoom-sub-lbl">--</span>
      </div>
      <div class="clf-zoom-stage">
        <div id="clf-zoom-svg-wrap"></div>
        <div class="clf-legend">
          <span class="clf-lg"><span class="clf-sw bone"></span>Hueso / cortical</span>
          <span class="clf-lg"><span class="clf-sw cart"></span>Cartílago / articulación</span>
          <span class="clf-lg"><span class="clf-sw fx"></span>Trazo / lesión</span>
          <span class="clf-lg"><span class="clf-sw ref"></span>Referencia / ligamento</span>
        </div>
      </div>
      <div class="clf-zoom-subs" id="clf-zoom-subtypes" role="tablist" aria-label="Comparar subtipos"></div>
      <div class="clf-box"><strong>Criterios clave:</strong> <span id="clf-zoom-crit">--</span></div>''',
        '''      <div class="clf-zoom-meta">
        <span class="clf-ao" id="clf-zoom-ao">--</span>
        <span class="clf-zoom-sub" id="clf-zoom-sub-lbl">--</span>
        <div class="clf-vtabs" id="clf-zoom-view-tabs" role="group" aria-label="Modo de visualización ampliado" style="margin-left:auto">
          <button type="button" class="clf-vtab active" data-clf-view="hd" aria-pressed="true">Lámina HD</button>
          <button type="button" class="clf-vtab" data-clf-view="grid" aria-pressed="false">Comparar</button>
          <button type="button" class="clf-vtab" data-clf-view="svg" aria-pressed="false">SVG</button>
        </div>
      </div>
      <div class="clf-zoom-stage">
        <div id="clf-zoom-svg-wrap"></div>
        <div class="clf-legend">
          <span class="clf-lg"><span class="clf-sw bone"></span>Hueso / cortical</span>
          <span class="clf-lg"><span class="clf-sw cart"></span>Cartílago / fisis</span>
          <span class="clf-lg"><span class="clf-sw fx"></span>Trazo / lesión</span>
          <span class="clf-lg"><span class="clf-sw art"></span>Arterias</span>
          <span class="clf-lg"><span class="clf-sw vein"></span>Venas</span>
          <span class="clf-lg"><span class="clf-sw nerv"></span>Nervios</span>
        </div>
      </div>
      <div class="clf-zoom-subs" id="clf-zoom-subtypes" role="tablist" aria-label="Comparar subtipos"></div>
      <div id="clf-zoom-neurovasc"></div>
      <div class="clf-box"><strong>Criterios clave:</strong> <span id="clf-zoom-crit">--</span></div>''',
        1,
    )

    # Inject CLF_ANATOMY + render helpers
    d.rep(
        '      const clfState = { region: "all", query: "", id: "garden", subIdx: 0, lat: "" };',
        build_atlas_js_v81(anatomy_json),
        1,
    )

    # Update clfSyncZoomModal, clfSelect, clfRender
    d.rep(
        '''        if ($("clf-zoom-svg-wrap")) $("clf-zoom-svg-wrap").innerHTML = clfRenderSvg(cls, sub, "z");''',
        '''        if ($("clf-zoom-svg-wrap")) $("clf-zoom-svg-wrap").innerHTML = clfRenderVisual(cls, sub, "z");
        if ($("clf-zoom-neurovasc")) $("clf-zoom-neurovasc").innerHTML = clfRenderNeurovasc(cls, true);
        clfSyncViewTabs();''',
        1,
    )
    d.rep(
        '''      function clfSelect(clsId, subIdx) {
        const cls = clfGetById(clsId);
        clfState.id = cls.id;
        clfState.subIdx = Math.max(0, Math.min(cls.subtypes.length - 1, subIdx || 0));
        clfRender();
      }''',
        '''      function clfSelect(clsId, subIdx) {
        const cls = clfGetById(clsId);
        clfState.id = cls.id;
        clfState.subIdx = Math.max(0, Math.min(cls.subtypes.length - 1, subIdx || 0));
        clfState.showRef = false;
        clfRender();
      }''',
        1,
    )
    d.rep(
        '''        if ($("clf-svg-wrap")) $("clf-svg-wrap").innerHTML = clfRenderSvg(cls, sub, "m");
        if ($("clf-svg-cap")) $("clf-svg-cap").textContent = cls.bone + " · " + sub.code;
        clfSyncZoomModal(cls, sub);''',
        '''        if ($("clf-svg-wrap")) $("clf-svg-wrap").innerHTML = clfRenderVisual(cls, sub, "m");
        if ($("clf-svg-cap")) $("clf-svg-cap").textContent = cls.bone + " · " + sub.code;
        if ($("clf-neurovasc")) $("clf-neurovasc").innerHTML = clfRenderNeurovasc(cls, false);
        clfSyncViewTabs();
        clfSyncZoomModal(cls, sub);''',
        1,
    )

    # Reset showRef when clicking subtype pills + wire view-mode tabs, comparative grid clicks, ref toggle, image zoom, and error fallback (CSP-clean, zero inline handlers)
    d.rep(
        '''        if ($("clf-subtypes")) {
          $("clf-subtypes").addEventListener("click", (e) => {
            const b = e.target.closest("button[data-subidx]");
            if (!b) return;
            clfState.subIdx = parseInt(b.dataset.subidx, 10) || 0;
            clfRender();
          });
        }''',
        '''        if ($("clf-subtypes")) {
          $("clf-subtypes").addEventListener("click", (e) => {
            const b = e.target.closest("button[data-subidx]");
            if (!b) return;
            clfState.subIdx = parseInt(b.dataset.subidx, 10) || 0;
            clfState.showRef = false;
            clfRender();
          });
        }
        ["clf-view-tabs", "clf-zoom-view-tabs"].forEach((tid) => {
          const el = $(tid);
          if (!el) return;
          el.addEventListener("click", (e) => {
            const b = e.target.closest("button[data-clf-view]");
            if (!b) return;
            clfState.view = b.dataset.clfView || "hd";
            if (clfState.view !== "hd") clfState.showRef = false;
            clfRender();
          });
        });
        ["clf-svg-wrap", "clf-zoom-svg-wrap"].forEach((wid) => {
          const w = $(wid);
          if (!w) return;
          w.addEventListener("click", (e) => {
            const gSub = e.target.closest("button[data-grid-sub]");
            if (gSub) {
              clfState.subIdx = parseInt(gSub.dataset.gridSub, 10) || 0;
              clfState.showRef = false;
              clfState.view = "hd";
              clfRender();
              return;
            }
            if (e.target.closest("button[data-grid-ref]")) {
              clfState.showRef = true;
              clfState.view = "hd";
              clfRender();
              return;
            }
            if (e.target.closest("button[data-clf-reftoggle]")) {
              clfState.showRef = !clfState.showRef;
              clfRender();
              return;
            }
            const img = e.target.closest('img[data-clf-openzoom="1"]');
            if (img && $("btn-clf-zoom")) $("btn-clf-zoom").click();
          });
          w.addEventListener("error", (e) => {
            if (!e.target || e.target.tagName !== "IMG") return;
            const stage = e.target.closest("[data-clf-fallback]");
            const pfx = (stage && stage.dataset.clfFallback) || (wid.indexOf("zoom") !== -1 ? "z" : "m");
            const cls = clfGetById(clfState.id);
            const sub = cls.subtypes[Math.max(0, Math.min(cls.subtypes.length - 1, clfState.subIdx))];
            w.innerHTML = clfRenderSvg(cls, sub, pfx);
          }, true);
        });''',
        1,
    )
    d.rep(
        '''        if ($("clf-zoom-subtypes")) {
          $("clf-zoom-subtypes").addEventListener("click", (e) => {
            const b = e.target.closest("button[data-subidx]");
            if (!b) return;
            clfState.subIdx = parseInt(b.dataset.subidx, 10) || 0;
            clfRender();
          });
        }''',
        '''        if ($("clf-zoom-subtypes")) {
          $("clf-zoom-subtypes").addEventListener("click", (e) => {
            const b = e.target.closest("button[data-subidx]");
            if (!b) return;
            clfState.subIdx = parseInt(b.dataset.subidx, 10) || 0;
            clfState.showRef = false;
            clfRender();
          });
        }''',
        1,
    )

    # Search palette label
    d.rep(
        'Clasificación de fracturas (Atlas SVG · 24 escalas AO/OTA)',
        'Clasificación de fracturas (Atlas Anatómico HD · 24 escalas AO/OTA)',
        1,
    )

    # Export v81 helpers to raPruebasAmbito
    d.rep(
        '''          get "clfRenderSvg"() { return clfRenderSvg; },
          get "clfSelect"() { return clfSelect; },
          get "clfState"() { return clfState; },''',
        '''          get "CLF_ANATOMY"() { return CLF_ANATOMY; },
          get "clfAtlasSrc"() { return clfAtlasSrc; },
          get "clfRender"() { return clfRender; },
          get "clfRenderNeurovasc"() { return clfRenderNeurovasc; },
          get "clfRenderSvg"() { return clfRenderSvg; },
          get "clfRenderVisual"() { return clfRenderVisual; },
          get "clfSelect"() { return clfSelect; },
          get "clfState"() { return clfState; },''',
        1,
    )

    # 2. apps/tyo/selftest.js
    s = Doc("apps/tyo/selftest.js")
    s.rep(
        '''          const dom86 = !!$("calc-clasif") && !!document.querySelector('#calc-subnav button[data-calc="clasif"]') && !!document.querySelector('#clf-svg-wrap svg') && isModuleOn("calc-clasif") === true;
          ok86 = safe86 && dom86;
          det86 = "nota limpia PDF " + safe86 + " · panel y SVG montados " + dom86;''',
        '''          const dom86 = !!$("calc-clasif") && !!document.querySelector('#calc-subnav button[data-calc="clasif"]') && !!(document.querySelector('#clf-svg-wrap img.clf-nb-img') || document.querySelector('#clf-svg-wrap svg')) && !!document.querySelector('#clf-neurovasc .clf-nv-wrap') && isModuleOn("calc-clasif") === true;
          ok86 = safe86 && dom86;
          det86 = "nota limpia PDF " + safe86 + " · panel, lámina HD y neurovascular montados " + dom86;''',
        1,
    )
    s.rep(
        '''          const prevId87 = clfState.id, prevSub87 = clfState.subIdx;
          const btnZ = $("btn-clf-zoom"), modZ = $("modal-clf-zoom"), btnCZ = $("btn-close-clf-zoom");
          if (btnZ && modZ && btnCZ) {
            btnZ.click();
            const opened87 = modZ.classList.contains("open");
            const zSvg = document.querySelector("#clf-zoom-svg-wrap svg");
            const hasZDefs = !!zSvg && /z-clf-bone/.test(zSvg.outerHTML) && !/m-clf-bone/.test(zSvg.outerHTML);
            const subBtns87 = document.querySelectorAll("#clf-zoom-subtypes button[data-subidx]");
            if (subBtns87.length > 1) subBtns87[1].click();
            const switched87 = clfState.subIdx === (subBtns87.length > 1 ? 1 : 0);
            btnCZ.click();
            const closed87 = !modZ.classList.contains("open");
            clfSelect(prevId87, prevSub87);
            ok87 = opened87 && !!zSvg && hasZDefs && switched87 && closed87;
            det87 = "abre " + opened87 + " · IDs SVG aislados " + hasZDefs + " · cambio subtipo " + switched87 + " · cierra " + closed87;''',
        '''          const prevId87 = clfState.id, prevSub87 = clfState.subIdx, prevView87 = clfState.view;
          const btnZ = $("btn-clf-zoom"), modZ = $("modal-clf-zoom"), btnCZ = $("btn-close-clf-zoom");
          if (btnZ && modZ && btnCZ) {
            clfState.view = "svg";
            clfRender();
            btnZ.click();
            const opened87 = modZ.classList.contains("open");
            const zSvg = document.querySelector("#clf-zoom-svg-wrap svg");
            const hasZDefs = !!zSvg && /z-clf-bone/.test(zSvg.outerHTML) && !/m-clf-bone/.test(zSvg.outerHTML);
            const subBtns87 = document.querySelectorAll("#clf-zoom-subtypes button[data-subidx]");
            if (subBtns87.length > 1) subBtns87[1].click();
            const switched87 = clfState.subIdx === (subBtns87.length > 1 ? 1 : 0);
            btnCZ.click();
            const closed87 = !modZ.classList.contains("open");
            clfState.view = prevView87;
            clfSelect(prevId87, prevSub87);
            ok87 = opened87 && !!zSvg && hasZDefs && switched87 && closed87;
            det87 = "abre " + opened87 + " · IDs SVG aislados " + hasZDefs + " · cambio subtipo " + switched87 + " · cierra " + closed87;''',
        1,
    )

    test_111 = r'''
        addTest("111. v81 Atlas Anatómico Neurovascular HD (Nano Banana 3: 24 escalas / 95 subtipos, vasos y nervios, 3 modos HD/Comparar/SVG)",
          (() => {
            const prevId = clfState.id, prevSub = clfState.subIdx, prevView = clfState.view, prevRef = clfState.showRef;
            try {
              const allMeta = FRACTURE_CLASSIFICATIONS.every((c) => {
                const a = CLF_ANATOMY[c.id];
                if (!a || !a.view || !a.bone || !a.lig || !a.vessels || !a.nerves || !a.pearl) return false;
                if (a.panels.length !== a.rows * a.cols || a.captions.length !== a.panels.length) return false;
                return c.subtypes.every((sub, i) => a.panels[i] === sub.svgKey && /^\.\/atlas\/[a-z0-9-]+\.webp$/.test(clfAtlasSrc(c, sub)));
              });
              clfState.view = "hd"; clfState.showRef = false;
              clfSelect("garden", 2);
              const hdImg = document.querySelector("#clf-svg-wrap img.clf-nb-img");
              const hdOk = !!hdImg && /atlas\/garden-3\.webp$/.test(hdImg.getAttribute("src") || "") && /circunfleja femoral medial/i.test($("clf-neurovasc").textContent) && /ciático/i.test($("clf-neurovasc").textContent);
              clfState.view = "grid"; clfRender();
              const gridCells = document.querySelectorAll("#clf-svg-wrap .clf-grid-cell");
              const gridImg = document.querySelector("#clf-svg-wrap img.clf-grid-img");
              const gridOk = !!gridImg && /atlas\/garden-full\.webp$/.test(gridImg.getAttribute("src") || "") && gridCells.length === 4;
              clfSelect("gustilo", 4); clfState.view = "hd"; clfState.showRef = true; clfRender();
              const refImg = document.querySelector("#clf-svg-wrap img.clf-nb-img");
              const refOk = !!refImg && /atlas\/gustilo-ref\.webp$/.test(refImg.getAttribute("src") || "");
              return allMeta && hdOk && gridOk && refOk;
            } finally {
              clfState.view = prevView; clfState.showRef = prevRef;
              clfSelect(prevId, prevSub);
            }
          })(), "24 escalas con láminas WebP HD, comparativa y referencias de vasos/nervios");'''

    anchor_110 = 'addTest("110. v80'
    i = s.txt.index(anchor_110)
    j = s.txt.index('          })(), "");', i) + len('          })(), "");')
    s.txt = s.txt[:j] + test_111 + s.txt[j:]

    # 3. apps/tyo/sw.js
    w = Doc("apps/tyo/sw.js")
    w.rep('const CACHE_NAME = "tyo-assist-v80";', 'const CACHE_NAME = "tyo-assist-v81";', 1)
    w.rep(
        '"../../fonts/commissioner.woff2"];',
        '"../../fonts/commissioner.woff2", ' + sw_atlas_assets + "];",
        1,
    )

    docs = [d, s, w]

    if not skip_shared:
        # 4. index.html (Hub SPECIALTIES card)
        h = Doc("index.html")
        i_hub = h.txt.index('appName: "TyO Assist",')
        j_hub = h.txt.index('\n        {\n          id:', i_hub)
        blk = h.txt[i_hub:j_hub]
        nb = (
            blk.replace('version: "v80"', 'version: "v81"', 1)
            .replace("esquemas SVG anatómicos", "atlas anatómico HD neurovascular", 1)
            .replace('"110 pruebas"', '"111 pruebas"', 1)
        )
        if nb == blk or "v81" not in nb or "111 pruebas" not in nb:
            sys.exit("[index.html] no se pudo actualizar la tarjeta de TyO Assist")
        h.txt = h.txt[:i_hub] + nb + h.txt[j_hub:]
        docs.append(h)

        # 5. CLAUDE.md
        cm = Doc("CLAUDE.md")
        cm.rep(
            "| tyo | TyO Assist | v80 | 110 |",
            "| tyo | TyO Assist | v81 | 111 |",
            1,
        )
        docs.append(cm)

    return docs


def syntax_check_js(docs: list[Doc]) -> None:
    """Extrae el <script> inline de apps/tyo/index.html y valida apps/tyo/selftest.js y sw.js con node --check."""
    by_rel = {doc.rel: doc.txt for doc in docs}
    html = by_rel["apps/tyo/index.html"]
    scripts = re.findall(r"<script(?:\s[^>]*)?>([\s\S]*?)</script>", html)
    inline_scripts = [sc for sc in scripts if sc.strip()]
    if not inline_scripts:
        sys.exit("[syntax-check] no se encontraron scripts inline en apps/tyo/index.html")

    with tempfile.TemporaryDirectory() as td:
        for idx, sc in enumerate(inline_scripts):
            fp = pathlib.Path(td) / f"tyo_inline_{idx}.js"
            fp.write_text(sc, encoding="utf-8")
            r = subprocess.run(["node", "--check", str(fp)], capture_output=True, text=True)
            if r.returncode != 0:
                sys.exit(f"[syntax-check] error JS en apps/tyo/index.html script #{idx}:\n{r.stderr}")

        for rel in ("apps/tyo/selftest.js", "apps/tyo/sw.js"):
            fp = pathlib.Path(td) / pathlib.Path(rel).name
            fp.write_text(by_rel[rel], encoding="utf-8")
            if rel.endswith("selftest.js"):
                # selftest.js usa `with (__raAmbito)` en modo no estricto a propósito
                r = subprocess.run(
                    ["node", "-e", "const fs=require('fs'); new Function(fs.readFileSync(process.argv[1],'utf8'));", str(fp)],
                    capture_output=True,
                    text=True,
                )
            else:
                r = subprocess.run(["node", "--check", str(fp)], capture_output=True, text=True)
            if r.returncode != 0:
                sys.exit(f"[syntax-check] error JS en {rel}:\n{r.stderr}")
    print("ok syntax-check (node): index.html inline JS, selftest.js, sw.js")


def main() -> int:
    ap = argparse.ArgumentParser(description="Parche TyO Assist v81 (Atlas Anatómico HD Nano Banana 3).")
    ap.add_argument("--dry-run", action="store_true", help="Valida todos los reemplazos y sintaxis JS en memoria sin escribir archivos.")
    ap.add_argument("--force", action="store_true", help="Permite aplicar aunque falten imágenes WebP (solo para pruebas locales).")
    ap.add_argument("--skip-shared", action="store_true", help="No modifica index.html ni CLAUDE.md.")
    args = ap.parse_args()

    spec = load_spec()
    missing = check_atlas_files(spec)

    if not args.dry_run and missing and not args.force:
        print(
            f"[BLOQUEADO] Faltan {len(missing)} láminas WebP en apps/tyo/atlas/ (ej.: {', '.join(missing[:6])}).\n"
            "Genera los 24 grids con Nano Banana 3 y ejecuta `python herramientas/tyo/build_atlas_nb3.py --crop --verify` antes de parchear.",
            file=sys.stderr,
        )
        return 1

    docs = patch_documents(spec, dry_run=args.dry_run, skip_shared=args.skip_shared)
    syntax_check_js(docs)

    if args.dry_run:
        print(
            f"DRY-RUN OK: {len(docs)} archivos verificados en memoria sin escribir cambios "
            f"(faltan {len(missing)} láminas WebP en apps/tyo/atlas/ para aplicar)."
        )
        return 0

    for doc in docs:
        doc.save()
    print("LISTO: TyO Assist v81 aplicado. Ejecuta autodiagnóstico (111 pruebas), e2e y auditoría 390 px antes del commit.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
