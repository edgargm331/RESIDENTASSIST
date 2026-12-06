# Oftalmo v1.5 -> v1.6: prednisona en arteritis de células gigantes 1 mg/kg/día, máx. 60 mg/día (EULAR 2018).
# Decisión escrita del médico: docs/DECISIONES-MEDICO.md fila 35 (5 dic 2026). Se retira el «POR PRECISAR» del tope;
# duración inicial y reducción siguen POR PRECISAR.
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:70], c, n); return s.replace(a, b)
H = os.path.join(ROOT, "apps", "oftalmo", "index.html"); W = os.path.join(ROOT, "apps", "oftalmo", "sw.js")
s = rd(H)
# 1. Catálogo
s = rep(s, 'dosis: "1 mg/kg/día VO en dosis única matutina; duración inicial POR PRECISAR; reducción gradual según reumatología (POR PRECISAR)", max: "60 mg/día (ACR permite hasta 80; POR PRECISAR)", maxMg: 60,',
           'dosis: "1 mg/kg/día VO en dosis única matutina, dentro del rango de 40–60 mg/día de EULAR 2018; duración inicial POR PRECISAR; reducción gradual según reumatología (POR PRECISAR)", max: "60 mg/día (EULAR 2018: 40–60 mg/día; criterio del médico, no se usa el tope de 80 mg de ACR/VF 2021)", maxMg: 60,')
# 2. Guía del protocolo y paso
s = rep(s, ' mg en dosis única (tope 60 mg; ACR permite hasta 80, POR PRECISAR).");', ' mg en dosis única (tope 60 mg; EULAR 2018: 40–60 mg/día).");')
s = rep(s, "y después prednisona 1 mg/kg/día. Sin pérdida visual: prednisona oral.", "y después prednisona 1 mg/kg/día (máx. 60 mg; EULAR 2018: 40–60 mg/día). Sin pérdida visual: prednisona oral 1 mg/kg/día (máx. 60 mg).")
# 3. Prueba existente
s = rep(s, 'ACG: prednisona 1 mg/kg (tope 60, ACR hasta 80) y metilprednisolona × 3 días"', 'ACG: prednisona 1 mg/kg (tope 60, EULAR 2018) y metilprednisolona × 3 días"')
s = rep(s, 'OFT_DRUGS.prednisona.max.indexOf("80") !== -1', 'OFT_DRUGS.prednisona.max.indexOf("EULAR 2018") !== -1')
# 4. Versión y contador
s = rep(s, "Oftalmo Assist v1.5", "Oftalmo Assist v1.6", 3)
s = rep(s, '<span class="spec-pill">v1.5</span>', '<span class="spec-pill">v1.6</span>')
s = rep(s, 'version: "1.5", prefix', 'version: "1.6", prefix')
s = rep(s, '["Versión 1.5 y contador', '["Versión 1.6 y contador')
s = rep(s, 'APP_META.version === "1.5"', 'APP_META.version === "1.6"')
s = rep(s, '.indexOf("v1.5") !== -1', '.indexOf("v1.6") !== -1', 2)
s = rep(s, "Autodiagnóstico determinístico (69 pruebas)", "Autodiagnóstico determinístico (70 pruebas)")
s = rep(s, "Ejecutar pruebas (69)", "Ejecutar pruebas (70)")
s = rep(s, "// Autodiagnóstico determinístico (69 pruebas reales)", "// Autodiagnóstico determinístico (70 pruebas reales)")
# 5. Prueba nueva
ancla = '          ["Pilocarpina 1 gota c/15 min'
s = rep(s, ancla,
  '          ["v1.6 Arteritis (EULAR 2018, fila 35): prednisona 1 mg/kg/día con tope 60 mg (45 kg = 45; 60 kg = 60; 90 kg = 60); sin «POR PRECISAR» en el tope; duración y reducción siguen POR PRECISAR", () => prednisonaMg(45) === 45 && prednisonaMg(60) === 60 && prednisonaMg(90) === 60 && Number.isNaN(prednisonaMg(0)) && OFT_DRUGS.prednisona.maxMg === 60 && OFT_DRUGS.prednisona.max.indexOf("POR PRECISAR") === -1 && OFT_DRUGS.prednisona.dosis.indexOf("EULAR 2018") !== -1 && OFT_DRUGS.prednisona.dosis.indexOf("duración inicial POR PRECISAR") !== -1],\n' + ancla)
wr(H, s)
w = rd(W)
w = rep(w, "Oftalmo Assist v1.5 (Núcleo", "Oftalmo Assist v1.6 (Núcleo")
w = rep(w, 'const CACHE_NAME = "oftalmo-assist-v1.5";', 'const CACHE_NAME = "oftalmo-assist-v1.6";')
wr(W, w)
print("ok oftalmo v1.6")
