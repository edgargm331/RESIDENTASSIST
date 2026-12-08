import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]


def rep(text, old, new, expected, label):
    n = text.count(old)
    if n != expected:
        raise RuntimeError(f"[{label}] expected {expected} occurrences, found {n}")
    return text.replace(old, new)


# 1) apps/pedi/index.html -> v1.22
pedi_path = ROOT / "apps" / "pedi" / "index.html"
pedi = pedi_path.read_text(encoding="utf-8")

pedi = rep(
    pedi,
    '<h1>Pedi Assist <span class="spec-pill"><span class="pill-pre">PEDI · </span>v1.21</span></h1>',
    '<h1>Pedi Assist <span class="spec-pill"><span class="pill-pre">PEDI · </span>v1.22</span></h1>',
    1,
    "pedi header pill",
)

pedi = rep(
    pedi,
    'const APP_META = { id: "pedi-assist", name: "Pedi Assist", specialty: "pediatria", version: "1.21", prefix: "ra_v1_" };',
    'const APP_META = { id: "pedi-assist", name: "Pedi Assist", specialty: "pediatria", version: "1.22", prefix: "ra_v1_" };',
    1,
    "pedi APP_META",
)

pedi = rep(
    pedi,
    'adapter: { specialty: "pedi", label: "Pediatría",',
    'adapter: { specialty: "pediatria", label: "Pediatría",',
    1,
    "pedi RAScribe adapter specialty",
)

pedi = rep(
    pedi,
    "// 74 Pruebas Determinísticas Pediátricas",
    "// 77 Pruebas Determinísticas Pediátricas",
    1,
    "pedi selftest header comment",
)

pedi = rep(
    pedi,
    '        const tests = [\n          ["v1.21 Expediente:',
    '        const tests = [\n'
    '          ["v1.22 Escriba E3: adapter.specialty === APP_META.specialty (\'pediatria\') y selector sin [object Object]", () => {\n'
    '            const opts = Array.from(document.querySelectorAll("#nota-scribe-host, .ras-select option"));\n'
    '            return APP_META.specialty === "pediatria" && !!raScribe && !!document.querySelector("#nota-scribe-host .ras-launch") &&\n'
    '              opts.every((o) => !String(o.textContent || "").includes("[object Object]"));\n'
    '          }],\n'
    '          ["v1.21 Expediente:',
    1,
    "pedi selftest 77",
)

pedi_path.write_text(pedi, encoding="utf-8")

# 2) apps/pedi/sw.js -> v1.22
sw_path = ROOT / "apps" / "pedi" / "sw.js"
sw = sw_path.read_text(encoding="utf-8")
sw = rep(sw, "Pedi Assist v1.21", "Pedi Assist v1.22", 1, "pedi sw comment")
sw = rep(sw, 'const CACHE_NAME = "pedi-assist-v1.21";', 'const CACHE_NAME = "pedi-assist-v1.22";', 1, "pedi sw CACHE_NAME")
sw_path.write_text(sw, encoding="utf-8")

print("OK: pedi v1.22 patched")
