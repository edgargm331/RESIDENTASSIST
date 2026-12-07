"""Ayudante comun para el alta rapida de ficha (estilo MG v1.6.9) en apps Plantilla A."""
from pathlib import Path
from _rx_pv import rd, wr, rep, eol, ROOT

FICHA_CSS = """    /* Alta rapida de paciente (estilo MG v1.6.9) */
    .ficha-chips { display: flex; gap: 8px; overflow-x: auto; padding: 2px 0 4px; scrollbar-width: none; }
    .ficha-chips::-webkit-scrollbar { display: none; }
    .ficha-chips .ficha-row { width: auto; flex: none; margin-top: 0; padding: 8px 12px; max-width: 220px; }
    .ficha-chips .ficha-row strong { flex: none; max-width: 130px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .ficha-chips .ficha-row span { min-width: 0; max-width: 80px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .ficha-chip-new { flex: none; min-height: 40px; padding: 0 14px; border-radius: 13px; border: 1px dashed var(--gold-line); background: transparent; color: var(--gold-text); font-weight: 700; display: inline-flex; align-items: center; gap: 6px; }
    .ficha-seg { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; }
    .ficha-seg-btn { min-height: 44px; border-radius: 12px; border: 1px solid var(--line); background: var(--inset); color: var(--text-2); font-weight: 700; font-size: 14px; }
    .ficha-seg-btn.is-active { background: var(--gold-soft); border-color: var(--gold-line); color: var(--gold-text); }
    .ficha-sexo-sel { position: absolute; width: 1px; height: 1px; opacity: 0; pointer-events: none; }
    .ficha-alg { display: flex; gap: 8px; align-items: stretch; }
    .ficha-alg input { flex: 1; min-width: 0; }
    .ficha-alg .btn { flex: none; }
    .ficha-mas { margin-top: 12px; border: 1px solid var(--line); border-radius: 13px; background: var(--inset); }
    .ficha-mas > summary { display: flex; align-items: center; justify-content: space-between; gap: 8px; min-height: 44px; padding: 10px 12px; font-size: 13.5px; font-weight: 700; color: var(--text-2); cursor: pointer; list-style: none; }
    .ficha-mas > summary::-webkit-details-marker { display: none; }
    .ficha-mas[open] > summary .ic { transform: rotate(180deg); }
    .ficha-mas-body { padding: 0 12px 12px; }
    .ficha-foot { position: sticky; bottom: calc(-24px - env(safe-area-inset-bottom)); z-index: 2; display: grid; grid-template-columns: minmax(0,1.35fr) minmax(0,1fr); gap: 8px; margin: 14px -18px 0; padding: 10px 18px calc(10px + env(safe-area-inset-bottom)); background: var(--modal-bg); border-top: 1px solid var(--line); }
    .ficha-foot .btn { width: 100%; justify-content: center; padding-left: 8px; padding-right: 8px; white-space: nowrap; }
    .ficha-mas-n { font-weight: 600; font-size: 12px; color: var(--muted); margin-left: auto; }
    .ficha-mas-n.has { color: var(--gold-text); }"""


def bump_app_version(app_id, name, cache_prefix, old_v, new_v, old_tests, new_tests):
    html_path = Path(ROOT) / "apps" / app_id / "index.html"
    sw_path = Path(ROOT) / "apps" / app_id / "sw.js"

    h_raw = rd(html_path)
    h = h_raw.replace("\r\n", "\n")
    h = rep(h, f"{name} v{old_v}", f"{name} v{new_v}", h.count(f"{name} v{old_v}"))
    pill_pre = name.replace(" Assist", "").upper()
    if f"{pill_pre} · v{old_v}" in h:
        h = rep(h, f"{pill_pre} · v{old_v}", f"{pill_pre} · v{new_v}", 1)
    h = rep(h, f'version: "{old_v}", prefix: "ra_v1_"', f'version: "{new_v}", prefix: "ra_v1_"', 1)
    h = rep(h, f"Autodiagnóstico determinístico ({old_tests} pruebas)", f"Autodiagnóstico determinístico ({new_tests} pruebas)", 1)
    h = rep(h, f"Ejecutar pruebas ({old_tests})", f"Ejecutar pruebas ({new_tests})", 1)

    sw_raw = rd(sw_path)
    sw = sw_raw.replace("\r\n", "\n")
    sw = rep(sw, f"{name} v{old_v}", f"{name} v{new_v}", sw.count(f"{name} v{old_v}"))
    sw = rep(sw, f'const CACHE_NAME = "{cache_prefix}-v{old_v}";', f'const CACHE_NAME = "{cache_prefix}-v{new_v}";', 1)
    return html_path, h_raw, h, sw_path, sw_raw, sw
