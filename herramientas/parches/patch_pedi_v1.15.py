# Pedi Assist v1.14 -> v1.15: azitromicina en OMA y NAC con alergia a betalactámicos, pauta de dos fases.
# DECISIONES-MEDICO filas 56 (A7) y 57 (A8): 10 mg/kg el día 1 (máx. 500 mg) y 5 mg/kg/día los días 2-5 (máx. 250 mg), 5 días.
# No cambia la azitromicina de faringitis ni ninguna otra dosis. 62 -> 63 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import rd, wr, rep, eol, bump, ROOT

H = os.path.join(ROOT, "apps", "pedi", "index.html"); W = os.path.join(ROOT, "apps", "pedi", "sw.js")
s = rd(H)

# 1. Protocolos OMA y NAC (solo con alergia a betalactámicos)
s = rep(s, 'const it = (key, dias, nota = "") => ({ key, dias, nota });',
        'const it = (key, dias, nota = "", pauta5 = false) => (pauta5 ? { key, dias, nota, pauta5: true } : { key, dias, nota });')
s = rep(s, 'const items = [it(abx, dias), it(paraKey, 5)];',
        'const items = [c.alergiaBL ? it("azitromicina", 5, "", true) : it(abx, dias), it(paraKey, 5)];')
s = rep(s, '→ Amoxicilina/Clavulanato 90 mg/kg/día.\\n• Analgesia obligatoria desde la primera consulta.";',
        '→ Amoxicilina/Clavulanato 90 mg/kg/día." + (c.alergiaBL ? "\\n• Alergia a betalactámicos: Azitromicina 10 mg/kg el día 1 (máx. 500 mg) y 5 mg/kg/día los días 2–5 (máx. 250 mg), 5 días en total. AAP 2013 prefiere cefalosporina si la alergia no es grave." : "") + "\\n• Analgesia obligatoria desde la primera consulta.";')
s = rep(s, eol(s, 'const abx = c.alergiaBL ? "azitromicina" : "amoxi_500_oma";\n          const items = [it(abx, 5), it(paraKey, 5)];'),
        eol(s, 'const abx = c.alergiaBL ? "azitromicina" : "amoxi_500_oma";\n          const items = [c.alergiaBL ? it("azitromicina", 5, "", true) : it(abx, 5), it(paraKey, 5)];'))
s = rep(s, '(en escolares con sospecha atípica valorar Azitromicina).\\n• Reevaluación obligatoria a las 48 horas.";',
        '(en escolares con sospecha atípica valorar Azitromicina)." + (c.alergiaBL ? "\\n• Alergia a betalactámicos: Azitromicina 10 mg/kg el día 1 (máx. 500 mg) y 5 mg/kg/día los días 2–5 (máx. 250 mg), 5 días en total (IDSA/PIDS 2011)." : "") + "\\n• Reevaluación obligatoria a las 48 horas.";')

# 2. Cálculo y texto de la receta
helper = '''      // v1.15: pauta de dos fases de azitromicina (alergia BL en OMA/NAC): día 1 10 mg/kg (máx. 500), días 2–5 5 mg/kg (máx. 250)
      function azitroFases(peso) {
        const d1 = Math.min(peso * 10, 500), d2 = Math.min(peso * 5, 250);
        const ml1 = (d1 * 5) / 200, ml2 = (d2 * 5) / 200;
        return { d1, d2, ml1, ml2, totalMl: Math.ceil(ml1 + 4 * ml2) };
      }
      function azitroMl(n) { return String(Math.round(n * 100) / 100); }
      function isPauta5(it) { return !!(it && it.pauta5 && it.key === "azitromicina"); }

      function formatRxItem(item, ctx) {'''
s = rep(s, eol(s, '      function formatRxItem(item, ctx) {'), eol(s, helper))
fmt = '''        if (isPauta5(item) && !r.textOnly) {
          const f = azitroFases(ctx.peso);
          const l5 = "Administrar " + azitroMl(f.ml1) + " mL [" + Math.round(f.d1) + " mg] por vía oral una vez al día el día 1; después " + azitroMl(f.ml2) + " mL [" + Math.round(f.d2) + " mg] una vez al día los días 2 a 5 (5 días en total)" + (item.nota ? ", " + item.nota : "") + ".";
          return { title: r.m.gen.toUpperCase() + " — " + r.m.pres, line: l5, total: "Volumen total estimado: ~" + f.totalMl + " mL (verificar presentación del frasco).", warns: [...r.warns] };
        }
        const mlTxt = round1(r.ml).toFixed(1) + " mL";'''
mt = '        const mlTxt = round1(r.ml).toFixed(1) + " mL";\n        const totalMl = '
s = rep(s, eol(s, mt), eol(s, fmt + '\n        const totalMl = '))

