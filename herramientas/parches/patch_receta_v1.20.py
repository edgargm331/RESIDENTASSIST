#!/usr/bin/env python3
"""Parche Recetario v1.20: autocompletado CIE-10 OMS offline en Receta, Estudios y Referencia."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INDEX = ROOT / "apps" / "receta" / "index.html"
SW = ROOT / "apps" / "receta" / "sw.js"


def rep(src: str, old: str, new: str, count: int = 1) -> str:
    n = src.count(old)
    if n != count:
        raise AssertionError(f"Se esperaba count={count} pero se encontró {n} para:\n{old[:140]}")
    return src.replace(old, new, count)


def patch_index():
    s = INDEX.read_text(encoding="utf-8")

    s = rep(s, "/* Recetario v1.19 · Tema Base44 (Resident Assist, 100 % offline, sin IA) */", "/* Recetario v1.20 · Tema Base44 (Resident Assist, 100 % offline, sin IA) */")
    s = rep(s, '<h1>Recetario <span class="spec-pill">v1.19</span></h1>', '<h1>Recetario <span class="spec-pill">v1.20</span></h1>')
    s = rep(s, 'const VERSION = "1.19";', 'const VERSION = "1.20";')
    s = rep(s, "<h3>Autodiagnóstico determinístico (97 pruebas)</h3>", "<h3>Autodiagnóstico determinístico (98 pruebas)</h3>")
    s = rep(s, "Ejecutar pruebas (97)", "Ejecutar pruebas (98)")
    s = rep(s, "/* --------------------------------------------------- 97 Pruebas determinísticas */", "/* --------------------------------------------------- 98 Pruebas determinísticas */")

    s = rep(
        s,
        '<input type="text" id="rx-diag" placeholder="Ej. Faringoamigdalitis aguda" />',
        '<input type="text" id="rx-diag" placeholder="Ej. Faringoamigdalitis aguda (busca CIE-10)" />',
    )
    s = rep(
        s,
        '<input type="text" id="est-diag" placeholder="Ej. Diabetes mellitus tipo 2" />',
        '<input type="text" id="est-diag" placeholder="Ej. Diabetes mellitus tipo 2 (busca CIE-10)" />',
    )
    s = rep(
        s,
        '<input type="text" id="ref-diag" placeholder="Diagnóstico" />',
        '<input type="text" id="ref-diag" placeholder="Diagnóstico (busca CIE-10)" />',
    )

    s = rep(
        s,
        """  <script src="../../core/ra-core-1.1.js"></script>
  <script src="./catalogo.js"></script>""",
        """  <script src="../../core/ra-core-1.1.js"></script>
  <script src="../../core/ra-cie10-1.0.js"></script>
  <script src="./catalogo.js"></script>""",
    )

    s = rep(
        s,
        """        t("97. Escritorio responsivo (v1.19): columnas #rx-workspace / #tab-perfil intactas y barra lateral amplia >=960px", () => {
          const cssTxt = Array.from(document.querySelectorAll("style")).map((s) => s.textContent).join("\\n");
          const hasMq = /@media \\(min-width:\\s*960px\\)/.test(cssTxt) && /@media \\(min-width:\\s*1120px\\)/.test(cssTxt);
          const rxMain = document.querySelector("#rx-workspace .rx-col-main");
          const rxSide = document.querySelector("#rx-workspace .rx-col-side");
          const pfCols = document.querySelectorAll("#tab-perfil .pf-col");
          const okDom = !!rxMain && !!rxSide && pfCols.length === 2 &&
            !!rxMain.querySelector("#rx-diag") && !!rxMain.querySelector("#rx-cat-q") &&
            !!rxSide.querySelector("#rx-editor-card") && !!rxSide.querySelector("#btn-rx-emit-pdf") &&
            !!pfCols[0].querySelector("#m-nombre") && !!pfCols[1].querySelector("#sig-canvas");
          const isDesk = window.innerWidth >= 960;
          if (!isDesk) return hasMq && okDom;
          const navCs = getComputedStyle(document.querySelector(".nav-bar"));
          const bodyCs = getComputedStyle(document.body);
          return hasMq && okDom && parseFloat(navCs.width) <= 260 && parseFloat(bodyCs.paddingLeft) >= 220;
        });

        const passCount = res.filter((x) => x.pass).length;""",
        """        t("97. Escritorio responsivo (v1.19): columnas #rx-workspace / #tab-perfil intactas y barra lateral amplia >=960px", () => {
          const cssTxt = Array.from(document.querySelectorAll("style")).map((s) => s.textContent).join("\\n");
          const hasMq = /@media \\(min-width:\\s*960px\\)/.test(cssTxt) && /@media \\(min-width:\\s*1120px\\)/.test(cssTxt);
          const rxMain = document.querySelector("#rx-workspace .rx-col-main");
          const rxSide = document.querySelector("#rx-workspace .rx-col-side");
          const pfCols = document.querySelectorAll("#tab-perfil .pf-col");
          const okDom = !!rxMain && !!rxSide && pfCols.length === 2 &&
            !!rxMain.querySelector("#rx-diag") && !!rxMain.querySelector("#rx-cat-q") &&
            !!rxSide.querySelector("#rx-editor-card") && !!rxSide.querySelector("#btn-rx-emit-pdf") &&
            !!pfCols[0].querySelector("#m-nombre") && !!pfCols[1].querySelector("#sig-canvas");
          const isDesk = window.innerWidth >= 960;
          if (!isDesk) return hasMq && okDom;
          const navCs = getComputedStyle(document.querySelector(".nav-bar"));
          const bodyCs = getComputedStyle(document.body);
          return hasMq && okDom && parseFloat(navCs.width) <= 260 && parseFloat(bodyCs.paddingLeft) >= 220;
        });

        t("98. Biblioteca CIE-10 (v1.20): catálogo >=13,000, siglas (HTA/DM2/faringoamigdalitis) y autocompletado conectado", () => {
          return !!window.RACIE10 && window.RACIE10.count() >= 13000 &&
            window.RACIE10.search("HTA", { limit: 3 })[0].c === "I10" &&
            window.RACIE10.search("DM2", { limit: 5 }).some((x) => x.c === "E11.9") &&
            window.RACIE10.search("faringoamigdalitis", { limit: 5 }).some((x) => /^J03/.test(x.c)) &&
            $("rx-diag").dataset.cie10Attached === "1" &&
            $("est-diag").dataset.cie10Attached === "1" &&
            $("ref-diag").dataset.cie10Attached === "1";
        });

        const passCount = res.filter((x) => x.pass).length;""",
    )

    s = rep(
        s,
        """      renderAll();
    })();
  </script>""",
        """      if (window.RACIE10 && typeof window.RACIE10.attach === "function") {
        window.RACIE10.attach({ diagInput: $("rx-diag"), codeInput: $("rx-cie10") });
        window.RACIE10.attach({ diagInput: $("est-diag"), codeInput: $("est-cie10") });
        window.RACIE10.attach({ diagInput: $("ref-diag"), codeInput: $("ref-cie10") });
      }
      renderAll();
    })();
  </script>""",
    )

    INDEX.write_text(s, encoding="utf-8", newline="\n")
    print("OK: apps/receta/index.html actualizado a v1.20 (98 pruebas, CIE-10)")


def patch_sw():
    s = SW.read_text(encoding="utf-8")
    s = rep(s, "Recetario v1.19", "Recetario v1.20")
    s = rep(s, 'const CACHE_NAME = "receta-assist-v1.19";', 'const CACHE_NAME = "receta-assist-v1.20";')
    s = rep(
        s,
        'const OPTIONAL_ASSETS = ["./manifest.json", "./icon.svg", "../../core/ra-ds-1.0.css", "../../fonts/crimson-pro.woff2", "../../fonts/commissioner.woff2"];',
        'const OPTIONAL_ASSETS = ["./manifest.json", "./icon.svg", "../../core/ra-ds-1.0.css", "../../core/ra-cie10-1.0.js", "../../fonts/crimson-pro.woff2", "../../fonts/commissioner.woff2"];',
    )
    SW.write_text(s, encoding="utf-8", newline="\n")
    print("OK: apps/receta/sw.js actualizado a receta-assist-v1.20")


if __name__ == "__main__":
    patch_index()
    patch_sw()
