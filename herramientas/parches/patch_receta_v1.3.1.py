#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Recetario v1.3.1: el autodiagnóstico nunca altera los datos reales del médico.
Instantánea de memoria y de todas las claves ra_v1_* antes de correr las pruebas; restauración exacta en finally.
Pruebas 32 y 37 restauran todo lo que borran; nueva prueba 49. Pruebas: 48 -> 49.
Uso: patch_receta_v1.3.1.py <repo residentassist>
Todo se aplica en memoria; solo se escribe si todos los rep pasan.
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
docs = []


class Doc:
    def __init__(self, rel):
        self.p = root / rel
        with open(self.p, encoding="utf-8", newline="") as f:
            self.t = f.read()
        CR, LF = chr(13), chr(10)
        self.crlf = (CR + LF) in self.t
        self.t = self.t.replace(CR + LF, LF)
        self.rel = rel
        docs.append(self)

    def rep(self, old, new, count=1):
        c = self.t.count(old)
        assert c == count, f"{self.rel}: se esperaban {count} y hay {c}: {old[:100]!r}"
        self.t = self.t.replace(old, new)

    def save(self):
        with open(self.p, "w", encoding="utf-8", newline="") as f:
            f.write(self.t.replace(chr(10), chr(13) + chr(10)) if self.crlf else self.t)


a = Doc("apps/receta/index.html")
rep = a.rep
rep("/* Recetario v1.3 · Tema Base44", "/* Recetario v1.3.1 · Tema Base44")
rep('<h1>Recetario <span class="spec-pill">v1.3</span></h1>', '<h1>Recetario <span class="spec-pill">v1.3.1</span></h1>')
rep("<h3>Autodiagnóstico determinístico (48 pruebas)</h3>", "<h3>Autodiagnóstico determinístico (49 pruebas)</h3>")
rep("Ejecutar pruebas (48)</button>", "Ejecutar pruebas (49)</button>")
rep('const VERSION = "1.3.0";', 'const VERSION = "1.3.1";')

# guarda de instantánea completa, antes del runner
rep("      /* --------------------------------------------------- 48 Pruebas determinísticas */\n      async function runSelfTests() {\n",
r"""      /* --------------------------------------------------- Guarda del autodiagnóstico (v1.3.1) */
      /* Las pruebas bloquean y recrean bóvedas; esta guarda devuelve EXACTO el estado real del médico. */
      function memSnapshot() {
        return {
          dek: vaultDek, id: vaultId, px: statePacientes, rx: stateRecetas, est: stateEstudios, ref: stateRefs,
          estDraft: estDraft, histKind: histKind, sig: stateFirma, imgs: stateImgs, act: activePxId,
          rxDraft: rxDraftItems, pendingEdit: pendingRxEdit, lastAct: lastActivityTs, bgTs: bgHiddenTs,
          reason: $("vault-lock-reason") ? $("vault-lock-reason").textContent : ""
        };
      }
      function memRestore(s) {
        vaultDek = s.dek; vaultId = s.id; statePacientes = s.px; stateRecetas = s.rx; stateEstudios = s.est; stateRefs = s.ref;
        estDraft = s.estDraft; histKind = s.histKind; stateFirma = s.sig; stateImgs = s.imgs; activePxId = s.act;
        rxDraftItems = s.rxDraft; pendingRxEdit = s.pendingEdit; lastActivityTs = s.lastAct; bgHiddenTs = s.bgTs;
        if ($("vault-lock-reason")) $("vault-lock-reason").textContent = s.reason;
      }
      function lsSnapshotRa() {
        const out = [];
        for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); if (k && k.startsWith("ra_v1_")) out.push([k, localStorage.getItem(k)]); }
        return out;
      }
      function lsRestoreRa(snap) {
        const before = new Map(snap);
        const now = [];
        for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); if (k && k.startsWith("ra_v1_")) now.push(k); }
        now.forEach((k) => { if (!before.has(k)) localStorage.removeItem(k); });
        before.forEach((v, k) => { if (localStorage.getItem(k) !== v) localStorage.setItem(k, v); });
      }
      async function selfTestGuard(fn) {
        const mem = memSnapshot(), ls = lsSnapshotRa();
        try { return await fn(); }
        finally { lsRestoreRa(ls); memRestore(mem); renderAll(); }
      }

      /* --------------------------------------------------- 49 Pruebas determinísticas */
      async function runSelfTests() { return selfTestGuard(runSelfTestsCore); }
      async function runSelfTestsCore() {
""")

# 32 y 37: restauran todo lo que borran
rep("""          const svDek = vaultDek, svPx = statePacientes;
          try { statePacientes = [{ id: "1" }]; lockVault("test"); return vaultDek === null && statePacientes.length === 0; }
          finally { vaultDek = svDek; statePacientes = svPx; }""",
"""          const mem = memSnapshot();
          try { statePacientes = [{ id: "1" }]; lockVault("test"); return vaultDek === null && statePacientes.length === 0; }
          finally { memRestore(mem); renderAll(); }""")
