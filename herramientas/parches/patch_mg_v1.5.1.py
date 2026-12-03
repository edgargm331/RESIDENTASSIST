#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MG Assist v1.5.1: correcciones de la historia clinica (ra-hc 1.0.0, sin cambios de formato ni de nucleo).
1. hcCerrar no cierra ni descarta si hcGuardar falla (cuota); la importacion solo avisa "importada" si se guardo.
2. "Borrar todos" y "Fin de guardia" purgan las historias de inmediato (hcPurgar tras saveFichas).
3. loadFichas marca fichasLecturaOk; si las fichas no se leyeron bien, hcPurgar solo quita vencidas, no huerfanas.
4. hcDescifrar solo acepta iter 600000 o 120000 (hcIterValida) antes de derivar la clave.
5. Archivo exportado: HC-<fecha>.ra-hc, sin iniciales del paciente.
6. (Node) herramientas/hc/ra-hc.test.cjs compara el nucleo dentro del index.html con ra-hc-core.js.
Pruebas 43 -> 47. Sin dosis, criterios ni claves nuevas de localStorage.
Uso: patch_mg_v1.5.1.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
VIEJAS, NUEVAS = 43, 47


class Doc:
    def __init__(self, rel):
        self.p = root / rel
        with open(self.p, encoding="utf-8", newline="") as f:
            self.t = f.read()
        CR, LF = chr(13), chr(10)
        self.crlf = (CR + LF) in self.t  # los archivos del repo son CRLF: se edita en LF y se guarda igual
        self.t = self.t.replace(CR + LF, LF)
        self.rel = rel

    def rep(self, old, new, count=1):
        c = self.t.count(old)
        assert c == count, f"{self.rel}: se esperaban {count} y hay {c}: {old[:90]!r}"
        self.t = self.t.replace(old, new)

    def save(self):
        with open(self.p, "w", encoding="utf-8", newline="") as f:
            f.write(self.t.replace(chr(10), chr(13) + chr(10)) if self.crlf else self.t)


# ---------------------------------------------------------------- apps/mg/index.html
d = Doc("apps/mg/index.html")
rep = d.rep

# Version visible y contador
rep('MG Assist v1.5 · Tema "Base44"', 'MG Assist v1.5.1 · Tema "Base44"')
rep('<span class="spec-pill">MG · v1.5</span>', '<span class="spec-pill">MG · v1.5.1</span>')
rep('<strong>MG Assist v1.5</strong> · Base Resident Assist', '<strong>MG Assist v1.5.1</strong> · Base Resident Assist')
rep('Ajustes · MG Assist v1.5', 'Ajustes · MG Assist v1.5.1')
rep('specialty: "mg", version: "1.5"', 'specialty: "mg", version: "1.5.1"')
rep(f'Autodiagnóstico determinístico ({VIEJAS} pruebas)', f'Autodiagnóstico determinístico ({NUEVAS} pruebas)')
rep(f'Ejecutar pruebas ({VIEJAS})', f'Ejecutar pruebas ({NUEVAS})')
rep(f'& {VIEJAS} PRUEBAS', f'& {NUEVAS} PRUEBAS')
rep(f'// {VIEJAS} Pruebas Determin', f'// {NUEVAS} Pruebas Determin')

# 3) loadFichas con bandera de lectura correcta
rep("""      let fichas = [], activeFichaId = null;
      function loadFichas() {
        try {
          const raw = JSON.parse(localStorage.getItem(KA("fichas")) || "[]");
          const now = Date.now();
          fichas = Array.isArray(raw) ? raw.filter((f) => !f.expiresAt || f.expiresAt > now) : [];
          activeFichaId = localStorage.getItem(KA("active_ficha")) || (fichas[0]?.id || null);
        } catch { fichas = []; activeFichaId = null; }
""", """      let fichas = [], activeFichaId = null;
      /* v1.5.1: true solo si la lista de fichas se leyó bien (JSON válido y todos los elementos con id).
         Si es false, hcPurgar no borra historias "huérfanas": la ficha pudo existir y no leerse. */
      let fichasLecturaOk = false;
      function loadFichas() {
        try {
          const raw = JSON.parse(localStorage.getItem(KA("fichas")) || "[]");
          const now = Date.now();
          fichasLecturaOk = Array.isArray(raw) && raw.every((f) => f && typeof f === "object" && typeof f.id === "string");
          fichas = Array.isArray(raw) ? raw.filter((f) => f && typeof f === "object" && (!f.expiresAt || f.expiresAt > now)) : [];
          activeFichaId = localStorage.getItem(KA("active_ficha")) || (fichas[0]?.id || null);
        } catch { fichas = []; activeFichaId = null; fichasLecturaOk = false; }
""")
rep("""          localStorage.setItem(KA("fichas"), JSON.stringify(fichas));
          if (activeFichaId) localStorage.setItem(KA("active_ficha"), activeFichaId);
          else localStorage.removeItem(KA("active_ficha"));
        } catch {}
        updatePxIndicators();""", """          localStorage.setItem(KA("fichas"), JSON.stringify(fichas));
          if (activeFichaId) localStorage.setItem(KA("active_ficha"), activeFichaId);
          else localStorage.removeItem(KA("active_ficha"));
          fichasLecturaOk = true; /* la lista en memoria ya es la que quedó guardada */
        } catch {}
        updatePxIndicators();""")
