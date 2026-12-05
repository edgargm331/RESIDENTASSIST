# patch_orl_v1.6.py - ORL Assist v1.5 -> v1.6: dosis pediatricas canonicas (DECISIONES-MEDICO filas 25 y 26)
import io, sys
BASE = r"C:\Users\52445\residentassist\apps\orl" + "\\"

def rep(s, viejo, nuevo, veces):
    n = s.count(viejo)
    assert n == veces, "conteo %d != %d para: %s" % (n, veces, viejo[:70])
    return s.replace(viejo, nuevo)

def rd(p):
    with io.open(p, "r", encoding="utf-8", newline="") as f: return f.read()
def wr(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)

s = rd(BASE + "index.html")
# versión
s = rep(s, "ORL Assist v1.5 · Tema", "ORL Assist v1.6 · Tema", 1)
s = rep(s, "ORL · v1.5</span>", "ORL · v1.6</span>", 1)
s = rep(s, "<strong>ORL Assist v1.5</strong>", "<strong>ORL Assist v1.6</strong>", 1)
s = rep(s, "Ajustes · ORL Assist v1.5", "Ajustes · ORL Assist v1.6", 1)
s = rep(s, 'version: "1.5", prefix', 'version: "1.6", prefix', 1)
# contador
s = rep(s, "(71 pruebas)", "(72 pruebas)", 1)
s = rep(s, "Ejecutar pruebas (71)", "Ejecutar pruebas (72)", 1)
s = rep(s, "AES-GCM & 71 PRUEBAS", "AES-GCM & 72 PRUEBAS", 1)
s = rep(s, "// 71 Pruebas Determinísticas Reales", "// 72 Pruebas Determinísticas Reales", 1)
# A) amoxicilina OMA pediátrica
s = rep(s, "const dose = pediDose(c.peso, 45, 1500);", "const dose = pediDose(c.peso, 45, 2000);", 1)
s = rep(s, "(90 mg/kg/día; tope 3,000 mg/día)", "(90 mg/kg/día; tope 2,000 mg por toma y 4,000 mg/día)", 1)
s = rep(s, 'maxTxt: "hasta 90 mg/kg/día; tope 3,000 mg/día"', 'maxTxt: "hasta 90 mg/kg/día; tope 2,000 mg por toma y 4,000 mg/día"', 1)
# B) paracetamol pediátrico
s = rep(s, "const mg = pediDose(peso, 15, 500);", "const mg = pediDose(peso, 15, 1000);", 1)
s = rep(s, "15 mg/kg por toma (máx. 500 mg) en suspensión", "15 mg/kg por toma (máx. 1,000 mg) en suspensión", 1)
s = rep(s, 'maxTxt: "15 mg/kg por toma (máx. 500 mg); máx.', 'maxTxt: "15 mg/kg por toma (máx. 1,000 mg); máx.', 1)
s = rep(s, "paraPedMl(40).ml === 15.6;", "paraPedMl(40).ml === 18.8;", 1)  # dependia del tope viejo de 500 mg
# prueba nueva
nueva = '''          }],
          ["Dosis pediátricas canónicas: amoxicilina OMA tope 2,000 mg por toma y paracetamol tope 1,000 mg por toma (v1.6)", () => {
            return pediDose(30, 45, 2000) === 1350 && pediDose(50, 45, 2000) === 2000 &&
              paraPedMl(80).mg === 1000 && paraPedMl(16).mg === 240 &&
              ORL_DRUGS.amoxicilina_susp.maxTxt.indexOf("2,000 mg por toma y 4,000 mg/día") !== -1 &&
              ORL_DRUGS.paracetamol_ped.maxTxt.indexOf("máx. 1,000 mg") !== -1;
          }]
        ];
        let ok = 0; const fails = [];'''
s = rep(s, "          }]\n        ];\n        let ok = 0; const fails = [];", nueva, 1) if "\r\n" not in s else rep(s, "          }]\r\n        ];\r\n        let ok = 0; const fails = [];", nueva.replace("\n", "\r\n"), 1)
wr(BASE + "index.html", s)

w = rd(BASE + "sw.js")
w = rep(w, "ORL Assist v1.5", "ORL Assist v1.6", 1)
w = rep(w, 'CACHE_NAME = "orl-assist-v1.5"', 'CACHE_NAME = "orl-assist-v1.6"', 1)
wr(BASE + "sw.js", w)
print("OK")
