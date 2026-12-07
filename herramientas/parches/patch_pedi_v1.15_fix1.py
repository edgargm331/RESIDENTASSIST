# Pedi v1.15 fix1: azitroMl a 1 decimal; pauta5 deshabilita el campo Días (pauta fija: 5 días). +1 prueba (63 -> 64).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import rep, rd, wr, eol, ROOT
P = os.path.join(ROOT, "apps", "pedi", "index.html")
s = rd(P)

s = rep(s, 'function azitroMl(n) { return String(Math.round(n * 100) / 100); }',
        'function azitroMl(n) { return round1(n).toFixed(1); }\n      function rxDiasField(it) {\n        return isPauta5(it)\n          ? \'<label class="field">Días · pauta fija: 5 días<input type="number" data-rf="dias" value="5" disabled /></label>\'\n          : \'<label class="field">Días<input type="number" data-rf="dias" min="1" max="30" value="\' + it.dias + \'" /></label>\';\n      }'.replace("\n", eol(s, "\n")), 1)
s = rep(s, """'<label class="field">Días<input type="number" data-rf="dias" min="1" max="30" value="' + it.dias + '" /></label>' +""",
        "rxDiasField(it) +", 1)

test = '''          ["v1.15 fix1: azitroMl con 1 decimal (2.25 → 2.3, 4.444 → 4.4, 9 → 9.0) y la pauta de 5 días muestra el campo Días deshabilitado («pauta fija: 5 días»); un ítem normal sigue editable", () => {
            const a = buildProtocolData("oma", { peso: 12, ageMonths: 12, alergiaBL: true }).items[0];
            const h5 = rxDiasField(a), hn = rxDiasField({ key: "amoxicilina", dias: 7, nota: "" });
            return azitroMl(2.25) === "2.3" && azitroMl(4.444) === "4.4" && azitroMl(9) === "9.0" &&
              h5.indexOf("disabled") >= 0 && h5.indexOf("pauta fija: 5 días") >= 0 && hn.indexOf("disabled") < 0 && hn.indexOf('value="7"') >= 0;
          }],
'''
s = rep(s, '          ["v1.15 Azitromicina con alergia BL en OMA y NAC en dos fases',
        eol(s, test) + '          ["v1.15 Azitromicina con alergia BL en OMA y NAC en dos fases', 1)
s = rep(s, "(63 pruebas)", "(64 pruebas)", 1)
wr(P, s)
print("ok")
