import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]


def rep(text, old, new, expected, label):
    n = text.count(old)
    if n != expected:
        raise RuntimeError(f"[{label}] expected {expected} occurrences, found {n}")
    return text.replace(old, new)


# 1) apps/cx/index.html -> v1.19
cx_path = ROOT / "apps" / "cx" / "index.html"
cx = cx_path.read_text(encoding="utf-8")

cx = rep(
    cx,
    '<h1>Cx Assist <span class="spec-pill">CX · v1.18</span></h1>',
    '<h1>Cx Assist <span class="spec-pill">CX · v1.19</span></h1>',
    1,
    "cx header pill",
)

cx = rep(
    cx,
    'const APP_META = { id: "cx-assist", name: "Cx Assist", specialty: "cirugia", version: "1.18", prefix: "ra_v1_" };',
    'const APP_META = { id: "cx-assist", name: "Cx Assist", specialty: "cirugia", version: "1.19", prefix: "ra_v1_" };',
    1,
    "cx APP_META",
)

cx = rep(
    cx,
    'adapter: { specialty: "cx", label: "Cirugía General",',
    'adapter: { specialty: "cirugia", label: "Cirugía General",',
    1,
    "cx RAScribe adapter specialty",
)

cx = rep(
    cx,
    "// 68 Pruebas Determinísticas Quirúrgicas",
    "// 69 Pruebas Determinísticas Quirúrgicas",
    1,
    "cx selftest header comment",
)

cx = rep(
    cx,
    '        const tests = [\n          ["v1.18 Expediente:',
    '        const tests = [\n'
    '          ["v1.19 Escriba E3: adapter.specialty === APP_META.specialty (\'cirugia\') y selector sin [object Object]", () => {\n'
    '            const opts = Array.from(document.querySelectorAll("#nota-scribe-host, .ras-select option"));\n'
    '            return APP_META.specialty === "cirugia" && !!raScribe && !!document.querySelector("#nota-scribe-host .ras-launch") &&\n'
    '              opts.every((o) => !String(o.textContent || "").includes("[object Object]"));\n'
    '          }],\n'
    '          ["v1.18 Expediente:',
    1,
    "cx selftest 69",
)

cx_path.write_text(cx, encoding="utf-8")

# 2) apps/cx/sw.js -> v1.19
sw_path = ROOT / "apps" / "cx" / "sw.js"
sw = sw_path.read_text(encoding="utf-8")
sw = rep(sw, "Cx Assist v1.18", "Cx Assist v1.19", 1, "cx sw comment")
sw = rep(sw, 'const CACHE_NAME = "cx-assist-v1.18";', 'const CACHE_NAME = "cx-assist-v1.19";', 1, "cx sw CACHE_NAME")
sw_path.write_text(sw, encoding="utf-8")

print("OK: cx v1.19 patched")
