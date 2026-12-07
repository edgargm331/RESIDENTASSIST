# Cx v1.13 fix1: Parkland sin "todo en 1 h" ni "0 mL/h" (ATLS 10.ª ed., 2018). No sube versión.
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:90], c, n); return s.replace(a, b)

H = os.path.join(ROOT, "apps", "cx", "index.html")
s = rd(H)
assert "\r\n" not in s

# 1) computeParkland
old_fn = s[s.index("      function computeParkland("):s.index("      function calcLiq() {")]
assert old_fn.count("\n") == 11
s = rep(s, old_fn, r'''      function computeParkland(peso, scq, hrsElapsed, yaMl) {
        if (!Number.isFinite(peso) || peso <= 0 || !Number.isFinite(scq) || scq <= 0) return null;
        const total24 = 2 * peso * scq;                 // adultos 2 mL/kg/%SCQ (ATLS 10.ª ed., 2018)
        const first8 = total24 / 2;
        const yaVacio = !Number.isFinite(yaMl);
        const ya = !yaVacio && yaMl > 0 ? yaMl : 0;
        const h = Number.isFinite(hrsElapsed) ? Math.min(24, Math.max(0, hrsElapsed)) : 0;
        const asume0 = yaVacio && h >= 2;
        // Llegada tardía: no reponer de golpe lo atrasado; nunca todo en 1 h (DECISIONES-MEDICO fila 50).
        const fuera = h >= 22;                         // quedan < 2 h para la hora 24: no se calcula tasa
        const tardia = h >= 6 && h < 22;               // quedan < 2 h para la hora 8 (o ya pasó): sin fase de 8 h
        const fase8 = h < 6;
        const meta = fase8 ? first8 : total24;
        const superada = !fuera && ya >= meta;
        const pendiente = fuera ? null : Math.max(0, meta - ya);
        const remH = fuera ? null : (fase8 ? 8 : 24) - h;
        const rate = fuera || superada ? null : pendiente / remH;
        const sig16 = fase8 ? (ya > first8 ? (total24 - ya) / 16 : first8 / 16) : null;
        return { total24, first8, ya, h, yaVacio, asume0, pendiente, fase8, tardia, fuera, superada, exceso: superada ? ya - meta : 0, remH, rate, rateFirst8: rate, rateNext16: sig16 !== null && sig16 > 0 ? sig16 : null };
      }
      function parklandTexto(pk, html) {
        const b = (t) => html ? "<strong>" + t + "</strong>" : t, r = (x) => Math.round(x), rh = (x) => Math.round(x * 10) / 10;
        let t = "Total 24 h = " + b(r(pk.total24) + " mL") + " de Ringer Lactato (2 mL/kg/%SCQ, adulto). ";
        if (pk.asume0) t += "Se asume 0 mL ya administrados. ";
        if (pk.fuera) return t + "Fuera de la ventana útil de Parkland: titular por diuresis (0.5 mL/kg/h adulto; 1 mL/kg/h niño < 30 kg). Ya administrado: " + r(pk.ya) + " mL.";
        if (pk.tardia) t += "Llegada tardía: no reponer de golpe lo atrasado; el pendiente se reparte hasta la hora 24 y se titula por diuresis. ";
        t += (pk.fase8 ? "Primeras 8 h: " + r(pk.first8) + " mL; " : "Total 24 h: ") + "ya administrado: " + r(pk.ya) + " mL. ";
        if (pk.superada) t += "Ya se superó la meta (+" + r(pk.exceso) + " mL): no suspender líquidos; bajar la tasa y titular por diuresis; vigilar sobrerreanimación.";
        else t += "Pendiente " + r(pk.pendiente) + " mL a " + b(r(pk.rate) + " mL/h") + " en las " + rh(pk.remH) + " h que faltan hasta la hora " + (pk.fase8 ? "8" : "24") + ".";
        if (pk.fase8 && pk.rateNext16 !== null) t += " Siguientes 16 h: " + b(r(pk.rateNext16) + " mL/h") + ".";
        return t;
      }
''')

# 2) calcLiq
s = rep(s, 'hrs = parseFloat($("liq-hrs").value) || 0, ya = parseFloat($("liq-ya").value) || 0;',
           'hrs = parseFloat($("liq-hrs").value) || 0, ya = parseFloat($("liq-ya").value);')
s = rep(s, '''$("liq-pk-sub").textContent = pk ? Math.round(pk.rate) + " mL/h (próx. " + (Math.round(pk.remH * 10) / 10) + "h)" : "Hartmann 2 mL/kg/%";''',
           '''$("liq-pk-sub").textContent = pk ? (pk.fuera ? "Titular por diuresis" : pk.superada ? "Meta superada: titular" : Math.round(pk.rate) + " mL/h (próx. " + (Math.round(pk.remH * 10) / 10) + "h)") : "Hartmann 2 mL/kg/%";''')

