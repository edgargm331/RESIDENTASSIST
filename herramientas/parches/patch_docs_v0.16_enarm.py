#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Documentos del Hub v0.16 (ENARM Assist v1.0 enlazada). Uso: patch_docs_v0.16_enarm.py <repo>"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
cur = {}


def rep(old, new, count=1):
    c = cur["t"].count(old)
    assert c == count, f"docs v0.16 ({cur['f']}): se esperaban {count} y hay {c}: {old[:90]!r}"
    cur["t"] = cur["t"].replace(old, new)


def abrir(rel):
    cur["f"] = rel
    cur["t"] = (root / rel).read_text(encoding="utf-8")


def guardar():
    (root / cur["f"]).write_text(cur["t"], encoding="utf-8")


# CLAUDE.md
abrir("CLAUDE.md")
rep("- **Hub v0.15 (raíz):**", "- **Hub v0.16 (raíz):**")
rep("(`core/ra-cie10-1.0.js`). 18 módulos activos.", "(`core/ra-cie10-1.0.js`). 19 módulos activos.")
rep("| tyo | TyO Assist | v65 | 80 |", "| enarm | ENARM Assist | v1.0 | 49 | Propia offline (`ENARM_CFG`, `ra_v1_enarm_*`; simulacros 280/140/50, casos seriados, perlas SM-2 en 6 mazos y diagnóstico de brecha; esquema `enarm-schema-1.0.js` + validador `scripts/validate-enarm.mjs`; banco en borrador; sin IA) |\n| tyo | TyO Assist | v65 | 80 |")
rep("radio, derma, uci, ritmo con `ra_v1_ritmo_*`)", "radio, derma, uci, enarm, ritmo con `ra_v1_ritmo_*`)")
guardar()

# README.md
abrir("README.md")
rep("# Resident Assist (`residentassist.app`) — v0.15", "# Resident Assist (`residentassist.app`) — v0.16")
rep("15 especialidades activas con 104 temas en borrador)\n", "15 especialidades activas con 104 temas en borrador)\n    ├── enarm/ ENARM Assist v1.0 (49 pruebas, simulacros, casos seriados, perlas SM-2 y diagnóstico de brecha; banco en borrador)\n")
guardar()

# docs/Resident-Assist-plan.md
abrir("docs/Resident-Assist-plan.md")
rep("| v0.15, 18 módulos activos (lanzador", "| v0.16, 19 módulos activos (lanzador")
rep("| TyO | `apps/tyo/`, el Hub abre", "| ENARM Assist | `apps/enarm/` | v1.0 (49 pruebas, tarjeta en Hub v0.16 y caso en la E2E, caché `enarm-v1.0`): simulacros 280/140/50 y especiales (inglés, GPC/NOM, urgencias) con pausa persistida, casos seriados con descarte de distractores, 66 perlas SM-2 en 6 mazos, diagnóstico de brecha por troncal; 24 casos / 80 reactivos en borrador. Notas: `docs/ENARM-Assist-v1.0.md` |\n| TyO | `apps/tyo/`, el Hub abre")
rep("8. **Pendientes clínicos del médico (POR PRECISAR):**", "7d. **ENARM Assist v1.0** publicada (5 dic 2026) y enlazada en el Hub v0.16. Banco en borrador (24 casos, 80 reactivos, 66 perlas).\n   - Decisiones del médico (POR PRECISAR): potasio 3.3 vs 3.5 en CAD, AAS 81 vs 150 mg, volumen del Plan B, edades CENSIA, códigos y años de GPC.\n   - Correr `pruebas/e2e_ra.cjs` en la computadora del médico (ya incluye ENARM); en la sesión de Claude el permiso de levantar el puente local quedó bloqueado.\n   - v1.1: ampliar el banco (meta ≥ 280 reactivos para un simulacro completo real) y aprobar casos.\n8. **Pendientes clínicos del médico (POR PRECISAR):**")
rep("Resident Study 44/44 (v0.4) y TyO 80/80", "Resident Study 44/44 (v0.4), ENARM 49/49 (v1.0) y TyO 80/80")
guardar()

# docs/ENARM-Assist-v1.0.md
abrir("docs/ENARM-Assist-v1.0.md")
rep("offline desde la primera visita. **Aún no enlazada en el Hub.**", "offline desde la primera visita. Enlazada en el Hub v0.16 (5 dic 2026).")
rep("- **Pendiente:** `pruebas/e2e_ra.cjs` no se corrió en esta sesión; agregar ENARM a la E2E al enlazarla en el Hub.", "- `pruebas/e2e_ra.cjs` ya incluye ENARM (tarjeta en el Hub, autodiagnóstico 49/49 + integridad, caché `enarm-v1.0`, sin red y solo `ra_v1_enarm_*`). **Pendiente:** correrla con el puente local; en la sesión de Claude no se permitió levantarlo.")
rep("## Para activarla en el Hub\n", "## En el Hub (v0.16)\n")
rep("Agregar a `SPECIALTIES` de `index.html` (raíz):", "Tarjeta en `SPECIALTIES` de `index.html` (raíz), aplicada con `herramientas/parches/patch_hub_v0.16_enarm.py`:")
rep(", subir versión del Hub y su `sw.js`, y agregar `enarm` a la lista de la E2E.", "; Hub v0.16 y `resident-assist-hub-v0.16` en su `sw.js`.")
guardar()
print("Documentos v0.16 aplicados")
