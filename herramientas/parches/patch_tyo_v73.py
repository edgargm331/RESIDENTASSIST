import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]


def rep(text, old, new, expected, label):
    n = text.count(old)
    if n != expected:
        raise RuntimeError(f"[{label}] expected {expected} occurrences, found {n}")
    return text.replace(old, new)


# 1) apps/tyo/index.html -> v73
p = ROOT / "apps" / "tyo" / "index.html"
txt = p.read_text(encoding="utf-8")

txt = rep(txt, '<span id="foot-version">v72 Intuitiva</span>', '<span id="foot-version">v73 Intuitiva</span>', 1, "tyo footer version")
txt = rep(txt, '<h3 id="cfg-title">Ajustes <span class="ver-chip">v72</span></h3>', '<h3 id="cfg-title">Ajustes <span class="ver-chip">v73</span></h3>', 1, "tyo settings chip")
txt = rep(txt, '      version: "72",\n      versionLabel: "v72 Intuitiva",', '      version: "73",\n      versionLabel: "v73 Intuitiva",', 1, "tyo TYO_CONFIG version")

txt = rep(
    txt,
    """        notas: [
          { id: "Ingreso", label: "Nota de Ingreso TyO (8.1 / 7.1)" },
          { id: "Evolución", label: "Nota de Evolución (8.3)" },
          { id: "Preoperatoria", label: "Preoperatoria / Postquirúrgica" },
          { id: "Alta", label: "Nota de Egreso / Alta TyO (8.9)" }
        ],""",
    """        notas: [
          "Nota de Ingreso TyO (8.1 / 7.1)",
          "Nota de Evolución (8.3)",
          "Preoperatoria / Postquirúrgica",
          "Nota de Egreso / Alta TyO (8.9)"
        ],""",
    1,
    "tyo notas string array",
)

txt = rep(
    txt,
    '          if (prev && modo === "agregar") return;',
    '          if (prev && modo !== "reemplazar") return;',
    1,
    "tyo raScribeWrite sv guard",
)

txt = rep(
    txt,
    "            send: (body) => callGemini([{ text: body.prompt }], { systemInstruction: body.systemInstruction })",
    '            send: (body) => Promise.race([callGemini([{ text: body.prompt }], { systemInstruction: body.systemInstruction }), new Promise((_, rej) => setTimeout(() => rej(new Error("Tiempo de espera agotado (45 s).")), 45000))])',
    1,
    "tyo send 45s timeout",
)

txt = rep(
    txt,
    '        addTest("94. v72 Expediente: raSendNotaToExpediente abre #modal-nota-envio y cancela sin escribir sessionStorage", ok94, det94);',
    '        addTest("94. v72 Expediente: raSendNotaToExpediente abre #modal-nota-envio y cancela sin escribir sessionStorage", ok94, det94);\n'
    '\n'
    '        const opts95 = Array.from(document.querySelectorAll(".ras-select option"));\n'
    '        const ok95 = Array.isArray(TYO_SCRIBE_ADAPTER.notas) && TYO_SCRIBE_ADAPTER.notas.length === 4 &&\n'
    '          TYO_SCRIBE_ADAPTER.notas.every((n) => typeof n === "string" && n.trim().length > 0) &&\n'
    '          opts95.every((o) => !String(o.textContent || "").includes("[object Object]"));\n'
    '        addTest("95. v73 Escriba E3: TYO_SCRIBE_ADAPTER.notas son cadenas (sin [object Object])", ok95, "notas=" + TYO_SCRIBE_ADAPTER.notas.length);\n'
    '\n'
    '        const pTa96 = $("nv-ta").value;\n'
    '        let ok96 = false, det96 = "";\n'
    '        try {\n'
    '          $("nv-ta").value = "128/78";\n'
    '          raScribeWrite("nv-ta", "100/60", "insertar");\n'
    '          const kept96 = $("nv-ta").value === "128/78";\n'
    '          raScribeWrite("nv-ta", "100/60", "reemplazar");\n'
    '          const rep96 = $("nv-ta").value === "100/60";\n'
    '          ok96 = kept96 && rep96;\n'
    '          det96 = "kept=" + kept96 + " replaced=" + rep96;\n'
    '        } catch (e) { det96 = "Error: " + e.message; }\n'
    '        finally { $("nv-ta").value = pTa96; }\n'
    '        addTest("96. v73 Escriba E3: raScribeWrite(\'nv-ta\', ..., \'insertar\') protege TA previa", ok96, det96);',
    1,
    "tyo selftests 95-96",
)

p.write_text(txt, encoding="utf-8")

# 2) apps/tyo/sw.js -> v73
sw_p = ROOT / "apps" / "tyo" / "sw.js"
sw = sw_p.read_text(encoding="utf-8")
sw = rep(sw, 'const CACHE_NAME = "tyo-assist-v72";', 'const CACHE_NAME = "tyo-assist-v73";', 1, "tyo sw CACHE_NAME")
sw_p.write_text(sw, encoding="utf-8")

print("OK: tyo v73 patched")