i = s.index('          ? "<strong>Parkland (" + p + " kg · "')
j = s.index('          : "<strong>Mantenimiento basal', i)
s = rep(s, s[i:j], '''          ? "<strong>Parkland (" + p + " kg · " + scq + " % SCQ):</strong> " + parklandTexto(pk, true) +
          " <strong>Titular por diuresis:</strong> 0.5 mL/kg/h adulto; 1 mL/kg/h niño &lt; 30 kg. Niños: 3 mL/kg/%SCQ; quemadura eléctrica: 4 mL/kg/%SCQ (esta calculadora usa 2 mL/kg). ATLS 10.ª ed. (2018)."
''')
i = s.index('          ? "Reanimación Parkland (" + p')
j = s.index('          : "Líquidos basales (Holliday-Segar', i)
s = rep(s, s[i:j], '''          ? "Reanimación Parkland (" + p + " kg, " + scq + "% SCQ): " + parklandTexto(pk, false) + " Titular por diuresis 0.5 mL/kg/h adulto (1 mL/kg/h niño < 30 kg); niños 3 mL/kg/%SCQ. ATLS 10.ª ed. (2018)."
''')

# 3) rótulo y aviso del campo
s = rep(s, 'Volumen ya administrado (mL, opcional)<input', 'Volumen ya administrado desde la quemadura, incluido el prehospitalario (mL)<input')

# 4) pruebas
i = s.index('          ["v1.13 Parkland 70 kg 40 % SCQ, 7 h, 2000 mL dados')
j = s.index('\n', i) + 1
new_tests = r'''          ["v1.13 Parkland 70 kg 40 % SCQ, 7 h, 2000 mL dados: sin fase de 8 h, pendiente 3600 mL en 17 h ≈ 212 mL/h con aviso de llegada tardía; nunca todo en 1 h", () => { const k = computeParkland(70, 40, 7, 2000), m = computeParkland(70, 40, 10, 2800), t = parklandTexto(k, false); return k.total24 === 5600 && k.tardia && !k.fase8 && k.pendiente === 3600 && k.remH === 17 && Math.round(k.rate) === 212 && t.indexOf("Llegada tardía") !== -1 && !m.fase8 && m.pendiente === 2800 && m.remH === 14 && Math.round(m.rate) === 200; }],
          ["v1.13 Parkland 70 kg 40 % SCQ, 4 h, 3000 mL dados: «ya se superó la meta» (+200 mL), no suspender, 16 h siguientes ≈ 163 mL/h y nunca «0 mL/h»", () => { const k = computeParkland(70, 40, 4, 3000), t = parklandTexto(k, false); return k.superada && k.exceso === 200 && k.rate === null && Math.round(k.rateNext16) === 163 && t.indexOf("Ya se superó la meta (+200 mL)") !== -1 && t.indexOf("no suspender líquidos") !== -1 && t.indexOf("0 mL/h") === -1; }],
          ["v1.13 Parkland 70 kg 40 % SCQ, 23 h: fuera de la ventana útil, sin tasa, titular por diuresis; sin ya administrado a ≥ 2 h se asume 0 mL", () => { const k = computeParkland(70, 40, 23, 0), a = computeParkland(70, 40, 3, NaN), t = parklandTexto(k, false); return k.fuera && k.rate === null && t.indexOf("Fuera de la ventana útil de Parkland") !== -1 && t.indexOf("mL/h</") === -1 && a.asume0 && parklandTexto(a, false).indexOf("Se asume 0 mL ya administrados") !== -1 && !computeParkland(70, 40, 1, NaN).asume0; }],
'''
s = rep(s, s[i:j], new_tests)

# 5) contador 55 -> 57
s = rep(s, "Autodiagnóstico determinístico (55 pruebas)", "Autodiagnóstico determinístico (57 pruebas)")
s = rep(s, "Ejecutar pruebas (55)", "Ejecutar pruebas (57)")
s = rep(s, "AJUSTES: MÓDULOS, PUENTE, RESPALDO AES-GCM & 55 PRUEBAS", "AJUSTES: MÓDULOS, PUENTE, RESPALDO AES-GCM & 57 PRUEBAS")
s = rep(s, "// 55 Pruebas Determinísticas Quirúrgicas", "// 57 Pruebas Determinísticas Quirúrgicas")
wr(H, s)
print("ok cx v1.13 fix1 (57 pruebas)")
