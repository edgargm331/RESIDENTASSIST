import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]


def rep(text, old, new, expected, label):
    n = text.count(old)
    if n != expected:
        raise RuntimeError(f"[{label}] expected {expected} occurrences, found {n}")
    return text.replace(old, new)


# 1) apps/psiq/index.html -> v1.15
p = ROOT / "apps" / "psiq" / "index.html"
txt = p.read_text(encoding="utf-8")

txt = rep(txt, "Psiq Assist v1.14 · Extensiones mínimas compatibles Base44", "Psiq Assist v1.15 · Extensiones mínimas compatibles Base44", 1, "psiq comment")
txt = rep(txt, '<h1>Psiq Assist <span class="ver-chip"><span class="pill-pre">PSIQ · </span>v1.14</span></h1>', '<h1>Psiq Assist <span class="ver-chip"><span class="pill-pre">PSIQ · </span>v1.15</span></h1>', 1, "psiq header")
txt = rep(txt, '<div class="foot-name">Psiq Assist v1.14 · Resident Assist Ecosystem</div>', '<div class="foot-name">Psiq Assist v1.15 · Resident Assist Ecosystem</div>', 1, "psiq footer")
txt = rep(txt, 'const RA_PSIQ_VERSION = "1.14";', 'const RA_PSIQ_VERSION = "1.15";', 1, "psiq RA_PSIQ_VERSION")

txt = rep(
    txt,
    """      notas: [
        { id: "consulta", label: "Valoración psiquiátrica inicial" },
        { id: "urgencias", label: "Nota de urgencias psiquiátricas" },
        { id: "evolucion", label: "Nota de evolución / Examen mental" },
        { id: "alta", label: "Nota de egreso / Plan de seguridad" }
      ],""",
    """      notas: [
        "Valoración psiquiátrica inicial",
        "Nota de urgencias psiquiátricas",
        "Nota de evolución / Examen mental",
        "Nota de egreso / Plan de seguridad"
      ],""",
    1,
    "psiq notas string array",
)

txt = rep(
    txt,
    '        if (exists && modo === "agregar") return;',
    '        if (exists && modo !== "reemplazar") return;',
    1,
    "psiq raScribeWrite insertar guard",
)

txt = rep(
    txt,
    '          send: (body) => callAiBridge(body)',
    '          send: (body) => Promise.race([callAiBridge(body), new Promise((_, rej) => setTimeout(() => rej(new Error("Tiempo de espera agotado (45 s).")), 45000))])',
    1,
    "psiq send 45s timeout",
)

txt = rep(
    txt,
    """            return isOpen && noWrite && closed;
          } finally {
            dxEl.value = pDx; rawEl.value = pRaw;
            if (prevSs === null) sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
            else sessionStorage.setItem(RA_NOTA_INBOX_KEY, prevSs);
          }
        }]
      ];""",
    """            return isOpen && noWrite && closed;
          } finally {
            dxEl.value = pDx; rawEl.value = pRaw;
            if (prevSs === null) sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
            else sessionStorage.setItem(RA_NOTA_INBOX_KEY, prevSs);
          }
        }],
        ["63. v1.15 Escriba E3: PSIQ_SCRIBE_ADAPTER.notas son cadenas (sin [object Object] en DOM)", () => {
          const sel = document.querySelector("#nota-scribe-host, .ras-select");
          const opts = Array.from(document.querySelectorAll(".ras-select option"));
          return Array.isArray(PSIQ_SCRIBE_ADAPTER.notas) && PSIQ_SCRIBE_ADAPTER.notas.length === 4 &&
            PSIQ_SCRIBE_ADAPTER.notas.every((n) => typeof n === "string" && n.trim().length > 0) &&
            (!sel || !String(sel.textContent || "").includes("[object Object]")) &&
            opts.every((o) => !String(o.textContent || "").includes("[object Object]"));
        }],
        ["64. v1.15 Escriba E3: raScribeWrite('sv:ta', ..., 'insertar') protege vitales previos; 'reemplazar' actualiza", () => {
          const box = $("n04-sv"), prev = box.value;
          try {
            box.value = "TA 125/80";
            raScribeWrite("sv:ta", "110/70", "insertar");
            const kept = box.value.includes("125/80") && !box.value.includes("110/70");
            raScribeWrite("sv:ta", "110/70", "reemplazar");
            const replaced = box.value.includes("110/70") && !box.value.includes("125/80");
            return kept && replaced;
          } finally {
            box.value = prev;
          }
        }]
      ];""",
    1,
    "psiq selftests 63-64",
)

p.write_text(txt, encoding="utf-8")

# 2) apps/psiq/sw.js -> v1.15 + arrayBuffer drain
sw_p = ROOT / "apps" / "psiq" / "sw.js"
sw = sw_p.read_text(encoding="utf-8")
sw = rep(sw, "Psiq Assist v1.14", "Psiq Assist v1.15", 1, "psiq sw comment")
sw = rep(sw, 'const CACHE_NAME = "psiq-assist-v1.14";', 'const CACHE_NAME = "psiq-assist-v1.15";', 1, "psiq sw CACHE_NAME")
sw = rep(
    sw,
    "        coreEntries.push([asset, resp]);",
    "        const buf = await resp.arrayBuffer();\n"
    "        coreEntries.push([asset, new Response(buf, { status: resp.status, statusText: resp.statusText, headers: resp.headers })]);",
    1,
    "psiq sw arrayBuffer drain",
)
sw_p.write_text(sw, encoding="utf-8")

print("OK: psiq v1.15 patched")