rep("""          const svDek = vaultDek, svImgs = stateImgs;
          try {
            stateImgs = { logo: "data:image/png;base64,AA==",""",
"""          const mem = memSnapshot();
          try {
            stateImgs = { logo: "data:image/png;base64,AA==",""")
rep("""          } finally { vaultDek = svDek; stateImgs = svImgs; }
        });

        t("38.""", """          } finally { memRestore(mem); renderAll(); }
        });

        t("38.""")

# prueba 49
rep("""        const passCount = res.filter((x) => x.pass).length;""",
r"""        await ta("49. El autodiagnóstico no altera datos reales: tras bloquear, la guarda restaura memoria y ra_v1_receta_recetas byte a byte", () => scratch("frase-guarda-real-10", async () => {
          const px = normalizePaciente({ nombres: "X", apellidos: "Y" });
          const rec = buildRecetaRecord({ folioNum: stateRecetas.nextFolio, px, medico: { nombre: "Dr", cedula: "1", domicilio: "D" }, diagnostico: "Dx", items: [{ catId: "omeprazol", gen: "Omeprazol", pres: "20 mg", via: "oral", dosis: "1", mgToma: 20, freqH: 24, dias: 5, cant: 5, frac: "IV", ab: false }] });
          await saveAndEmitReceta(rec);
          const raw = localStorage.getItem(RK("recetas")), folios = stateRecetas.items.length, nf = stateRecetas.nextFolio;
          const dek = vaultDek, vid = vaultId;
          let dentroVacio = false;
          await selfTestGuard(async () => {
            lockVault("prueba-49");
            dentroVacio = stateRecetas.items.length === 0 && vaultDek === null;
            localStorage.removeItem(RK("recetas"));
            localStorage.setItem(RK("zz_temporal_49"), "x");
          });
          return dentroVacio && !!raw && localStorage.getItem(RK("recetas")) === raw && localStorage.getItem(RK("zz_temporal_49")) === null &&
            stateRecetas.items.length === folios && stateRecetas.nextFolio === nf && vaultDek === dek && vaultId === vid;
        }));

        const passCount = res.filter((x) => x.pass).length;""")
rep("""        renderAll();
      }
      $("btn-run-selftest").addEventListener("click", runSelfTests);""",
"""      }
      $("btn-run-selftest").addEventListener("click", runSelfTests);""")

s = Doc("apps/receta/sw.js")
s.rep("Recetario v1.3 (", "Recetario v1.3.1 (")
s.rep('"receta-assist-v1.3"', '"receta-assist-v1.3.1"')

h = Doc("index.html")
h.rep('appName: "Recetario",\n          version: "v1.3",', 'appName: "Recetario",\n          version: "v1.3.1",')
h.rep('"Logo · Sello · PDF", "48 pruebas"', '"Logo · Sello · PDF", "49 pruebas"')

e = Doc("pruebas/e2e_ra.cjs")
e.rep("receta-assist-v1.3", "receta-assist-v1.3.1", 3)
e.rep("Recetario v1.3", "Recetario v1.3.1", 3)

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.3 | 48 |", "| receta | Recetario | v1.3.1 | 49 |")
r = Doc("README.md")
r.rep("Recetario v1.3   (48 pruebas", "Recetario v1.3.1   (49 pruebas")

p = Doc("docs/PLAN-RECETARIO.md")
p.rep("`receta-assist-v1.3`, 48 pruebas).\n", "`receta-assist-v1.3`, 48 pruebas).\n- **v1.3.1:** ~~hecha~~ (4 dic 2026: el autodiagnóstico ya no altera los datos reales del médico: toma una instantánea de la memoria y de todas las claves `ra_v1_*` y la restaura al terminar, pase lo que pase; las pruebas 32 y 37 restauran todo lo que borran; nueva prueba 49; `receta-assist-v1.3.1`, 49 pruebas).\n")

d = Doc("docs/Resident-Assist-plan.md")
d.rep("v1.3 (48 pruebas, solicitud", "v1.3.1 (49 pruebas, el autodiagnóstico ya no toca los datos reales, solicitud")
d.rep("48 pruebas). Pendiente v1.4 (agenda)", "48 pruebas). ~~**v1.3.1**~~ hecha (4 dic 2026: el autodiagnóstico toma instantánea de memoria y de `ra_v1_*` y la restaura siempre; pruebas 32 y 37 corregidas; 49 pruebas). Pendiente v1.4 (agenda)")
d.rep("Recetario 48/48 (v1.3)", "Recetario 49/49 (v1.3.1)")

for x in docs:
    x.save()
print("ok")
