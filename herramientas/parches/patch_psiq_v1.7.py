import io
P = "apps/psiq/index.html"
S = "apps/psiq/sw.js"
def load(p):
    return io.open(p, encoding="utf-8", newline="").read().replace("\r\n", "\n")
h, s = load(P), load(S)
def rep(txt, viejo, nuevo, veces):
    assert txt.count(viejo) == veces, (viejo[:60], txt.count(viejo), veces)
    return txt.replace(viejo, nuevo)

h = rep(h, "Psiq Assist v1.6 · Extensiones", "Psiq Assist v1.7 · Extensiones", 1)
h = rep(h, "PSIQ · v1.6", "PSIQ · v1.7", 1)
h = rep(h, "Psiq Assist v1.6 · Resident Assist Ecosystem", "Psiq Assist v1.7 · Resident Assist Ecosystem", 1)
h = rep(h, 'version: "1.6",', 'version: "1.7",', 1)
h = rep(h, "Suite de 49 Pruebas", "Suite de 50 Pruebas", 1)
h = rep(h, "Ejecutar 49 pruebas", "Ejecutar 50 pruebas", 1)
h = rep(h, "SUITE DE 49 PRUEBAS", "SUITE DE 50 PRUEBAS", 1)
h = rep(h, '<span id="px-label">Px</span>', '<span id="px-chip-lbl">Px</span>', 1)
h = rep(h, '''      const lbl = $("px-label");
      if (active) {
        btnPx.classList.add("has-ficha");
        lbl.textContent = active.ini;''', '''      const lbl = $("px-chip-lbl");
      lbl.textContent = pxChipText(active);
      btnPx.setAttribute("aria-label", active ? "Paciente activo: " + pxChipText(active) + ". Abrir fichas" : "Sin paciente activo. Abrir fichas");
      if (active) {
        btnPx.classList.add("has-ficha");''', 1)
h = rep(h, '''        btnPx.classList.remove("has-ficha");
        lbl.textContent = "Px";
''', '''        btnPx.classList.remove("has-ficha");
''', 1)
h = rep(h, '''    function renderFichasUI() {''', '''    /* v1.7: texto del chip del encabezado (solo iniciales; «Px» si no hay paciente activo). Nunca el nombre completo. */
    function pxChipText(active) {
      return active && active.ini ? String(active.ini) : "Px";
    }

    function renderFichasUI() {''', 1)
h = rep(h, '''            rxCtrlLabel("I") === "RECETARIO ESPECIAL COFEPRIS" && rxCtrlLabel("II") === "RECETA INDIVIDUAL";
        }]
      ];''', '''            rxCtrlLabel("I") === "RECETARIO ESPECIAL COFEPRIS" && rxCtrlLabel("II") === "RECETA INDIVIDUAL";
        }],
        ["50. v1.7: chip del paciente activo muestra solo iniciales y vuelve a «Px» al quitar la ficha", () => {
          const fk = STORAGE_KEYS.fichas, ak = STORAGE_KEYS.activeFicha;
          const prevF = LS.get(fk, []), prevA = LS.getRaw(ak, "");
          try {
            if (pxChipText(null) !== "Px" || pxChipText({ ini: "AB" }) !== "AB") return false;
            LS.set(fk, [{ id: "t-chip", ini: "ZQ", edad: "30", sexo: "M", cama: "9", alergias: "", dx: "", pend: "", ts: Date.now() }]);
            LS.setRaw(ak, "t-chip");
            renderFichasUI();
            const conFicha = $("px-chip-lbl").textContent === "ZQ" && $("btn-px").classList.contains("has-ficha");
            LS.set(fk, []);
            LS.setRaw(ak, "");
            renderFichasUI();
            return conFicha && $("px-chip-lbl").textContent === "Px" && !$("btn-px").classList.contains("has-ficha");
          } finally {
            LS.set(fk, prevF);
            LS.setRaw(ak, prevA);
            renderFichasUI();
          }
        }]
      ];''', 1)
s = rep(s, "Psiq Assist v1.6", "Psiq Assist v1.7", 1)
s = rep(s, 'psiq-assist-v1.6', 'psiq-assist-v1.7', 1)
io.open(P, "w", encoding="utf-8", newline="").write(h.replace("\n", "\r\n"))
io.open(S, "w", encoding="utf-8", newline="").write(s.replace("\n", "\r\n"))
print("ok")