rep("""        const f = getActiveFicha();
        $("ficha-nombre").value = f?.nombre || "";""", """        const f = getActiveFicha();
        $("ficha-nombre").value = f?.nombre || "";""")  # ancla de control (1)

# 2) Borrar todos y Fin de guardia purgan las HC al momento
rep("""        fichas = []; activeFichaId = null; saveFichas(); renderFichaModal(); showToast("Fichas eliminadas.");
      });""", """        borrarTodasFichasLocales(); showToast("Fichas eliminadas.");
      });
      /* v1.5.1: las historias clínicas se borran junto con las fichas, no al siguiente arranque */
      function borrarTodasFichasLocales() {
        fichas = []; activeFichaId = null; saveFichas(); hcPurgar(); renderFichaModal();
      }""")
rep("""        saveHistoryStore(); saveFichas(); renderHistory();
        showToast("Fin de guardia: datos locales purgados.");""", """        saveHistoryStore(); saveFichas(); hcPurgar(); renderHistory();
        showToast("Fin de guardia: datos locales purgados.");""")

# 3) hcPurgar respeta la bandera
rep("""          const r = RAHC.purgarVencidas(hcLeerMapa(), Date.now(), fichas.map((f) => f.id));""",
    """          /* sin lectura confiable de fichas solo se quitan las vencidas por fecha (null = sin revisar huérfanas) */
          const r = RAHC.purgarVencidas(hcLeerMapa(), Date.now(), fichasLecturaOk ? fichas.map((f) => f.id) : null);""")

# 1) hcCerrar
rep("""      function hcCerrar() {
        if (hcSucio) hcGuardar(true);
        clearTimeout(hcTimer);""", """      function hcCerrar() {
        /* v1.5.1: si no se pudo guardar (cuota), la hoja sigue abierta con el aviso para poder exportar */
        if (hcSucio && hcDoc && hcFichaId && !hcGuardar(true)) return;
        clearTimeout(hcTimer);""")
rep("""          hcDoc = nd;
          hcGuardar(true);
          hcRender();
          showToast("Historia clínica importada.");
        } catch { showToast("Frase incorrecta o archivo dañado."); }""", """          hcDoc = nd;
          const guardada = hcGuardar(true);
          hcRender();
          if (guardada) showToast("Historia clínica importada.");
          else {
            hcSucio = true;
            hcMensaje("La historia importada está en pantalla, pero no se pudo guardar. Exporta el archivo cifrado (.ra-hc) y libera espacio.", "danger");
            showToast("No se pudo guardar la historia importada.");
          }
        } catch (err) { showToast(err && err.message === "Archivo no válido" ? "Archivo no válido." : "Frase incorrecta o archivo dañado."); }""")

# 4) iter solo 600000 o 120000
rep("""      async function hcDescifrar(texto, pass) {
        const env = JSON.parse(texto);
        if (!env || env.formato !== "ra-hc-cifrado") throw new Error("formato");
        const key = await deriveAesKey(pass, hcUnB64(env.salt), Number(env.iter) || RA_BK_ITER_LEGACY);""",
    """      function hcIterValida(n) { return n === RA_BK_ITER || n === RA_BK_ITER_LEGACY; }
      async function hcDescifrar(texto, pass) {
        const env = JSON.parse(texto);
        if (!env || env.formato !== "ra-hc-cifrado") throw new Error("Archivo no válido");
        if (!hcIterValida(env.iter)) throw new Error("Archivo no válido"); /* antes de derivar la clave */
        const key = await deriveAesKey(pass, hcUnB64(env.salt), env.iter);""")

# 5) nombre del archivo sin iniciales
rep("""          const ini = String(hcDoc.identificacion.iniciales || initialsOf(hcDoc.identificacion.nombre) || "Px").replace(/[^A-Za-z0-9]/g, "") || "Px";
""", "")
rep('a.download = "HC-" + ini + "-" + todayISO() + ".ra-hc";', 'a.download = "HC-" + todayISO() + ".ra-hc";')

