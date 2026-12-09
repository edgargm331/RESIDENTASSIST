"""Parche idempotente para actualizar ENARM Assist a v1.14:
- Separa por defecto el banco base aprobado (94 casos / 280 reactivos + 66 perlas) de los Volumenes 1-5 (Borrador Beta)
- Agrega etiqueta visible «Borrador Beta» en lista y viñeta de casos Vol. 1-5
- Opt-in #en-beta-toggle en Hoy (ra_v1_enarm_incluir_beta, 0 escrituras al cargar)
- Sube cache SW a enarm-v1.14 y autodiagnostico a 75/75 + integridad = 76/76
Uso: python herramientas/parches/patch_enarm_v1.14.py
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
ENARM_HTML = ROOT / "apps" / "enarm" / "index.html"
ENARM_SW = ROOT / "apps" / "enarm" / "sw.js"


def rep(src: str, old: str, new: str, count: int = 1) -> str:
    n = src.count(old)
    if n != count:
        raise AssertionError(f"Se esperaba count={count} para fragmento {old[:70]!r}, encontrado={n}")
    return src.replace(old, new, count)


def main() -> int:
    html = ENARM_HTML.read_text(encoding="utf-8")
    sw = ENARM_SW.read_text(encoding="utf-8")

    if 'const ENARM_CFG = { id: "enarm", version: "1.14"' in html and '"enarm-v1.14"' in sw:
        print("ENARM Assist ya esta en v1.14")
        return 0

    # 1. SW v1.14
    sw = rep(sw, 'const CACHE_NAME = "enarm-v1.13";', 'const CACHE_NAME = "enarm-v1.14";', 1)

    # 2. Version, footer, selftest counters
    html = rep(html, '<span class="spec-pill" id="ver-pill">v1.13</span>', '<span class="spec-pill" id="ver-pill">v1.14</span>', 1)
    html = rep(html, '<b>ENARM Assist <span id="about-ver">v1.13</span>', '<b>ENARM Assist <span id="about-ver">v1.14</span>', 1)
    html = rep(
        html,
        '<div class="app-foot">ENARM Assist v1.13 · Offline · Base aprobada (280 + 66) · Vol. 1–5 en borrador</div>',
        '<div class="app-foot">ENARM Assist v1.14 · Offline · Base aprobada (280 + 66) · Vol. 1–5 en Borrador Beta</div>',
        1
    )
    html = rep(
        html,
        'const ENARM_CFG = { id: "enarm", version: "1.13", cacheName: "enarm-v1.13", prefix: "ra_v1_enarm_", tests: 74, nuevasPorDia: 15, segPorReactivo: 300 * 60 / 280 };',
        'const ENARM_CFG = { id: "enarm", version: "1.14", cacheName: "enarm-v1.14", prefix: "ra_v1_enarm_", tests: 75, nuevasPorDia: 15, segPorReactivo: 300 * 60 / 280 };',
        1
    )
    html = rep(html, '<h4>Autodiagnóstico (74 pruebas)</h4>', '<h4>Autodiagnóstico (75 pruebas)</h4>', 1)
    html = rep(html, '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (74)</button>', '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (75)</button>', 1)

    # 3. S.fV default = "base" + esBorradorBeta / incluirBeta / casosActivosHoy
    html = rep(
        html,
        '    const S = { tab: "hoy", D: null, run: null, sim: null, timer: null, last: 0, fV: "todos", fQ: "", cLim: 60, fT: "todas", fD: "todas", fE: {}, mazo: "todos", dseg: "brecha", review: "incorrectas" };',
        r"""    const S = { tab: "hoy", D: null, run: null, sim: null, timer: null, last: 0, fV: "base", fQ: "", cLim: 60, fT: "todas", fD: "todas", fE: {}, mazo: "todos", dseg: "brecha", review: "incorrectas" };
    function esBorradorBeta(D, c) { return !!(D && D.volDe && c && D.volDe[c.id] && D.volDe[c.id] !== "base"); }
    function incluirBeta() { return !!lsGet(KE("incluir_beta"), false); }
    function casosActivosHoy(D) {
      if (!D || !Array.isArray(D.casos)) return [];
      return incluirBeta() ? D.casos : D.casos.filter((c) => !esBorradorBeta(D, c));
    }""",
        1
    )

    # 4. renderHoy alert with opt-in toggle #en-beta-toggle
    old_hoy_alert = r"""      h += baseAprobada ? '<div class="alert ok" style="margin-top:14px"><b>Banco base aprobado clínicamente por el autor:</b> ' + rxBase + " reactivos y 66 perlas. <b>Volúmenes 1–5 en borrador</b> (" + (Object.keys(D.rx).length - rxBase) + " reactivos y " + (D.perlas.length - 66) + " perlas pendientes de aprobación).</div>" : '<div class="alert info" style="margin-top:14px">Contenido en <b>borrador</b>: ' + D.casos.length + " casos, " + Object.keys(D.rx).length + " reactivos y " + D.perlas.length + " perlas pendientes de aprobación del autor.</div>";"""
    new_hoy_alert = r"""      const rxBeta = Object.keys(D.rx).length - rxBase;
      h += baseAprobada ? '<div class="alert ok" style="margin-top:14px"><b>Banco base aprobado clínicamente:</b> ' + rxBase + " reactivos y 66 perlas listas para estudiar. <br/><label style=\"display:flex;align-items:flex-start;gap:8px;margin-top:8px;cursor:pointer\"><input type=\"checkbox\" id=\"en-beta-toggle\"" + (incluirBeta() ? " checked" : "") + " style=\"width:18px;height:18px;margin-top:2px;accent-color:var(--gold)\" /><span>Incluir <b>Volúmenes 1–5 (Borrador Beta)</b> en bloques rápidos (" + rxBeta + " reactivos pendientes de aprobación)</span></label></div>" : '<div class="alert info" style="margin-top:14px">Contenido en <b>borrador</b>: ' + D.casos.length + " casos, " + Object.keys(D.rx).length + " reactivos y " + D.perlas.length + " perlas pendientes de aprobación del autor.</div>";"""
    html = rep(html, old_hoy_alert, new_hoy_alert, 1)

    # 5. vinetaHtml Beta tag
    old_vin = """    function vinetaHtml(c, extra) {
      return '<div class="vineta"><div class="tags"><span class="tag tag-gold">' + esc(BCORTO[bucketDe(c)]) + '</span><span class="tag">' + esc(c.subtema) + "</span>" + (c.idioma === "en" ? '<span class="tag">EN</span>' : "") + (extra || "") + "</div>" + esc(c.vineta) + "</div>";
    }"""
    new_vin = """    function vinetaHtml(c, extra) {
      const betaTag = esBorradorBeta(S.D, c) ? '<span class="tag" style="background:var(--warn-bg);color:var(--warn-ink);border-color:var(--warn-line)">Borrador Beta</span>' : "";
      return '<div class="vineta"><div class="tags"><span class="tag tag-gold">' + esc(BCORTO[bucketDe(c)]) + '</span><span class="tag">' + esc(c.subtema) + "</span>" + (c.idioma === "en" ? '<span class="tag">EN</span>' : "") + betaTag + (extra || "") + "</div>" + esc(c.vineta) + "</div>";
    }"""
    html = rep(html, old_vin, new_vin, 1)

    # 6. estudiarAhora & bloque rapido use casosActivosHoy(D)
    html = rep(
        html,
        '      startEstudio(itemsDeCasos(barajar(D.casos)).slice(0, 10), "Bloque rápido", "hoy");',
        '      startEstudio(itemsDeCasos(barajar(casosActivosHoy(D))).slice(0, 10), incluirBeta() ? "Bloque rápido (inc. Beta)" : "Bloque rápido (Base aprobada)", "hoy");',
        1
    )
    html = rep(
        html,
        '          if (a === "bloque") startEstudio(itemsDeCasos(barajar(D.casos)).slice(0, 10), "Bloque rápido", "hoy");',
        '          if (a === "bloque") startEstudio(itemsDeCasos(barajar(casosActivosHoy(D))).slice(0, 10), incluirBeta() ? "Bloque rápido (inc. Beta)" : "Bloque rápido (Base aprobada)", "hoy");',
        1
    )

    # 7. VOL_CHIPS & Beta badge in renderCasos()
    html = rep(
        html,
        '    const VOL_CHIPS = [["todos", "Todos"], ["base", "Base (94)"], ["vol1", "Vol. 1"], ["vol2", "Vol. 2"], ["vol3", "Vol. 3"], ["vol4", "Vol. 4"], ["vol5", "Vol. 5"]];',
        '    const VOL_CHIPS = [["base", "Aprobado (94)"], ["todos", "Todos (inc. Beta)"], ["vol1", "Vol. 1 (Beta)"], ["vol2", "Vol. 2 (Beta)"], ["vol3", "Vol. 3 (Beta)"], ["vol4", "Vol. 4 (Beta)"], ["vol5", "Vol. 5 (Beta)"]];',
        1
    )
    html = rep(
        html,
        '(esGpcNom(c) ? " · GPC/NOM" : "") + \'</span></span><svg class="ic"><use href="#i-right"/></svg></button>\';',
        '(esGpcNom(c) ? " · GPC/NOM" : "") + (esBorradorBeta(D, c) ? " · Borrador Beta" : "") + \'</span></span><svg class="ic"><use href="#i-right"/></svg></button>\';',
        1
    )

    # 8. Bind #en-beta-toggle change event
    html = rep(
        html,
        '      $("btn-theme").addEventListener("click", toggleTheme);',
        '      $("btn-theme").addEventListener("click", toggleTheme);\n      $("hoy-body").addEventListener("change", (e) => { if (e.target && e.target.id === "en-beta-toggle") { lsSet(KE("incluir_beta"), !!e.target.checked); renderHoy(); } });',
        1
    )

    # 9. Add self-test 74 (base approved default vs Beta opt-in) and shift meta test to 75
    old_st_74 = """        await t("74. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración", () => {"""
    new_st_74_75 = """        await t("74. Separación v1.14: filtro inicial base aprobada (94 casos / 280 reactivos) y Vol. 1–5 marcados Beta", () => {
          if (!S.D) return false;
          store.removeItem(KE("incluir_beta"));
          const activosBase = casosActivosHoy(S.D);
          const rxBaseN = activosBase.reduce((a, c) => a + c.reactivos.length, 0);
          const v1Case = S.D.casos.find((c) => S.D.volDe[c.id] === "vol1");
          const baseCase = S.D.casos.find((c) => S.D.volDe[c.id] === "base");
          return S.fV === "base" && activosBase.length === 94 && rxBaseN === 280 && !!v1Case && esBorradorBeta(S.D, v1Case) && !!baseCase && !esBorradorBeta(S.D, baseCase);
        });
        await t("75. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración", () => {"""
    html = rep(html, old_st_74, new_st_74_75, 1)

    ENARM_HTML.write_text(html, encoding="utf-8")
    ENARM_SW.write_text(sw, encoding="utf-8")
    print("OK: ENARM Assist actualizado a v1.14")
    return 0


if __name__ == "__main__":
    sys.exit(main())
