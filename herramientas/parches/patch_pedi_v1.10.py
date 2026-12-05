# Pedi Assist v1.9 -> v1.10: tope amoxicilina dosis alta OMA 2000 mg/toma y 4000 mg/dia (AAP 2013; DECISIONES-MEDICO fila 25)
import io
def rd(p):
    with io.open(p, "r", encoding="utf-8", newline="") as f: return f.read()
def wr(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
def rep(s, viejo, nuevo, veces):
    n = s.count(viejo)
    assert n == veces, "conteo %d != %d para: %s" % (n, veces, viejo[:70])
    return s.replace(viejo, nuevo)

P = "apps/pedi/index.html"
s = rd(P)
s = rep(s, 'maxDoseMg: 1000, maxDayMg: 3000, bl: true, note: "dosis alta OMA / NAC"', 'maxDoseMg: 2000, maxDayMg: 4000, bl: true, note: "dosis alta OMA / NAC"', 1)
s = rep(s, 'Pedi Assist v1.9', 'Pedi Assist v1.10', 3)
s = rep(s, 'PEDI · v1.9', 'PEDI · v1.10', 1)
s = rep(s, 'version: "1.9", prefix', 'version: "1.10", prefix', 1)
s = rep(s, '(57 pruebas)', '(58 pruebas)', 1)
s = rep(s, 'Ejecutar pruebas (57)', 'Ejecutar pruebas (58)', 1)
s = rep(s, 'RESPALDO AES-GCM & 57 PRUEBAS', 'RESPALDO AES-GCM & 58 PRUEBAS', 1)
s = rep(s, '// 57 Pruebas Determin', '// 58 Pruebas Determin', 1)
anchor = '          ["Amoxi/Clav 400/5 en 16 kg = 360 mg = 4.5 mL", '
nl = "\r\n" if "\r\n" in s else "\n"
nuevo = ('          ["Amoxicilina dosis alta OMA: tope 2000 mg/toma (50 kg) y 1275 mg sin tope (30 kg), AAP 2013", () => { const a = computePediDose(50, "amoxi_500_oma", 120, {}); const b = computePediDose(30, "amoxi_500_oma", 84, {}); return a.doseMg === 2000 && a.capped === true && Math.round(b.doseMg) === 1275 && !b.capped; }],' + nl)
s = rep(s, anchor, nuevo + anchor, 1)
wr(P, s)

W = "apps/pedi/sw.js"
w = rd(W)
w = rep(w, 'Pedi Assist v1.9', 'Pedi Assist v1.10', 1)
w = rep(w, '"pedi-assist-v1.9"', '"pedi-assist-v1.10"', 1)
wr(W, w)
print("ok")
