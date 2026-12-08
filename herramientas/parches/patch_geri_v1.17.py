import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]


def rep(text, old, new, expected, label):
    n = text.count(old)
    if n != expected:
        raise RuntimeError(f"[{label}] expected {expected} occurrences, found {n}")
    return text.replace(old, new)


# 1) apps/geri/index.html -> v1.17
p = ROOT / "apps" / "geri" / "index.html"
txt = p.read_text(encoding="utf-8")

txt = rep(txt, "Geri Assist v1.16 · Arquitectura Base44 (Resident Assist)", "Geri Assist v1.17 · Arquitectura Base44 (Resident Assist)", 1, "geri css comment")
txt = rep(txt, '<h1>Geri Assist <span class="ver-chip"><span class="pill-pre">GERI · </span>v1.16</span></h1>', '<h1>Geri Assist <span class="ver-chip"><span class="pill-pre">GERI · </span>v1.17</span></h1>', 1, "geri header")
txt = rep(txt, '<p class="foot-name">Geri Assist v1.16 · Resident Assist (residentassist.app)</p>', '<p class="foot-name">Geri Assist v1.17 · Resident Assist (residentassist.app)</p>', 1, "geri footer")
txt = rep(txt, 'const RA_APP_VERSION = "1.16";', 'const RA_APP_VERSION = "1.17";', 1, "geri RA_APP_VERSION")

txt = rep(
    txt,
    """      notas: [
        { id: "vgi", label: "Valoración Geriátrica Integral (VGI)" },
        { id: "evolucion", label: "Nota de evolución geriátrica" },
        { id: "interconsulta", label: "Interconsulta geriátrica" },
        { id: "alta", label: "Nota de egreso / plan de cuidados" }
      ],""",
    """      notas: [
        "Valoración Geriátrica Integral (VGI)",
        "Nota de evolución geriátrica",
        "Interconsulta geriátrica",
        "Nota de egreso / plan de cuidados"
      ],""",
    1,
    "geri notas string array",
)

txt = rep(
    txt,
    """    const GERI_SV_FIELDS = new Set(["n-ta", "n-fc", "n-fr", "n-temp", "n-spo2", "n-glu"]);
    function raScribeRead(id) {""",
    """    const GERI_SV_FIELDS = new Set(["n-ta", "n-fc", "n-fr", "n-temp", "n-spo2", "n-glu"]);
    function raScribeKnown() {
      const base = aiKnown();
      const folio = Array.isArray(base.folio) ? base.folio.slice() : [];
      const extra = Array.isArray(base.extra) ? base.extra.slice() : [];
      try {
        const px = typeof getActivePx === "function" ? getActivePx() : null;
        if (px) {
          const cama = String(px.cama || "").trim();
          const cuid = String(px.cuidador || "").trim();
          const ini = String(px.ini || "").trim();
          if (cama.length >= 3 && !folio.includes(cama)) folio.push(cama);
          if (cuid.length >= 3 && !extra.includes(cuid)) extra.push(cuid);
          if (ini.length >= 3 && !extra.includes(ini)) extra.push(ini);
        }
      } catch (_) {}
      return Object.assign({}, base, { folio: folio, extra: extra });
    }
    function raScribeRead(id) {""",
    1,
    "geri raScribeKnown helper",
)

txt = rep(
    txt,
    '        if (prev && modo === "agregar") return;',
    '        if (prev && modo !== "reemplazar") return;',
    1,
    "geri raScribeWrite sv guard",
)

txt = rep(
    txt,
    "          known: aiKnown,",
    "          known: raScribeKnown,",
    1,
    "geri RAScribe known",
)

txt = rep(
    txt,
    "          send: (body) => callWorkerAI(body)",
    '          send: (body) => Promise.race([callWorkerAI(body), new Promise((_, rej) => setTimeout(() => rej(new Error("Tiempo de espera agotado (45 s).")), 45000))])',
    1,
    "geri send 45s timeout",
)

txt = rep(
    txt,
    """            return isOpen && noWrite && closed;
          } finally {
            dxEl.value = pDx; inEl.value = pIn;
            if (prevSs === null) sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
            else sessionStorage.setItem(RA_NOTA_INBOX_KEY, prevSs);
          }
        }]
      ];""",
    """            return isOpen && noWrite && closed;
          } finally {
            dxEl.value = pDx; inEl.value = pIn;
            if (prevSs === null) sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
            else sessionStorage.setItem(RA_NOTA_INBOX_KEY, prevSs);
          }
        }],
        ["68. v1.17 Escriba E3: GERI_SCRIBE_ADAPTER.notas son cadenas y raScribeKnown incluye cama/cuidador de ficha activa", () => {
          const prevL = state.pxList, prevId = state.pxActiveId;
          try {
            const tmp = { id: "px_k17", ini: "M.G.R.", cama: "Cama 304", cuidador: "Rosa Pérez", edad: 82, sexo: "F", peso: 58, tfg: 50, cfs: 4, alergias: "" };
            state.pxList = [tmp]; state.pxActiveId = "px_k17";
            const k = raScribeKnown();
            const opts = Array.from(document.querySelectorAll(".ras-select option"));
            return Array.isArray(GERI_SCRIBE_ADAPTER.notas) && GERI_SCRIBE_ADAPTER.notas.length === 4 &&
              GERI_SCRIBE_ADAPTER.notas.every((n) => typeof n === "string" && n.trim().length > 0) &&
              opts.every((o) => !String(o.textContent || "").includes("[object Object]")) &&
              k.folio.includes("Cama 304") && k.extra.includes("Rosa Pérez");
          } finally {
            state.pxList = prevL; state.pxActiveId = prevId;
          }
        }],
        ["69. v1.17 Escriba E3: raScribeWrite('n-ta', ..., 'insertar') protege TA previa y 'reemplazar' la actualiza", () => {
          const el = $("n-ta"), prev = el.value;
          try {
            el.value = "132/78";
            raScribeWrite("n-ta", "110/70", "insertar");
            const kept = el.value === "132/78";
            raScribeWrite("n-ta", "110/70", "reemplazar");
            const repOk = el.value === "110/70";
            return kept && repOk;
          } finally {
            el.value = prev;
          }
        }]
      ];""",
    1,
    "geri selftests 68-69",
)

p.write_text(txt, encoding="utf-8")

# 2) apps/geri/sw.js -> v1.17 + arrayBuffer drain
sw_p = ROOT / "apps" / "geri" / "sw.js"
sw = sw_p.read_text(encoding="utf-8")
sw = rep(sw, "Geri Assist v1.16", "Geri Assist v1.17", 1, "geri sw comment")
sw = rep(sw, 'const CACHE_NAME = "geri-assist-v1.16";', 'const CACHE_NAME = "geri-assist-v1.17";', 1, "geri sw CACHE_NAME")
sw = rep(
    sw,
    "        coreEntries.push([asset, resp]);",
    "        const buf = await resp.arrayBuffer();\n"
    "        coreEntries.push([asset, new Response(buf, { status: resp.status, statusText: resp.statusText, headers: resp.headers })]);",
    1,
    "geri sw arrayBuffer drain",
)
sw_p.write_text(sw, encoding="utf-8")

print("OK: geri v1.17 patched")
