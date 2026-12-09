# -*- coding: utf-8 -*-
"""Parche UCI Assist v1.10 — Saneamiento móvil 390 px en .tag-badge de #tab-notas."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def replace_once(text: str, old: str, new: str, label: str) -> str:
    cnt = text.count(old)
    if cnt != 1:
        raise RuntimeError(f"Expected 1 occurrence for {label}, found {cnt}")
    return text.replace(old, new, 1)


def main() -> None:
    sw_path = ROOT / "apps" / "uci" / "sw.js"
    raw_sw = sw_path.read_text(encoding="utf-8")
    nl_sw = "\r\n" if "\r\n" in raw_sw else "\n"
    sw = raw_sw.replace("\r\n", "\n")
    sw = replace_once(
        sw,
        "// sw.js — Service Worker Offline-First para UCI Assist v1.9 (Núcleo Resident Assist)",
        "// sw.js — Service Worker Offline-First para UCI Assist v1.10 (Núcleo Resident Assist)",
        "sw header",
    )
    sw = replace_once(sw, 'const CACHE_NAME = "uci-assist-v1.9";', 'const CACHE_NAME = "uci-assist-v1.10";', "sw cache name")
    sw_path.write_text(sw.replace("\n", nl_sw), encoding="utf-8")

    html_path = ROOT / "apps" / "uci" / "index.html"
    raw_html = html_path.read_text(encoding="utf-8")
    nl = "\r\n" if "\r\n" in raw_html else "\n"
    html = raw_html.replace("\r\n", "\n")

    html = replace_once(html, 'UCI Assist v1.9 · Tema "Base44" (Núcleo Resident Assist)', 'UCI Assist v1.10 · Tema "Base44" (Núcleo Resident Assist)', "css banner")
    html = replace_once(html, '<h1>UCI Assist <span class="spec-pill">UCI · v1.9</span></h1>', '<h1>UCI Assist <span class="spec-pill">UCI · v1.10</span></h1>', "header pill")
    html = replace_once(html, "<strong>UCI Assist v1.9</strong>", "<strong>UCI Assist v1.10</strong>", "footer version")
    html = replace_once(html, '<h3 id="cfg-title">Ajustes · UCI Assist v1.9</h3>', '<h3 id="cfg-title">Ajustes · UCI Assist v1.10</h3>', "settings title")
    html = replace_once(
        html,
        '<h4>Autodiagnóstico determinístico (95 pruebas)</h4>\n        <button type="button" class="btn btn-secondary btn-sm" id="btn-run-selftest"><svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (95)</button>',
        '<h4>Autodiagnóstico determinístico (96 pruebas)</h4>\n        <button type="button" class="btn btn-secondary btn-sm" id="btn-run-selftest"><svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (96)</button>',
        "selftest header and button",
    )
    html = replace_once(
        html,
        'const APP_META = { id: "uci-assist", name: "UCI Assist", specialty: "medicina_critica", version: "1.9", prefix: "ra_v1_" };',
        'const APP_META = { id: "uci-assist", name: "UCI Assist", specialty: "medicina_critica", version: "1.10", prefix: "ra_v1_" };',
        "APP_META version",
    )
    html = replace_once(
        html,
        "    .tag-badge { height: 28px; font-size: 12px; font-weight: 650; letter-spacing: 0.01em; text-transform: none; }",
        "    .tag-badge { min-height: 28px; height: auto; max-width: 100%; white-space: normal; line-height: 1.3; padding: 5px 11px; font-size: 12px; font-weight: 650; letter-spacing: 0.01em; text-transform: none; }",
        "css tag-badge wrap",
    )
    html = replace_once(
        html,
        r'''            return k === "ra_v1_uci_hc" && raIsOwn(k) === true && !raIsShared(k) && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;
          }]
        ];''',
        r'''            return k === "ra_v1_uci_hc" && raIsOwn(k) === true && !raIsShared(k) && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;
          }],
          ["v1.10 UI móvil 390 px: .tag-badge en #tab-notas permite ajuste de línea sin desbordar horizontalmente", () => {
            const el = document.querySelector("#tab-notas .tag-badge");
            if (!el) return false;
            const cs = getComputedStyle(el);
            return cs.whiteSpace === "normal" && cs.maxWidth === "100%";
          }]
        ];''',
        "append 96th test",
    )
    html_path.write_text(html.replace("\n", nl), encoding="utf-8")
    print("✓ UCI Assist v1.10 patched successfully.")


if __name__ == "__main__":
    main()
