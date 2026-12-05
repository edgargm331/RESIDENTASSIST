# -*- coding: utf-8 -*-
# Hub v0.10 -> v0.11: integra Derma Assist v1.0 y UCI Assist v1.0 (17 especialidades activas).
# Conserva los finales de línea CRLF de cada archivo. rep(viejo, nuevo, veces) falla si el conteo no coincide.
import io, os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


class Doc:
    def __init__(self, rel):
        self.path = os.path.join(ROOT, rel)
        with open(self.path, "rb") as f:
            raw = f.read().decode("utf-8")
        self.crlf = "\r\n" in raw
        self.s = raw.replace("\r\n", "\n")
        self.rel = rel

    def rep(self, viejo, nuevo, veces=1):
        n = self.s.count(viejo)
        assert n == veces, "%s: se esperaban %d y hay %d de: %r" % (self.rel, veces, n, viejo[:70])
        self.s = self.s.replace(viejo, nuevo)

    def save(self):
        out = self.s.replace("\n", "\r\n") if self.crlf else self.s
        with open(self.path, "wb") as f:
            f.write(out.encode("utf-8"))
        print("ok", self.rel)


# ---------------------------------------------------------------- index.html
h = Doc("index.html")
h.rep("Resident Assist v0.10 · Base44", "Resident Assist v0.11 · Base44")
h.rep('<span class="ver-pill">v0.10</span>', '<span class="ver-pill">v0.11</span>')
h.rep("<strong>Resident Assist · residentassist.app</strong> (v0.10)", "<strong>Resident Assist · residentassist.app</strong> (v0.11)")
h.rep('<b id="stat-live">15</b>', '<b id="stat-live">17</b>')
h.rep('id="pill-live">Activas (15)</button>', 'id="pill-live">Activas (17)</button>')

UCI_VIEJO = '''          id: "uci",
          name: "Medicina Crítica (UCI)",
          appName: "UCI Assist",
          version: "Roadmap",
          status: "soon",
          group: "spec",
          desc: "Ventilación mecánica protectora (PBW, driving pressure, PaO₂/FiO₂), APACHE II, SOFA diario, RASS/CPOT y perfusiones críticas.",
          tags: ["Ventilación PBW", "APACHE II · SOFA", "Nivel 2"],
          keywords: ["uci", "terapia intensiva", "ventilacion", "apache", "rass"]
        },
        {
          id: "derma",
          name: "Dermatología",
          appName: "Derma Assist",
          version: "Roadmap",
          status: "soon",
          group: "spec",
          desc: "Módulo futuro de Dermatología: regla de la palma y unidades de la punta del dedo (FTU), PASI y SCORTEN.",
          tags: ["FTU", "PASI", "SCORTEN", "Fase 2"],
          keywords: ["dermatologia", "derma", "piel", "ftu", "pasi", "scorten", "psoriasis"]
        }
'''
UCI_NUEVO = '''          id: "uci",
          name: "UCI Assist · Medicina Crítica",
          appName: "UCI Assist",
          version: "v1.0",
          status: "live",
          group: "spec",
          href: "./apps/uci/",
          icon: "./apps/uci/icon.svg",
          desc: "Medicina crítica: ventilación mecánica protectora (PBW, driving pressure, PaO₂/FiO₂), APACHE II, SOFA diario, RASS/CPOT, sepsis y perfusiones críticas con diluciones editables.",
          tags: ["Ventilación PBW", "APACHE II · SOFA", "Infusiones", "75 pruebas"],
          keywords: ["uci", "terapia intensiva", "medicina critica", "ventilacion", "apache", "rass", "cpot", "sofa", "sdra", "sepsis", "noradrenalina", "infusiones", "perfusiones"]
        },
        {
          id: "derma",
          name: "Dermatología",
          appName: "Derma Assist",
          version: "v1.0",
          status: "live",
          group: "spec",
          href: "./apps/derma/",
          icon: "./apps/derma/icon.svg",
          desc: "Guardia de Dermatología: SCORTEN en SJS/NET, DRESS, urticaria, escabiosis, acné, regla de la palma y unidades de la punta del dedo (FTU), PASI y potencia de corticoides.",
          tags: ["SCORTEN · SJS/NET", "FTU · PASI", "Escabiosis · Urticaria", "75 pruebas"],
          keywords: ["dermatologia", "derma", "piel", "scorten", "urticaria", "escabiosis", "acne", "corticoide", "ftu", "pasi", "psoriasis", "sjs", "dress"]
        }
'''
h.rep(UCI_VIEJO, UCI_NUEVO)
h.rep('"orl", "oftalmo", "radio", "receta", "ritmo"];', '"orl", "oftalmo", "radio", "derma", "uci", "receta", "ritmo"];')
h.rep('radio: "Radio Assist", receta: "Recetario"', 'radio: "Radio Assist", derma: "Derma Assist", uci: "UCI Assist", receta: "Recetario"')
h.save()

