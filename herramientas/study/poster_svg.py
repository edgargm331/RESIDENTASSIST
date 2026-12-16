"""Genera pósteres SVG ligeros (<3 KB) con <title> para nuevas videoclases de TyO R1."""
from __future__ import annotations

import html
import pathlib
import textwrap

GALERIA = pathlib.Path(__file__).resolve().parents[2] / "apps" / "study" / "galeria"


def write_poster(
    slug: str,
    titulo: str,
    bloque: int,
    numero: int,
    subtitulo: str,
    anio: str = "R1",
    esp_label: str = "TYO",
) -> pathlib.Path:
    lines = textwrap.wrap(titulo, width=28)[:3]
    sub_lines = textwrap.wrap(subtitulo, width=50)[:2]
    y0 = 225 - (len(lines) - 1) * 26
    t_svg = "\n".join(
        f'  <text x="64" y="{y0 + i * 54}" font-family="Georgia,serif" font-size="42" font-weight="700" fill="#fffff4">{html.escape(line)}</text>'
        for i, line in enumerate(lines)
    )
    sy0 = y0 + len(lines) * 54 + 18
    s_svg = "\n".join(
        f'  <text x="64" y="{sy0 + i * 28}" font-family="Arial,sans-serif" font-size="20" fill="#b8d5df">{html.escape(line)}</text>'
        for i, line in enumerate(sub_lines)
    )
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 540" role="img">
  <title>{html.escape(titulo)}</title>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0a1b24"/>
      <stop offset="100%" stop-color="#133340"/>
    </linearGradient>
  </defs>
  <rect width="840" height="540" fill="url(#bg)"/>
  <rect x="34" y="34" width="772" height="472" rx="22" fill="none" stroke="#2a5564" stroke-width="2"/>
  <rect x="64" y="80" width="236" height="36" rx="18" fill="#17444b" stroke="#6cd0b2" stroke-width="1.5"/>
  <text x="182" y="104" text-anchor="middle" font-family="Arial,sans-serif" font-size="16" font-weight="700" letter-spacing="1.6" fill="#82dac3">{html.escape(esp_label)} · {html.escape(anio)} · BLOQUE {bloque} · {numero}/5</text>
{t_svg}
{s_svg}
  <line x1="64" y1="448" x2="776" y2="448" stroke="#2c5360" stroke-width="2"/>
  <text x="64" y="482" font-family="Arial,sans-serif" font-size="16" font-weight="700" letter-spacing="1.5" fill="#f5ce87">RESIDENT STUDY · VIDEOCLASE ILUSTRADA</text>
  <circle cx="748" cy="476" r="18" fill="#f2c372"/>
  <polygon points="743,467 743,485 758,476" fill="#0a1b24"/>
</svg>
"""
    dst = GALERIA / f"{slug}.svg"
    dst.write_text(svg, encoding="utf-8")
    return dst
