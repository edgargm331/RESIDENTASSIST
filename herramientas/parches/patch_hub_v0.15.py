#!/usr/bin/env python3
"""Parche Hub v0.15: integra tarjeta de Resident Study v0.1 (18 módulos en vivo)."""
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

    s = rep(s, '<span class="ver-pill">v0.14</span>', '<span class="ver-pill">v0.15</span>')
    s = rep(
        s,
        'Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.14</span>',
        'Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.15</span>',
    )
    s = rep(s, '<span class="hero-index">MÉXICO · 17 MÓDULOS EN VIVO</span>', '<span class="hero-index">MÉXICO · 18 MÓDULOS EN VIVO</span>')
    s = rep(s, '<span class="orbit-num">17</span>', '<span class="orbit-num">18</span>')
    s = rep(s, '<b id="stat-live">17</b>', '<b id="stat-live">18</b>')
    s = rep(s, '<button type="button" class="pill" data-filter="live" id="pill-live">Activas (17)</button>', '<button type="button" class="pill" data-filter="live" id="pill-live">Activas (18)</button>')
    s = rep(s, '<a href="#sec-especialidades">Directorio de especialidades (17)</a>', '<a href="#sec-especialidades">Directorio de especialidades (18)</a>')

    s = rep(
        s,
        """          desc: "Guardia de Dermatología: SCORTEN en SJS/NET, DRESS, urticaria, escabiosis, acné, regla de la palma y unidades de la punta del dedo (FTU), PASI y potencia de corticoides.",
          tags: ["SCORTEN · SJS/NET", "FTU · PASI", "Escabiosis · Urticaria", "77 pruebas"],
          keywords: ["dermatologia", "derma", "piel", "scorten", "urticaria", "escabiosis", "acne", "corticoide", "ftu", "pasi", "psoriasis", "sjs", "dress"]
        }
      ];""",
        """          desc: "Guardia de Dermatología: SCORTEN en SJS/NET, DRESS, urticaria, escabiosis, acné, regla de la palma y unidades de la punta del dedo (FTU), PASI y potencia de corticoides.",
          tags: ["SCORTEN · SJS/NET", "FTU · PASI", "Escabiosis · Urticaria", "77 pruebas"],
          keywords: ["dermatologia", "derma", "piel", "scorten", "urticaria", "escabiosis", "acne", "corticoide", "ftu", "pasi", "psoriasis", "sjs", "dress"]
        },
        {
          id: "study",
          name: "Estudio y Certificación",
          appName: "Resident Study",
          version: "v0.1",
          status: "live",
          group: "spec",
          href: "./apps/study/",
          icon: "./apps/study/icon.svg",
          desc: "Motor de estudio offline para residentes (R1–R4) y especialistas: resúmenes con guías citadas, tarjetas SM-2 con repaso espaciado, cuestionarios y casos interactivos. Piloto TyO (10 temas en borrador).",
          tags: ["Piloto TyO · 10 temas", "SM-2 · Casos", "38 pruebas"],
          keywords: ["study", "estudio", "puem", "certificacion", "recertificacion", "tarjetas", "sm2", "repaso", "simulacro", "casos", "tyo", "residente"]
        }
      ];""",
    )

    INDEX.write_text(s, encoding="utf-8", newline="\n")
    print("OK: index.html actualizado a v0.15 (18 módulos en vivo con Resident Study)")


def patch_sw():
    s = SW.read_text(encoding="utf-8")
    s = rep(s, 'const CACHE_NAME = "resident-assist-hub-v0.14";', 'const CACHE_NAME = "resident-assist-hub-v0.15";')
    SW.write_text(s, encoding="utf-8", newline="\n")
    print("OK: sw.js actualizado a resident-assist-hub-v0.15")


if __name__ == "__main__":
    patch_index()
    patch_sw()
