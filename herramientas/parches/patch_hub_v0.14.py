#!/usr/bin/env python3
"""Parche Hub v0.14: Vara de Esculapio en sello del pie, actualización de versión y caché."""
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
    s = rep(
        s,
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
        """    @media (max-width: 480px) {
      .brand { gap: 7px; }
      .brand-mark { width: 30px; height: 30px; border-radius: 8px; }
      .brand-name { font-size: 15.5px; }
      .domain-lbl { font-size: 8.5px; letter-spacing: 0.04em; }
      .ver-pill { font-size: 8.5px; padding: 2px 5px; }
      .app-header h1 { gap: 5px; }
      .header-actions { gap: 4px; }
      .hbtn { height: 34px; }
      .hbtn-round { width: 34px; }
      .hbtn#btn-settings span { display: none; }
      .hbtn#btn-settings { padding: 0; width: 34px; }
      .hbtn#btn-cie10 { padding: 0 8px; font-size: 11px; gap: 4px; }
      .hero-kicker { font-size: 9.5px; letter-spacing: 0.07em; }
    }""",
    )
    s = rep(s, '<span class="ver-pill">v0.13</span>', '<span class="ver-pill">v0.14</span>')
    s = rep(
        s,
        'Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.13</span>',
        'Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.14</span>',
    )
    s = rep(
        s,
        '<path d="M50 38v24M38 50h24" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
        '<path d="M50 35v30" stroke="currentColor" stroke-width="2.1" stroke-linecap="round"/>'
        '<path d="M44 59c3 0 11-3 11-7s-10-4-10-8 10-4 10-8c0-2-2-3-5-3" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
    )
    INDEX.write_text(s, encoding="utf-8", newline="\n")
    print("OK: index.html actualizado a v0.14 (Vara de Esculapio en sello)")


def patch_sw():
    s = SW.read_text(encoding="utf-8")
    s = rep(s, 'const CACHE_NAME = "resident-assist-hub-v0.13";', 'const CACHE_NAME = "resident-assist-hub-v0.14";')
    SW.write_text(s, encoding="utf-8", newline="\n")
    print("OK: sw.js actualizado a resident-assist-hub-v0.14")


if __name__ == "__main__":
    patch_index()
    patch_sw()