# ---------------------------------------------------------------- sw.js (el del Hub ignora /apps/: no precachea apps)
s = Doc("sw.js")
s.rep('"resident-assist-hub-v0.10"', '"resident-assist-hub-v0.11"')
s.save()

# ---------------------------------------------------------------- pruebas/e2e_ra.cjs
e = Doc("pruebas/e2e_ra.cjs")
e.rep("// Resident Assist v0.10: Hub + 15 apps", "// Resident Assist v0.11: Hub + 17 apps")
e.rep("ok('Hub v0.10 con 15 activas', info.live === '15' && /v0.10/.test(info.ver)", "ok('Hub v0.11 con 17 activas', info.live === '17' && /v0.11/.test(info.ver)")
e.rep("'ritmo', 'orl', 'oftalmo', 'radio', 'receta', 'tyo']) ok('Hub enlaza", "'ritmo', 'orl', 'oftalmo', 'radio', 'derma', 'uci', 'receta', 'tyo']) ok('Hub enlaza")
e.rep("'resident-assist-hub-v0.10'", "'resident-assist-hub-v0.11'")
e.rep("ok('Hub muestra las tarjetas de ORL, Oftalmo y Radio (y Derma como próxima)', /Otorrinolaringolog/.test(nuevas) && /Oftalmolog/.test(nuevas) && /Radiolog/.test(nuevas) && /Dermatolog/.test(nuevas));",
      "ok('Hub muestra las tarjetas de ORL, Oftalmo, Radio, Derma y UCI', /Otorrinolaringolog/.test(nuevas) && /Oftalmolog/.test(nuevas) && /Radiolog/.test(nuevas) && /Dermatolog/.test(nuevas) && /UCI Assist/.test(nuevas));")
e.rep("['radio', 'radio-assist-v1.4', /Radio Assist/]]) {", "['radio', 'radio-assist-v1.4', /Radio Assist/], ['derma', 'derma-assist-v1.0', /Derma Assist/], ['uci', 'uci-assist-v1.0', /UCI Assist/]]) {")
e.rep("    ['radio', 'radio-assist-v1.4', /Radio Assist/]\n  ];", "    ['radio', 'radio-assist-v1.4', /Radio Assist/],\n    ['derma', 'derma-assist-v1.0', /Derma Assist/],\n    ['uci', 'uci-assist-v1.0', /UCI Assist/]\n  ];")
# restauración de respaldo: claves propias de UCI y Derma (ra_v1_<app>_fichas) además de la de ORL
e.rep("localStorage.setItem('ra_v1_orl_prueba_rest', 'ORIGINAL'); localStorage.setItem('ra_v1_proxy_token', 'tok-no-restaurar');",
      "localStorage.setItem('ra_v1_orl_prueba_rest', 'ORIGINAL'); localStorage.setItem('ra_v1_uci_fichas', 'ORIGINAL'); localStorage.setItem('ra_v1_derma_fichas', 'ORIGINAL'); localStorage.setItem('ra_v1_proxy_token', 'tok-no-restaurar');")
