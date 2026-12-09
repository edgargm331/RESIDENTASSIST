"""Parche idempotente para actualizar ENARM Assist de v1.14 a v1.15:
- Banco ENARM completo aprobado (547 casos / 1,708 reactivos / 1,146 perlas SM-2, 0 POR PRECISAR)
- Filtro inicial S.fV = "todos" (547 casos) y esBorradorBeta dinamico segun estado aprobado del banco
- Actualiza cacheName a "enarm-v1.15" y autoprueba 74
Uso: python herramientas/parches/patch_enarm_v1.15.py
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

    if 'version: "1.15"' in html and 'CACHE_NAME = "enarm-v1.15"' in sw and "todosAprobados" in html:
        print("ENARM Assist ya esta en v1.15")
        return 0

    sw = rep(sw, 'const CACHE_NAME = "enarm-v1.14";', 'const CACHE_NAME = "enarm-v1.15";', 1)

    html = rep(
        html,
        '<p class="cfg-help"><b>ENARM Assist <span id="about-ver">v1.14</span> · Parte de Resident Assist.</b></p>',
        '<p class="cfg-help"><b>ENARM Assist <span id="about-ver">v1.15</span> · Parte de Resident Assist.</b></p>',
        1
    )
    html = rep(
        html,
        '<div class="app-foot">ENARM Assist v1.14 · Offline · Base aprobada (280 + 66) · Vol. 1–5 en Borrador Beta</div>',
        '<div class="app-foot">ENARM Assist v1.15 · Offline · 547 casos · 1,708 reactivos · 1,146 perlas aprobadas</div>',
        1
    )
    html = rep(
        html,
        'const ENARM_CFG = { id: "enarm", version: "1.14", cacheName: "enarm-v1.14", prefix: "ra_v1_enarm_", tests: 75, nuevasPorDia: 15, segPorReactivo: 300 * 60 / 280 };',
        'const ENARM_CFG = { id: "enarm", version: "1.15", cacheName: "enarm-v1.15", prefix: "ra_v1_enarm_", tests: 75, nuevasPorDia: 15, segPorReactivo: 300 * 60 / 280 };',
        1
    )

    old_state_helpers = """    const S = { tab: "hoy", D: null, run: null, sim: null, timer: null, last: 0, fV: "base", fQ: "", cLim: 60, fT: "todas", fD: "todas", fE: {}, mazo: "todos", dseg: "brecha", review: "incorrectas" };
    function esBorradorBeta(D, c) { return !!(D && D.volDe && c && D.volDe[c.id] && D.volDe[c.id] !== "base"); }"""
    new_state_helpers = """    const S = { tab: "hoy", D: null, run: null, sim: null, timer: null, last: 0, fV: "todos", fQ: "", cLim: 60, fT: "todas", fD: "todas", fE: {}, mazo: "todos", dseg: "brecha", review: "incorrectas" };
    function esBorradorBeta(D, c) {
      if (!D || !c || !Array.isArray(D.bancos)) return false;
      const vol = D.volDe && D.volDe[c.id];
      if (!vol || vol === "base") return false;
      return !D.bancos.some((b) => VOL_MOD[b.modulo] === vol && b.estado === "aprobado");
    }"""
    html = rep(html, old_state_helpers, new_state_helpers, 1)

    old_hoy_alert = r"""      const rxBeta = Object.keys(D.rx).length - rxBase;
      h += baseAprobada ? '<div class="alert ok" style="margin-top:14px"><b>Banco base aprobado clínicamente:</b> ' + rxBase + " reactivos y 66 perlas listas para estudiar. <br/><label style=\"display:flex;align-items:flex-start;gap:8px;margin-top:8px;cursor:pointer\"><input type=\"checkbox\" id=\"en-beta-toggle\"" + (incluirBeta() ? " checked" : "") + " style=\"width:18px;height:18px;margin-top:2px;accent-color:var(--gold)\" /><span>Incluir <b>Volúmenes 1–5 (Borrador Beta)</b> en bloques rápidos (" + rxBeta + " reactivos pendientes de aprobación)</span></label></div>" : '<div class="alert info" style="margin-top:14px">Contenido en <b>borrador</b>: ' + D.casos.length + " casos, " + Object.keys(D.rx).length + " reactivos y " + D.perlas.length + " perlas pendientes de aprobación del autor.</div>";"""
    new_hoy_alert = r"""      const rxBeta = Object.keys(D.rx).length - rxBase;
      const todosAprobados = D.bancos.length >= 10 && D.bancos.every((b) => b.estado === "aprobado") && (D.perlasBancos || []).every((pf) => pf.estado === "aprobado");
      h += todosAprobados
        ? '<div class="alert ok" style="margin-top:14px"><b>Banco ENARM completo aprobado clínicamente:</b> ' + D.casos.length + " casos, " + Object.keys(D.rx).length + " reactivos y " + D.perlas.length + " perlas SM-2 listas para estudiar (0 pendientes).</div>"
        : (baseAprobada ? '<div class="alert ok" style="margin-top:14px"><b>Banco base aprobado clínicamente:</b> ' + rxBase + " reactivos y 66 perlas listas para estudiar. <br/><label style=\"display:flex;align-items:flex-start;gap:8px;margin-top:8px;cursor:pointer\"><input type=\"checkbox\" id=\"en-beta-toggle\"" + (incluirBeta() ? " checked" : "") + " style=\"width:18px;height:18px;margin-top:2px;accent-color:var(--gold)\" /><span>Incluir <b>Volúmenes 1–5 (Borrador Beta)</b> en bloques rápidos (" + rxBeta + " reactivos pendientes de aprobación)</span></label></div>" : '<div class="alert info" style="margin-top:14px">Contenido en <b>borrador</b>: ' + D.casos.length + " casos, " + Object.keys(D.rx).length + " reactivos y " + D.perlas.length + " perlas pendientes de aprobación del autor.</div>");"""
    html = rep(html, old_hoy_alert, new_hoy_alert, 1)

    html = rep(
        html,
        'const VOL_CHIPS = [["base", "Aprobado (94)"], ["todos", "Todos (inc. Beta)"], ["vol1", "Vol. 1 (Beta)"], ["vol2", "Vol. 2 (Beta)"], ["vol3", "Vol. 3 (Beta)"], ["vol4", "Vol. 4 (Beta)"], ["vol5", "Vol. 5 (Beta)"]];',
        'const VOL_CHIPS = [["todos", "Todos (547)"], ["base", "Base (94)"], ["vol1", "Vol. 1 (91)"], ["vol2", "Vol. 2 (91)"], ["vol3", "Vol. 3 (91)"], ["vol4", "Vol. 4 (90)"], ["vol5", "Vol. 5 (90)"]];',
        1
    )

    old_st_71 = """        await t("71. Bancos v1.13: 6 bancos base aprobados (280 reactivos + 66 perlas), Vol. 1–5 en borrador sin sesgo y anclas base", () => {
          if (!S.D) return false;
          const sg = SCH.sesgoCorrectas(S.D.bancos);
          const baseCasos = S.D.bancos.filter((b) => !VOL_MOD[b.modulo]);
          const volCasos = S.D.bancos.filter((b) => !!VOL_MOD[b.modulo]);
          const pBase = (S.D.perlasBancos || []).find((p) => (p.perlas || []).length === 66);
          const pVol = (S.D.perlasBancos || []).find((p) => (p.perlas || []).length > 66);
          const baseOk = baseCasos.length === 5 && baseCasos.every((b) => b.estado === "aprobado" && b.aprobado === "2026-12-09" && !/POR PRECISAR/.test(JSON.stringify(b))) &&
            !!pBase && pBase.estado === "aprobado" && pBase.aprobado === "2026-12-09" && !/POR PRECISAR/.test(JSON.stringify(pBase));
          const volBorrador = volCasos.length === 5 && volCasos.every((b) => b.estado === "borrador" && b.aprobado === null) &&
            !!pVol && pVol.estado === "borrador" && pVol.aprobado === null;
          const acg = S.D.rx.enarm_mi_c025_r2, pcm = S.D.rx.enarm_pedi_c020_r3, sep = S.D.rx.enarm_gyo_c019_r2;
          return S.D.casos.length === 547 && sg.total === 1708 && S.D.perlas.length === 1146 && baseOk && volBorrador && sg.sesgo === false && sg.conteo.join("/") === "441/459/424/384" &&"""
    new_st_71 = """        await t("71. Bancos v1.15: 12 JSON (base + Vol. 1–5 + perlas) 100 % aprobados, sin sesgo ni POR PRECISAR y anclas clínicas", () => {
          if (!S.D) return false;
          const sg = SCH.sesgoCorrectas(S.D.bancos);
          const baseCasos = S.D.bancos.filter((b) => !VOL_MOD[b.modulo]);
          const volCasos = S.D.bancos.filter((b) => !!VOL_MOD[b.modulo]);
          const pBase = (S.D.perlasBancos || []).find((p) => (p.perlas || []).length === 66);
          const pVol = (S.D.perlasBancos || []).find((p) => (p.perlas || []).length > 66);
          const baseOk = baseCasos.length === 5 && baseCasos.every((b) => b.estado === "aprobado" && b.aprobado === "2026-12-09" && !/POR PRECISAR/.test(JSON.stringify(b))) &&
            !!pBase && pBase.estado === "aprobado" && pBase.aprobado === "2026-12-09" && !/POR PRECISAR/.test(JSON.stringify(pBase));
          const volAprobados = volCasos.length === 5 && volCasos.every((b) => b.estado === "aprobado" && b.aprobado === "2026-12-09" && !/POR PRECISAR/.test(JSON.stringify(b))) &&
            !!pVol && pVol.estado === "aprobado" && pVol.aprobado === "2026-12-09" && !/POR PRECISAR/.test(JSON.stringify(pVol));
          const acg = S.D.rx.enarm_mi_c025_r2, pcm = S.D.rx.enarm_pedi_c020_r3, sep = S.D.rx.enarm_gyo_c019_r2;
          return S.D.casos.length === 547 && sg.total === 1708 && S.D.perlas.length === 1146 && baseOk && volAprobados && sg.sesgo === false && sg.conteo.join("/") === "441/459/424/384" &&"""
    html = rep(html, old_st_71, new_st_71, 1)

    old_st_74 = """        await t("74. Separación v1.14: filtro inicial base aprobada (94 casos / 280 reactivos) y Vol. 1–5 marcados Beta", () => {
          if (!S.D) return false;
          store.removeItem(KE("incluir_beta"));
          const activosBase = casosActivosHoy(S.D);
          const rxBaseN = activosBase.reduce((a, c) => a + c.reactivos.length, 0);
          const v1Case = S.D.casos.find((c) => S.D.volDe[c.id] === "vol1");
          const baseCase = S.D.casos.find((c) => S.D.volDe[c.id] === "base");
          return S.fV === "base" && activosBase.length === 94 && rxBaseN === 280 && !!v1Case && esBorradorBeta(S.D, v1Case) && !!baseCase && !esBorradorBeta(S.D, baseCase);
        });"""
    new_st_74 = """        await t("74. ENARM v1.15 completo aprobado: 547 casos / 1,708 reactivos / 1,146 perlas y filtro inicial todos", () => {
          if (!S.D) return false;
          const activos = casosActivosHoy(S.D);
          const rxN = activos.reduce((a, c) => a + c.reactivos.length, 0);
          const v1Case = S.D.casos.find((c) => S.D.volDe[c.id] === "vol1");
          const baseCase = S.D.casos.find((c) => S.D.volDe[c.id] === "base");
          return S.fV === "todos" && activos.length === 547 && rxN === 1708 && S.D.perlas.length === 1146 && !!v1Case && !esBorradorBeta(S.D, v1Case) && !!baseCase && !esBorradorBeta(S.D, baseCase);
        });"""
    html = rep(html, old_st_74, new_st_74, 1)

    ENARM_HTML.write_text(html, encoding="utf-8")
    ENARM_SW.write_text(sw, encoding="utf-8")
    print("OK: ENARM Assist actualizado a v1.15")
    return 0


if __name__ == "__main__":
    sys.exit(main())
