import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]


def rep(text, old, new, expected, label):
    n = text.count(old)
    if n != expected:
        raise RuntimeError(f"[{label}] expected {expected} occurrences, found {n}")
    return text.replace(old, new)


# 1) apps/anest/index.html -> v1.18
p = ROOT / "apps" / "anest" / "index.html"
txt = p.read_text(encoding="utf-8")

txt = rep(txt, "<title>Anest Assist v1.17 — Guardia de Anestesiología (México)</title>", "<title>Anest Assist v1.18 — Guardia de Anestesiología (México)</title>", 1, "anest title")
txt = rep(txt, "/* Anest Assist v1.17 · Tema", "/* Anest Assist v1.18 · Tema", 1, "anest css comment")
txt = rep(txt, '<div class="brand-title">Anest Assist <span class="badge accent">v1.17</span></div>', '<div class="brand-title">Anest Assist <span class="badge accent">v1.18</span></div>', 1, "anest header badge")
txt = rep(
    txt,
    "Anest Assist v1.17 · Anestesiología (México) · Caché <code>anest-assist-v1.17</code>",
    "Anest Assist v1.18 · Anestesiología (México) · Caché <code>anest-assist-v1.18</code>",
    1,
    "anest footer",
)
txt = rep(txt, '    version: "1.17",', '    version: "1.18",', 1, "anest cfg version")
txt = rep(txt, '    cacheName: "anest-assist-v1.17",', '    cacheName: "anest-assist-v1.18",', 1, "anest cfg cacheName")
txt = rep(txt, '"PRODID:-//Anest Assist v1.17//ES-MX//EN"', '"PRODID:-//Anest Assist v1.18//ES-MX//EN"', 1, "anest ics prodid")
txt = rep(
    txt,
    '    t("01. CACHE_NAME === \'anest-assist-v1.17\'", ANEST_CFG.cacheName === "anest-assist-v1.17");',
    '    t("01. CACHE_NAME === \'anest-assist-v1.18\'", ANEST_CFG.cacheName === "anest-assist-v1.18");',
    1,
    "anest test 01",
)
txt = rep(txt, 'ANEST_CFG.version === "1.17"', 'ANEST_CFG.version === "1.18"', 1, "anest test 46 version")

txt = rep(
    txt,
    """    notas: [
      { id: "preanest", label: "Valoración preanestésica (NOM-006)" },
      { id: "trans", label: "Nota transanestésica" },
      { id: "postanest", label: "Nota postanestésica / UCPA (Aldrete)" },
      { id: "ic_dolor", label: "Interconsulta anestesiología / dolor" }
    ],""",
    """    notas: [
      "Valoración preanestésica (NOM-006)",
      "Nota transanestésica",
      "Nota postanestésica / UCPA (Aldrete)",
      "Interconsulta anestesiología / dolor"
    ],""",
    1,
    "anest notas string array",
)

txt = rep(
    txt,
    """  const ANEST_SV_LABELS = { ta: "TA", fc: "FC", fr: "FR", temp: "T", spo2: "SpO2", glu: "Gluc" };
  function anestSvRegex(svKey) {""",
    """  const ANEST_SV_LABELS = { ta: "TA", fc: "FC", fr: "FR", temp: "T", spo2: "SpO2", glu: "Gluc" };
  function raScribeKnown() {
    const base = aiKnown();
    const folio = Array.isArray(base.folio) ? base.folio.slice() : [];
    const extra = Array.isArray(base.extra) ? base.extra.slice() : [];
    try {
      const p = typeof getActivePatient === "function" ? getActivePatient() : null;
      if (p && !p.isDemo) {
        const sala = String(p.sala || "").trim();
        const ini = String(p.ini || "").trim();
        if (sala.length >= 3 && !folio.includes(sala)) folio.push(sala);
        if (ini.length >= 3 && ini.toUpperCase() !== "DEMO" && !extra.includes(ini)) extra.push(ini);
      }
    } catch (_) {}
    return Object.assign({}, base, { folio: folio, extra: extra });
  }
  function anestSvRegex(svKey) {""",
    1,
    "anest raScribeKnown helper",
)

