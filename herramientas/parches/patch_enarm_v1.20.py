"""Integra el volumen 6 en ENARM Assist v1.19. Ejecutar desde la raíz."""
from pathlib import Path

app = Path("apps/enarm")
cambios = {}


def abrir(ruta):
    global archivo, texto
    archivo = Path(ruta)
    texto = archivo.read_text(encoding="utf-8")


def rep(antes, despues, veces=1):
    global texto
    if texto.count(antes) != veces:
        raise ValueError(f"{archivo}: se esperaba {veces} vez/veces {antes[:80]!r}")
    texto = texto.replace(antes, despues)
    cambios[archivo] = texto


def bloque(inicio, fin, nuevo):
    a = texto.index(inicio)
    rep(texto[a:texto.index(fin, a)], nuevo)


abrir(app / "data/manifest-index.json")
rep('      "archivo": "srs-perlas-mx.json",', '''      "archivo": "vol6-enarm.json",
      "modulo": "volseis",
      "tipo": "casos"
    },
    {
      "archivo": "srs-perlas-mx.json",''')

abrir(app / "sw.js")
rep("enarm-v1.19", "enarm-v1.20")
rep('  "./data/vol5-enarm.json",', '  "./data/vol5-enarm.json",\n  "./data/vol6-enarm.json",')

abrir(app / "index.html")
rep("v1.19", "v1.20", 3)
rep('version: "1.19"', 'version: "1.20"')
rep('tests: 79', 'tests: 80')
rep('(79 pruebas)', '(80 pruebas)')
rep('Ejecutar pruebas (79)', 'Ejecutar pruebas (80)')
rep('547 casos · 1,708 reactivos · 1,146 perlas aprobadas',
    '579 casos · 1,804 reactivos (96 en revisión) · 1,146 perlas aprobadas')
rep('volcinco: "vol5"', 'volcinco: "vol5", volseis: "vol6"')
rep('Contenido educativo original alineado a Guías de Práctica Clínica (CENETEC) y Normas Oficiales Mexicanas vigentes, citadas en cada caso.',
    'Contenido educativo original con referencias a guías nacionales e internacionales y, cuando corresponde, a normas mexicanas.')
rep('Los bancos marcados «Borrador» están pendientes de aprobación del autor; lo marcado «POR PRECISAR» falta verificar.',
    'Los casos marcados «En revisión» están pendientes de aprobación clínica.')
rep('Borrador Beta', 'En revisión', 3)
# Los permisos para ver los volúmenes 1 a 5 no activan un borrador posterior.
rep('KE("incluir_beta")', 'KE("incluir_beta_vol6")', 2)
rep('    function armarSimulacro(D, modo, n, rnd) {', '''    function casosSimulacro(D, modo) {
      const casos = casosActivosHoy(D), filtro = MODOS[modo].f;
      return filtro ? filtrarCasos({ ...D, casos }, filtro, {}) : casos;
    }
    function armarSimulacro(D, modo, n, rnd) {
      const casos = casosSimulacro(D, modo);''')
rep('tomar(filtrarCasos(D, M.f, {}), n, rnd)', 'tomar(casos, n, rnd)')
rep('tomar(D.casos.filter(', 'tomar(casos.filter(', 3)
rep('const M = MODOS[modo]; return (M.f ? filtrarCasos(D, M.f, {}) : D.casos).reduce',
    'return casosSimulacro(D, modo).reduce')
bloque('      const bBase = D.bancos.filter', '      $("hoy-body").innerHTML = h;', '''      const aprobados = D.casos.filter((c) => !esBorradorBeta(D, c));
      const rxAprobados = aprobados.reduce((n, c) => n + c.reactivos.length, 0);
      const perlasAprobadas = D.perlasBancos.reduce((n, b) => n + (b.estado === "aprobado" ? b.perlas.length : 0), 0);
      const pendientes = D.casos.length - aprobados.length;
      h += '<div class="alert ok" style="margin-top:14px"><b>Banco con aprobación clínica</b> · ' +
        aprobados.length + " casos, " + rxAprobados + " reactivos y " + perlasAprobadas + " perlas.</div>";
      if (pendientes) {
        h += '<div class="alert info" style="margin-top:10px"><b>Vol. 6 en revisión</b> · ' + pendientes + " casos y " +
          (Object.keys(D.rx).length - rxAprobados) + ' reactivos disponibles en Casos.' +
          '<label style="display:flex;align-items:flex-start;gap:8px;margin-top:8px;cursor:pointer"><input type="checkbox" id="en-beta-toggle"' +
          (incluirBeta() ? " checked" : "") + ' style="width:18px;height:18px;margin-top:2px;accent-color:var(--gold)">' +
          '<span>Incluirlos en los bloques rápidos y simulacros nuevos</span></label></div>';
      }
''')
rep('incluirBeta() ? "Bloque rápido (inc. Beta)" : "Bloque rápido (Base aprobada)"',
    'incluirBeta() ? "Bloque rápido (incluye casos en revisión)" : "Bloque rápido (banco aprobado)"', 2)
bloque('          if (a === "bloque") { const allOk', '          else if (a === "srs")', '''          if (a === "bloque") iniciarBloqueRapido(D);
''')
rep('      startEstudio(itemsDeCasos(barajar(casosActivosHoy(D)))', '''      iniciarBloqueRapido(D);
    }
    function iniciarBloqueRapido(D) {
      startEstudio(itemsDeCasos(barajar(casosActivosHoy(D)))''')
bloque('    const VOL_CHIPS = ', '    function renderCasos()', '''    function chipsVolumen(D) {
      const conteos = { base: 0 };
      for (const v of Object.values(D.volDe)) conteos[v] = (conteos[v] || 0) + 1;
      const chips = [["todos", "Todos (" + D.casos.length + ")"], ["base", "Base (" + conteos.base + ")"]];
      for (const v of Object.values(VOL_MOD)) {
        if (conteos[v]) chips.push([v, "Vol. " + v.slice(3) + " (" + conteos[v] + ")"]);
      }
      return chips;
    }
''')
rep('VOL_CHIPS.map', 'chipsVolumen(D).map')
rep('      h += \'<div class="btn-stack"><button type="button" class="btn btn-ghost-gold" data-perla=', r'''      for (const url of c.fuentes || []) {
        if (/^https:\/\/[a-z0-9.-]+\//i.test(url)) {
          h += '<a class="assist-link" href="' + esc(url) + '" target="_blank" rel="noopener noreferrer">Consultar ' + esc(new URL(url).hostname) + '</a>';
        }
      }
      h += '<div class="btn-stack"><button type="button" class="btn btn-ghost-gold" data-perla=''')

abrir("index.html")
rep('appName: "ENARM Assist",\n          version: "v1.19"', 'appName: "ENARM Assist",\n          version: "v1.20"')
rep('547 casos seriados y 1,146 perlas SM-2 aprobadas, plan',
    '547 casos seriados y 1,146 perlas SM-2 aprobadas. Vol. 6 con 32 casos adicionales en revisión. Plan')
rep('"Plan · Simulacros · SRS", "79 pruebas"', '"Plan · Simulacros · SRS", "80 pruebas"')

for ruta, contenido in cambios.items():
    ruta.write_text(contenido, encoding="utf-8", newline="\n")
