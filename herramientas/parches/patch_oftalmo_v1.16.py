# patch_oftalmo_v1.16.py — Oftalmo Assist v1.16: botón «Estudiar este tema» hacia Resident Study v1.0 (RAStudyLink 1.0, 91 pruebas)
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _study_link_a import ROOT, _read, _write, apply, rep  # noqa: E402

if __name__ == "__main__":
    apply('oftalmo', 'Oftalmo Assist', '1.15', '1.16', 88, 91, 4, 'Glaucoma agudo de ángulo cerrado', 'glaucoma-agudo-angulo-cerrado')
    hp = ROOT / "apps/oftalmo/index.html"
    t, eol = _read(hp)
    t = rep(
        t,
        '["Versión 1.15 y contador de pruebas coherente en título, botón, encabezado y ajustes", () => { const n = String(tests.length); return APP_META.version === "1.15" && APP_META.id === "oftalmo-assist" && KA("x") === "ra_v1_oftalmo_x" && $("btn-run-selftest").textContent.indexOf("(" + n + ")") !== -1 && $("selftest-title").textContent.indexOf("(" + n + " pruebas)") !== -1 && $("cfg-title").textContent.indexOf("v1.15") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.15") !== -1 && document.title.indexOf("Oftalmo Assist") === 0; }],',
        '["Versión 1.16 y contador de pruebas coherente en título, botón, encabezado y ajustes", () => { const n = String(tests.length); return APP_META.version === "1.16" && APP_META.id === "oftalmo-assist" && KA("x") === "ra_v1_oftalmo_x" && $("btn-run-selftest").textContent.indexOf("(" + n + ")") !== -1 && $("selftest-title").textContent.indexOf("(" + n + " pruebas)") !== -1 && $("cfg-title").textContent.indexOf("v1.16") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.16") !== -1 && document.title.indexOf("Oftalmo Assist") === 0; }],',
        1,
        "oftalmo selftest version assertion",
    )
    _write(hp, t, eol)
    print("OK oftalmo version assertion -> v1.16")
