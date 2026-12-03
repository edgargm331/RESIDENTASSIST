#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MG Assist v1.4: privacidad hacia la IA (hallazgo del auditor clinico).
- "Pulir con IA" mandaba la nota completa, con el folio de "Cama / Exp." (linea Identificacion) y la linea
  "Elabora: nombre · Ced. Prof.". Ahora stripForAi(texto, folio) (pura) quita toda linea "Elabora:" y toda
  aparicion literal del folio y limpia los separadores " | " sueltos; lo que viaja al puente es ese texto.
  La nota local sigue completa. Al aplicar la propuesta se restaura la linea Elabora al final; el folio no se
  reinserta (aviso breve).
- detectPii reconoce "Exp. 001234" / "Expediente: 123456" / "No. exp 1234" como numero de expediente.
- La entrega de guardia ya no incluye el folio (solo iniciales, edad, sexo y Dx).
- No hay otros envios de la nota al puente (el otro callAiBridge es Vision, que manda solo la imagen recortada).
- Prueba nueva: stripForAi, detectPii y entrega sin folio. Pruebas 36 -> 37.
Uso: patch_mg_v14.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
p = root / "apps" / "mg" / "index.html"
h = p.read_text(encoding="utf-8")


def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"mg v1.4: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)


# 1) Version visible y contador
rep('MG Assist v1.3 · Tema "Base44"', 'MG Assist v1.4 · Tema "Base44"')
rep('<span class="spec-pill">MG · v1.3</span>', '<span class="spec-pill">MG · v1.4</span>')
rep('<strong>MG Assist v1.3</strong> · Base Resident Assist', '<strong>MG Assist v1.4</strong> · Base Resident Assist')
rep('Ajustes · MG Assist v1.3', 'Ajustes · MG Assist v1.4')
rep('specialty: "mg", version: "1.3"', 'specialty: "mg", version: "1.4"')
rep('Autodiagnóstico determinístico (36 pruebas)', 'Autodiagnóstico determinístico (37 pruebas)')
rep('Ejecutar pruebas (36)', 'Ejecutar pruebas (37)')
rep('& 36 PRUEBAS', '& 37 PRUEBAS')
rep('// 36 Pruebas Determin', '// 37 Pruebas Determin')

# 2) stripForAi (pura) y patron de expediente en detectPii
rep("      function detectPii(text) {", r"""      /* Pura: lo que viaja a la IA no lleva el folio ni la linea "Elabora:" (nombre y cedula del medico) */
      let aiElaboraLine = "";
      function stripForAi(text, folio) {
        const folios = (Array.isArray(folio) ? folio : [folio]).map((x) => String(x == null ? "" : x).trim()).filter(Boolean);
        return String(text == null ? "" : text).split("\n").filter((l) => !/^\s*Elabora:/i.test(l)).map((l) => {
          let had = false;
          folios.forEach((fo) => { if (l.indexOf(fo) !== -1) { had = true; l = l.split(fo).join(""); } });
          if (!had) return l;
          l = l.replace(/\s*\|(?:\s*\|)+/g, " |");
          l = l.replace(/\s+\|\s*$/, "").replace(/^(\s*[^|\n]*:)\s*\|\s*/, "$1 ");
          return l.replace(/(\S)[ \t]{2,}/g, "$1 ").replace(/[ \t]+$/, "");
        }).join("\n");
      }
      function detectPii(text) {""")
rep("""hits.push("correo electrónico");
        return hits;""", """hits.push("correo electrónico");
        if (/\\b(exp(ediente)?\\.?|no\\.?\\s*exp\\.?)\\s*[:#]?\\s*\\d{3,}/i.test(text)) hits.push("número de expediente");
        return hits;""")

# 3) "Pulir con IA": solo viaja el texto sin folio ni Elabora
rep("""        const base = $("nota-output").value.trim() || buildNom004Note();
        const pii = detectPii(base);""", """        const base = $("nota-output").value.trim() || buildNom004Note();
        const baseAi = stripForAi(base, [$("nota-folio").value, getActiveFicha()?.folio]); /* sin folio ni línea Elabora */
        aiElaboraLine = (base.match(/^[ \\t]*Elabora:.*$/im) || [""])[0].trim();
        const pii = detectPii(baseAi);""")