txt = rep(
    txt,
    '      if (re.test(cur) && modo === "agregar") return;',
    '      if (re.test(cur) && modo !== "reemplazar") return;',
    1,
    "anest raScribeWrite insertar guard",
)

txt = rep(
    txt,
    "        known: aiKnown,",
    "        known: raScribeKnown,",
    1,
    "anest RAScribe known",
)

txt = rep(
    txt,
    "        send: (body) => callBridgeAI({ systemText: body.systemInstruction, userParts: [{ text: body.prompt }], maxTokens: 2048 })",
    '        send: (body) => Promise.race([callBridgeAI({ systemText: body.systemInstruction, userParts: [{ text: body.prompt }], maxTokens: 2048 }), new Promise((_, rej) => setTimeout(() => rej(new Error("Tiempo de espera agotado (45 s).")), 45000))])',
    1,
    "anest send 45s timeout",
)

txt = rep(
    txt,
    """        if (prevSs === null) sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
        else sessionStorage.setItem(RA_NOTA_INBOX_KEY, prevSs);
      }
    })());
    return res;""",
    """        if (prevSs === null) sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
        else sessionStorage.setItem(RA_NOTA_INBOX_KEY, prevSs);
      }
    })());
    t("79. v1.18 Escriba E3: ANEST_SCRIBE_ADAPTER.notas son cadenas y raScribeKnown incluye sala/ini de ficha no demo", (function () {
      const prevF = lsGet("fichas_v1", null), prevA = lsGet("ficha_active_id", null);
      try {
        lsSet("fichas_v1", JSON.stringify([{ id: "px_a18", ini: "M.A.R.", sala: "Qx-04", isDemo: false }]));
        lsSet("ficha_active_id", "px_a18");
        const k = raScribeKnown();
        const opts = Array.from(document.querySelectorAll(".ras-select option"));
        return Array.isArray(ANEST_SCRIBE_ADAPTER.notas) && ANEST_SCRIBE_ADAPTER.notas.length === 4 &&
          ANEST_SCRIBE_ADAPTER.notas.every((n) => typeof n === "string" && n.trim().length > 0) &&
          opts.every((o) => !String(o.textContent || "").includes("[object Object]")) &&
          k.folio.includes("Qx-04") && k.extra.includes("M.A.R.");
      } finally {
        if (prevF === null) localStorage.removeItem(ANEST_CFG.prefix + "fichas_v1");
        else lsSet("fichas_v1", prevF);
        if (prevA === null) localStorage.removeItem(ANEST_CFG.prefix + "ficha_active_id");
        else lsSet("ficha_active_id", prevA);
      }
    })());
    t("80. v1.18 Escriba E3: raScribeWrite('sv:ta', ..., 'insertar') protege TA previa y 'reemplazar' actualiza", (function () {
      const ed = $("nota-editor"), prev = ed.value;
      try {
        ed.value = "TA 118/74, FC 72";
        raScribeWrite("sv:ta", "100/60", "insertar");
        const kept = ed.value.includes("118/74") && !ed.value.includes("100/60");
        raScribeWrite("sv:ta", "100/60", "reemplazar");
        const repOk = ed.value.includes("100/60") && !ed.value.includes("118/74");
        return kept && repOk;
      } finally { ed.value = prev; }
    })());
    return res;""",
    1,
    "anest selftests 79-80",
)

p.write_text(txt, encoding="utf-8")

# 2) apps/anest/sw.js -> v1.18 + arrayBuffer drain
sw_p = ROOT / "apps" / "anest" / "sw.js"
sw = sw_p.read_text(encoding="utf-8")
sw = rep(sw, "Anest Assist v1.17", "Anest Assist v1.18", 1, "anest sw comment")
sw = rep(sw, 'const CACHE_NAME = "anest-assist-v1.17";', 'const CACHE_NAME = "anest-assist-v1.18";', 1, "anest sw CACHE_NAME")
sw = rep(
    sw,
    "        coreEntries.push([asset, resp]);",
    "        const buf = await resp.arrayBuffer();\n"
    "        coreEntries.push([asset, new Response(buf, { status: resp.status, statusText: resp.statusText, headers: resp.headers })]);",
    1,
    "anest sw arrayBuffer drain",
)
sw_p.write_text(sw, encoding="utf-8")

print("OK: anest v1.18 patched")
