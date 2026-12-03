#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Psiq Assist v1.3: privacidad de la foto que se envia a Vision IA (mismo cambio aprobado en MG v1.2).
Recorte en hoja modal propia (sin alert/confirm nativo), re-codificacion JPEG solo del area recortada
(lado <= 1600 px, sin EXIF/GPS), #vision-no-pii como candado que se desmarca tras cada envio,
imagen solo en memoria, contrato con el puente intacto (imageBase64 = data URL, ahora siempre image/jpeg).
Pruebas 41 -> 42. Las funciones JS salen del bloque compartido _vision_crop_a.py (mismo codigo que MG).
Uso: patch_psiq_v13.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
p = root / "apps" / "psiq" / "index.html"
h = p.read_text(encoding="utf-8")


def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"psiq v1.3: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)


# Funciones JS compartidas (de _vision_crop_a.py), adaptadas a Psiq: candado #vision-no-pii y vista previa #vision-preview-img
src = (pathlib.Path(__file__).parent / "_vision_crop_a.py").read_text(encoding="utf-8")
ini = src.index('let visionCleanNote = "";')
fin_txt = "function cropPointerUp() { visionDrag = null; }"
fin = src.index(fin_txt) + len(fin_txt)
funcs = src[ini:fin].replace('let visionCleanNote = "";\n      ', "")
funcs = "\n".join(l[2:] if l.startswith("  ") else l for l in funcs.splitlines())
assert funcs.count("vision-pii-confirm") == 2 and funcs.count('$("vision-preview").removeAttribute("src");') == 1
funcs = funcs.replace("vision-pii-confirm", "vision-no-pii").replace('$("vision-preview").removeAttribute("src");', '$("vision-preview-img").removeAttribute("src");')
funcs = funcs.replace("/* v1.2 · la foto", "/* la foto").lstrip()
assert "/*" in funcs and "'''" not in funcs

# 1) Version visible, respaldo y contador (41 -> 42)
rep("Psiq Assist v1.2 · Extensiones mínimas", "Psiq Assist v1.3 · Extensiones mínimas")
rep('<span class="ver-chip">PSIQ · v1.2</span>', '<span class="ver-chip">PSIQ · v1.3</span>')
rep('<div class="foot-name">Psiq Assist v1.2 ·', '<div class="foot-name">Psiq Assist v1.3 ·')
rep('app: "psiq-assist",\n          version: "1.2",', 'app: "psiq-assist",\n          version: "1.3",')
rep("Suite de 41 Pruebas Determinísticas</h4>", "Suite de 42 Pruebas Determinísticas</h4>")
rep("Ejecutar 41 pruebas determinísticas", "Ejecutar 42 pruebas determinísticas")
rep("// 14. SUITE DE 41 PRUEBAS", "// 14. SUITE DE 42 PRUEBAS")

# 2) CSS
rep("    #vision-output { margin-top: 12px; }",
    """    #vision-output { margin-top: 12px; }
    /* Vision IA: hoja de recorte y privacidad */
    #modal-vision-crop .modal { max-width: 480px; }
    .crop-wrap { position: relative; width: 100%; max-width: 420px; margin: 10px auto 0; border-radius: 14px; overflow: hidden; background: #000; touch-action: none; }
    .crop-wrap canvas { display: block; width: 100%; height: auto; touch-action: none; cursor: crosshair; }
    .vision-warn { font-size: 13px; line-height: 1.5; color: var(--text); background: var(--danger-bg); border: 1px solid var(--danger-line); border-radius: 14px; padding: 12px 14px; margin-top: 12px; }
    .crop-reset-row { display: flex; justify-content: center; margin-top: 8px; }""")

# 3) HTML: aviso visible, boton con candado, hoja de recorte
rep("<small>Cubre o recorta nombre completo, expediente y fecha de nacimiento antes de subir</small>",
    "<small>La foto no debe incluir nombre, expediente, CURP, NSS, fecha de nacimiento, teléfono, código de barras o QR. Al elegirla podrás recortarla; se envía solo el recorte, sin EXIF/GPS.</small>")
rep('<button type="button" class="btn btn-primary" id="btn-vision-run"><svg',
    '<button type="button" class="btn btn-primary" id="btn-vision-run" disabled="disabled"><svg')
