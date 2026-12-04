# Recetario v1.6 fix2: correcciones del auditor clínico (solo textos de población/cita y presentación idéntica a ORL; sin dosis nuevas)
import io
p = r"C:\Users\52445\residentassist\apps\receta\index.html"
with io.open(p, encoding="utf-8", newline="") as f: H = f.read()
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)
AINE = " Ibuprofeno/naproxeno solo si TFG ≥ 60, sin embarazo ni gastritis (si no, quítalo)."
H = rep(H, "/* Integradas: copia literal de los esquemas de adulto", "/* Integradas: copia de los esquemas de adulto (misma dosis por toma; presentación o población pueden ser más conservadoras)", 1)
H = rep(H, 'pob: "Adulto con Centor/McIsaac ≥ 4 o prueba positiva; sin alergia a betalactámicos."',
           'pob: "Adulto con prueba rápida o cultivo positivo (IDSA 2012; MG usa Centor/McIsaac ≥ 4: decide el médico); sin alergia a betalactámicos.' + AINE + '"', 1)
H = rep(H, 'sin alergia a betalactámicos.",\n          fuente: "ORL Assist · Rinosinusitis', 'sin alergia a betalactámicos.' + AINE + '",\n          fuente: "ORL Assist · Rinosinusitis', 1)
H = rep(H, 'pob: "Adulto o niño ≥ 6 meses; gota no ototóxica (útil si la membrana no se ve)."',
           'pob: "Adulto; gota no ototóxica (útil si la membrana no se ve). En niños ≥ 6 meses la gota es igual, pero el analgésico va por peso: no uses esta plantilla.' + AINE + '"', 1)
H = rep(H, 'pob: "Adulto SIN banderas rojas; sin contraindicación para AINE."', 'pob: "Adulto SIN banderas rojas.' + AINE + '"', 1)
H = rep(H, 'fuente: "MG Assist · Lumbalgia (ACP 2017)"', 'fuente: "MG Assist · Lumbalgia (ACP 2017; paracetamol, omeprazol profiláctico y dosis de metocarbamol: POR PRECISAR)"', 1)
H = rep(H, 'pob: "Adulto NO embarazada (ARA-II contraindicado en embarazo)."', 'pob: "Adulto NO embarazada (ARA-II contraindicado en embarazo); control de creatinina y potasio."', 1)
H = rep(H, 'fuente: "MG Assist · HTA (ACC/AHA y ESC 2024; marco nacional GPC IMSS-076-08)"',
           'fuente: "MG Assist · HTA (ACC/AHA 2017, actualización AHA/ACC 2025 POR PRECISAR; ESC 2024; marco nacional GPC IMSS-076-08, año POR PRECISAR)"', 1)
H = rep(H, 'pob: "Adulto no embarazada, tras drenaje; sin alergia a sulfas."', 'pob: "Adulto no embarazada, tras drenaje; sin alergia a sulfas; TFG ≥ 30 mL/min (15–30: mitad de dosis; < 15: evitar; POR PRECISAR)."', 1)
H = rep(H, 'fuente: "MG Assist · GEPI (OMS, Plan A/B de rehidratación)"', 'fuente: "MG Assist · GEPI (OMS, Tratamiento de la diarrea 2005, Plan A/B: año POR PRECISAR)"', 1)
H = rep(H, 'pob: "Mujer adulta (metronidazol también es seguro en embarazo)."', 'pob: "Mujer adulta. Embarazo: precaución; evitar en el 1.er trimestre si es posible."', 1)
H = rep(H, 'Valaciclovir es opcional (nunca solo); ajustar si TFG < 50."', 'Valaciclovir es opcional (nunca solo; quítalo si no lo indicas); ajustar si TFG < 50. Embarazo: individualizar con obstetricia (POR PRECISAR)."', 1)
H = rep(H, '{ catId: "valaciclovir", pres: "comprimidos de 1,000 mg", via: "oral", dosis: "1 comprimido (1,000 mg)", uni: 1,',
           '{ catId: "valaciclovir", pres: "tabletas de 500 mg", via: "oral", dosis: "2 tabletas (1,000 mg)", uni: 2,', 1)
H = rep(H, "<p class=\"muted\">Se guarda cifrada en tu bóveda (solo medicamentos, diagnóstico e indicaciones; nunca datos del paciente).</p>",
           "<p class=\"muted\">Se guarda cifrada en tu bóveda (solo medicamentos, diagnóstico e indicaciones; nunca datos del paciente).</p>\n      <div class=\"alert warn\">No escribas el nombre ni datos del paciente en el diagnóstico o las indicaciones de una plantilla.</div>", 1)
# prueba 72: con paciente activo, la plantilla no lleva sus datos
H = rep(H, '''          await deletePlantilla(p.id);
          return vacia && !claro && limpia && ok1 && ok2''', '''          const pxAct = { id: "px_tpl", nombres: "NOMBRE_PX_CENTINELA", apellidos: "APELLIDO_PX", identificacion: {}, alergiasClases: [], alergiasTexto: "" };
          statePacientes = [pxAct]; activePxId = "px_tpl";
          const q = await savePlantilla("TPL_PX", [{ gen: "X", pres: "x", via: "oral", dosis: "1", freqH: 8, dias: 1, cant: 3 }], { diag: "dx" });
          const sinPx = !/NOMBRE_PX_CENTINELA|APELLIDO_PX|px_tpl/.test(JSON.stringify(statePlantillas)) && Object.keys(q).sort().join() === "cie10,creado,diag,id,indic,items,nombre,usos";
          await deletePlantilla(q.id);
          await deletePlantilla(p.id);
          return sinPx && vacia && !claro && limpia && ok1 && ok2''', 1)
with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(H)
print("ok fix2")
