# Pedi Assist v1.17 fix1 (sin subir versión): correcciones de revisión. 66->... 67 -> 68 pruebas.
# 1) IVU <3 meses (o edad inválida): el bloqueo también impide Imprimir/PDF y Copiar texto. 2) Plan B: rango por toma.
# 3) Amibiasis: nota de amebicida luminal (POR PRECISAR). 4) Metilprednisolona: NAEPP 2007. 5) Faringitis sin prueba: sin «antibiótico» en indicaciones.
# 6) Personalizado sin intervalo: limpia dos-badge/tope/freq/gotas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol

H = os.path.join(ROOT, "apps", "pedi", "index.html")
s = rd(H)

# contador 67 -> 68
s = rep(s, "Autodiagnóstico determinístico (67 pruebas)", "Autodiagnóstico determinístico (68 pruebas)")
s = rep(s, "Ejecutar pruebas (67)", "Ejecutar pruebas (68)")
s = rep(s, "& 67 PRUEBAS", "& 68 PRUEBAS")
s = rep(s, "// 67 Pruebas Determinísticas", "// 68 Pruebas Determinísticas")

# 1) IVU
s = rep(s, "const bloqueaOral = ivuOralBloqueada(ageM);",
        "const sinEdad = !Number.isFinite(ageM), bloqueaOral = ivuOralBloqueada(ageM) || sinEdad;")
s = rep(s, '(bloqueaOral ? "\\n⛔ MENOR DE 3 MESES: receta oral BLOQUEADA. Hospitalizar para valoración y antibiótico IV." : "")',
        '(bloqueaOral ? (sinEdad ? "\\n⛔ Capture la edad: en < 3 meses se hospitaliza. Receta oral BLOQUEADA." : "\\n⛔ MENOR DE 3 MESES: receta oral BLOQUEADA. Hospitalizar para valoración y antibiótico IV.") : "")')
s = rep(s, 'bloqueo: bloqueaOral ? "⛔ Menor de 3 meses: receta oral BLOQUEADA. Hospitalizar." : ""',
        'bloqueo: bloqueaOral ? (sinEdad ? "⛔ Capture la edad: en < 3 meses se hospitaliza. Receta oral BLOQUEADA." : "⛔ Menor de 3 meses: receta oral BLOQUEADA. Hospitalizar.") : ""')
# imprimir / copiar
s = rep(s, '$("btn-receta-copy").addEventListener("click", () => copyText(buildRecetaText()));',
        '$("btn-receta-copy").addEventListener("click", () => { if (rxState.bloqueo) { showToast(rxState.bloqueo); return; } copyText(buildRecetaText()); });')
a = eol(s, '$("btn-receta-print").addEventListener("click", async () => {\n')
s = rep(s, a, a + '        if (rxState.bloqueo) { showToast(rxState.bloqueo); return; }\n'.replace("\n", "\r\n" if "\r\n" in s else "\n"))
s = rep(s, 'function raRefreshBtn() { const b = $("btn-receta-recetario");',
        'function raRefreshBtn() { ["btn-receta-print", "btn-receta-copy"].forEach((id) => { const x = $(id); if (x) x.disabled = !!rxState.bloqueo; }); const b = $("btn-receta-recetario");')

# 2) Plan B
s = rep(s, '" mL</strong> en tomas fraccionadas c/20–30 min (" + Math.round((p * 50) / 8) + " mL cada 30 min).',
        '" mL</strong> en tomas fraccionadas c/20–30 min (de " + Math.round((p * 50) / 8) + " a " + Math.round((p * 100) / 8) + " mL por toma cada 30 min).')

# 3) Amibiasis
s = rep(s, 'note: "amibiasis · 7–10 días (la app calcula 35 mg/kg/día; el rango llega a 50)"',
        'note: "amibiasis · 7–10 días (la app calcula 35 mg/kg/día; el rango llega a 50). Después, amebicida luminal (paromomicina o yodoquinol; disponibilidad en México POR PRECISAR)"')

# 4) NAEPP
s = rep(s, "Metilprednisolona IV 1–2 mg/kg/día (máx. 60 mg/día) + MgSO₄ 50 mg/kg IV (máx 2 g).\\nGuía: GINA 2025.",
        "Metilprednisolona IV 1–2 mg/kg/día (máx. 60 mg/día, NAEPP 2007) + MgSO₄ 50 mg/kg IV (máx 2 g).\\nGuía: GINA 2025.")

# 5) Faringitis
s = rep(s, 'indic: "Ofrecer líquidos abundantes, alimentos suaves y completar los días de antibiótico.\\nAcudir',
        'indic: (c.strepPos ? "Ofrecer líquidos abundantes, alimentos suaves y completar los días de antibiótico." : "Ofrecer líquidos abundantes y alimentos suaves. Sin antibiótico mientras no haya prueba rápida o cultivo positivo.") + "\\nAcudir')

# 6) Personalizado
s = rep(s, '$("dos-dia").textContent = "--"; $("dos-res").className = r && r.needsFreq',
        '$("dos-dia").textContent = "--"; $("dos-badge").textContent = "--"; $("dos-badge").className = "badge ok"; $("dos-tope").textContent = "Tope adulto"; $("dos-freq").textContent = "c/8 h"; $("dos-gotas").textContent = "mL exactos"; $("dos-res").className = r && r.needsFreq')

# prueba nueva
anchor = '          ["v1.16 Vision IA: aviso obligatorio'
test = ('          ["v1.17 fix1: IVU sin edad válida bloquea receta oral y pide capturar la edad; faringitis sin prueba no dice «completar antibiótico»; metilprednisolona cita NAEPP 2007; amibiasis menciona amebicida luminal POR PRECISAR", () => {\n'
        '            const iN = buildProtocolData("ivu", { peso: 10, ageMonths: NaN, alergiaBL: false }), fa0 = buildProtocolData("faringo", { peso: 20, ageMonths: 72, alergiaBL: false, strepPos: false }), fa1 = buildProtocolData("faringo", { peso: 20, ageMonths: 72, alergiaBL: false, strepPos: true });\n'
        '            return iN.items.length === 0 && /Capture la edad/.test(iN.bloqueo) && fa0.indic.indexOf("completar los días de antibiótico") < 0 && fa1.indic.indexOf("completar los días de antibiótico") >= 0 &&\n'
        '              buildProtocolData("asma", { peso: 12, ageMonths: 36 }).guide.indexOf("NAEPP 2007") >= 0 && /POR PRECISAR/.test(PEDI_MEDS.metronidazol_ameba.note) && /amebicida luminal/.test(PEDI_MEDS.metronidazol_ameba.note);\n'
        '          }],\n')
s = rep(s, anchor, test.replace("\n", "\r\n" if "\r\n" in s else "\n") + anchor)
wr(H, s)
print("ok pedi v1.17 fix1 (68 pruebas)")
