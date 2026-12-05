#!/usr/bin/env python3
"""Aplica Resident Assist Design System (core/ra-ds-1.0.css) al Hub y las 17 apps."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
BASE44_APPS = [
    "anest", "cx", "derma", "geri", "gyo", "mg", "mi",
    "oftalmo", "orl", "pedi", "psiq", "radio", "receta",
    "tyo", "uci", "urg"
]
DS_LINK_APP = '  <link rel="stylesheet" href="../../core/ra-ds-1.0.css" />\n'
DS_LINK_HUB = '  <link rel="stylesheet" href="./core/ra-ds-1.0.css" />\n'
DS_ASSETS = ['"../../core/ra-ds-1.0.css"', '"../../fonts/crimson-pro.woff2"', '"../../fonts/commissioner.woff2"']


def replace_once(text: str, old: str, new: str, label: str) -> str:
    n = text.count(old)
    if n != 1:
        raise AssertionError(f"[{label}] se esperaba 1 coincidencia, se encontraron {n}")
    return text.replace(old, new, 1)


def patch_app_html(app_id: str) -> None:
    p = ROOT / "apps" / app_id / "index.html"
    txt = p.read_text(encoding="utf-8")
    if "core/ra-ds-1.0.css" in txt:
        return
    if "</head>" in txt:
        txt = replace_once(txt, "</head>", DS_LINK_APP + "</head>", f"{app_id}-head")
    else:
        txt = replace_once(txt, "<body", DS_LINK_APP + "</head>\n<body", f"{app_id}-body-fallback")
    p.write_text(txt, encoding="utf-8", newline="")


def patch_app_sw(app_id: str) -> None:
    p = ROOT / "apps" / app_id / "sw.js"
    txt = p.read_text(encoding="utf-8")
    m = re.search(r"const\s+OPTIONAL_ASSETS\s*=\s*\[([^\]]*)\]", txt)
    if not m:
        raise AssertionError(f"[{app_id}-sw] no se encontró OPTIONAL_ASSETS")
    inner = m.group(1)
    to_add = [a for a in DS_ASSETS if a.strip('"') not in inner]
    if not to_add:
        return
    new_inner = inner.rstrip()
    if new_inner and not new_inner.endswith(","):
        new_inner += ", "
    elif new_inner:
        new_inner += " "
    new_inner += ", ".join(to_add)
    txt = txt[:m.start(1)] + new_inner + txt[m.end(1):]
    p.write_text(txt, encoding="utf-8", newline="")


def patch_hub() -> None:
    p = ROOT / "index.html"
    txt = p.read_text(encoding="utf-8")
    if "core/ra-ds-1.0.css" not in txt:
        txt = replace_once(txt, "  <style>", DS_LINK_HUB + "  <style>", "hub-head")
        p.write_text(txt, encoding="utf-8", newline="")

    sw_p = ROOT / "sw.js"
    sw = sw_p.read_text(encoding="utf-8")
    if "./core/ra-ds-1.0.css" not in sw:
        sw = replace_once(
            sw,
            '"./fonts/commissioner.woff2"]',
            '"./fonts/commissioner.woff2", "./core/ra-ds-1.0.css"]',
            "hub-sw"
        )
        sw_p.write_text(sw, encoding="utf-8", newline="")


def patch_ritmo() -> None:
    html_p = ROOT / "apps" / "ritmo" / "index.html"
    html = html_p.read_text(encoding="utf-8")
    if "core/ra-ds-1.0.css" not in html:
        html = replace_once(
            html,
            '<link rel="stylesheet" href="styles.css">',
            '<link rel="stylesheet" href="../../core/ra-ds-1.0.css">\n<link rel="stylesheet" href="styles.css">',
            "ritmo-link"
        )
    html = html.replace('content="#F9F8FD"', 'content="#f6f3ee"').replace('content="#100F18"', 'content="#0b0b0c"')
    if '<body>' in html:
        html = html.replace('<body>', '<body class="ra-ritmo">', 1)
    html_p.write_text(html, encoding="utf-8", newline="")

    css_p = ROOT / "apps" / "ritmo" / "styles.css"
    css = css_p.read_text(encoding="utf-8")
    old_vars = """:root {
  --bg: hsl(250, 45%, 98.5%);
  --card: hsl(0, 0%, 100%);
  --fg: hsl(244, 30%, 14%);
  --muted: hsl(248, 28%, 94%);
  --muted-fg: hsl(245, 14%, 48%);
  --border: hsl(248, 22%, 90%);
  --primary-h: 246;
  --primary-s: 81%;
  --primary-l: 69%;
  --primary: hsl(var(--primary-h), var(--primary-s), var(--primary-l));
  --primary-dark: hsl(246, 72%, 58%);
  --primary-fg: #FFFFFF;
  --accent: hsl(248, 65%, 95%);
  --accent-fg: hsl(246, 68%, 54%);
  --success: #3FBFA0;
  --destructive: hsl(6, 76%, 56%);
  --destructive-soft: hsla(6, 76%, 56%, 0.12);
  --shadow-surface: 0 1px 2px rgba(23, 20, 48, 0.03), 0 8px 24px -14px rgba(23, 20, 48, 0.09);
  --shadow-dock: 0 12px 36px -14px rgba(23, 20, 48, 0.30);
  --shadow-fab: 0 18px 34px -12px hsla(246, 81%, 62%, 0.72);
  --shadow-now: 0 22px 48px -22px hsla(246, 81%, 58%, 0.58);
  --font-display: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, system-ui, sans-serif;
  --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, system-ui, sans-serif;
  --ease: cubic-bezier(0.22, 1, 0.36, 1);
}

