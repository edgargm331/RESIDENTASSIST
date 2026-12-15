# -*- coding: utf-8 -*-
"""Recetario v1.36 · Plan Consultorio, paso 2 (docs/PLAN-CONSULTORIO.md): acciones directas desde el Hub.

Un solo cambio: el Recetario entiende #accion=<id> (lista cerrada de 12 acciones) y, después del PIN o Face ID,
abre la función que ya existe: nueva receta, solicitud de estudios, nueva cita, agenda, nota clínica, informe médico
(resumen clínico del expediente), hoja de referencia, nuevo paciente, pacientes, expediente, historia clínica y
consentimiento informado. El hash solo nombra la acción (sin datos del paciente) y se borra de la barra al leerlo,
igual que #importar. Con la sesión cerrada se ve «Inicia sesión para continuar: …». Sin claves nuevas.
+1 prueba (142), tarjeta del Hub, caché receta-assist-v1.36, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.36.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.35</span></h1>', '<h1>Recetario <span class="spec-pill">v1.36</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (141 pruebas)", "Autodiagnóstico determinístico (142 pruebas)", 1)

d.rep('''      let importHashPending = false;
      let notaHashPending = false;
''', '''      let importHashPending = false;
      let notaHashPending = false;
      /* v1.36 · Plan Consultorio: el Hub abre una acción con #accion=<id>. El hash solo nombra la acción (lista cerrada,
         sin datos del paciente); se borra de la barra al leerlo y la acción corre después del PIN o Face ID. */
      const RX_ACCIONES = {
        receta: "Nueva receta", estudios: "Solicitud de estudios", cita: "Nueva cita", agenda: "Agenda",
        nota: "Nueva nota clínica", informe: "Informe médico (resumen clínico)", referencia: "Hoja de referencia",
        paciente: "Nuevo paciente", pacientes: "Pacientes", expediente: "Expediente clínico",
        hc: "Historia clínica", consentimiento: "Consentimiento informado"
      };
      let accionHashPending = "";
      function parseAccionHash(h) {
        const m = /^#accion=([a-z]+)$/.exec(String(h || ""));
        return m && Object.prototype.hasOwnProperty.call(RX_ACCIONES, m[1]) ? m[1] : "";
      }
''', 1)

d.rep('''        if (notaHashPending && rdn.ok && unlocked) { notaHashPending = false; openNotaImportSheet(rdn.b); }
        if (importHashPending && rd.ok && unlocked) { importHashPending = false; openImportSheet(); }
      }
''', '''        if (notaHashPending && rdn.ok && unlocked) { notaHashPending = false; openNotaImportSheet(rdn.b); }
        if (importHashPending && rd.ok && unlocked) { importHashPending = false; openImportSheet(); }
        if (accionHashPending) { /* v1.36 · Plan Consultorio */
          if (unlocked) { const a = accionHashPending; accionHashPending = ""; setTimeout(() => runAccionHash(a), 0); }
          else if (!$("inbox-aviso-unlock").innerHTML) $("inbox-aviso-unlock").innerHTML = `<div class="alert warn"><strong>Inicia sesión para continuar:</strong> ${esc(RX_ACCIONES[accionHashPending])}.</div>`;
        }
      }

      /* v1.36 · Plan Consultorio: cada acción abre la función que ya existe (las de documentos piden sesión y paciente). */
      function runAccionHash(a) {
        switch (a) {
          case "receta": setTab("receta"); break;
          case "estudios": openEstudios(null); break;
          case "cita": openCitaForm(null); break;
          case "agenda": openAgenda(); break;
          case "nota": openNota(null, null); break;
          case "informe":
            openExpediente(null);
            if (vaultDek && statePacientes.length) showToast("Elige al paciente y toca «Resumen PDF» para el informe médico.");
            break;
          case "referencia": openReferencia(null); break;
          case "paciente":
            setTab("pacientes");
            if ($("btn-px-new")) $("btn-px-new").click();
            showToast("Captura al nuevo paciente y toca Guardar.");
            break;
          case "pacientes": setTab("pacientes"); break;
          case "expediente": openExpediente(null); break;
          case "hc": openHc(null); break;
          case "consentimiento": openConsent(null, null); break;
          default: return false;
        }
        return true;
      }
''', 1)

d.rep('''      importHashPending = window.location.hash === "#importar";
      notaHashPending = window.location.hash === "#importar-nota";
''', '''      importHashPending = window.location.hash === "#importar";
      notaHashPending = window.location.hash === "#importar-nota";
      accionHashPending = parseAccionHash(window.location.hash); /* v1.36 */
''', 1)
d.rep('''        else if (window.location.hash === "#importar-nota") notaHashPending = true;
        else return;''', '''        else if (window.location.hash === "#importar-nota") notaHashPending = true;
        else if (parseAccionHash(window.location.hash)) accionHashPending = parseAccionHash(window.location.hash); /* v1.36 */
        else return;''', 1)

d.rep('          get "setTab"() { return setTab; },', '''          get "setTab"() { return setTab; },
          get "RX_ACCIONES"() { return RX_ACCIONES; },
          get "parseAccionHash"() { return parseAccionHash; },
          get "runAccionHash"() { return runAccionHash; },
          get "accionHashPending"() { return accionHashPending; }, set "accionHashPending"(v) { accionHashPending = v; },''', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep("        const passCount = res.filter((x) => x.pass).length;", '''        t("142. v1.36 Plan Consultorio: #accion=<id> abre la función existente tras el PIN (lista cerrada de 12, sin datos en la URL)", () => {
          const parse = parseAccionHash("#accion=receta") === "receta" && parseAccionHash("#accion=cita") === "cita" &&
            parseAccionHash("#accion=borrar") === "" && parseAccionHash("#accion=receta&px=Juan") === "" && parseAccionHash("") === "" && parseAccionHash("#importar") === "";
          const ids = Object.keys(RX_ACCIONES);
          const lista = ids.length === 12 && ["receta", "estudios", "cita", "agenda", "nota", "informe", "referencia", "paciente", "pacientes", "expediente", "hc", "consentimiento"].every((k) => ids.includes(k));
          const act = document.querySelector(".nav-btn.active");
          const prevTab = act ? act.dataset.tab : "inicio";
          const corre = runAccionHash("pacientes") === true && document.getElementById("tab-pacientes").classList.contains("active") && runAccionHash("nada") === false;
          setTab(prevTab);
          return parse && lista && corre && accionHashPending === "";
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.35", "Recetario v1.36", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.35";', 'const CACHE_NAME = "receta-assist-v1.36";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.35"', 'version: "v1.36"', 1).replace('"141 pruebas"', '"142 pruebas"', 1)
assert nb != blk and 'v1.36' in nb and '142 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.35'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.35'", "'receta-assist-v1.36'")
e.rep("Recetario v1.35: 65 plantillas", "Recetario v1.36: 65 plantillas", 1)
e.rep("y 141/141 pruebas (Consultorio Lite", "y 142/142 pruebas (Consultorio Lite", 1)
e.rep("/141\\/141 pruebas aprobadas/", "/142\\/142 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.35 | 141 |", "| receta | Recetario | v1.36 | 142 |", 1)
c.rep("Propia offline-first (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + Inicio minimalista en teléfono +",
      "Propia offline-first (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + Inicio minimalista en teléfono + acciones directas `#accion=<id>` desde el Hub [12, tras el PIN] +", 1)
c.save()
