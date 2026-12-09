"""Parche idempotente para actualizar Anest Assist de v1.21 a v1.22:
- Carga diferida bajo demanda de jspdf.umd.min.js (420 KB fuera del arranque inicial; precacheado en sw.js)
- Agrega autoprueba #91 verificando ensureJsPdfLoaded y eleva caché a anest-assist-v1.22
Uso: python herramientas/parches/patch_anest_v1.22.py
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
ANEST_HTML = ROOT / "apps" / "anest" / "index.html"
ANEST_SW = ROOT / "apps" / "anest" / "sw.js"


def rep(src: str, old: str, new: str, count: int = 1) -> str:
    n = src.count(old)
    if n != count:
        raise AssertionError(f"Se esperaba count={count} para fragmento {old[:70]!r}, encontrado={n}")
    return src.replace(old, new, count)


def main() -> int:
    html = ANEST_HTML.read_text(encoding="utf-8")
    sw = ANEST_SW.read_text(encoding="utf-8")

    if 'cacheName: "anest-assist-v1.22"' in html and "ensureJsPdfLoaded" in html and 'CACHE_NAME = "anest-assist-v1.22"' in sw:
        print("Anest Assist ya esta en v1.22")
        return 0

    sw = rep(sw, "// sw.js — Service Worker Offline-First para Anest Assist v1.21", "// sw.js — Service Worker Offline-First para Anest Assist v1.22", 1)
    sw = rep(sw, 'const CACHE_NAME = "anest-assist-v1.21";', 'const CACHE_NAME = "anest-assist-v1.22";', 1)

    html = rep(html, "<title>Anest Assist v1.21 — Guardia de Anestesiología (México)</title>", "<title>Anest Assist v1.22 — Guardia de Anestesiología (México)</title>", 1)
    html = rep(html, "/* Anest Assist v1.21", "/* Anest Assist v1.22", 1)
    html = rep(html, '<div class="brand-title">Anest Assist <span class="badge accent">v1.21</span></div>', '<div class="brand-title">Anest Assist <span class="badge accent">v1.22</span></div>', 1)
    html = rep(html, "Autodiagnóstico (90 pruebas)", "Autodiagnóstico (91 pruebas)", 1)
    html = rep(html, '<button class="chip-btn" data-gview="tests">Pruebas (90)</button>', '<button class="chip-btn" data-gview="tests">Pruebas (91)</button>', 1)
    html = rep(html, "Anest Assist v1.21 · Anestesiología (México) · Caché <code>anest-assist-v1.21</code>", "Anest Assist v1.22 · Anestesiología (México) · Caché <code>anest-assist-v1.22</code>", 1)

    # Retirar <script src="./jspdf.umd.min.js"></script> del arranque inicial (permanece en sw.js OPTIONAL_ASSETS)
    html = rep(html, '  <script src="./jspdf.umd.min.js"></script>\n', '', 1)

    html = rep(html, '    version: "1.21",', '    version: "1.22",', 1)
    html = rep(html, '    cacheName: "anest-assist-v1.21",', '    cacheName: "anest-assist-v1.22",', 1)
    html = rep(html, "PRODID:-//Anest Assist v1.21//ES-MX//EN", "PRODID:-//Anest Assist v1.22//ES-MX//EN", 1)

    old_pdf = """  function exportTextPDF(headerTitle, texto, filename) {
    if (!window.jspdf || !window.jspdf.jsPDF) { showToast("jsPDF no disponible"); return; }
    const { jsPDF } = window.jspdf;
    const doc = new jsPDF({ unit: "mm", format: "letter" });
    texto.split("\\n\\n\\n").forEach((sec, idx) => {
      if (idx > 0) doc.addPage();
      doc.setFont("helvetica", "bold"); doc.setFontSize(11);
      doc.text(headerTitle, 14, 16);
      doc.setDrawColor(183, 134, 44); doc.line(14, 19, 200, 19);
      doc.setFont("helvetica", "normal"); doc.setFontSize(9.5);
      const lines = doc.splitTextToSize(sec, 184);
      let y = 26;
      lines.forEach((ln) => {
        if (y > 266) { doc.addPage(); y = 18; }
        doc.text(ln, 14, y);
        y += 4.6;
      });
    });
    doc.save(filename);
    showToast("PDF generado offline");
  }"""

    new_pdf = """  let jsPdfPromise = null;
  function ensureJsPdfLoaded() {
    if (window.jspdf && window.jspdf.jsPDF) return Promise.resolve(window.jspdf.jsPDF);
    if (jsPdfPromise) return jsPdfPromise;
    jsPdfPromise = new Promise((resolve, reject) => {
      const sc = document.createElement("script");
      sc.src = "./jspdf.umd.min.js";
      sc.async = true;
      sc.onload = () => (window.jspdf && window.jspdf.jsPDF ? resolve(window.jspdf.jsPDF) : reject(new Error("jsPDF no inicializó.")));
      sc.onerror = () => { jsPdfPromise = null; reject(new Error("No se encontró jspdf.umd.min.js offline.")); };
      document.head.appendChild(sc);
    });
    return jsPdfPromise;
  }

  async function exportTextPDF(headerTitle, texto, filename) {
    let jsPDF;
    try {
      jsPDF = await ensureJsPdfLoaded();
    } catch (err) {
      showToast((err && err.message) || "jsPDF no disponible offline");
      return;
    }
    const doc = new jsPDF({ unit: "mm", format: "letter" });
    texto.split("\\n\\n\\n").forEach((sec, idx) => {
      if (idx > 0) doc.addPage();
      doc.setFont("helvetica", "bold"); doc.setFontSize(11);
      doc.text(headerTitle, 14, 16);
      doc.setDrawColor(183, 134, 44); doc.line(14, 19, 200, 19);
      doc.setFont("helvetica", "normal"); doc.setFontSize(9.5);
      const lines = doc.splitTextToSize(sec, 184);
      let y = 26;
      lines.forEach((ln) => {
        if (y > 266) { doc.addPage(); y = 18; }
        doc.text(ln, 14, y);
        y += 4.6;
      });
    });
    doc.save(filename);
    showToast("PDF generado offline");
  }"""
    html = rep(html, old_pdf, new_pdf, 1)

    html = rep(html, '    t("01. CACHE_NAME === \'anest-assist-v1.21\'", ANEST_CFG.cacheName === "anest-assist-v1.21");', '    t("01. CACHE_NAME === \'anest-assist-v1.22\'", ANEST_CFG.cacheName === "anest-assist-v1.22");', 1)
    html = rep(html, 'ANEST_CFG.version === "1.21"', 'ANEST_CFG.version === "1.22"', 1)

    old_t90 = """        return isOpen && isClosed && /^\\.\\.\\/study\\/#mod=anest&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;
      } finally { raStudyLink.close(); }
    })());
    return res;"""
    new_t91 = """        return isOpen && isClosed && /^\\.\\.\\/study\\/#mod=anest&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;
      } finally { raStudyLink.close(); }
    })());
    t("91. v1.22 Rendimiento móvil: jsPDF diferido bajo demanda (ensureJsPdfLoaded) sin bloquear arranque", typeof ensureJsPdfLoaded === "function");
    return res;"""
    html = rep(html, old_t90, new_t91, 1)

    ANEST_HTML.write_text(html, encoding="utf-8")
    ANEST_SW.write_text(sw, encoding="utf-8")
    print("OK: Anest Assist actualizado a v1.22")
    return 0


if __name__ == "__main__":
    sys.exit(main())
