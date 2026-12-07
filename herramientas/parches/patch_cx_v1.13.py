# Cx Assist v1.12 -> v1.13: Parkland corregido (hallazgo A1 de docs/AUDITORIA-FASE4.md).
# DECISIONES-MEDICO fila 50 (6 dic 2026, "Si, apruebalos"): adultos 2 mL/kg/%SCQ (ATLS 10.a ed., 2018); ninos 3 y electricas 4 (nota visible,
# la calculadora no distingue edad ni mecanismo); la mitad en las primeras 8 h MENOS lo ya administrado, repartida en las horas que faltan
# (minimo 1 h); con >= 8 h, el resto del total de 24 h en las horas que faltan hasta la hora 24. Campo opcional "ya administrado" (mL, vacio = 0).
# Sin cambios en otras dosis ni claves de localStorage. 54 -> 55 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol, bump

H = os.path.join(ROOT, "apps", "cx", "index.html"); W = os.path.join(ROOT, "apps", "cx", "sw.js")
s = rd(H)
LF = "\r\n" if "\r\n" in s else "\n"


def R(a, b, n=1):
    global s
    s = rep(s, a.replace("\n", LF), b.replace("\n", LF), n)


# --- HTML: campo opcional y rotulos
R('Horas transcurridas desde quemadura (0–8 h)<input type="number" id="liq-hrs" step="0.5" min="0" max="24" value="0" /></label>',
  'Horas transcurridas desde quemadura (0–24 h)<input type="number" id="liq-hrs" step="0.5" min="0" max="24" value="0" /></label>\n'
  '              <label class="field" style="margin-top:10px">Volumen ya administrado (mL, opcional)<input type="number" id="liq-ya" inputmode="decimal" step="50" min="0" placeholder="0" /></label>')
R('id="liq-pk-sub">Hartmann 4 mL/kg/%</div>', 'id="liq-pk-sub">Hartmann 2 mL/kg/%</div>')
R('Fórmula de Parkland (Baxter 1968): 4 mL × kg × %SCQ (50 % en primeras 8 h desde el evento, 50 % siguientes 16 h; titular a diuresis 0.5–1 mL/kg/h). Holliday-Segar (1957).',
  'Parkland (ATLS 10.ª ed., 2018): adultos 2 mL × kg × %SCQ; niños 3 mL/kg/%SCQ; quemadura eléctrica 4 mL/kg/%SCQ (la calculadora usa 2 mL/kg). '
  '50 % en las primeras 8 h desde la quemadura menos lo ya administrado; el resto en las 16 h siguientes. Titular por diuresis: 0.5 mL/kg/h adulto, 1 mL/kg/h niño &lt; 30 kg. Holliday-Segar (1957).')

# --- JS: fórmula
R('''      function computeParkland(peso, scq, hrsElapsed) {
        if (!Number.isFinite(peso) || peso <= 0 || !Number.isFinite(scq) || scq <= 0) return null;
        const total24 = 4 * peso * scq;
        const first8 = total24 / 2;
        const remH = Math.max(1, 8 - (Number.isFinite(hrsElapsed) ? Math.min(7, Math.max(0, hrsElapsed)) : 0));
        return { total24, first8, rateFirst8: first8 / remH, rateNext16: (total24 / 2) / 16, remH };
      }''',
  '''      function computeParkland(peso, scq, hrsElapsed, yaMl) {
        if (!Number.isFinite(peso) || peso <= 0 || !Number.isFinite(scq) || scq <= 0) return null;
        const total24 = 2 * peso * scq;                 // adultos 2 mL/kg/%SCQ (ATLS 10.ª ed., 2018)
        const first8 = total24 / 2;
        const ya = Number.isFinite(yaMl) && yaMl > 0 ? yaMl : 0;
        const h = Number.isFinite(hrsElapsed) ? Math.min(24, Math.max(0, hrsElapsed)) : 0;
        const fase8 = h < 8;
        const pendiente = Math.max(0, (fase8 ? first8 : total24) - ya);
        const remH = Math.max(1, (fase8 ? 8 : 24) - h);
        return { total24, first8, ya, pendiente, fase8, remH, rate: pendiente / remH, rateFirst8: pendiente / remH, rateNext16: (total24 / 2) / 16 };
      }''')
R('''        const p = parseFloat($("liq-peso").value), scq = parseFloat($("liq-scq").value) || 0, hrs = parseFloat($("liq-hrs").value) || 0;
        const hs = computeHollidaySegar(p), pk = computeParkland(p, scq, hrs);''',
  '''        const p = parseFloat($("liq-peso").value), scq = parseFloat($("liq-scq").value) || 0, hrs = parseFloat($("liq-hrs").value) || 0, ya = parseFloat($("liq-ya").value) || 0;
        const hs = computeHollidaySegar(p), pk = computeParkland(p, scq, hrs, ya);''')
R('Math.round(pk.rateFirst8) + " mL/h (próx. " + pk.remH + "h)" : "Hartmann 4 mL/kg/%";',
  'Math.round(pk.rate) + " mL/h (próx. " + (Math.round(pk.remH * 10) / 10) + "h)" : "Hartmann 2 mL/kg/%";')
