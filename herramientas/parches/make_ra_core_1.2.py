# RACore 1.2.0 = 1.1.0 + «cama N» oculta antes de la IA (perfil ra-estricto). PLAN-MAESTRO Fase 4.
# Decisión del médico: «Sí, empieza» (6 dic 2026) con la opción por defecto del plan: sí se oculta el número de cama.
# core/ra-core-1.1.js es inmutable: este script crea core/ra-core-1.2.js a partir de él. No toca dosis ni claves.
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:70], c, n); return s.replace(a, b)
SRC = os.path.join(ROOT, "core", "ra-core-1.1.js"); DST = os.path.join(ROOT, "core", "ra-core-1.2.js")
assert not os.path.exists(DST), "core/ra-core-1.2.js ya existe: es inmutable una vez publicado"
s = rd(SRC)
s = rep(s, '/* Resident Assist - nucleo compartido RACore 1.1.0 (= 1.0.0 + pii.prepareForAi, perfil "ra-estricto")',
           '/* Resident Assist - nucleo compartido RACore 1.2.0 (= 1.1.0 + numero de cama oculto en pii.prepareForAi)')
s = rep(s, '   Lo nuevo es aditivo: RACore.pii.prepareForAi (anonimizado estricto aprobado por el medico el 3 dic 2026). */',
           '   Lo nuevo es aditivo: RACore.pii.prepareForAi (anonimizado estricto aprobado por el medico el 3 dic 2026).\n'
           '   1.2.0 (6 dic 2026, PLAN-MAESTRO Fase 4): en prepareForAi, "cama 12", "Cama: 5", "cama No. 12-B" -> "cama [CAMA]".\n'
           '   No toca "reposo en cama 24 horas", "cabecera de cama 30 grados", "cama 24h" ni "cama exp" (eso ya es [EXP]).\n'
           '   Todo lo demas es identico a la 1.1.0. */')
s = rep(s, 'var VERSION = "1.1.0";', 'var VERSION = "1.2.0";')
CAMA = (
    '    /* 1.2.0: numero de cama tras la palabra "cama" (no "cama exp", que ya es [EXP]). No se toca si el numero es tiempo, angulo o porcentaje. */\n'
    '    s = s.replace(rx(PRE_A + "(cama)(?![" + LET + "0-9])" + EXP_MID + "(\\\\d{1,4}(?:-?[A-Za-z])?)(?![" + LET + "0-9])(?![.,]\\\\d)'
    '(?![ \\\\t]*(?:\\u00B0|\\u00BA|%|grados?|h(?:rs?|oras?)?|min(?:utos)?|d(?:\\u00ED|i)as?|semanas?|meses|a(?:\\u00F1|n)os?)(?![" + LET + "]))", "gi"), function (x, pre, lab, mid, num) {\n'
    '      if (/^\\d+[hdm]$/i.test(num)) return x; /* cama 24h, 2d, 30m: tiempo, no cama */\n'
    '      bump(st, "cama", "[CAMA]", 1); return pre + lab + mid + "[CAMA]";\n'
    '    });\n')
s = rep(s, '    if (ranges.length) { s = replaceRanges(s, ranges, "[EXP]"); bump(st, "expediente", "[EXP]", ranges.length); }\n    s = s.replace(rx(PRE_A + "(" + FN_LABEL',
           '    if (ranges.length) { s = replaceRanges(s, ranges, "[EXP]"); bump(st, "expediente", "[EXP]", ranges.length); }\n' + CAMA + '    s = s.replace(rx(PRE_A + "(" + FN_LABEL')
s = rep(s, '["01. Version 1.1.0 y RA_CORE_VERSION", function () { return VERSION === "1.1.0" && (!root || root.RA_CORE_VERSION === undefined || root.RA_CORE_VERSION === "1.1.0"); }],',
           '["01. Version 1.2.0 y RA_CORE_VERSION", function () { return VERSION === "1.2.0" && (!root || root.RA_CORE_VERSION === undefined || root.RA_CORE_VERSION === "1.2.0"); }],')
ancla = '\n    ]);\n  }\n  function selfTestAsync() {'
s = rep(s, ancla, ',\n'
    '      ["67. prepareForAi 1.2: cama N, Cama: N, cama No. N-B y cama #N se ocultan", function () { var r = prepareForAi("Cama 12, cama: 5, cama No. 12-B, cama #3, CAMA 7A"); return r.ok && r.text === "Cama [CAMA], cama: [CAMA], cama No. [CAMA], cama #[CAMA], CAMA [CAMA]" && r.redactions.some(function (x) { return x.tipo === "cama" && x.marca === "[CAMA]" && x.count === 5; }); }],\n'
    '      ["68. prepareForAi 1.2: reposo en cama 24 horas, cabecera de cama 30 grados, cama 24h y cama 2 dias no cambian", function () { var t = "Reposo en cama 24 horas. Cabecera de cama 30\\u00B0. Cama 24h. Cama 2 d\\u00EDas. Cabecera de cama a 45 grados. Cama 1.5 m"; var r = prepareForAi(t); return r.ok && r.text === t && r.redactions.length === 0; }],\n'
    '      ["69. prepareForAi 1.2: cama exp sigue como [EXP]; segunda pasada idempotente con [CAMA]", function () { var a = prepareForAi("Cama 12 | cama exp 123456 | Exp. 12345"); var b = prepareForAi(a.text); return a.ok && a.text === "Cama [CAMA] | cama exp [EXP] | Exp. [EXP]" && b.ok && b.text === a.text && b.redactions.length === 0; }]'
    + ancla)
wr(DST, s)
print("ok core/ra-core-1.2.js")