# Pruebas nuevas (43 -> 47)
NUEVAS_PRUEBAS = r"""          }],
          ["v1.5.1: un guardado fallido (cuota) no cierra la historia ni la descarta; con espacio sí cierra", () => {
            const rawHc = localStorage.getItem(HC_KEY), sF = fichas, sA = activeFichaId, hadOpen = $("modal-hc").classList.contains("open");
            const orig = Storage.prototype.setItem;
            try {
              fichas = [{ id: "ra-test-q", nombre: "Ana López", expiresAt: Date.now() + 3600000 }];
              hcAbrir("ra-test-q");
              hcSucio = true;
              Storage.prototype.setItem = function () { throw new DOMException("cuota", "QuotaExceededError"); };
              hcCerrar();
              const sigue = $("modal-hc").classList.contains("open") && hcDoc !== null && hcFichaId === "ra-test-q" && hcSucio === true;
              Storage.prototype.setItem = orig;
              hcCerrar();
              const cerro = !$("modal-hc").classList.contains("open") && hcDoc === null && !!hcLeerMapa()["ra-test-q"];
              return sigue && cerro;
            } finally {
              Storage.prototype.setItem = orig;
              clearTimeout(hcTimer);
              $("modal-hc").classList.toggle("open", hadOpen);
              hcDoc = null; hcFichaId = null; hcSucio = false; $("hc-form").innerHTML = ""; hcMensaje("", "");
              fichas = sF; activeFichaId = sA;
              if (rawHc === null) localStorage.removeItem(HC_KEY); else localStorage.setItem(HC_KEY, rawHc);
            }
          }],
          ["v1.5.1: «Borrar todos» purga las historias clínicas al momento", () => {
            const rawHc = localStorage.getItem(HC_KEY), rawF = localStorage.getItem(KA("fichas")), rawA = localStorage.getItem(KA("active_ficha"));
            const sF = fichas, sA = activeFichaId, sOk = fichasLecturaOk, ahora = Date.now();
            try {
              fichas = [{ id: "ra-test-d1", nombre: "Prueba", expiresAt: ahora + 3600000 }]; activeFichaId = "ra-test-d1"; fichasLecturaOk = true;
              localStorage.setItem(HC_KEY, JSON.stringify({ "ra-test-d1": RAHC.nuevo({ app: "mg", fichaId: "ra-test-d1", caducaMs: ahora + 3600000 }) }));
              const antes = Object.keys(hcLeerMapa()).length;
              borrarTodasFichasLocales();
              return antes === 1 && Object.keys(hcLeerMapa()).length === 0 && fichas.length === 0 && activeFichaId === null;
            } finally {
              fichas = sF; activeFichaId = sA; fichasLecturaOk = sOk;
              if (rawHc === null) localStorage.removeItem(HC_KEY); else localStorage.setItem(HC_KEY, rawHc);
              if (rawF === null) localStorage.removeItem(KA("fichas")); else localStorage.setItem(KA("fichas"), rawF);
              if (rawA === null) localStorage.removeItem(KA("active_ficha")); else localStorage.setItem(KA("active_ficha"), rawA);
              renderFichaModal(); updatePxIndicators();
            }
          }],
          ["v1.5.1: con las fichas dañadas no se borran las historias huérfanas (solo las vencidas por fecha)", () => {
            const rawHc = localStorage.getItem(HC_KEY), rawF = localStorage.getItem(KA("fichas")), rawA = localStorage.getItem(KA("active_ficha"));
            const sF = fichas, sA = activeFichaId, sOk = fichasLecturaOk, ahora = Date.now();
            try {
              const mk = (id, cad) => RAHC.nuevo({ app: "mg", fichaId: id, caducaMs: cad });
              const poner = () => localStorage.setItem(HC_KEY, JSON.stringify({ "ra-test-h1": mk("ra-test-h1", ahora + 3600000), "ra-test-h2": mk("ra-test-h2", ahora - 5000) }));
              poner();
              localStorage.setItem(KA("fichas"), "{dañado");
              loadFichas();
              const a = fichasLecturaOk === false, n1 = hcPurgar(), q1 = Object.keys(hcLeerMapa()).join();
              poner();
              localStorage.setItem(KA("fichas"), JSON.stringify([null, { id: "x" }]));
              loadFichas();
              const b = fichasLecturaOk === false, n2 = hcPurgar(), q2 = Object.keys(hcLeerMapa()).join();
              poner();
              localStorage.setItem(KA("fichas"), "[]");
              loadFichas();
              const c = fichasLecturaOk === true, n3 = hcPurgar(), q3 = Object.keys(hcLeerMapa()).join();
              return a && n1 === 1 && q1 === "ra-test-h1" && b && n2 === 1 && q2 === "ra-test-h1" && c && n3 === 2 && q3 === "";
            } finally {
              fichas = sF; activeFichaId = sA; fichasLecturaOk = sOk;
              if (rawHc === null) localStorage.removeItem(HC_KEY); else localStorage.setItem(HC_KEY, rawHc);
              if (rawF === null) localStorage.removeItem(KA("fichas")); else localStorage.setItem(KA("fichas"), rawF);
              if (rawA === null) localStorage.removeItem(KA("active_ficha")); else localStorage.setItem(KA("active_ficha"), rawA);
              updatePxIndicators();
            }
          }],
          ["v1.5.1: el archivo .ra-hc solo acepta iter 600000 o 120000 y lo valida antes de derivar la clave", () => {
            const src = String(hcDescifrar);
            return hcIterValida(600000) && hcIterValida(120000) && !hcIterValida(1) && !hcIterValida(0) && !hcIterValida(undefined) &&
              !hcIterValida(null) && !hcIterValida("600000") && !hcIterValida(100000000) && !hcIterValida(NaN) &&
              src.indexOf("hcIterValida") > -1 && src.indexOf("hcIterValida") < src.indexOf("deriveAesKey") && src.indexOf("env.iter) ||") === -1;
          }]
        ];
        let ok = 0; const fails = [];"""