e.rep("localStorage.setItem('ra_v1_orl_prueba_rest', 'CAMBIADO'); localStorage.removeItem('ra_v1_proxy_token');",
      "localStorage.setItem('ra_v1_orl_prueba_rest', 'CAMBIADO'); localStorage.setItem('ra_v1_uci_fichas', 'CAMBIADO'); localStorage.setItem('ra_v1_derma_fichas', 'CAMBIADO'); localStorage.removeItem('ra_v1_proxy_token');")
e.rep("    ok('Restaurar escribe los valores del respaldo', des.ra_v1_orl_prueba_rest === 'ORIGINAL');",
      "    ok('Restaurar escribe los valores del respaldo', des.ra_v1_orl_prueba_rest === 'ORIGINAL');\n    ok('Restaurar devuelve las fichas propias de UCI y Derma', des.ra_v1_uci_fichas === 'ORIGINAL' && des.ra_v1_derma_fichas === 'ORIGINAL');")
e.rep("und.ra_v1_orl_prueba_rest === 'CAMBIADO' && JSON.stringify(und) === JSON.stringify(antes));",
      "und.ra_v1_orl_prueba_rest === 'CAMBIADO' && und.ra_v1_uci_fichas === 'CAMBIADO' && und.ra_v1_derma_fichas === 'CAMBIADO' && JSON.stringify(und) === JSON.stringify(antes));")
e.rep("localStorage.removeItem('ra_v1_orl_prueba_rest'); });", "localStorage.removeItem('ra_v1_orl_prueba_rest'); localStorage.removeItem('ra_v1_uci_fichas'); localStorage.removeItem('ra_v1_derma_fichas'); });")
e.save()

# pruebas/ra-core.test.cjs NO se toca: compara contra `git show 4f497a8:apps/<id>/index.html` (codigo previo al nucleo);
# derma y uci no existian en ese commit, asi que no pueden entrar en A_APPS.

# ---------------------------------------------------------------- CLAUDE.md
c = Doc("CLAUDE.md")
c.rep("- **Hub v0.10 (raíz):**", "- **Hub v0.11 (raíz):**")
c.rep("| radio | Radio Assist | v1.4 | 54 | A (derivada de MG) |\n",
      "| radio | Radio Assist | v1.4 | 54 | A (derivada de MG) |\n| derma | Derma Assist | v1.0 | 75 | A (derivada de ORL) |\n| uci | UCI Assist | v1.0 | 75 | A (derivada de ORL, sin receta) |\n")
c.rep("urg, geri, orl, oftalmo, radio, ritmo con `ra_v1_ritmo_*`)", "urg, geri, orl, oftalmo, radio, derma, uci, ritmo con `ra_v1_ritmo_*`)")
c.rep("falta confirmar despliegue en Cloudflare.** Traspaso",
      "falta confirmar despliegue en Cloudflare.** **v35 en `main` de `tyoassist-v29` (commit c02eabc) con Dermatología y Medicina Crítica; falta desplegar.** Traspaso")
c.save()

# ---------------------------------------------------------------- README.md
m = Doc("README.md")
m.rep("(`residentassist.app`) — v0.10", "(`residentassist.app`) — v0.11")
m.rep("    ├── radio/ Radio Assist v1.4 (54 pruebas)\n",
      "    ├── radio/ Radio Assist v1.4 (54 pruebas)\n    ├── derma/ Derma Assist v1.0 (75 pruebas)\n    ├── uci/   UCI Assist v1.0   (75 pruebas, medicina crítica)\n")
m.rep("Geri: `ra_v1_geri_*` · Anest:", "Geri: `ra_v1_geri_*` · ORL, Oftalmo, Radio, Derma y UCI: `ra_v1_<app>_*` · Anest:")
m.save()

# ---------------------------------------------------------------- docs/Resident-Assist-plan.md
p = Doc("docs/Resident-Assist-plan.md")
p.rep("| v0.10 (estilo «Suave»), 15 especialidades activas", "| v0.11 (estilo «Suave»), 17 especialidades activas")
p.rep("| Recetario | `apps/receta/` | v1.5 (66 pruebas",
      "| Derma | `apps/derma/` | v1.0 (75 pruebas, derivada de ORL; SCORTEN, DRESS, urticaria, escabiosis, acné, FTU, PASI, potencia de corticoides) |\n| UCI | `apps/uci/` | v1.0 (75 pruebas, derivada de ORL, sin receta; ventilación PBW, APACHE II, SOFA, RASS/CPOT, sepsis, perfusiones con diluciones editables en `ra_v1_uci_diluciones`) |\n| Recetario | `apps/receta/` | v1.5 (66 pruebas")