# 3. Borrador del Recetario
s = rep(s, 'const m = r.m, txt = !!r.textOnly;', 'const m = r.m, txt = !!r.textOnly, p5 = !txt && isPauta5(it), f5 = p5 ? azitroFases(ctx.peso) : null;')
s = rep(s, 'dosis: txt ? r.line : round1(r.ml).toFixed(1) + " mL" + gotas + " [" + Math.round(r.doseMg) + " mg]",',
        'dosis: txt ? r.line : p5 ? "Día 1: " + azitroMl(f5.ml1) + " mL [" + Math.round(f5.d1) + " mg]; días 2–5: " + azitroMl(f5.ml2) + " mL [" + Math.round(f5.d2) + " mg]" : round1(r.ml).toFixed(1) + " mL" + gotas + " [" + Math.round(r.doseMg) + " mg]",')
s = rep(s, 'mgToma: txt ? 0 : fin0(Math.round(r.doseMg)), freqH: txt ? 0 : fin0(r.freq), dias: fin0(it.dias),',
        'mgToma: txt ? 0 : fin0(Math.round(p5 ? f5.d1 : r.doseMg)), freqH: txt ? 0 : fin0(r.freq), dias: p5 ? 5 : fin0(it.dias),')
s = rep(s, 'cant: txt ? 0 : fin0(Math.ceil(r.ml * (24 / r.freq) * Number(it.dias || 1))), unidad',
        'cant: txt ? 0 : p5 ? f5.totalMl : fin0(Math.ceil(r.ml * (24 / r.freq) * Number(it.dias || 1))), unidad')

# 4. Prueba nueva
test = ('          ["v1.15 Azitromicina con alergia BL en OMA y NAC en dos fases: 12 kg/1 año OMA → día 1 120 mg, días 2–5 60 mg, 5 días; 60 kg NAC → topes 500 y 250 mg; faringitis y sin alergia no cambian", () => {\n'
        '            const o = buildProtocolData("oma", { peso: 12, ageMonths: 12, alergiaBL: true }), a = o.items[0];\n'
        '            const fo = formatRxItem(a, { peso: 12, ageMonths: 12, alergiaBL: true });\n'
        '            const n = buildProtocolData("nac", { peso: 60, ageMonths: 120, alergiaBL: true }), fn = formatRxItem(n.items[0], { peso: 60, ageMonths: 120, alergiaBL: true });\n'
        '            const f1 = azitroFases(12), f2 = azitroFases(60);\n'
        '            const fa = buildProtocolData("faringo", { peso: 15, ageMonths: 60, alergiaBL: true }).items[0];\n'
        '            const sa = buildProtocolData("oma", { peso: 12, ageMonths: 12, alergiaBL: false }).items[0];\n'
        '            return a.key === "azitromicina" && a.dias === 5 && a.pauta5 === true && f1.d1 === 120 && f1.d2 === 60 && f1.totalMl === 9 &&\n'
        '              fo.line.indexOf("[120 mg]") >= 0 && fo.line.indexOf("[60 mg]") >= 0 && fo.line.indexOf("días 2 a 5") >= 0 &&\n'
        '              f2.d1 === 500 && f2.d2 === 250 && n.items[0].dias === 5 && fn.line.indexOf("[500 mg]") >= 0 && fn.line.indexOf("[250 mg]") >= 0 &&\n'
        '              o.guide.indexOf("AAP 2013 prefiere cefalosporina") >= 0 && !fa.pauta5 && !sa.pauta5 && sa.key !== "azitromicina";\n'
        '          }],\n')
anchor = eol(s, "        const tests = [\n")
s = rep(s, anchor, anchor + eol(s, test))

# 5. Versión y contadores
s = bump(s, [
    ("<strong>Pedi Assist v1.14</strong>", "<strong>Pedi Assist v1.15</strong>"), ('Pedi Assist v1.14 · Tema "Base44"', 'Pedi Assist v1.15 · Tema "Base44"'),
    ("Ajustes · Pedi Assist v1.14", "Ajustes · Pedi Assist v1.15"), ('<span class="pill-pre">PEDI · </span>v1.14</span>', '<span class="pill-pre">PEDI · </span>v1.15</span>'),
    ('version: "1.14", prefix: "ra_v1_"', 'version: "1.15", prefix: "ra_v1_"'),
    ("Autodiagnóstico determinístico (62 pruebas)", "Autodiagnóstico determinístico (63 pruebas)"), ("Ejecutar pruebas (62)", "Ejecutar pruebas (63)"),
    ("// 62 Pruebas Determinísticas", "// 63 Pruebas Determinísticas"), ("& 62 PRUEBAS", "& 63 PRUEBAS"),
])
wr(H, s)
w = rd(W)
w = bump(w, [("Pedi Assist v1.14 (Núcleo", "Pedi Assist v1.15 (Núcleo"), ('const CACHE_NAME = "pedi-assist-v1.14";', 'const CACHE_NAME = "pedi-assist-v1.15";')])
wr(W, w)
print("ok pedi v1.15 (63 pruebas)")