rep("            prompt: base\n", "            prompt: baseAi\n")
rep('$("nota-output").value = $("ai-diff-proposed").value;', """{
          let prop = $("ai-diff-proposed").value.trim();
          if (aiElaboraLine && !/^\\s*Elabora:/im.test(prop)) prop += "\\n" + aiElaboraLine; /* la línea Elabora vuelve al final */
          $("nota-output").value = prop;
        }""")
rep('showToast("Propuesta IA aplicada.")', 'showToast("Propuesta IA aplicada. El folio no se reinserta: agrégalo en la nota local si lo necesitas.")')

# 4) Entrega de guardia sin folio
rep('(f.folio ? "[" + f.folio + "] " : "") + ', '')

# 5) Prueba nueva
rep("""]
        ];
        let ok = 0; const fails = [];""", r"""],
          ["v1.4: privacidad hacia la IA — stripForAi quita folio y «Elabora», detectPii marca «Exp.», la entrega no lleva folio", () => {
            const nota = "Identificación: 40a M | Exp. 001234 | Alergias: ninguna\nPLAN: reposo\n------\nElabora: Dr. X · Céd. Prof. 123";
            const s = stripForAi(nota, "Exp. 001234");
            const fOld = fichas, hadModal = $("modal-entrega").classList.contains("open"), prevOut = $("entrega-output").textContent;
            let entrega = "";
            try {
              fichas = [{ id: "ra-test-priv", nombre: "Juan Pérez", edad: "40", sexo: "M", folio: "EXP987654", dx: "HTA" }];
              $("btn-open-entrega").click();
              entrega = $("entrega-output").textContent;
            } finally {
              fichas = fOld; $("entrega-output").textContent = prevOut; $("modal-entrega").classList.toggle("open", hadModal);
            }
            return s.indexOf("001234") === -1 && !/Elabora/i.test(s) && s.indexOf("| |") === -1 && /40a M \| Alergias: ninguna/.test(s) && /PLAN: reposo/.test(s) &&
              stripForAi("a | b", "") === "a | b" && detectPii("Exp. 001234").indexOf("número de expediente") !== -1 && detectPii("Dolor torácico").length === 0 &&
              entrega.indexOf("EXP987654") === -1 && entrega.indexOf("JP") !== -1;
          }]
        ];
        let ok = 0; const fails = [];""")

p.write_text(h, encoding="utf-8")


def edit(rel, pairs):
    f = root / rel
    t = f.read_text(encoding="utf-8")
    for old, new in pairs:
        assert t.count(old) == 1, f"mg v1.4 {rel}: {old[:80]!r} -> {t.count(old)}"
        t = t.replace(old, new)
    f.write_text(t, encoding="utf-8")


# 6) sw.js
edit("apps/mg/sw.js", [("MG Assist v1.3", "MG Assist v1.4"), ('const CACHE_NAME = "mg-assist-v1.3";', 'const CACHE_NAME = "mg-assist-v1.4";')])

# 7) Hub
hub = (root / "index.html").read_text(encoding="utf-8")
i = hub.index('id: "mg",')
j = hub.index("\n        {", i)
card = hub[i:j]
assert card.count('version: "v1.3"') == 1 and card.count('"36 pruebas"') == 1, "mg: tarjeta del Hub"
card = card.replace('version: "v1.3"', 'version: "v1.4"').replace('"36 pruebas"', '"37 pruebas"')
(root / "index.html").write_text(hub[:i] + card + hub[j:], encoding="utf-8")

# 8) Documentos
edit("README.md", [("MG Assist v1.3    (36 pruebas)", "MG Assist v1.4    (37 pruebas)")])
edit("CLAUDE.md", [("| mg | MG Assist | v1.3 | 36 |", "| mg | MG Assist | v1.4 | 37 |")])
edit("docs/Resident-Assist-plan.md", [
    ("| MG | `residentassist.app/apps/mg/` | v1.3 (36 pruebas, chip de paciente al abrir) |", "| MG | `residentassist.app/apps/mg/` | v1.4 (37 pruebas, sin folio ni «Elabora» hacia la IA) |"),
    ("MG 36/36 (v1.3, chip de paciente al abrir)", "MG 37/37 (v1.4, privacidad hacia la IA)"),
])
edit("pruebas/e2e_ra.cjs", [("'mg-assist-v1.3'", "'mg-assist-v1.4'")])
print("mg v1.4: parche completo")