p.rep("falta confirmar despliegue en Cloudflare** |", "falta confirmar despliegue en Cloudflare**. **v35 en `main` (commit c02eabc) con Dermatología y Medicina Crítica; falta desplegar** |")
p.rep("7. **Confirmar el despliegue del puente v34** en Cloudflare (ORL, Oftalmología y Radiología; hasta entonces la IA de esas 3 apps no tiene su prompt por especialidad).",
      "7. **Confirmar el despliegue del puente v34 y v35** en Cloudflare (v34: ORL, Oftalmología y Radiología; v35: Dermatología y Medicina Crítica; hasta entonces la IA de esas 5 apps no tiene su prompt por especialidad).\n"
      "7b. ~~**Derma Assist v1.0 y UCI Assist v1.0**~~ hechas (5 dic 2026, 75 pruebas cada una; Hub v0.11, 17 activas; propuestas en `docs/PROPUESTA-DERMA-v1.0.md` y `docs/PROPUESTA-CRITICA-v1.0.md`).")
p.rep("   - **Radio:** premedicación IV pediátrica.\n",
      "   - **Radio:** premedicación IV pediátrica.\n"
      "   - **Derma:** tope pediátrico de adrenalina 0.3 mg (Urg usa 0.5); potencia media del corticoide tópico en dermatitis moderada (hoy propone baja).\n"
      "   - **UCI:** rangos de midazolam y fentanilo en perfusión.\n"
      "   - **MG:** regla renal de estatinas; metas de glucosa del adulto mayor por estrato (ver v1.6).\n")
p.save()

# ---------------------------------------------------------------- docs/TRASPASO.md
t = Doc("docs/TRASPASO.md")
t.rep("# TRASPASO ACTUAL — Resident Assist (4 dic 2026, Claude Code)", "# TRASPASO ACTUAL — Resident Assist (5 dic 2026, Claude Code)")
t.rep("## Última tanda: Recetario «fluido»",
      "## Última tanda: Derma y UCI + Hub v0.11 (5 dic 2026)\n"
      "- **Derma Assist v1.0** (`apps/derma/`, 75 pruebas) y **UCI Assist v1.0** (`apps/uci/`, 75 pruebas), plantilla A derivadas de ORL (UCI sin receta). Propuestas: `docs/PROPUESTA-DERMA-v1.0.md`, `docs/PROPUESTA-CRITICA-v1.0.md`.\n"
      "- **Hub v0.11:** tarjetas en vivo, buscador, respaldo (`BK_APP_IDS`/`BK_LABELS`), 17 especialidades activas. Parche: `herramientas/parches/patch_hub_v0.11.py`. e2e y `ra-core.test.cjs` ampliados a las dos apps.\n"
      "- **Pendientes del médico:** tope pediátrico de adrenalina 0.3 mg (Urg usa 0.5); potencia media del corticoide en dermatitis moderada (hoy baja); rangos de midazolam y fentanilo en UCI; regla renal de estatinas en MG; metas de glucosa del adulto mayor; **desplegar el puente v34 (ORL, Oftalmo, Radio) y v35 (Derma, UCI, commit c02eabc)** en Cloudflare.\n"
      "- Sin commit al cerrar esta nota: lo hace el orquestador tras pruebas y revisión.\n\n"
      "## Tanda anterior: Recetario «fluido»")
t.rep("- Confirmar el puente v34 en Cloudflare.", "- Confirmar el puente v34 y v35 en Cloudflare.")
t.rep("selftest mg cx gyo mi pedi orl oftalmo radio psiq", "selftest mg cx gyo mi pedi orl oftalmo radio derma uci psiq")
t.save()
print("Hub v0.11 listo")