rep("""          }]
        ];
        let ok = 0; const fails = [];""", NUEVAS_PRUEBAS)
d.save()

# ---------------------------------------------------------------- sw.js
s = Doc("apps/mg/sw.js")
s.rep("Service Worker Offline-First para MG Assist v1.5 ", "Service Worker Offline-First para MG Assist v1.5.1 ")
s.rep('const CACHE_NAME = "mg-assist-v1.5";', 'const CACHE_NAME = "mg-assist-v1.5.1";')
s.save()

# ---------------------------------------------------------------- Hub (tarjeta MG)
h = Doc("index.html")
h.rep('appName: "MG Assist",\n          version: "v1.5",', 'appName: "MG Assist",\n          version: "v1.5.1",')
h.rep('"Historia clínica NOM-004", "43 pruebas"]', '"Historia clínica NOM-004", "47 pruebas"]')
h.save()

# ---------------------------------------------------------------- docs
r = Doc("README.md")
r.rep("mg/    MG Assist v1.5    (43 pruebas)", "mg/    MG Assist v1.5.1  (47 pruebas)")
r.save()
c = Doc("CLAUDE.md")
c.rep("| mg | MG Assist | v1.5 | 43 |", "| mg | MG Assist | v1.5.1 | 47 |")
c.save()
pl = Doc("docs/Resident-Assist-plan.md")
pl.rep("v1.5 (43 pruebas, historia clínica completa NOM-004)", "v1.5.1 (47 pruebas, historia clínica completa NOM-004; guardado, purga y archivo cifrado corregidos)")
pl.rep("MG 43/43 (v1.5, historia clínica NOM-004)", "MG 47/47 (v1.5.1, historia clínica NOM-004)")
pl.save()
e = Doc("pruebas/e2e_ra.cjs")
e.rep("'mg-assist-v1.5'", "'mg-assist-v1.5.1'")
e.save()

# ---------------------------------------------------------------- herramientas/hc
k = Doc("herramientas/hc/README.md")
k.rep("la prueba de la app compara el contenido entre marcadores con el canónico.",
      "la prueba que compara el contenido entre marcadores con el canónico vive en `ra-hc.test.cjs` (Node, sin navegador): lee `apps/<id>/index.html` y `ra-hc-core.js`, normaliza CRLF/LF y falla si difieren. Hoy cubre `apps/mg/`; al sumar una app se agrega su ruta en esa lista.")
k.save()
t = Doc("herramientas/hc/ra-hc.test.cjs")
t.t = t.t.rstrip("\n") + """

// La copia del núcleo dentro de cada app debe ser idéntica a ra-hc-core.js (fuente única).
const APPS_CON_HC = ['mg'];
for (const id of APPS_CON_HC) {
  test('apps/' + id + ': el núcleo entre los marcadores es idéntico a ra-hc-core.js', () => {
    const norm = (x) => x.replace(/\\r\\n/g, '\\n').trim();
    const html = norm(fs.readFileSync(path.join(__dirname, '..', '..', 'apps', id, 'index.html'), 'utf8'));
    const ini = '/* RA-HC-CORE 1.0.0 INICIO */', fin = '/* RA-HC-CORE 1.0.0 FIN */';
    assert.strictEqual(html.split(ini).length, 2, 'un solo marcador de inicio');
    assert.strictEqual(html.split(fin).length, 2, 'un solo marcador de fin');
    const a = html.indexOf(ini) + ini.length, b = html.indexOf(fin);
    assert.ok(b > a, 'el fin va después del inicio');
    assert.strictEqual(norm(html.slice(a, b)), norm(fs.readFileSync(ruta, 'utf8')));
  });
}
"""
t.save()
print("mg v1.5.1 aplicado")