R('''Total 24 h = <strong>" + Math.round(pk.total24) + " mL</strong> de Ringer Lactato. Primeras 8 h: " + Math.round(pk.first8) + " mL (a <strong>" + Math.round(pk.rateFirst8) + " mL/h</strong> en las " + pk.remH + " h restantes); siguientes 16 h: <strong>" + Math.round(pk.rateNext16) + " mL/h</strong>. Titular a diuresis 0.5–1 mL/kg/h."''',
  '''Total 24 h = <strong>" + Math.round(pk.total24) + " mL</strong> de Ringer Lactato (2 mL/kg/%SCQ, adulto). " + (pk.fase8
            ? "Primeras 8 h: " + Math.round(pk.first8) + " mL; ya administrado: " + Math.round(pk.ya) + " mL; pendiente " + Math.round(pk.pendiente) + " mL a <strong>" + Math.round(pk.rate) + " mL/h</strong> en las " + (Math.round(pk.remH * 10) / 10) + " h que faltan hasta la hora 8; siguientes 16 h: <strong>" + Math.round(pk.rateNext16) + " mL/h</strong>."
            : "Ya pasaron 8 h: resto de las 24 h = " + Math.round(pk.pendiente) + " mL (total − " + Math.round(pk.ya) + " mL ya administrados) a <strong>" + Math.round(pk.rate) + " mL/h</strong> en las " + (Math.round(pk.remH * 10) / 10) + " h que faltan hasta la hora 24.") +
          " <strong>Titular por diuresis:</strong> 0.5 mL/kg/h adulto; 1 mL/kg/h niño &lt; 30 kg. Niños: 3 mL/kg/%SCQ; quemadura eléctrica: 4 mL/kg/%SCQ (esta calculadora usa 2 mL/kg). ATLS 10.ª ed. (2018)."''')
R('''" mL Hartmann/24h (" + Math.round(pk.rateFirst8) + " mL/h primeras " + pk.remH + "h; " + Math.round(pk.rateNext16) + " mL/h siguientes 16h)."''',
  '''" mL Hartmann/24h (2 mL/kg/%SCQ; ya administrado " + Math.round(pk.ya) + " mL; " + Math.round(pk.rate) + " mL/h durante " + (Math.round(pk.remH * 10) / 10) + " h hasta la hora " + (pk.fase8 ? "8" : "24") + (pk.fase8 ? "; " + Math.round(pk.rateNext16) + " mL/h siguientes 16h" : "") + "). Titular por diuresis 0.5 mL/kg/h adulto (1 mL/kg/h niño < 30 kg); niños 3 mL/kg/%SCQ. ATLS 10.ª ed. (2018)."''')
R('["liq-peso", "liq-scq", "liq-hrs"].forEach', '["liq-peso", "liq-scq", "liq-hrs", "liq-ya"].forEach')

# --- Pruebas (se reemplazan las 2 de Parkland con 4 mL/kg y se agrega 1: 54 -> 55 con la tercera)
R('''          ["Parkland 70 kg 30% SCQ = 8400 mL", () => computeParkland(70, 30, 0).total24 === 8400],
          ["Parkland ajusta tasa con 2 h transcurridas", () => Math.round(computeParkland(70, 30, 2).rateFirst8) === 700],''',
  '''          ["v1.13 Parkland adulto 2 mL/kg/%SCQ: 70 kg 30 % SCQ = 4200 mL; con 2 h transcurridas, 2100 mL en 6 h = 350 mL/h", () => { const k = computeParkland(70, 30, 2, 0); return k.total24 === 4200 && Math.round(k.rate) === 350; }],
          ["v1.13 Parkland 70 kg 40 % SCQ, 3 h, 0 mL dados: 2800 mL en 5 h = 560 mL/h", () => { const k = computeParkland(70, 40, 3, 0); return k.total24 === 5600 && k.first8 === 2800 && k.remH === 5 && Math.round(k.rate) === 560; }],
          ["v1.13 Parkland 70 kg 40 % SCQ, 7 h, 2000 mL dados: pendiente 800 mL en 1 h; con ≥ 8 h reparte el resto de 24 h", () => { const k = computeParkland(70, 40, 7, 2000), m = computeParkland(70, 40, 10, 2800); return k.total24 === 5600 && k.first8 === 2800 && k.pendiente === 800 && k.remH === 1 && Math.round(k.rate) === 800 && !m.fase8 && m.pendiente === 2800 && m.remH === 14 && Math.round(m.rate) === 200; }],''')

# --- Versión y contadores
s = bump(s, [
    ("<strong>Cx Assist v1.12</strong>", "<strong>Cx Assist v1.13</strong>"), ('Cx Assist v1.12 · Tema "Base44"', 'Cx Assist v1.13 · Tema "Base44"'),
    ("Ajustes · Cx Assist v1.12", "Ajustes · Cx Assist v1.13"), ('<span class="spec-pill">CX · v1.12</span>', '<span class="spec-pill">CX · v1.13</span>'),
    ('version: "1.12", prefix: "ra_v1_"', 'version: "1.13", prefix: "ra_v1_"'),
    ("Autodiagnóstico determinístico (54 pruebas)", "Autodiagnóstico determinístico (55 pruebas)"), ("Ejecutar pruebas (54)", "Ejecutar pruebas (55)"),
    ("& 54 PRUEBAS", "& 55 PRUEBAS"), ("// 54 Pruebas Determinísticas", "// 55 Pruebas Determinísticas"),
])
wr(H, s)
w = rd(W)
w = rep(w, "Cx Assist v1.12 (Núcleo", "Cx Assist v1.13 (Núcleo")
w = rep(w, 'const CACHE_NAME = "cx-assist-v1.12";', 'const CACHE_NAME = "cx-assist-v1.13";')
wr(W, w)
print("ok cx v1.13 (55 pruebas)")
