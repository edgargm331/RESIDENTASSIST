# MI v1.15 fix1 (revisión): NaCl 3 % grave, transfusión con 3 umbrales, citas ADA/KDIGO, atorvastatina 20 mg con TFG <60. Sin subir versión.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import rd, wr, rep, ROOT
P = os.path.join(ROOT, "apps", "mi", "index.html")
s = rd(P)

s = rep(s, "NaCl 3 % 150 mL IV en 20 min, repetible según respuesta clínica; controlar Na⁺ tras cada bolo.",
           "NaCl 3 % 150 mL IV en 20 min; repetible hasta 2 veces más o hasta subir 5 mEq/L; medir Na⁺ a los 20 min de cada bolo.")
s = rep(s, "grave 150 mL en 20 min, repetible; moderado", "grave 150 mL en 20 min, repetible hasta 2 veces más o hasta subir 5 mEq/L; moderado")

s = rep(s, '<option value="est">Estable sin SCA (&lt;7 g/dL)</option><option value="sca">',
           '<option value="est">Estable sin SCA (&lt;7 g/dL)</option><option value="card">Cardiopatía crónica / cirugía cardiaca (&lt;8 g/dL · AABB 2023)</option><option value="sca">')
s = rep(s, 'function umbralTransfHb(ctx) { return ctx === "sca" ? 10 : 7; }',
           'function umbralTransfHb(ctx) { return ctx === "sca" ? 10 : ctx === "card" ? 8 : 7; }')

s = rep(s, "ADA 2025 · KDIGO 2013)", "ADA 2026 · KDIGO 2013 (lípidos))")

s = rep(s, 'items.push(it("atorvastatina", 1, 24, 30, "por la noche"));',
           'items.push(it("atorvastatina", tfg < 60 ? 0.5 : 1, 24, 30, "por la noche"));')
s = rep(s, "máximo 20 mg/día (KDIGO 2013); la tableta de 40 mg excede el tope, ajustar la dosis.",
           "máximo 20 mg/día (KDIGO 2013); se propone media tableta de 40 mg (20 mg).")

s = rep(s, '          ["v1.14 Fila 65 (KDIGO 2013)',
 '          ["v1.15 fix1: umbral transfusional en 3 opciones (estable <7, cardiopatía/cirugía cardiaca <8, SCA <10) y la lista trae la opción cardiopatía", () => umbralTransfHb("est") === 7 && umbralTransfHb("card") === 8 && umbralTransfHb("sca") === 10 && !!document.querySelector("#ane-ctx option[value=card]")],\n'
 '          ["v1.14 Fila 65 (KDIGO 2013)')

s = rep(s, "(67 pruebas)", "(68 pruebas)")
s = rep(s, "Ejecutar pruebas (67)", "Ejecutar pruebas (68)")
s = rep(s, "& 67 PRUEBAS", "& 68 PRUEBAS")
s = rep(s, "// 67 Pruebas", "// 68 Pruebas")
s = rep(s, r"\([^()\n]*\d{4}[^()\n]*\)/.test(buildProtocolData", r"\((?:[^()\n]|\([^()\n]*\))*\d{4}(?:[^()\n]|\([^()\n]*\))*\)/.test(buildProtocolData")
wr(P, s)
print("ok")
