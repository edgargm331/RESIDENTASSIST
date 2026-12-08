import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]


def rep(text, old, new, expected, label):
    n = text.count(old)
    if n != expected:
        raise RuntimeError(f"[{label}] expected {expected} occurrences, found {n}")
    return text.replace(old, new)


# 1) apps/urg/index.html -> v1.14 (ESTRICTO ES5)
p = ROOT / "apps" / "urg" / "index.html"
txt = p.read_text(encoding="utf-8")

txt = rep(txt, "Urg Assist v1.13", "Urg Assist v1.14", 2, "urg version banners")
txt = rep(txt, '<h3 id="cfg-title">Ajustes <span class="ver-chip">Urg v1.13</span></h3>', '<h3 id="cfg-title">Ajustes <span class="ver-chip">Urg v1.14</span></h3>', 1, "urg settings chip")

txt = rep(
    txt,
    """    notas: [
      { id: "inicial", label: "Ingreso a Urgencias" },
      { id: "evolucion", label: "Evolución / Revaloración" },
      { id: "choque", label: "Choque / Estabilización" },
      { id: "egreso", label: "Nota de Egreso / Alta" }
    ],""",
    """    notas: [
      "Ingreso a Urgencias",
      "Evolución / Revaloración",
      "Choque / Estabilización",
      "Nota de Egreso / Alta"
    ],""",
    1,
    "urg notas string array",
)

txt = rep(
    txt,
    '      if (exists && modo === "agregar") return;',
    '      if (exists && modo !== "reemplazar") return;',
    1,
    "urg raScribeWrite sv guard",
)

txt = rep(
    txt,
    '      if (modo === "agregar" && el.value && el.value !== "Reservado a evolución") return;',
    '      if (modo !== "reemplazar" && el.value && el.value !== "Reservado a evolución") return;',
    1,
    "urg raScribeWrite prog guard",
)

txt = rep(
    txt,
    """    return callAiBridge(body).then(function (res) {
      return res && res.text ? res.text : "";
    });""",
    """    return Promise.race([
      callAiBridge(body).then(function (res) {
        return res && res.text ? res.text : "";
      }),
      new Promise(function (_, rej) {
        setTimeout(function () { rej(new Error("Tiempo de espera agotado (45 s).")); }, 45000);
      })
    ]);""",
    1,
    "urg raScribeSend 45s timeout ES5",
)

txt = rep(
    txt,
    """        return isOpen && noWrite && closed;
      } finally {
        dxEl.value = pDx; hpiEl.value = pHpi;
        if (prevSs === null) sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
        else sessionStorage.setItem(RA_NOTA_INBOX_KEY, prevSs);
      }
    })(), "");""",
    """        return isOpen && noWrite && closed;
      } finally {
        dxEl.value = pDx; hpiEl.value = pHpi;
        if (prevSs === null) sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
        else sessionStorage.setItem(RA_NOTA_INBOX_KEY, prevSs);
      }
    })(), "");

    check("70. v1.14 Escriba E3: URG_SCRIBE_ADAPTER.notas son cadenas ES5 válidas (sin [object Object])", (function () {
      var i, okN = Array.isArray(URG_SCRIBE_ADAPTER.notas) && URG_SCRIBE_ADAPTER.notas.length === 4;
      for (i = 0; i < URG_SCRIBE_ADAPTER.notas.length; i++) {
        if (typeof URG_SCRIBE_ADAPTER.notas[i] !== "string" || !URG_SCRIBE_ADAPTER.notas[i]) okN = false;
      }
      var opts = document.querySelectorAll(".ras-select option");
      for (i = 0; i < opts.length; i++) {
        if (String(opts[i].textContent || "").indexOf("[object Object]") !== -1) okN = false;
      }
      return okN;
    })(), "");

    check("71. v1.14 Escriba E3: raScribeWrite con 'insertar' protege #note-vitals TA y #note-prog previos", (function () {
      var svEl = $("note-vitals"), prEl = $("note-prog");
      var pSv = svEl.value, pPr = prEl.value;
      try {
        svEl.value = "TA 130/80";
        raScribeWrite("sv:ta", "100/60", "insertar");
        var keptSv = svEl.value.indexOf("130/80") !== -1 && svEl.value.indexOf("100/60") === -1;
        prEl.value = "Grave para la vida y la función";
        raScribeWrite("note-prog", "bueno", "insertar");
        var keptPr = prEl.value.indexOf("Grave") !== -1;
        raScribeWrite("note-prog", "bueno", "reemplazar");
        var repPr = prEl.value.indexOf("Bueno") !== -1;
        return keptSv && keptPr && repPr;
      } finally {
        svEl.value = pSv; prEl.value = pPr;
      }
    })(), "");""",
    1,
    "urg selftests 70-71",
)

p.write_text(txt, encoding="utf-8")

# 2) apps/urg/sw.js -> v1.14 + arrayBuffer drain
sw_p = ROOT / "apps" / "urg" / "sw.js"
sw = sw_p.read_text(encoding="utf-8")
sw = rep(sw, "Urg Assist v1.13", "Urg Assist v1.14", 1, "urg sw comment")
sw = rep(sw, 'const CACHE_NAME = "urg-assist-v1.13";', 'const CACHE_NAME = "urg-assist-v1.14";', 1, "urg sw CACHE_NAME")
sw = rep(
    sw,
    """            if (isCacheable(asset, resp, true)) {
              coreEntries.push([asset, resp]);
              anyPageOk = true;
            }""",
    """            if (isCacheable(asset, resp, true)) {
              const buf = await resp.arrayBuffer();
              coreEntries.push([asset, new Response(buf, { status: resp.status, statusText: resp.statusText, headers: resp.headers })]);
              anyPageOk = true;
            }""",
    1,
    "urg sw arrayBuffer drain html",
)
sw = rep(
    sw,
    """          if (!isCacheable(asset, resp, false)) {
            throw new Error("Falta activo esencial del núcleo: se conserva la versión guardada.");
          }
          coreEntries.push([asset, resp]);""",
    """          if (!isCacheable(asset, resp, false)) {
            throw new Error("Falta activo esencial del núcleo: se conserva la versión guardada.");
          }
          const buf = await resp.arrayBuffer();
          coreEntries.push([asset, new Response(buf, { status: resp.status, statusText: resp.statusText, headers: resp.headers })]);""",
    1,
    "urg sw arrayBuffer drain core",
)
sw_p.write_text(sw, encoding="utf-8")

print("OK: urg v1.14 patched")
