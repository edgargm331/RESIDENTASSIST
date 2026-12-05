#!/usr/bin/env python3
"""Parche Hub v0.12: refinamiento editorial arquitectónico Base44 (Crimson Pro + Commissioner)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INDEX = ROOT / "index.html"
SW = ROOT / "sw.js"
E2E = ROOT / "pruebas" / "e2e_ra.cjs"
CLAUDE = ROOT / "CLAUDE.md"
README = ROOT / "README.md"


def replace_once(text: str, old: str, new: str, label: str) -> str:
    n = text.count(old)
    if n != 1:
        raise AssertionError(f"[{label}] se esperaba 1 coincidencia, se encontraron {n}")
    return text.replace(old, new, 1)


def main() -> None:
    html = INDEX.read_text(encoding="utf-8")

    # 1. Version bump & gutter/editorial CSS
    html = replace_once(
        html,
        "Resident Assist v0.11 · Base44 Editorial Fluido (residentassist.app)",
        "Resident Assist v0.12 · Monografía Editorial Base44 (residentassist.app)",
        "css-comment"
    )
    html = replace_once(
        html,
        "--gutter: max(16px, calc((100% - 940px) / 2));",
        "--gutter: max(18px, calc((100% - 1180px) / 2));",
        "gutter"
    )

    old_css_mid = """    /* Header */
    .app-header {
      position: sticky; top: 0; z-index: 50;
      background: var(--header-bg);
      -webkit-backdrop-filter: saturate(170%) blur(18px);
      backdrop-filter: saturate(170%) blur(18px);
      border-bottom: 1px solid var(--line);
      padding: calc(env(safe-area-inset-top) + 9px) var(--gutter) 9px;
    }
    .app-header-in { display: flex; align-items: center; justify-content: space-between; gap: 12px; }
    .brand { display: flex; align-items: center; gap: 11px; min-width: 0; }
    .brand-mark { width: 38px; height: 38px; border-radius: 11px; flex: none; box-shadow: 0 0 0 1px rgba(214,165,64,0.28), 0 6px 16px rgba(0,0,0,0.28); }
    .brand-copy { min-width: 0; }
    .domain-lbl { display: block; font-size: 11.5px; color: var(--muted); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; letter-spacing: 0.01em; }
    .app-header h1 { font-size: 20px; font-weight: 700; display: flex; align-items: center; gap: 8px; min-width: 0; line-height: 1.1; }
    .brand-name { font-family: var(--font-display); font-size: 22px; font-weight: 600; letter-spacing: -0.01em; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; min-width: 0; }
    .ver-pill { font-size: 10px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; padding: 2px 8px; border-radius: 999px; background: var(--gold-soft); border: 1px solid var(--gold-line); color: var(--gold-text); flex: none; white-space: nowrap; }
    .header-actions { display: flex; align-items: center; gap: 8px; flex: none; }
    @media (max-width: 420px) {
      .domain-lbl { font-size: 9px; letter-spacing: 0.055em; }
      .ver-pill { font-size: 9px; padding: 2px 6px; }
      .hbtn#btn-settings span { display: none; }
      .hbtn#btn-settings { padding: 0; width: 42px; }
      .hero-kicker { font-size: 9.5px; letter-spacing: 0.07em; }
    }
    .hbtn {
      display: inline-flex; align-items: center; justify-content: center; gap: 6px;
      height: 42px; padding: 0 14px; border-radius: 999px; border: 1px solid var(--line-2);
      background: var(--tint-1); color: var(--text); font-size: 13px; font-weight: 600;
      transition: transform 0.16s var(--ease), border-color 0.18s var(--ease), background-color 0.18s var(--ease);
    }
    .hbtn:hover { border-color: var(--gold-line); background: var(--tint-2); }
    .hbtn-round { width: 42px; padding: 0; }
    .hbtn:active { transform: scale(0.95); }

    /* Main & Compact Editorial Hero */
    main { position: relative; z-index: 1; padding-bottom: calc(40px + env(safe-area-inset-bottom)); }
    .hero { padding: 20px var(--gutter) 10px; }
    .hero-top { display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap; }
    .tag {
      display: inline-flex; align-items: center; gap: 6px; height: 26px; padding: 0 11px; border-radius: 999px;
      font-size: 11px; font-weight: 600; letter-spacing: 0.03em;
      background: var(--gold-soft); border: 1px solid var(--gold-line); color: var(--gold-text);
    }
    .hero h2 {
      font-family: var(--font-display); font-size: clamp(29px, 5.4vw, 44px); font-weight: 600;
      letter-spacing: -0.015em; line-height: 1.05; margin: 12px 0 8px; max-width: 22ch;
    }
    .hero p { font-size: 14px; color: var(--muted); max-width: 58ch; line-height: 1.48; }
    .meta-strip {
      display: flex; align-items: center; gap: 10px; flex-wrap: wrap;
      margin-top: 12px; font-size: 12.5px; color: var(--muted);
    }
    .meta-item { display: inline-flex; align-items: center; gap: 5px; }
    .meta-item b { color: var(--gold-text); font-weight: 700; font-variant-numeric: tabular-nums; }
    .meta-dot { width: 3px; height: 3px; border-radius: 50%; background: var(--line-2); }

    /* Search, Resume & Quick-Launch Strip */
    .search-wrap { position: relative; margin-top: 14px; max-width: 680px; }
    .search-box {
      display: flex; align-items: center; gap: 10px; height: 48px; padding: 0 12px 0 15px;
      border-radius: 15px; background: var(--card); border: 1px solid var(--line-2); box-shadow: var(--shadow);
      transition: border-color 0.2s var(--ease), box-shadow 0.2s var(--ease);
    }
    .search-box:focus-within { border-color: var(--gold-line); box-shadow: 0 0 0 3px var(--gold-soft), var(--shadow); }
    .search-box input { flex: 1; min-width: 0; border: none; background: transparent; outline: none; font-size: 14.5px; }
    .search-kbd { font-family: var(--mono); font-size: 11px; color: var(--muted); padding: 2px 7px; border-radius: 6px; border: 1px solid var(--line-2); background: var(--tint-1); }
    @media (max-width: 640px) { .search-kbd { display: none; } }
    .search-menu {
      position: absolute; left: 0; right: 0; top: calc(100% + 6px); z-index: 40;
      background: var(--card); border: 1px solid var(--line-2); border-radius: 15px; padding: 6px; box-shadow: var(--shadow);
      max-height: 52vh; overflow: auto; overscroll-behavior: contain;
    }
    .search-item {
      display: flex; align-items: center; justify-content: space-between; gap: 10px; width: 100%; min-height: 44px;
      padding: 9px 12px; border-radius: 10px; border: none; background: none; text-align: left; font-size: 14px;
      transition: background-color 0.14s var(--ease);
    }
    .search-item:hover { background: var(--tint-2); }
    .search-item small { color: var(--gold-text); font-weight: 700; font-size: 12px; white-space: nowrap; }

    .resume-bar {
      margin-top: 12px; display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap;
      padding: 11px 15px; border-radius: 16px; background: var(--card); border: 1px solid var(--gold-line);
      background-image: radial-gradient(90% 80% at 95% 50%, var(--gold-soft), transparent 65%);
      transition: border-color 0.2s var(--ease);
    }
    .resume-bar strong { font-size: 14px; }
    .resume-bar span { display: block; font-size: 12px; color: var(--muted); }

    .quick-wrap { margin-top: 14px; }
    .quick-lbl { font-size: 11px; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; color: var(--muted); margin-bottom: 7px; }
    .quick-strip { display: flex; gap: 8px; overflow-x: auto; padding-bottom: 4px; scrollbar-width: none; }
    .quick-strip::-webkit-scrollbar { display: none; }
    .quick-chip {
      flex: none; display: inline-flex; align-items: center; gap: 8px; min-height: 44px; padding: 6px 13px 6px 8px;
      border-radius: 999px; background: var(--card); border: 1px solid var(--line-2); font-size: 13px; font-weight: 600;
      transition: transform 0.16s var(--ease), border-color 0.18s var(--ease), background-color 0.18s var(--ease);
    }
    .quick-chip:hover { border-color: var(--gold-line); background: var(--card-2); transform: translateY(-1px); }
    .quick-chip:active { transform: scale(0.96); }
    .quick-chip img { width: 26px; height: 26px; border-radius: 50%; object-fit: cover; flex: none; border: 1px solid var(--line); }
    .quick-chip small { color: var(--gold-text); font-size: 11px; font-weight: 700; }

    /* Section & filters */
    .sec { padding: 14px var(--gutter); }
    .sec-head { display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap; margin-bottom: 12px; }
    .sec-head h3 { font-family: var(--font-display); font-size: 22px; font-weight: 600; letter-spacing: -0.01em; }
    .pills { display: flex; gap: 8px; overflow-x: auto; padding-bottom: 4px; scrollbar-width: none; }
    .pills::-webkit-scrollbar { display: none; }
    .pill {
      flex: none; min-height: 38px; padding: 0 14px; border-radius: 999px;
      border: 1px solid var(--line-2); background: var(--card); color: var(--text-2); font-size: 13px; font-weight: 600;
      transition: transform 0.16s var(--ease), background-color 0.18s var(--ease), border-color 0.18s var(--ease);
    }
    .pill:hover { border-color: var(--gold-line); }
    .pill:active { transform: scale(0.96); }
    .pill.active { background: linear-gradient(90deg, var(--gold-2), var(--gold)); border-color: transparent; color: var(--gold-ink); font-weight: 700; }

    /* Lighter, Fluid Specialty Cards */
    .spec-grid { display: grid; grid-template-columns: minmax(0,1fr); gap: 10px; }
    @media (min-width: 680px) { .spec-grid { grid-template-columns: repeat(2, minmax(0,1fr)); gap: 12px; } }
    @keyframes card-in { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: none; } }
    .spec-card {
      position: relative; display: flex; flex-direction: column; gap: 9px;
      padding: 15px 16px; border-radius: 18px; background: var(--card); border: 1px solid var(--line);
      transition: transform 0.2s var(--ease), border-color 0.2s var(--ease), box-shadow 0.22s var(--ease);
      animation: card-in 0.24s var(--ease) both;
    }
    .spec-card.is-live { border-color: var(--line-2); cursor: pointer; }
    .spec-card.is-live:hover { border-color: var(--gold-line); box-shadow: var(--shadow); transform: translateY(-2px); }
    .spec-card.is-live:active { transform: scale(0.99); }
    .spec-card.is-soon { opacity: 0.74; background: var(--bg-alt); --muted: #a8a29a; }
    body:not(.dark) .spec-card.is-soon { --muted: #453e34; --warn-ink: #603a00; }
    .sc-top { display: flex; align-items: flex-start; justify-content: space-between; gap: 10px; }
    .sc-brand { display: flex; align-items: center; gap: 11px; min-width: 0; }
    .sc-ico {
      width: 44px; height: 44px; border-radius: 12px; flex: none; overflow: hidden;
      background: var(--tint-2); border: 1px solid var(--line); display: grid; place-items: center; color: var(--gold-text);
    }
    .sc-ico img { width: 100%; height: 100%; object-fit: cover; display: block; }
    .sc-title { font-family: var(--font-display); font-size: 18.5px; font-weight: 600; letter-spacing: -0.01em; line-height: 1.15; }
    .sc-sub { font-size: 12px; color: var(--muted); margin-top: 2px; }
    .sc-desc {
      font-size: 13px; color: var(--text-2); line-height: 1.45;
      display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden;
    }
    .sc-tags { display: flex; flex-wrap: wrap; gap: 5px; }
    .mini-tag { font-size: 11px; font-weight: 600; padding: 2px 8px; border-radius: 999px; background: var(--tint-1); border: 1px solid var(--line); color: var(--muted); }
    .sc-foot { margin-top: auto; padding-top: 8px; border-top: 1px solid var(--line); display: flex; align-items: center; justify-content: space-between; gap: 10px; }
    .status-dot { display: inline-flex; align-items: center; gap: 6px; font-size: 12px; font-weight: 600; color: var(--ok-ink); }
    .status-dot::before { content: ""; width: 7px; height: 7px; border-radius: 50%; background: currentColor; }
    .card-open {
      display: inline-flex; align-items: center; gap: 5px; min-height: 34px; padding: 4px 12px; border-radius: 999px;
      background: var(--gold-soft); border: 1px solid var(--gold-line); color: var(--gold-text); font-size: 12.5px; font-weight: 700;
      transition: background-color 0.18s var(--ease), color 0.18s var(--ease), transform 0.18s var(--ease);
    }
    .card-open .ic { width: 14px; height: 14px; transition: transform 0.18s var(--ease); }
    .spec-card.is-live:hover .card-open { background: linear-gradient(90deg, var(--gold-2), var(--gold)); border-color: transparent; color: var(--gold-ink); }
    .spec-card.is-live:hover .card-open .ic { transform: translateX(2px); }
    .badge { display: inline-flex; align-items: center; gap: 5px; padding: 3px 9px; border-radius: 999px; font-size: 11.5px; font-weight: 600; white-space: nowrap; }
    .badge.ok { background: var(--ok-bg); color: var(--ok-ink); border: 1px solid var(--ok-line); }
    .badge.warn { background: var(--warn-bg); color: var(--warn-ink); border: 1px solid var(--warn-line); }
    .badge.muted { background: var(--tint-2); color: var(--muted); border: 1px solid var(--line); }

    .btn {
      display: inline-flex; align-items: center; justify-content: center; gap: 7px;
      min-height: 44px; padding: 9px 16px; border-radius: 13px; border: 1px solid transparent;
      background: var(--card-2); color: var(--text); font-size: 13.5px; font-weight: 650;
      transition: transform 0.16s var(--ease), border-color 0.18s var(--ease), opacity 0.18s var(--ease);
    }
    .btn:active { transform: scale(0.97); }
    .btn-primary { background: linear-gradient(90deg, var(--gold-2), var(--gold)); color: var(--gold-ink); box-shadow: 0 8px 18px rgba(214,165,64,0.2); font-weight: 700; }
    .btn-secondary { background: var(--tint-1); border-color: var(--line-2); color: var(--text); }
    .btn-danger { background: var(--danger-bg); border-color: var(--danger-line); color: var(--danger-ink); }
    .btn-sm { min-height: 38px; padding: 6px 13px; font-size: 13px; border-radius: 11px; }
    .pin-btn {
      width: 44px; height: 44px; margin: -6px -6px -6px 0; border-radius: 50%; border: 1px solid transparent;
      background: transparent; color: var(--muted); display: inline-flex; align-items: center; justify-content: center; flex: none;
      transition: transform 0.16s var(--ease), color 0.18s var(--ease), background-color 0.18s var(--ease), border-color 0.18s var(--ease);
    }
    .pin-btn:hover { background: var(--tint-2); border-color: var(--line); }
    .pin-btn:active { transform: scale(0.9); }
    .pin-btn.pinned { color: var(--gold-text); background: var(--gold-soft); border-color: var(--gold-line); }

    /* Shared Core Info Card */
    .core-card {
      padding: 18px; border-radius: 20px; background: var(--card); border: 1px solid var(--line);
      display: grid; grid-template-columns: minmax(0,1fr); gap: 14px;
    }
    @media (min-width: 720px) { .core-card { grid-template-columns: 1.35fr 1fr; align-items: center; padding: 20px; } }
    .core-card h3 { font-family: var(--font-display); font-size: 21px; font-weight: 600; letter-spacing: -0.01em; line-height: 1.15; }
    .core-list { list-style: none; margin: 10px 0 0; padding: 0; display: grid; gap: 6px; font-size: 13px; color: var(--text-2); }
    .core-list li { display: flex; align-items: center; gap: 8px; }
    .core-list .ic { width: 15px; height: 15px; color: var(--gold-text); }"""

    new_css_mid = """    /* Header Editorial */
    .app-header {
      position: sticky; top: 0; z-index: 50;
      background: var(--header-bg);
      -webkit-backdrop-filter: saturate(170%) blur(18px);
      backdrop-filter: saturate(170%) blur(18px);
      border-bottom: 1px solid var(--line);
      padding: calc(env(safe-area-inset-top) + 10px) var(--gutter) 10px;
    }
    .app-header-in { display: flex; align-items: center; justify-content: space-between; gap: 14px; }
    .brand { display: flex; align-items: center; gap: 11px; min-width: 0; }
    .brand-mark { width: 38px; height: 38px; border-radius: 11px; flex: none; box-shadow: 0 0 0 1px rgba(214,165,64,0.28), 0 6px 16px rgba(0,0,0,0.28); }
    .brand-copy { min-width: 0; }
    .domain-lbl { display: block; font-size: 10.5px; color: var(--muted); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; letter-spacing: 0.09em; text-transform: uppercase; font-family: var(--mono); }
    .app-header h1 { font-size: 20px; font-weight: 700; display: flex; align-items: center; gap: 8px; min-width: 0; line-height: 1.1; }
    .brand-name { font-family: var(--font-display); font-size: 22px; font-weight: 600; letter-spacing: -0.015em; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; min-width: 0; }
    .ver-pill { font-family: var(--mono); font-size: 10px; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; padding: 2px 8px; border-radius: 999px; background: var(--gold-soft); border: 1px solid var(--gold-line); color: var(--gold-text); flex: none; white-space: nowrap; }
    .header-nav { display: none; align-items: center; gap: 26px; font-size: 13px; font-weight: 600; color: var(--muted); }
    @media (min-width: 860px) { .header-nav { display: flex; } }
    .header-nav a, .header-nav button {
      position: relative; background: none; border: none; padding: 6px 0; color: var(--text-2);
      transition: color 0.18s var(--ease);
    }
    .header-nav a::after, .header-nav button::after {
      content: ""; position: absolute; left: 0; right: 0; bottom: 2px; height: 1px; background: var(--gold);
      transform: scaleX(0); transform-origin: left; transition: transform 0.22s var(--ease);
    }
    .header-nav a:hover, .header-nav button:hover { color: var(--gold-text); }
    .header-nav a:hover::after, .header-nav button:hover::after { transform: scaleX(1); }
    .header-actions { display: flex; align-items: center; gap: 8px; flex: none; }
    @media (max-width: 420px) {
      .domain-lbl { font-size: 9px; letter-spacing: 0.055em; }
      .ver-pill { font-size: 9px; padding: 2px 6px; }
      .hbtn#btn-settings span { display: none; }
      .hbtn#btn-settings { padding: 0; width: 42px; }
      .hero-kicker { font-size: 9.5px; letter-spacing: 0.07em; }
    }
    .hbtn {
      display: inline-flex; align-items: center; justify-content: center; gap: 6px;
      height: 40px; padding: 0 15px; border-radius: 999px; border: 1px solid var(--line-2);
      background: var(--tint-1); color: var(--text); font-size: 13px; font-weight: 600;
      transition: transform 0.16s var(--ease), border-color 0.18s var(--ease), background-color 0.18s var(--ease);
    }
    .hbtn:hover { border-color: var(--gold-line); background: var(--tint-2); }
    .hbtn-round { width: 40px; padding: 0; }
    .hbtn:active { transform: scale(0.95); }

    /* Main & Monograph Editorial Hero */
    main { position: relative; z-index: 1; padding-bottom: calc(32px + env(safe-area-inset-bottom)); }
    .hero { padding: 22px var(--gutter) 8px; }
    .hero-rail {
      display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap;
      padding-bottom: 14px; border-bottom: 1px solid var(--line);
    }
    .hero-kicker { font-family: var(--mono); font-size: 11px; letter-spacing: 0.11em; text-transform: uppercase; color: var(--gold-text); font-weight: 600; }
    .hero-index { font-family: var(--mono); font-size: 11px; letter-spacing: 0.08em; color: var(--muted); font-variant-numeric: tabular-nums; }
    .tag {
      display: inline-flex; align-items: center; gap: 6px; height: 26px; padding: 0 11px; border-radius: 999px;
      font-size: 11px; font-weight: 600; letter-spacing: 0.04em;
      background: var(--gold-soft); border: 1px solid var(--gold-line); color: var(--gold-text);
    }
    .hero-mast {
      position: relative; display: grid; grid-template-columns: minmax(0,1fr); gap: 18px;
      padding: 24px 0 26px; border-bottom: 1px solid var(--line);
    }
    @media (min-width: 860px) { .hero-mast { grid-template-columns: 1.45fr 0.55fr; align-items: end; padding: 34px 0 34px; } }
    .hero h2 {
      font-family: var(--font-display); font-size: clamp(36px, 5.8vw, 66px); font-weight: 600;
      letter-spacing: -0.025em; line-height: 0.98; margin: 0; max-width: 15ch; text-wrap: balance;
    }
    .hero-it { font-style: italic; font-weight: 500; }
    .hero-orbit {
      display: none; position: relative; min-height: 152px; align-items: center; justify-content: flex-end;
    }
    @media (min-width: 860px) { .hero-orbit { display: flex; } }
    .orbit-disc {
      position: relative; width: 152px; height: 152px; border-radius: 50%;
      border: 1px solid var(--gold-line);
      background: radial-gradient(circle at 38% 35%, var(--gold-soft), transparent 72%);
      display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; padding: 14px;
    }
    .orbit-disc::before {
      content: ""; position: absolute; inset: -14px; border-radius: 50%;
      border: 1px dashed var(--line-2); pointer-events: none;
    }
    .orbit-num { font-family: var(--font-display); font-size: 40px; font-weight: 600; line-height: 1; color: var(--gold-text); }
    .orbit-lbl { font-family: var(--mono); font-size: 9.5px; letter-spacing: 0.1em; text-transform: uppercase; color: var(--muted); margin-top: 6px; line-height: 1.35; }

    /* Architectural Split Band (C.S. hairline style) */
    .split-band {
      display: grid; grid-template-columns: minmax(0,1fr); border-bottom: 1px solid var(--line);
    }
    @media (min-width: 860px) { .split-band { grid-template-columns: 1fr 1.15fr; } }
    .band-cell { padding: 20px 0; min-width: 0; display: flex; flex-direction: column; gap: 14px; }
    @media (min-width: 860px) {
      .band-cell:first-child { padding: 24px 28px 24px 0; border-right: 1px solid var(--line); }
      .band-cell:last-child { padding: 24px 0 24px 28px; }
    }
    @media (max-width: 859.98px) {
      .band-cell:first-child { border-bottom: 1px solid var(--line); }
    }
    .hero-sub { font-size: 14.5px; color: var(--text-2); max-width: 48ch; line-height: 1.52; }
    .meta-strip {
      display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 12px;
      padding-top: 10px; border-top: 1px solid var(--line);
    }
    .meta-item { display: flex; flex-direction: column; gap: 2px; min-width: 0; }
    .meta-item b { font-family: var(--font-display); font-size: 26px; font-weight: 600; line-height: 1.05; color: var(--gold-text); font-variant-numeric: tabular-nums; }
    .meta-item span { font-size: 11.5px; color: var(--muted); line-height: 1.3; }

    /* Search, Resume & Quick-Launch Strip */
    .search-wrap { position: relative; }
    .search-box {
      display: flex; align-items: center; gap: 10px; height: 48px; padding: 0 12px 0 16px;
      border-radius: 999px; background: var(--card); border: 1px solid var(--line-2); box-shadow: var(--shadow);
      transition: border-color 0.2s var(--ease), box-shadow 0.2s var(--ease);
    }
    .search-box:focus-within { border-color: var(--gold-line); box-shadow: 0 0 0 3px var(--gold-soft), var(--shadow); }
    .search-box input { flex: 1; min-width: 0; border: none; background: transparent; outline: none; font-size: 14.5px; }
    .search-kbd { font-family: var(--mono); font-size: 11px; color: var(--muted); padding: 2px 7px; border-radius: 6px; border: 1px solid var(--line-2); background: var(--tint-1); }
    @media (max-width: 640px) { .search-kbd { display: none; } }
    .search-menu {
      position: absolute; left: 0; right: 0; top: calc(100% + 6px); z-index: 40;
      background: var(--card); border: 1px solid var(--line-2); border-radius: 16px; padding: 6px; box-shadow: var(--shadow);
      max-height: 52vh; overflow: auto; overscroll-behavior: contain;
    }
    .search-item {
      display: flex; align-items: center; justify-content: space-between; gap: 10px; width: 100%; min-height: 44px;
      padding: 9px 12px; border-radius: 11px; border: none; background: none; text-align: left; font-size: 14px;
      transition: background-color 0.14s var(--ease);
    }
    .search-item:hover { background: var(--tint-2); }
    .search-item small { color: var(--gold-text); font-weight: 700; font-size: 12px; white-space: nowrap; }

    .resume-bar {
      display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap;
      padding: 12px 16px; border-radius: 18px; background: var(--card); border: 1px solid var(--gold-line);
      background-image: radial-gradient(90% 80% at 95% 50%, var(--gold-soft), transparent 65%);
      transition: border-color 0.2s var(--ease);
    }
    .resume-bar strong { font-size: 13.5px; }
    .resume-bar span { display: block; font-size: 12px; color: var(--muted); }

    .quick-wrap { min-width: 0; }
    .quick-lbl { font-family: var(--mono); font-size: 10.5px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); margin-bottom: 8px; }
    .quick-strip { display: flex; gap: 8px; overflow-x: auto; padding-bottom: 4px; scrollbar-width: none; }
    @media (min-width: 760px) { .quick-strip { flex-wrap: wrap; overflow-x: visible; } }
    .quick-strip::-webkit-scrollbar { display: none; }
    .quick-chip {
      flex: none; display: inline-flex; align-items: center; gap: 8px; min-height: 42px; padding: 5px 13px 5px 7px;
      border-radius: 999px; background: var(--card); border: 1px solid var(--line-2); font-size: 13px; font-weight: 600;
      transition: transform 0.16s var(--ease), border-color 0.18s var(--ease), background-color 0.18s var(--ease);
    }
    .quick-chip:hover { border-color: var(--gold-line); background: var(--card-2); transform: translateY(-1px); }
    .quick-chip:active { transform: scale(0.96); }
    .quick-chip img { width: 26px; height: 26px; border-radius: 50%; object-fit: cover; flex: none; border: 1px solid var(--line); }
    .quick-chip small { font-family: var(--mono); color: var(--gold-text); font-size: 10.5px; font-weight: 700; }

    /* Section Headers & Filters */
    .sec { padding: 26px var(--gutter) 12px; }
    .sec-head { display: flex; align-items: flex-end; justify-content: space-between; gap: 16px; flex-wrap: wrap; margin-bottom: 18px; padding-bottom: 12px; border-bottom: 1px solid var(--line); }
    .sec-kicker { display: block; font-family: var(--mono); font-size: 11px; letter-spacing: 0.09em; text-transform: uppercase; color: var(--gold-text); margin-bottom: 4px; }
    .sec-head h3 { font-family: var(--font-display); font-size: clamp(26px, 3.8vw, 36px); font-weight: 600; letter-spacing: -0.015em; line-height: 1.05; }
    .pills { display: flex; flex-wrap: wrap; gap: 8px; max-width: 100%; }
    @media (max-width: 480px) { .pill { min-height: 34px; padding: 0 12px; font-size: 12.5px; } }
    .pill {
      flex: none; min-height: 36px; padding: 0 15px; border-radius: 999px;
      border: 1px solid var(--line-2); background: var(--card); color: var(--text-2); font-size: 13px; font-weight: 600;
      transition: transform 0.16s var(--ease), background-color 0.18s var(--ease), border-color 0.18s var(--ease);
    }
    .pill:hover { border-color: var(--gold-line); }
    .pill:active { transform: scale(0.96); }
    .pill.active { background: linear-gradient(90deg, var(--gold-2), var(--gold)); border-color: transparent; color: var(--gold-ink); font-weight: 700; }

    /* Editorial 3-Col Specialty Cards with Circular Action */
    .spec-grid { display: grid; grid-template-columns: minmax(0,1fr); gap: 12px; }
    @media (min-width: 680px) { .spec-grid { grid-template-columns: repeat(2, minmax(0,1fr)); gap: 14px; } }
    @media (min-width: 1040px) { .spec-grid { grid-template-columns: repeat(3, minmax(0,1fr)); gap: 16px; } }
    @keyframes card-in { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: none; } }
    .spec-card {
      position: relative; display: flex; flex-direction: column; gap: 10px;
      padding: 18px; border-radius: 24px; background: var(--card); border: 1px solid var(--line);
      transition: transform 0.2s var(--ease), border-color 0.2s var(--ease), box-shadow 0.22s var(--ease);
      animation: card-in 0.24s var(--ease) both;
    }
    .spec-card.is-live { border-color: var(--line-2); cursor: pointer; }
    .spec-card.is-live:hover { border-color: var(--gold-line); box-shadow: var(--shadow); transform: translateY(-2px); }
    .spec-card.is-live:active { transform: scale(0.99); }
    .spec-card.is-soon { opacity: 0.74; background: var(--bg-alt); --muted: #a8a29a; }
    body:not(.dark) .spec-card.is-soon { --muted: #453e34; --warn-ink: #603a00; }
    .sc-top { display: flex; align-items: center; justify-content: space-between; gap: 10px; }
    .sc-brand { display: flex; align-items: center; gap: 10px; min-width: 0; }
    .sc-num { font-family: var(--mono); font-size: 11px; color: var(--muted); font-variant-numeric: tabular-nums; flex: none; }
    .sc-ico {
      width: 40px; height: 40px; border-radius: 13px; flex: none; overflow: hidden;
      background: var(--tint-2); border: 1px solid var(--line); display: grid; place-items: center; color: var(--gold-text);
    }
    .sc-ico img { width: 100%; height: 100%; object-fit: cover; display: block; }
    .sc-sub { font-family: var(--mono); font-size: 10.5px; letter-spacing: 0.06em; text-transform: uppercase; color: var(--gold-text); }
    .sc-title { font-family: var(--font-display); font-size: 21px; font-weight: 600; letter-spacing: -0.015em; line-height: 1.12; margin-top: 2px; }
    .sc-desc {
      font-size: 13px; color: var(--text-2); line-height: 1.48;
      display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden;
    }
    .sc-tags { display: flex; flex-wrap: wrap; gap: 6px; }
    .mini-tag { font-size: 11px; font-weight: 600; padding: 3px 9px; border-radius: 999px; background: var(--tint-1); border: 1px solid var(--line); color: var(--muted); }
    .sc-foot { margin-top: auto; padding-top: 10px; border-top: 1px solid var(--line); display: flex; align-items: center; justify-content: space-between; gap: 10px; }
    .status-dot { display: inline-flex; align-items: center; gap: 6px; font-size: 11.5px; font-weight: 600; color: var(--ok-ink); }
    .status-dot::before { content: ""; width: 6px; height: 6px; border-radius: 50%; background: currentColor; }
    .card-open {
      display: inline-flex; align-items: center; justify-content: center; gap: 6px; min-height: 36px; min-width: 36px; padding: 0 12px; border-radius: 999px;
      background: var(--gold-soft); border: 1px solid var(--gold-line); color: var(--gold-text); font-size: 12px; font-weight: 700;
      transition: background-color 0.18s var(--ease), color 0.18s var(--ease), transform 0.18s var(--ease), padding 0.18s var(--ease);
    }
    .card-open .ic { width: 15px; height: 15px; transition: transform 0.18s var(--ease); }
    .spec-card.is-live:hover .card-open { background: linear-gradient(90deg, var(--gold-2), var(--gold)); border-color: transparent; color: var(--gold-ink); }
    .spec-card.is-live:hover .card-open .ic { transform: translateX(2px); }
    .empty-grid { grid-column: 1 / -1; padding: 28px 20px; text-align: center; border-radius: 22px; border: 1px dashed var(--line-2); color: var(--muted); font-size: 14px; }
    .badge { display: inline-flex; align-items: center; gap: 5px; padding: 3px 9px; border-radius: 999px; font-size: 11.5px; font-weight: 600; white-space: nowrap; }
    .badge.ok { background: var(--ok-bg); color: var(--ok-ink); border: 1px solid var(--ok-line); }
    .badge.warn { background: var(--warn-bg); color: var(--warn-ink); border: 1px solid var(--warn-line); }
    .badge.muted { background: var(--tint-2); color: var(--muted); border: 1px solid var(--line); }

    .btn {
      display: inline-flex; align-items: center; justify-content: center; gap: 7px;
      min-height: 44px; padding: 9px 16px; border-radius: 999px; border: 1px solid transparent;
      background: var(--card-2); color: var(--text); font-size: 13.5px; font-weight: 650;
      transition: transform 0.16s var(--ease), border-color 0.18s var(--ease), opacity 0.18s var(--ease);
    }
    .btn:active { transform: scale(0.97); }
    .btn-primary { background: linear-gradient(90deg, var(--gold-2), var(--gold)); color: var(--gold-ink); box-shadow: 0 8px 18px rgba(214,165,64,0.2); font-weight: 700; }
    .btn-secondary { background: var(--tint-1); border-color: var(--line-2); color: var(--text); }
    .btn-danger { background: var(--danger-bg); border-color: var(--danger-line); color: var(--danger-ink); }
    .btn-sm { min-height: 38px; padding: 6px 14px; font-size: 13px; border-radius: 999px; }
    .pin-btn {
      width: 38px; height: 38px; margin: -4px -4px -4px 0; border-radius: 50%; border: 1px solid transparent;
      background: transparent; color: var(--muted); display: inline-flex; align-items: center; justify-content: center; flex: none;
      transition: transform 0.16s var(--ease), color 0.18s var(--ease), background-color 0.18s var(--ease), border-color 0.18s var(--ease);
    }
    .pin-btn:hover { background: var(--tint-2); border-color: var(--line); }
    .pin-btn:active { transform: scale(0.9); }
    .pin-btn.pinned { color: var(--gold-text); background: var(--gold-soft); border-color: var(--gold-line); }

    /* Architectural Core Band (03) */
    .core-card {
      border-radius: 26px; background: var(--card); border: 1px solid var(--line-2); overflow: hidden;
      display: grid; grid-template-columns: minmax(0,1fr);
    }
    @media (min-width: 860px) { .core-card { grid-template-columns: 0.95fr 1.25fr; } }
    .core-lead { padding: 24px; display: flex; flex-direction: column; justify-content: space-between; gap: 16px; border-bottom: 1px solid var(--line); }
    @media (min-width: 860px) { .core-lead { padding: 28px; border-bottom: none; border-right: 1px solid var(--line); } }
    .core-card h3 { font-family: var(--font-display); font-size: clamp(24px, 3vw, 30px); font-weight: 600; letter-spacing: -0.015em; line-height: 1.08; margin-top: 6px; }
    .core-sub { font-size: 13.5px; color: var(--muted); line-height: 1.5; margin-top: 8px; }
    .core-grid { display: grid; grid-template-columns: minmax(0,1fr); }
    @media (min-width: 560px) { .core-grid { grid-template-columns: repeat(2, minmax(0,1fr)); } }
    .core-cell { padding: 20px 22px; border-bottom: 1px solid var(--line); display: flex; flex-direction: column; gap: 6px; }
    @media (min-width: 560px) {
      .core-cell:nth-child(odd) { border-right: 1px solid var(--line); }
      .core-cell:nth-last-child(-n+2) { border-bottom: none; }
    }
    @media (max-width: 559.98px) { .core-cell:last-child { border-bottom: none; } }
    .core-cell-num { font-family: var(--mono); font-size: 11px; color: var(--gold-text); font-weight: 700; letter-spacing: 0.06em; }
    .core-cell strong { font-size: 14px; font-weight: 700; color: var(--text); }
    .core-cell p { font-size: 12.5px; color: var(--muted); line-height: 1.45; }"""

    html = replace_once(html, old_css_mid, new_css_mid, "css-mid")

    old_footer_css = """    footer { padding: 8px var(--gutter) 32px; position: relative; z-index: 1; }
    .foot-card { border-radius: 18px; background: var(--card); border: 1px solid var(--line); padding: 14px 16px; text-align: center; font-size: 12px; color: var(--muted); line-height: 1.5; }"""

    new_footer_css = """    footer.site-foot {
      position: relative; z-index: 1; overflow: hidden; margin-top: 18px;
      border-top: 1px solid var(--line); background: var(--bg-alt);
      padding: 28px var(--gutter) calc(38px + env(safe-area-inset-bottom));
    }
    .foot-watermark {
      position: absolute; left: 50%; bottom: -18px; transform: translateX(-50%);
      font-family: var(--font-display); font-size: clamp(54px, 12vw, 148px); font-weight: 600;
      letter-spacing: -0.03em; line-height: 0.9; white-space: nowrap; color: var(--text);
      opacity: 0.045; pointer-events: none; user-select: none;
    }
    .foot-grid { position: relative; z-index: 1; display: grid; grid-template-columns: minmax(0,1fr); gap: 20px; align-items: center; }
    @media (min-width: 760px) { .foot-grid { grid-template-columns: 1.4fr 1fr auto; gap: 28px; } }
    .foot-brand { font-family: var(--font-display); font-size: 22px; font-weight: 600; color: var(--text); margin-bottom: 6px; }
    .foot-copy { font-size: 12px; color: var(--muted); line-height: 1.55; max-width: 56ch; }
    .foot-links { display: flex; flex-direction: column; gap: 6px; font-size: 13px; color: var(--text-2); }
    .foot-links a, .foot-links button { background: none; border: none; padding: 2px 0; text-align: left; color: inherit; }
    .foot-links a:hover, .foot-links button:hover { color: var(--gold-text); }
    .foot-seal { justify-self: start; color: var(--gold-text); }
    @media (min-width: 760px) { .foot-seal { justify-self: end; } }"""

    html = replace_once(html, old_footer_css, new_footer_css, "footer-css")

    # Adjust override block end ("Estilo Suave v0.10") so rounded specs don't clobber new header/cards/footer
    old_suave = """    .spec-card { border-radius: var(--r-card); padding: 18px; gap: 11px; background: linear-gradient(180deg, var(--card), var(--card) 60%, var(--card-2)); box-shadow: var(--soft-hi), var(--soft-sh); }
    .spec-card.is-live:hover { box-shadow: var(--soft-hi), var(--soft-sh); }
    .spec-card.is-soon { box-shadow: var(--soft-hi), var(--soft-in); }
    .sc-ico { border-radius: 16px; }
    .sc-title { font-size: 19px; }
    .sc-sub { font-size: 12.5px; }
    .mini-tag { text-transform: none; letter-spacing: 0; padding: 3px 10px; }
    .resume-bar, .foot-card, .rv-group { border-radius: var(--r-inner); box-shadow: var(--soft-hi), var(--soft-in); }"""

    new_suave = """    .spec-card { border-radius: var(--r-card); padding: 18px; gap: 10px; background: linear-gradient(180deg, var(--card), var(--card) 60%, var(--card-2)); box-shadow: var(--soft-hi), var(--soft-sh); }
    .spec-card.is-live:hover { box-shadow: var(--soft-hi), var(--soft-sh); }
    .spec-card.is-soon { box-shadow: var(--soft-hi), var(--soft-in); }
    .sc-ico { border-radius: 14px; }
    .mini-tag { text-transform: none; letter-spacing: 0; padding: 3px 10px; }
    .resume-bar, .rv-group { border-radius: var(--r-inner); box-shadow: var(--soft-hi), var(--soft-in); }"""

    html = replace_once(html, old_suave, new_suave, "suave-trim")
    html = replace_once(html, "footer { padding-bottom: calc(40px + env(safe-area-inset-bottom)); }", "", "suave-foot")

    # 2. HTML: Header, Hero Masthead, Specialties Section, Core Band, Editorial Footer
    old_body_top = """  <header class="app-header">
    <div class="app-header-in">
      <div class="brand">
        <img class="brand-mark" src="./icon.svg" alt="Resident Assist" />
        <div class="brand-copy">
          <span class="domain-lbl" id="header-sub">residentassist.app · Plataforma Clínica</span>
          <h1><span class="brand-name">Resident Assist</span> <span class="ver-pill">v0.11</span></h1>
        </div>
      </div>
      <div class="header-actions">
        <button type="button" class="hbtn" id="btn-install-pwa" style="display:none">Instalar</button>
        <button type="button" class="hbtn hbtn-round" id="btn-theme" aria-label="Cambiar tema"><svg class="ic"><use href="#i-sun"/></svg></button>
        <button type="button" class="hbtn" id="btn-settings"><svg class="ic gold"><use href="#i-settings"/></svg><span>Ajustes</span></button>
      </div>
    </div>
  </header>

  <main>
    <section class="hero">
      <div class="hero-top">
        <span class="tag"><svg class="ic" style="width:14px;height:14px"><use href="#i-shield"/></svg>100 % Offline · LFPDPPP · NOM-004 / NOM-007</span>
      </div>
      <h2>Tu copiloto clínico para cada <span class="gold-text">guardia y servicio</span></h2>
      <p>Escalas determinísticas, protocolos auditados, recetas Art. 29–30 RIS y notas NOM-004 sincronizadas en todo <strong>residentassist.app</strong>.</p>
      <div class="meta-strip">
        <span class="meta-item"><b id="stat-live">17</b> especialidades activas</span>
        <span class="meta-dot" aria-hidden="true"></span>
        <span class="meta-item"><b>60+</b> escalas determinísticas</span>
        <span class="meta-dot" aria-hidden="true"></span>
        <span class="meta-item">Perfil <b id="stat-med-ok">Local</b></span>
      </div>

      <div class="search-wrap">
        <div class="search-box">
          <svg class="ic" style="color:var(--muted)"><use href="#i-search"/></svg>
          <input type="text" id="global-search" placeholder="Buscar especialidad, escala o protocolo (ej. Alvarado, Bishop, NEWS2)..." autocomplete="off" />
          <span class="search-kbd" aria-hidden="true">/</span>
          <button type="button" id="btn-search-clear" class="hidden" style="background:none;border:none;color:var(--muted);padding:6px;min-width:36px;min-height:36px" aria-label="Limpiar"><svg class="ic"><use href="#i-x"/></svg></button>
        </div>
        <div id="search-menu" class="search-menu hidden"></div>
      </div>

      <div id="resume-bar" class="resume-bar hidden">
        <div>
          <strong id="resume-title">Continuar en tu último servicio</strong>
          <span id="resume-sub">Abre directo donde te quedaste</span>
        </div>
        <a id="resume-link" href="./" class="btn btn-primary btn-sm">Abrir ahora <svg class="ic" style="width:15px;height:15px"><use href="#i-arrow"/></svg></a>
      </div>

      <div class="quick-wrap" id="quick-wrap">
        <div class="quick-lbl" id="quick-lbl">Acceso rápido</div>
        <div class="quick-strip" id="quick-strip"></div>
      </div>
    </section>

    <section class="sec">
      <div class="sec-head">
        <h3>Especialidades y servicios</h3>
        <div class="pills" id="filter-pills" role="tablist">
          <button type="button" class="pill active" data-filter="all">Todas</button>
          <button type="button" class="pill" data-filter="live" id="pill-live">Activas (17)</button>
          <button type="button" class="pill" data-filter="troncal">Troncales Próximas</button>
          <button type="button" class="pill" data-filter="spec">Otras Especialidades</button>
        </div>
      </div>
      <div class="spec-grid" id="spec-grid"></div>
    </section>

    <section class="sec">
      <div class="core-card">
        <div>
          <span class="tag" style="margin-bottom:8px">NÚCLEO COMPARTIDO RESIDENT CORE</span>
          <h3>Configura una vez, úsalo en todas tus especialidades</h3>
          <ul class="core-list">
            <li><svg class="ic"><use href="#i-check"/></svg><span><strong>Perfil Médico (Art. 29 RIS):</strong> nombre, cédula y domicilio listos para todas tus recetas y notas.</span></li>
            <li><svg class="ic"><use href="#i-check"/></svg><span><strong>Puente IA único:</strong> un solo Cloudflare Worker con API Key oculta para todas las especialidades.</span></li>
            <li><svg class="ic"><use href="#i-check"/></svg><span><strong>Respaldo cifrado AES-GCM 256:</strong> exporta e importa tu configuración, historial y rol de guardias.</span></li>
            <li><svg class="ic"><use href="#i-check"/></svg><span><strong>Modo Offline real:</strong> sin internet en quirófano, urgencias o tococirugía todo lo clínico sigue funcionando.</span></li>
          </ul>
        </div>
        <div style="display:flex;flex-direction:column;gap:10px">
          <button type="button" class="btn btn-primary" id="btn-open-profile"><svg class="ic"><use href="#i-settings"/></svg>Configurar Perfil y Puente IA</button>
          <button type="button" class="btn btn-secondary" id="btn-open-backup"><svg class="ic gold"><use href="#i-shield"/></svg>Respaldo cifrado AES-GCM</button>
        </div>
      </div>
    </section>
  </main>

  <footer>
    <div class="foot-card">
      <strong>Resident Assist · residentassist.app</strong> (v0.11)<br/>
      Herramienta de apoyo clínico para residentes y médicos. No sustituye el juicio clínico ni los protocolos institucionales.<br/>
      Privacidad LFPDPPP: los datos de pacientes permanecen únicamente en tu dispositivo.
    </div>
  </footer>"""

    new_body_top = """  <header class="app-header">
    <div class="app-header-in">
      <div class="brand">
        <img class="brand-mark" src="./icon.svg" alt="Resident Assist" />
        <div class="brand-copy">
          <span class="domain-lbl" id="header-sub">residentassist.app · Guardias México</span>
          <h1><span class="brand-name">Resident Assist</span> <span class="ver-pill">v0.12</span></h1>
        </div>
      </div>
      <nav class="header-nav" aria-label="Secciones principales">
        <a href="#sec-especialidades">Especialidades</a>
        <a href="#sec-nucleo">Núcleo Core</a>
        <button type="button" id="nav-open-settings">Ajustes</button>
      </nav>
      <div class="header-actions">
        <button type="button" class="hbtn" id="btn-install-pwa" style="display:none">Instalar</button>
        <button type="button" class="hbtn hbtn-round" id="btn-theme" aria-label="Cambiar tema"><svg class="ic"><use href="#i-sun"/></svg></button>
        <button type="button" class="hbtn" id="btn-settings"><svg class="ic gold"><use href="#i-settings"/></svg><span>Ajustes</span></button>
      </div>
    </div>
  </header>

  <main>
    <section class="hero">
      <div class="hero-rail">
        <span class="hero-kicker">01 · Plataforma Clínica Offline · LFPDPPP · NOM-004</span>
        <span class="hero-index">MÉXICO · 17 MÓDULOS EN VIVO</span>
      </div>

      <div class="hero-mast">
        <div>
          <h2>Precisión clínica.<br/>Guardia <span class="gold-text hero-it">sin fricción.</span></h2>
        </div>
        <div class="hero-orbit" aria-hidden="true">
          <div class="orbit-disc">
            <span class="orbit-num">17</span>
            <span class="orbit-lbl">Especialidades<br/>100 % Local</span>
          </div>
        </div>
      </div>

      <div class="split-band">
        <div class="band-cell">
          <p class="hero-sub">Escalas determinísticas, protocolos auditados, recetas Art. 29–30 RIS y notas NOM-004 sincronizadas en todo <strong>residentassist.app</strong>.</p>
          <div class="meta-strip">
            <div class="meta-item"><b id="stat-live">17</b><span>Especialidades activas</span></div>
            <div class="meta-item"><b>60+</b><span>Escalas validadas</span></div>
            <div class="meta-item"><b id="stat-med-ok">Local</b><span>Perfil médico</span></div>
          </div>
          <div id="resume-bar" class="resume-bar hidden">
            <div>
              <strong id="resume-title">Continuar en tu último servicio</strong>
              <span id="resume-sub">Abre directo donde te quedaste</span>
            </div>
            <a id="resume-link" href="./" class="btn btn-primary btn-sm">Abrir <svg class="ic" style="width:15px;height:15px"><use href="#i-arrow"/></svg></a>
          </div>
        </div>

        <div class="band-cell">
          <div class="search-wrap">
            <div class="search-box">
              <svg class="ic" style="color:var(--muted)"><use href="#i-search"/></svg>
              <input type="text" id="global-search" placeholder="Buscar especialidad, escala o protocolo (ej. Alvarado, NEWS2)..." autocomplete="off" />
              <span class="search-kbd" aria-hidden="true">/</span>
              <button type="button" id="btn-search-clear" class="hidden" style="background:none;border:none;color:var(--muted);padding:6px;min-width:36px;min-height:36px" aria-label="Limpiar"><svg class="ic"><use href="#i-x"/></svg></button>
            </div>
            <div id="search-menu" class="search-menu hidden"></div>
          </div>

          <div class="quick-wrap" id="quick-wrap">
            <div class="quick-lbl" id="quick-lbl">Acceso rápido</div>
            <div class="quick-strip" id="quick-strip"></div>
          </div>
        </div>
      </div>
    </section>

    <section class="sec" id="sec-especialidades">
      <div class="sec-head">
        <div>
          <span class="sec-kicker">02 · Directorio clínico</span>
          <h3>Especialidades y servicios</h3>
        </div>
        <div class="pills" id="filter-pills" role="tablist">
          <button type="button" class="pill active" data-filter="all">Todas</button>
          <button type="button" class="pill" data-filter="live" id="pill-live">Activas (17)</button>
          <button type="button" class="pill" data-filter="pinned" id="pill-pinned">Fijadas</button>
          <button type="button" class="pill" data-filter="troncal">Troncales</button>
          <button type="button" class="pill" data-filter="spec">Especialidades</button>
        </div>
      </div>
      <div class="spec-grid" id="spec-grid"></div>
    </section>

    <section class="sec" id="sec-nucleo">
      <div class="core-card">
        <div class="core-lead">
          <div>
            <span class="sec-kicker">03 · Núcleo Compartido</span>
            <h3>Configura una vez, úsalo en todo tu turno</h3>
            <p class="core-sub">Perfil médico, puente IA privado y respaldo AES-GCM 256 compartidos en el mismo origen sin almacenar datos de pacientes en la nube.</p>
          </div>
          <div class="btn-row" style="margin-top:0">
            <button type="button" class="btn btn-primary" id="btn-open-profile"><svg class="ic"><use href="#i-settings"/></svg>Perfil y Puente IA</button>
            <button type="button" class="btn btn-secondary" id="btn-open-backup"><svg class="ic gold"><use href="#i-shield"/></svg>Respaldo AES-GCM</button>
          </div>
        </div>
        <div class="core-grid">
          <div class="core-cell">
            <span class="core-cell-num">01</span>
            <strong>Perfil Médico (Art. 29 RIS)</strong>
            <p>Nombre, cédula, especialidad y domicilio listos para cada receta y nota NOM-004.</p>
          </div>
          <div class="core-cell">
            <span class="core-cell-num">02</span>
            <strong>Puente IA único y privado</strong>
            <p>Un solo Cloudflare Worker para todas las especialidades con anonimización previa local.</p>
          </div>
          <div class="core-cell">
            <span class="core-cell-num">03</span>
            <strong>Respaldo cifrado AES-GCM</strong>
            <p>Exporta e importa ajustes, historial y rol de guardias en sobre cifrado con vista previa.</p>
          </div>
          <div class="core-cell">
            <span class="core-cell-num">04</span>
            <strong>Modo Offline verdadero</strong>
            <p>Sin señal en quirófano, urgencias o tococirugía todo el cálculo clínico sigue activo.</p>
          </div>
        </div>
      </div>
    </section>
  </main>

  <footer class="site-foot">
    <div class="foot-watermark" aria-hidden="true">Resident Assist</div>
    <div class="foot-grid">
      <div>
        <div class="foot-brand">Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.12</span></div>
        <p class="foot-copy">Herramienta de apoyo clínico determinístico para residentes y médicos en México. No sustituye el juicio clínico ni los protocolos institucionales. Privacidad LFPDPPP: los datos de pacientes permanecen únicamente en este dispositivo.</p>
      </div>
      <div class="foot-links">
        <a href="#sec-especialidades">Directorio de especialidades (17)</a>
        <a href="#sec-nucleo">Arquitectura y seguridad</a>
        <button type="button" id="foot-open-settings">Ajustes globales y respaldo</button>
      </div>
      <div class="foot-seal" aria-hidden="true">
        <svg width="88" height="88" viewBox="0 0 100 100" role="img">
          <defs><path id="sealPath" d="M50,50 m-37,0 a37,37 0 1,1 74,0 a37,37 0 1,1 -74,0"/></defs>
          <circle cx="50" cy="50" r="46" fill="none" stroke="currentColor" stroke-width="0.9" opacity="0.45"/>
          <circle cx="50" cy="50" r="26" fill="none" stroke="currentColor" stroke-width="0.9" opacity="0.45"/>
          <path d="M50 38v24M38 50h24" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
          <text font-size="8.2" font-family="Commissioner,sans-serif" font-weight="700" letter-spacing="2.2" fill="currentColor" opacity="0.88">
            <textPath href="#sealPath">OFFLINE · NOM-004 · MÉXICO · </textPath>
          </text>
        </svg>
      </div>
    </div>
  </footer>"""

    html = replace_once(html, old_body_top, new_body_top, "body-top-html")

    # 3. JS: pinned filter, clean numbered monograph card markup, header/footer settings links & Enter/Escape search
    old_render_grid = """      /* ---------- Render de tarjetas ---------- */
      let activeFilter = "all";
      function renderGrid() {
        const favs = new Set(getFavs());
        const list = SPECIALTIES.filter((s) => {
          if (activeFilter === "live") return s.status === "live";
          if (activeFilter === "troncal") return s.group === "troncal";
          if (activeFilter === "spec") return s.group === "spec";
          return true;
        }).sort((a, b) => {
          const fa = favs.has(a.id) ? 0 : 1, fb = favs.has(b.id) ? 0 : 1;
          if (fa !== fb) return fa - fb;
          if (a.status !== b.status) return a.status === "live" ? -1 : 1;
          return 0;
        });

        $("spec-grid").innerHTML = list.map((s) => {
          const live = s.status === "live";
          const pinned = favs.has(s.id);
          const icoHtml = s.icon
            ? '<img src="' + s.icon + '" alt="' + escapeHtml(s.appName) + '" />'
            : '<svg class="ic" style="width:22px;height:22px"><use href="#i-activity"/></svg>';
          const actionHtml = live
            ? '<a class="card-open" href="' + s.href + '" data-launch="' + s.id + '">Abrir ' + escapeHtml(s.appName) + '<svg class="ic"><use href="#i-arrow"/></svg></a>'
            : '<span class="badge muted"><svg class="ic" style="width:13px;height:13px"><use href="#i-clock"/></svg>' + escapeHtml(s.version) + '</span>';
          return '<article class="spec-card ' + (live ? "is-live" : "is-soon") + '">' +
            '<div class="sc-top">' +
              '<div class="sc-brand">' +
                '<div class="sc-ico">' + icoHtml + '</div>' +
                '<div><div class="sc-title">' + escapeHtml(s.name) + '</div><div class="sc-sub">' + escapeHtml(s.appName) + ' · ' + escapeHtml(s.version) + '</div></div>' +
              '</div>' +
              (live ? '<button type="button" class="pin-btn' + (pinned ? " pinned" : "") + '" data-pin="' + s.id + '" title="Fijar especialidad" aria-label="Fijar especialidad"><svg class="ic" style="width:16px;height:16px"><use href="#i-star"/></svg></button>' : '') +
            '</div>' +
            '<p class="sc-desc">' + escapeHtml(s.desc) + '</p>' +
            '<div class="sc-tags">' + s.tags.slice(0, 3).map((t) => '<span class="mini-tag">' + escapeHtml(t) + '</span>').join("") + '</div>' +
            '<div class="sc-foot">' +
              (live ? '<span class="status-dot">Activa · Offline</span>' : '<span class="badge warn">En roadmap</span>') +
              actionHtml +
            '</div>' +
          '</article>';
        }).join("");
        renderQuickStrip();
      }"""

    new_render_grid = """      /* ---------- Render de tarjetas ---------- */
      let activeFilter = "all";
      function renderGrid() {
        const favs = new Set(getFavs());
        if ($("pill-pinned")) $("pill-pinned").textContent = favs.size ? "Fijadas (" + favs.size + ")" : "Fijadas";
        const list = SPECIALTIES.filter((s) => {
          if (activeFilter === "live") return s.status === "live";
          if (activeFilter === "pinned") return favs.has(s.id);
          if (activeFilter === "troncal") return s.group === "troncal";
          if (activeFilter === "spec") return s.group === "spec";
          return true;
        }).sort((a, b) => {
          const fa = favs.has(a.id) ? 0 : 1, fb = favs.has(b.id) ? 0 : 1;
          if (fa !== fb) return fa - fb;
          if (a.status !== b.status) return a.status === "live" ? -1 : 1;
          return 0;
        });

        $("spec-grid").innerHTML = list.length ? list.map((s, idx) => {
          const live = s.status === "live";
          const pinned = favs.has(s.id);
          const num = String(idx + 1).padStart(2, "0");
          const icoHtml = s.icon
            ? '<img src="' + s.icon + '" alt="' + escapeHtml(s.appName) + '" />'
            : '<svg class="ic" style="width:20px;height:20px"><use href="#i-activity"/></svg>';
          const actionHtml = live
            ? '<a class="card-open" href="' + s.href + '" data-launch="' + s.id + '" aria-label="Abrir ' + escapeHtml(s.appName) + '"><span>Abrir</span><svg class="ic"><use href="#i-arrow"/></svg></a>'
            : '<span class="badge muted"><svg class="ic" style="width:13px;height:13px"><use href="#i-clock"/></svg>' + escapeHtml(s.version) + '</span>';
          return '<article class="spec-card ' + (live ? "is-live" : "is-soon") + '">' +
            '<div class="sc-top">' +
              '<div class="sc-brand">' +
                '<span class="sc-num">' + num + '</span>' +
                '<div class="sc-ico">' + icoHtml + '</div>' +
                '<div style="min-width:0"><div class="sc-sub">' + escapeHtml(s.appName) + ' · ' + escapeHtml(s.version) + '</div><div class="sc-title">' + escapeHtml(s.name) + '</div></div>' +
              '</div>' +
              (live ? '<button type="button" class="pin-btn' + (pinned ? " pinned" : "") + '" data-pin="' + s.id + '" title="Fijar especialidad" aria-label="Fijar especialidad"><svg class="ic" style="width:16px;height:16px"><use href="#i-star"/></svg></button>' : '') +
            '</div>' +
            '<p class="sc-desc">' + escapeHtml(s.desc) + '</p>' +
            '<div class="sc-tags">' + s.tags.slice(0, 2).map((t) => '<span class="mini-tag">' + escapeHtml(t) + '</span>').join("") + '</div>' +
            '<div class="sc-foot">' +
              (live ? '<span class="status-dot">Activa · Offline</span>' : '<span class="badge warn">En roadmap</span>') +
              actionHtml +
            '</div>' +
          '</article>';
        }).join("") : '<div class="empty-grid">Todavía no fijas especialidades. Toca la estrella ★ en cualquier tarjeta para anclarla aquí.</div>';
        renderQuickStrip();
      }"""

    html = replace_once(html, old_render_grid, new_render_grid, "render-grid")

    # Search Enter / Escape & header/footer Ajustes listeners
    html = replace_once(
        html,
        """      $("btn-search-clear").addEventListener("click", () => {
        $("global-search").value = ""; $("search-menu").classList.add("hidden"); $("btn-search-clear").classList.add("hidden");
      });""",
        """      $("btn-search-clear").addEventListener("click", () => {
        $("global-search").value = ""; $("search-menu").classList.add("hidden"); $("btn-search-clear").classList.add("hidden");
      });
      $("global-search").addEventListener("keydown", (e) => {
        if (e.key === "Escape") { $("btn-search-clear").click(); $("global-search").blur(); }
        else if (e.key === "Enter") {
          const first = $("search-menu").querySelector("a[data-launch]");
          if (first) { e.preventDefault(); rememberLaunch(first.dataset.launch); location.href = first.getAttribute("href"); }
        }
      });""",
        "search-kbd"
    )
    html = replace_once(
        html,
        """      $("btn-settings").addEventListener("click", () => openSettings(false));""",
        """      $("btn-settings").addEventListener("click", () => openSettings(false));
      if ($("nav-open-settings")) $("nav-open-settings").addEventListener("click", () => openSettings(false));
      if ($("foot-open-settings")) $("foot-open-settings").addEventListener("click", () => openSettings(false));""",
        "settings-links"
    )

    INDEX.write_text(html, encoding="utf-8", newline="")

    # 4. sw.js, e2e_ra.cjs, CLAUDE.md, README.md -> v0.12
    sw = SW.read_text(encoding="utf-8")
    sw = replace_once(sw, 'const CACHE_NAME = "resident-assist-hub-v0.11";', 'const CACHE_NAME = "resident-assist-hub-v0.12";', "sw-hub")
    SW.write_text(sw, encoding="utf-8", newline="")

    e2e = E2E.read_text(encoding="utf-8")
    e2e = replace_once(e2e, "// Resident Assist v0.11:", "// Resident Assist v0.12:", "e2e-hdr")
    e2e = replace_once(e2e, "ok('Hub v0.11 con 17 activas', info.live === '17' && /v0.11/.test(info.ver)", "ok('Hub v0.12 con 17 activas', info.live === '17' && /v0.12/.test(info.ver)", "e2e-ver")
    e2e = replace_once(e2e, "'resident-assist-hub-v0.11'", "'resident-assist-hub-v0.12'", "e2e-cache")
    E2E.write_text(e2e, encoding="utf-8", newline="")

    cl = CLAUDE.read_text(encoding="utf-8")
    cl = replace_once(cl, "- **Hub v0.11 (raíz):**", "- **Hub v0.12 (raíz):**", "claude-hub")
    CLAUDE.write_text(cl, encoding="utf-8", newline="")

    rm = README.read_text(encoding="utf-8")
    rm = replace_once(rm, "# Resident Assist (`residentassist.app`) — v0.11", "# Resident Assist (`residentassist.app`) — v0.12", "readme-hub")
    README.write_text(rm, encoding="utf-8", newline="")

    print("OK: Hub actualizado a v0.12 (Monografía Editorial Base44).")


if __name__ == "__main__":
    main()