rep('  <div class="modal-backdrop" id="modal-confirm" role="alertdialog"',
    """  <!-- Vision IA: recorte y privacidad antes de analizar (cero alert/confirm nativo) -->
  <div class="modal-backdrop" id="modal-vision-crop" role="dialog" aria-modal="true" aria-labelledby="vision-crop-title">
    <div class="modal">
      <div class="modal-grab"></div>
      <div class="modal-head"><h3 id="vision-crop-title"><svg class="ic"><use href="#i-shield"/></svg> Recorta la foto</h3><button type="button" class="icon-round" id="btn-vision-crop-x" aria-label="Cancelar"><svg class="ic"><use href="#i-x"/></svg></button></div>
      <div class="vision-warn"><strong>Antes de enviar:</strong> la foto no debe mostrar nombre, expediente, CURP, NSS, fecha de nacimiento, teléfono ni código de barras o QR. Recorta solo la zona que necesitas.</div>
      <div class="crop-wrap"><canvas id="vision-crop-canvas" aria-label="Recuadro de recorte"></canvas></div>
      <div class="crop-reset-row"><button type="button" class="btn btn-secondary btn-sm" id="btn-vision-crop-reset">Reiniciar recorte</button></div>
      <div class="btn-duo" style="margin-top:14px">
        <button type="button" class="btn btn-secondary" id="btn-vision-crop-cancel">Cancelar</button>
        <button type="button" class="btn btn-primary" id="btn-vision-crop-ok">Usar recorte</button>
      </div>
    </div>
  </div>

  <div class="modal-backdrop" id="modal-confirm" role="alertdialog\"""")

# 4) JS: estado en memoria y funciones
rep('      visionDataUrl: "",\n', '')
rep('    function initVisionUI() {\n      $("vision-file").addEventListener("change", (ev) => {',
    "    /* Vision IA: la foto vive solo en memoria (imagen + recuadro); nunca en localStorage ni en el historial */\n    "
    + funcs.replace("\n", "\n") + '\n\n    function initVisionUI() {\n      $("vision-file").addEventListener("change", (ev) => {')
rep("""        const file = ev.target.files && ev.target.files[0];
        if (!file) return;
        const reader = new FileReader();
        reader.onload = () => {
          state.visionDataUrl = String(reader.result || "");
          $("vision-preview-img").src = state.visionDataUrl;
          $("vision-preview-wrap").classList.remove("hidden");
          $("vision-no-pii").checked = false;
        };
        reader.readAsDataURL(file);
      });
      $("btn-vision-clear").addEventListener("click", () => {
        state.visionDataUrl = "";
        $("vision-file").value = "";
        $("vision-preview-wrap").classList.add("hidden");
        $("vision-output").textContent = "";
      });""", """        const file = ev.target.files && ev.target.files[0];
        if (!file) return;
        clearVisionImage(); /* foto nueva: se descarta la anterior y se desmarca el candado */
        const url = URL.createObjectURL(file);
        const img = new Image();
        img.onload = () => {
          URL.revokeObjectURL(url);
          visionPending = img;
          const cv = $("vision-crop-canvas");
          const d = capLongSide(img.naturalWidth || img.width, img.naturalHeight || img.height, 640);
          cv.width = d.w; cv.height = d.h;
          resetCropRect();
          openModal("modal-vision-crop");
        };
        img.onerror = () => { URL.revokeObjectURL(url); clearVisionImage(); showToast("No se pudo leer la imagen."); };
        img.src = url;
      });
      (() => {
        const cv = $("vision-crop-canvas");
        cv.addEventListener("pointerdown", cropPointerDown);
        cv.addEventListener("pointermove", cropPointerMove);
        cv.addEventListener("pointerup", cropPointerUp);
        cv.addEventListener("pointercancel", cropPointerUp);
      })();
      $("btn-vision-crop-reset").addEventListener("click", resetCropRect);
      $("btn-vision-crop-x").addEventListener("click", cancelVisionCrop);
      $("btn-vision-crop-cancel").addEventListener("click", cancelVisionCrop);
      $("modal-vision-crop").addEventListener("click", (ev) => { if (ev.target === ev.currentTarget) cancelVisionCrop(); });
      $("btn-vision-crop-ok").addEventListener("click", () => {
        if (!visionPending || !visionDraw) return;
        const cv = $("vision-crop-canvas"), sx = (visionPending.naturalWidth || visionPending.width) / cv.width, sy = (visionPending.naturalHeight || visionPending.height) / cv.height;
        visionCropImg = visionPending;
        visionCropRect = { x: visionDraw.x * sx, y: visionDraw.y * sy, w: visionDraw.w * sx, h: visionDraw.h * sy };
        visionPending = null; visionDraw = null; visionDrag = null;
        cv.width = 0; cv.height = 0;
        $("vision-preview-img").src = cropToJpegUrl(visionCropImg, visionCropRect, 320, 0.7); /* vista previa del recorte, solo en memoria */
        $("vision-preview-wrap").classList.remove("hidden");
        $("vision-no-pii").checked = false;
        closeVisionCropSheet();
        updateVisionRunGate();
      });
      $("vision-no-pii").addEventListener("change", updateVisionRunGate);
      $("btn-vision-clear").addEventListener("click", () => {
        clearVisionImage();
        $("vision-output").textContent = "";
      });""")