:root.dark {
  --bg: hsl(250, 26%, 7.5%);
  --card: hsl(250, 22%, 11.5%);
  --fg: hsl(248, 30%, 96%);
  --muted: hsl(250, 18%, 17.5%);
  --muted-fg: hsl(248, 12%, 62%);
  --border: hsl(250, 18%, 20%);
  --primary-l: 72%;
  --primary: hsl(var(--primary-h), 84%, var(--primary-l));
  --primary-dark: hsl(246, 76%, 62%);
  --accent: hsl(248, 28%, 19%);
  --accent-fg: hsl(246, 85%, 78%);
  --destructive: hsl(6, 80%, 64%);
  --destructive-soft: hsla(6, 80%, 64%, 0.16);
  --shadow-surface: 0 1px 2px rgba(0, 0, 0, 0.25), 0 10px 26px -14px rgba(0, 0, 0, 0.45);
  --shadow-dock: 0 16px 40px -12px rgba(0, 0, 0, 0.65);
  --shadow-fab: 0 18px 34px -12px hsla(246, 84%, 64%, 0.55);
  --shadow-now: 0 24px 48px -22px hsla(246, 84%, 56%, 0.48);
}"""

    new_vars = """:root {
  --bg: #f6f3ee;
  --card: #ffffff;
  --fg: #1b1814;
  --muted: #efeae2;
  --muted-fg: #6f685e;
  --border: rgba(40, 30, 15, 0.11);
  --primary-h: 39;
  --primary-s: 61%;
  --primary-l: 45%;
  --primary: #b7862c;
  --primary-dark: #9c7021;
  --primary-fg: #1a1408;
  --accent: rgba(183, 134, 44, 0.12);
  --accent-fg: #7f5c12;
  --success: #23946a;
  --destructive: #c83232;
  --destructive-soft: rgba(200, 50, 50, 0.10);
  --shadow-surface: 0 1px 2px rgba(60, 45, 20, 0.04), 0 10px 26px -14px rgba(60, 45, 20, 0.10);
  --shadow-dock: 0 12px 36px -14px rgba(40, 30, 15, 0.22);
  --shadow-fab: 0 16px 32px -10px rgba(183, 134, 44, 0.45);
  --shadow-now: 0 20px 44px -18px rgba(183, 134, 44, 0.34);
  --font-display: "Crimson Pro", Georgia, "Times New Roman", serif;
  --font-sans: "Commissioner", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, system-ui, sans-serif;
  --ease: cubic-bezier(0.22, 1, 0.36, 1);
}

:root.dark {
  --bg: #0b0b0c;
  --card: #141314;
  --fg: #f3f1ee;
  --muted: #1b1a1a;
  --muted-fg: #9a948c;
  --border: rgba(255, 255, 255, 0.08);
  --primary-l: 55%;
  --primary: #d6a540;
  --primary-dark: #e3b862;
  --accent: rgba(214, 165, 64, 0.13);
  --accent-fg: #d6a540;
  --destructive: #e5484d;
  --destructive-soft: rgba(229, 72, 77, 0.14);
  --shadow-surface: 0 1px 2px rgba(0, 0, 0, 0.28), 0 14px 32px -14px rgba(0, 0, 0, 0.48);
  --shadow-dock: 0 16px 40px -12px rgba(0, 0, 0, 0.72);
  --shadow-fab: 0 16px 32px -10px rgba(214, 165, 64, 0.42);
  --shadow-now: 0 22px 44px -18px rgba(214, 165, 64, 0.32);
}"""

    if old_vars in css:
        css = replace_once(css, old_vars, new_vars, "ritmo-vars")
    css = css.replace("hsla(246, 85%, 70%, 0.11)", "rgba(214, 165, 64, 0.11)")
    css = css.replace("hsla(166, 55%, 52%, 0.06)", "rgba(214, 165, 64, 0.06)")
    css = css.replace(
        "background: linear-gradient(135deg, var(--nc, var(--primary)) 0%, color-mix(in srgb, var(--nc, var(--primary)) 78%, #261B5E) 100%);",
        "background: linear-gradient(135deg, color-mix(in srgb, var(--nc, #9e7120) 76%, #1f1709) 0%, color-mix(in srgb, var(--nc, #755114) 64%, #110d06) 100%);"
    )
    css_p.write_text(css, encoding="utf-8", newline="")

    sw_p = ROOT / "apps" / "ritmo" / "sw.js"
    sw = sw_p.read_text(encoding="utf-8")
    if "../../core/ra-ds-1.0.css" not in sw:
        sw = replace_once(
            sw,
            "'icon-512.png'];",
            "'icon-512.png', '../../core/ra-ds-1.0.css', '../../fonts/crimson-pro.woff2', '../../fonts/commissioner.woff2'];",
            "ritmo-sw"
        )
        sw_p.write_text(sw, encoding="utf-8", newline="")


def main() -> None:
    patch_hub()
    for app_id in BASE44_APPS:
        patch_app_html(app_id)
        patch_app_sw(app_id)
    patch_ritmo()
    print(f"OK: Design System Base44 Editorial aplicado al Hub + {len(BASE44_APPS) + 1} apps.")


if __name__ == "__main__":
    main()
