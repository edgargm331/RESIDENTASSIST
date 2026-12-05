#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Hub v0.16: integra ENARM Assist v1.0 (aprobado por el medico, 5 dic 2026).
- SPECIALTIES: tarjeta «live» enarm despues de study.
- Version visible v0.15 -> v0.16, contadores 18 -> 19 activas, CACHE_NAME del sw.js.
Uso: patch_hub_v0.16_enarm.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
cur = {}


def rep(old, new, count=1):
    c = cur["t"].count(old)
    assert c == count, f"hub v0.16: se esperaban {count} y hay {c}: {old[:90]!r}"
    cur["t"] = cur["t"].replace(old, new)


# index.html
p = root / "index.html"
cur["t"] = p.read_text(encoding="utf-8")
rep('<span class="ver-pill">v0.15</span>', '<span class="ver-pill">v0.16</span>')
rep('color:var(--gold-text)">v0.15</span>', 'color:var(--gold-text)">v0.16</span>')
rep('<b id="stat-live">18</b>', '<b id="stat-live">19</b>')
rep('id="pill-live">Activas (18)</button>', 'id="pill-live">Activas (19)</button>')
rep('''          keywords: ["study", "estudio", "puem", "certificacion", "recertificacion", "tarjetas", "sm2", "repaso", "simulacro", "casos", "tyo", "residente"]
        }
      ];''', '''          keywords: ["study", "estudio", "puem", "certificacion", "recertificacion", "tarjetas", "sm2", "repaso", "simulacro", "casos", "tyo", "residente"]
        },
        {
          id: "enarm",
          name: "Preparación ENARM",
          appName: "ENARM Assist",
          version: "v1.0",
          status: "live",
          group: "spec",
          href: "./apps/enarm/",
          icon: "./apps/enarm/icon.svg",
          desc: "Preparación offline para el ENARM: simulacros de 280/140/50 reactivos con pausa, casos seriados con descarte de distractores y cita de GPC/NOM, perlas con repaso espaciado SM-2 y diagnóstico de brecha por troncal. No pertenece a la CIFRHS · banco en borrador.",
          tags: ["Simulacros · Casos · SRS", "Brecha por troncal", "49 pruebas"],
          keywords: ["enarm", "examen", "nacional", "aspirantes", "residencias", "simulacro", "casos", "seriados", "perlas", "srs", "gpc", "nom", "cifrhs"]
        }
      ];''')
p.write_text(cur["t"], encoding="utf-8")

# sw.js
p = root / "sw.js"
cur["t"] = p.read_text(encoding="utf-8")
rep('const CACHE_NAME = "resident-assist-hub-v0.15";', 'const CACHE_NAME = "resident-assist-hub-v0.16";')
p.write_text(cur["t"], encoding="utf-8")
print("Hub v0.16 aplicado")
