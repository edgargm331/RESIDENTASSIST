# Recetario v1.12 fix1 (auditoría clínica): edad obligatoria, edad mínima por plantilla, redondeo hacia abajo con tope,
# gotas con mL y verificación de gotero, aviso paracetamol/ibuprofeno, cita del suero oral. Sin cambio de versión ni de dosis.
import io
base = r"C:\Users\52445\residentassist\apps\receta"
def load(p):
    with io.open(p, encoding="utf-8", newline="") as f: return f.read()
def save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
H = load(base + r"\index.html")
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)

# 2) edad mínima por plantilla
for pid, n in (("ped_oma", 6), ("ped_ivu", 6), ("ped_fiebre", 3), ("ped_rsa", 12)):
    H = rep(H, '{ id: "%s", ped: true,' % pid, '{ id: "%s", ped: true, minAgeMonths: %d,' % (pid, n), 1)

# 1) y 2) motivo de bloqueo + edad obligatoria
H = rep(H, "      /* Edad en meses: fecha de nacimiento,", '''      /* Motivo por el que una plantilla pediátrica no se puede calcular ("" si sí se puede). */
      function pedMotivo(tpl, peso, em) {
        if (!Number.isFinite(peso) || peso <= 0 || peso > 150) return "Captura el peso del paciente (entre 0.1 y 150 kg) para calcular las dosis.";
        if (!Number.isFinite(em)) return "Captura la edad en meses.";
        if (em < 1) return "Menores de 28 días: no usar plantillas.";
        if (tpl && tpl.minAgeMonths && em < tpl.minAgeMonths) return "Menores de " + tpl.minAgeMonths + " meses: valorar en hospital/urgencias, no usar plantilla.";
        return "";
      }
      /* Edad en meses: fecha de nacimiento,''', 1)
H = rep(H, "        if (em !== null && em < 1) return null;\n", "        if (em === null || em < 1 || (tpl.minAgeMonths && em < tpl.minAgeMonths)) return null;\n", 1)
H = rep(H, '''${v.em !== null && v.em < 1 && v.peso > 0 ? "Menores de 28 días: no usar plantillas." : "Captura el peso del paciente (entre 0.1 y 150 kg) para calcular las dosis."}''',
           '''${esc(pedMotivo(t, v.peso, v.em))}''', 1)
H = rep(H, '''showToast(v.em !== null && v.em < 1 && v.peso > 0 ? "Menores de 28 días: no usar plantillas." : "Captura el peso para calcular las dosis.");''',
           '''showToast(pedMotivo(t, v.peso, v.em) || "No se pudo calcular la plantilla.");''', 1)

# 3) y 4) redondeo hacia abajo con tope; gotas con mL
H = rep(H, 'if (d.gotas !== null) { const g = Math.max(1, d.gotas); mlToma',
           'if (d.gotas !== null) { const g = Math.max(1, d.topado ? Math.floor(d.ml * spec.gotasPerMl + 1e-9) : d.gotas); mlToma', 1)
H = rep(H, 'dosis = g + " gotas (" + Number(mg.toFixed(1)) + " mg)"; }',
           'dosis = mlToma.toFixed(1) + " mL (" + g + " gotas, " + Number(mg.toFixed(1)) + " mg)"; }', 1)
H = rep(H, 'mlToma = Math.max(0.1, Math.round(d.ml * 10) / 10);',
           'mlToma = Math.max(0.1, d.topado ? Math.floor(d.ml * 10 + 1e-9) / 10 : Math.round(d.ml * 10) / 10);', 1)
H = rep(H, 'd.topado ? "tope aplicado" : "", "surtir "',
           'd.topado ? "tope aplicado" : "", d.gotas !== null ? "20 gotas = 1 mL; verificar con el gotero del frasco" : "", "surtir "', 1)

# 5) paracetamol o ibuprofeno
AV = r'\nParacetamol o ibuprofeno: usar uno u otro según la fiebre o el dolor, sin alternarlos.'
H = rep(H, 'PED_IBU],\n          indic: "Hidratación abundante, alimentos blandos; completar el antibiótico.',
           'PED_IBU],\n          indic: "Hidratación abundante, alimentos blandos; completar el antibiótico.' + AV, 1)
H = rep(H, 'indic: "No introducir cotonetes ni gotas no indicadas en el oído.', 'indic: "No introducir cotonetes ni gotas no indicadas en el oído.' + AV, 1)
H = rep(H, 'indic: "Medios físicos suaves, hidratación; el antipirético es por malestar, no por la cifra.', 'indic: "Medios físicos suaves, hidratación; el antipirético es por malestar, no por la cifra.' + AV, 1)

# 6) cita del suero oral
H = rep(H, 'Pedi Assist · GEPI (OMS, Tratamiento de la diarrea 2005; GPC IMSS-156-08)', 'Pedi Assist · GEPI (Plan A, NOM-031-SSA2-1999 y GPC IMSS-156-08)', 1)

# 7) pruebas 83 y 84 ampliadas
H = rep(H, 'f8.items[0].dosis === "24 gotas (120 mg)" && f8.items[1].dosis === "4.0 mL (80 mg)";',
           'f8.items[0].dosis === "1.2 mL (24 gotas, 120 mg)" && /20 gotas = 1 mL/.test(f8.items[0].ind) && f8.items[1].dosis === "4.0 mL (80 mg)" &&\n            tplPedMaterializar(F, 70, 120).items[0].mgToma <= 1000 && tplPedMaterializar(F, 70, 120).items[0].mgToma > 900;', 1)
H = rep(H, '|| tplPedMaterializar(RX_PLANTILLAS[0], 12, 36) !== null) return false;',
           '|| tplPedMaterializar(RX_PLANTILLAS[0], 12, 36) !== null ||\n            tplPedMaterializar(O, 12, null) !== null || tplPedMaterializar(O, 12, 5) !== null || tplPedMaterializar(RX_PLANTILLAS_PED.find((x) => x.id === "ped_fiebre"), 12, 2) !== null) return false;', 1)
save(base + r"\index.html", H)
print("ok v1.12 fix1")
