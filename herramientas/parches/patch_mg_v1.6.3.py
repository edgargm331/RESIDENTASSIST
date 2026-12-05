#!/usr/bin/env python3
"""Parche MG Assist v1.6.3: autocompletado CIE-10 OMS en Historia Clínica, Ficha, Nota y Recetas."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INDEX = ROOT / "apps" / "mg" / "index.html"
SW = ROOT / "apps" / "mg" / "sw.js"


def rep(src: str, old: str, new: str, count: int = 1) -> str:
    n = src.count(old)
    if n != count:
        raise AssertionError(f"Se esperaba count={count} pero se encontró {n} para:\n{old[:140]}")
    return src.replace(old, new, count)


def patch_index():
    s = INDEX.read_text(encoding="utf-8")

    s = rep(s, 'MG Assist v1.6.2 · Tema "Base44" (Núcleo Resident Assist)', 'MG Assist v1.6.3 · Tema "Base44" (Núcleo Resident Assist)')
    s = rep(s, '<h1>MG Assist <span class="spec-pill">MG · v1.6.2</span></h1>', '<h1>MG Assist <span class="spec-pill">MG · v1.6.3</span></h1>')
    s = rep(s, '<strong>MG Assist v1.6.2</strong> · Base Resident Assist · 100 % offline · LFPDPPP &amp; NOM-004<br/>', '<strong>MG Assist v1.6.3</strong> · Base Resident Assist · 100 % offline · LFPDPPP &amp; NOM-004<br/>')
    s = rep(s, '<h3 id="cfg-title">Ajustes · MG Assist v1.6.2</h3>', '<h3 id="cfg-title">Ajustes · MG Assist v1.6.3</h3>')
    s = rep(s, 'const APP_META = { id: "mg-assist", name: "MG Assist", specialty: "mg", version: "1.6.2", prefix: "ra_v1_" };', 'const APP_META = { id: "mg-assist", name: "MG Assist", specialty: "mg", version: "1.6.3", prefix: "ra_v1_" };')
    s = rep(s, "<h4>Autodiagnóstico determinístico (90 pruebas)</h4>", "<h4>Autodiagnóstico determinístico (91 pruebas)</h4>")
    s = rep(s, "Ejecutar pruebas (90)", "Ejecutar pruebas (91)")
    s = rep(s, "AJUSTES: MÓDULOS, PUENTE, RESPALDO CIFRADO AES-GCM & 90 PRUEBAS", "AJUSTES: MÓDULOS, PUENTE, RESPALDO CIFRADO AES-GCM & 91 PRUEBAS")
    s = rep(s, "// 90 Pruebas Determinísticas Reales", "// 91 Pruebas Determinísticas Reales")

    s = rep(
        s,
        """  <script src="../../core/ra-core-1.1.js"></script>
  <script>""",
        """  <script src="../../core/ra-core-1.1.js"></script>
  <script src="../../core/ra-cie10-1.0.js"></script>
  <script>""",
    )

    s = rep(
        s,
        '          diagnostico: { texto: String(s.diag !== undefined ? s.diag : rxState.diag || ""), cie10: "" },',
        """          diagnostico: (function () {
            const rawDx = String(s.diag !== undefined ? s.diag : rxState.diag || "").trim();
            const mCie = rawDx.match(/\\s*\\(([A-Z]\\d{2}(?:\\.[0-9A-Z])?)\\)$/);
            return mCie ? { texto: rawDx.slice(0, mCie.index).trim(), cie10: mCie[1] } : { texto: rawDx, cie10: "" };
          })(),""",
    )

    s = rep(
        s,
        """        diagnosticos: () => hcEstSel("estadoSecciones.diagnosticos", "diagnosticos") + hcLista("diagnosticos", "Diagnósticos", [
          { k: "texto", l: "Diagnóstico" }, { k: "cie10.codigo", l: "CIE-10 código (manual)" }, { k: "cie10.texto", l: "CIE-10 texto (manual)" },
          { k: "tipo", l: "Tipo", t: "sel", opts: [["principal", "Principal"], ["secundario", "Secundario"]] },
          { k: "certeza", l: "Certeza", t: "sel", opts: [["presuntivo", "Presuntivo"], ["confirmado", "Confirmado"]] }
        ]),""",
        """        diagnosticos: () => hcEstSel("estadoSecciones.diagnosticos", "diagnosticos") + hcLista("diagnosticos", "Diagnósticos", [
          { k: "texto", l: "Diagnóstico", ph: "Buscar diagnóstico o código CIE-10..." }, { k: "cie10.codigo", l: "CIE-10 código", ph: "Ej. I10 o E11.9" }, { k: "cie10.texto", l: "CIE-10 descripción", ph: "Se llena al seleccionar" },
          { k: "tipo", l: "Tipo", t: "sel", opts: [["principal", "Principal"], ["secundario", "Secundario"]] },
          { k: "certeza", l: "Certeza", t: "sel", opts: [["presuntivo", "Presuntivo"], ["confirmado", "Confirmado"]] }
        ]),""",
    )

    s = rep(
        s,
        """      function hcRender() {
        if (!hcDoc) return;
        const modal = $("modal-hc").querySelector(".modal"), st = modal.scrollTop;
        $("hc-form").innerHTML = RAHC.secciones.map(hcSeccionHtml).join("");
        if ($("hc-nav")) $("hc-nav").innerHTML = hcNavHtml();
        modal.scrollTop = st;
        const id = hcDoc.identificacion, ed = id.edad && id.edad.valor != null ? id.edad.valor + " " + (id.edad.unidad === "m" ? "meses" : id.edad.unidad === "d" ? "días" : "a") : "";
        const cad = hcDoc.caduca ? new Date(hcDoc.caduca) : null;
        $("hc-resumen").textContent = [id.iniciales || initialsOf(id.nombre), ed, id.sexo].filter(Boolean).join(" · ") +
          (cad && !isNaN(cad.getTime()) ? " · caduca con la ficha: " + formatFechaMx(cad) + " " + cad.toLocaleTimeString("es-MX", { hour: "2-digit", minute: "2-digit" }) : "");
        hcActualizarProgreso();
      }""",
        """      let hcCieCtrls = [];
      function hcAttachCie10() {
        while (hcCieCtrls.length) {
          const c = hcCieCtrls.pop();
          if (c && typeof c.destroy === "function") c.destroy();
        }
        if (!(window.RACIE10 && typeof window.RACIE10.attach === "function")) return;
        const sec = $("hc-form").querySelector('details[data-sec="diagnosticos"]');
        if (!sec) return;
        sec.querySelectorAll(".hc-item").forEach((item) => {
          const diagInput = item.querySelector('input[data-hc^="diagnosticos."][data-hc$=".texto"]:not([data-hc$=".cie10.texto"])');
          const codeInput = item.querySelector('input[data-hc$=".cie10.codigo"]');
          const textInput = item.querySelector('input[data-hc$=".cie10.texto"]');
          if (!diagInput || !codeInput) return;
          const ctrl = window.RACIE10.attach({ diagInput, codeInput, textInput });
          if (ctrl) hcCieCtrls.push(ctrl);
        });
      }
      function hcRender() {
        if (!hcDoc) return;
        const modal = $("modal-hc").querySelector(".modal"), st = modal.scrollTop;
        $("hc-form").innerHTML = RAHC.secciones.map(hcSeccionHtml).join("");
        if ($("hc-nav")) $("hc-nav").innerHTML = hcNavHtml();
        modal.scrollTop = st;
        const id = hcDoc.identificacion, ed = id.edad && id.edad.valor != null ? id.edad.valor + " " + (id.edad.unidad === "m" ? "meses" : id.edad.unidad === "d" ? "días" : "a") : "";
        const cad = hcDoc.caduca ? new Date(hcDoc.caduca) : null;
        $("hc-resumen").textContent = [id.iniciales || initialsOf(id.nombre), ed, id.sexo].filter(Boolean).join(" · ") +
          (cad && !isNaN(cad.getTime()) ? " · caduca con la ficha: " + formatFechaMx(cad) + " " + cad.toLocaleTimeString("es-MX", { hour: "2-digit", minute: "2-digit" }) : "");
        hcActualizarProgreso();
        hcAttachCie10();
      }""",
    )

    s = rep(
        s,
        """          ["v1.6.1 Lípidos: tile en Crónicos, panel #calc-lipidos, tile de Recetas y accesos «Lípidos» y «Estatinas» en el buscador", () => {
            const e = Array.from(document.querySelectorAll("#cron-subnav .tile[data-calc]")).map((x) => x.dataset.calc);
            return e.indexOf("lipidos") >= 0 && !!$("calc-lipidos") && !!document.querySelector('#rx-proto-grid .tile[data-proto="lipidos"]') && !!$("rx-extra-lipidos") &&
              JUMP_ITEMS.some((x) => /Lípidos/.test(x.lbl)) && JUMP_ITEMS.some((x) => /Estatinas/.test(x.lbl));
          }]
        ];""",
        """          ["v1.6.1 Lípidos: tile en Crónicos, panel #calc-lipidos, tile de Recetas y accesos «Lípidos» y «Estatinas» en el buscador", () => {
            const e = Array.from(document.querySelectorAll("#cron-subnav .tile[data-calc]")).map((x) => x.dataset.calc);
            return e.indexOf("lipidos") >= 0 && !!$("calc-lipidos") && !!document.querySelector('#rx-proto-grid .tile[data-proto="lipidos"]') && !!$("rx-extra-lipidos") &&
              JUMP_ITEMS.some((x) => /Lípidos/.test(x.lbl)) && JUMP_ITEMS.some((x) => /Estatinas/.test(x.lbl));
          }],
          ["v1.6.3 Biblioteca CIE-10: catálogo >=13,000, siglas (HTA/DM2/apendicitis) y autocompletado conectado", () => {
            return !!window.RACIE10 && window.RACIE10.count() >= 13000 &&
              window.RACIE10.search("HTA", { limit: 3 })[0].c === "I10" &&
              window.RACIE10.search("DM2", { limit: 5 }).some((x) => x.c === "E11.9") &&
              window.RACIE10.search("apendicitis", { limit: 5 }).some((x) => x.c === "K35.8") &&
              $("ficha-dx").dataset.cie10Attached === "1" &&
              $("nota-dx").dataset.cie10Attached === "1" &&
              $("rx-receta-diag").dataset.cie10Attached === "1";
          }]
        ];""",
    )

    s = rep(
        s,
        """      const fInit = getActiveFicha();
      if (fInit) syncFichaToApp(fInit);
    })();""",
        """      const fInit = getActiveFicha();
      if (fInit) syncFichaToApp(fInit);
      if (window.RACIE10 && typeof window.RACIE10.attach === "function") {
        window.RACIE10.attach({ diagInput: $("ficha-dx"), mode: "single" });
        window.RACIE10.attach({ diagInput: $("nota-dx"), mode: "single" });
        window.RACIE10.attach({ diagInput: $("rx-receta-diag"), mode: "single" });
      }
    })();""",
    )

    INDEX.write_text(s, encoding="utf-8", newline="\n")
    print("OK: apps/mg/index.html actualizado a v1.6.3 (91 pruebas, CIE-10)")


def patch_sw():
    s = SW.read_text(encoding="utf-8")
    s = rep(s, "MG Assist v1.6.2", "MG Assist v1.6.3")
    s = rep(s, 'const CACHE_NAME = "mg-assist-v1.6.2";', 'const CACHE_NAME = "mg-assist-v1.6.3";')
    s = rep(
        s,
        'const OPTIONAL_ASSETS = ["./manifest.json", "./icon.svg", "../../core/ra-ds-1.0.css", "../../fonts/crimson-pro.woff2", "../../fonts/commissioner.woff2"];',
        'const OPTIONAL_ASSETS = ["./manifest.json", "./icon.svg", "../../core/ra-ds-1.0.css", "../../core/ra-cie10-1.0.js", "../../fonts/crimson-pro.woff2", "../../fonts/commissioner.woff2"];',
    )
    SW.write_text(s, encoding="utf-8", newline="\n")
    print("OK: apps/mg/sw.js actualizado a mg-assist-v1.6.3")


if __name__ == "__main__":
    patch_index()
    patch_sw()