rep("        if (!state.visionDataUrl) {", "        if (!visionCropImg || !visionCropRect) {")
rep("            imageBase64: state.visionDataUrl\n", "            imageBase64: reencodeCropToJpeg(visionCropImg, visionCropRect)\n")
rep("""        } finally {
          btn.disabled = false;
        }
      });
    }

    // Historial con TTL""", """        } finally {
          clearVisionImage(); /* la foto no se conserva: se limpia y se desmarca el candado tras cada envío */
        }
      });
    }

    // Historial con TTL""")

# 5) Prueba nueva (41 -> 42)
rep("RA_BK_ITER === 600000 && RA_BK_ITER_LEGACY === 120000;\n        }]\n      ];", r'''RA_BK_ITER === 600000 && RA_BK_ITER_LEGACY === 120000;
        }],
        ["42. v1.3: Vision IA re-codifica a JPEG (lado <= 1600 px) y mimeType siempre image/jpeg", () => {
          const a = capLongSide(3200, 2400, 1600), b = capLongSide(640, 480, 1600), c = document.createElement("canvas"); c.width = 40; c.height = 30;
          const url = reencodeCropToJpeg(c, { x: 0, y: 0, w: 40, h: 30 }), inl = buildVisionInline("data:image/png;base64,QUJD").inlineData;
          return a.w === 1600 && a.h === 1200 && b.w === 640 && b.h === 480 && /^data:image\/jpeg;base64,/.test(url) && inl.mimeType === "image/jpeg" && inl.data === "QUJD" && buildVisionInline("QUJD").inlineData.data === "QUJD";
        }]
      ];''')

p.write_text(h, encoding="utf-8")


def edit(rel, pairs):
    f = root / rel
    t = f.read_text(encoding="utf-8")
    for old, new in pairs:
        assert t.count(old) == 1, f"psiq v1.3 {rel}: {old[:80]!r} -> {t.count(old)}"
        t = t.replace(old, new)
    f.write_text(t, encoding="utf-8")


# 6) sw.js
edit("apps/psiq/sw.js", [("Psiq Assist v1.2", "Psiq Assist v1.3"), ('const CACHE_NAME = "psiq-assist-v1.2";', 'const CACHE_NAME = "psiq-assist-v1.3";')])

# 7) Hub: tarjeta de Psiq
hub = (root / "index.html").read_text(encoding="utf-8")
i = hub.index('id: "psiq",')
j = hub.index("\n        {", i)
card = hub[i:j]
assert card.count('version: "v1.2"') == 1 and card.count('"41 pruebas"') == 1, "psiq: tarjeta del Hub"
card = card.replace('version: "v1.2"', 'version: "v1.3"').replace('"41 pruebas"', '"42 pruebas"')
(root / "index.html").write_text(hub[:i] + card + hub[j:], encoding="utf-8")

# 8) Documentos
edit("README.md", [("Psiq Assist v1.2  (41 pruebas)", "Psiq Assist v1.3  (42 pruebas)")])
edit("CLAUDE.md", [("| psiq | Psiq Assist | v1.2 | 41 |", "| psiq | Psiq Assist | v1.3 | 42 |")])
edit("docs/Resident-Assist-plan.md", [("| Psiq | `apps/psiq/` | v1.2 (41 pruebas) |", "| Psiq | `apps/psiq/` | v1.3 (42 pruebas, Vision IA con recorte) |"), ("Psiq 41/41", "Psiq 42/42 (v1.3, Vision IA con recorte)")])
print("psiq v1.3: parche completo")
