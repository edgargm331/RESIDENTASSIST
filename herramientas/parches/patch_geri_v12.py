#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Geri Assist v1.2: privacidad de la foto que se envia a Vision IA (mismo criterio que MG/Urg).
Antes la foto se re-codificaba completa al elegirla (1280 px, JPEG) y se guardaba en state.visionImage.
Ahora: hoja modal propia con recorte y aviso de datos personales (sin alert/confirm nativo); al analizar
se re-codifica SOLO el area recortada (lado <= 1600 px, JPEG, sin EXIF/GPS); #vis-no-pii deshabilita
el envio hasta marcarlo y se desmarca tras cada envio; la imagen vive solo en memoria.
Contrato del puente intacto: {task, prompt, imageBase64, imageMimeType:"image/jpeg"}. Pruebas 41 -> 42.
Uso: patch_geri_v12.py <repo residentassist>
"""
import pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from _vision_crop_js import funciones

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
p = root / "apps" / "geri" / "index.html"
h = p.read_text(encoding="utf-8")


def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"geri v1.2: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)


FUNCS = funciones(pii="vis-no-pii", prev="vis-preview-img", wrap="vis-preview-wrap", archivo="vis-file", run="btn-vis-run")

# 1) Version visible, respaldo y contador (41 -> 42)
rep("Geri Assist v1.1 · Arquitectura Base44", "Geri Assist v1.2 · Arquitectura Base44")
rep('<span class="ver-chip">GERI · v1.1</span>', '<span class="ver-chip">GERI · v1.2</span>')
rep('<p class="foot-name">Geri Assist v1.1 ·', '<p class="foot-name">Geri Assist v1.2 ·')
rep('app: "geri-assist",\n        version: "1.1",', 'app: "geri-assist",\n        version: "1.2",')
rep("Autodiagnóstico Clínico Determinístico (41 pruebas)", "Autodiagnóstico Clínico Determinístico (42 pruebas)")
rep("Ejecutar 41 pruebas determinísticas", "Ejecutar 42 pruebas determinísticas")
rep("// 14. SUITE DE 41 PRUEBAS", "// 14. SUITE DE 42 PRUEBAS")

# 2) CSS
rep('    .file-drop input[type="file"] { position: absolute; inset: 0; opacity: 0; width: 100%; cursor: pointer; }',
    '''    .file-drop input[type="file"] { position: absolute; inset: 0; opacity: 0; width: 100%; cursor: pointer; }
    /* Vision IA: hoja de recorte y privacidad */
    #modal-vision-crop .modal { max-width: 480px; }
    .crop-wrap { position: relative; width: 100%; max-width: 420px; margin: 10px auto 0; border-radius: 14px; overflow: hidden; background: #000; touch-action: none; }
    .crop-wrap canvas { display: block; width: 100%; height: auto; touch-action: none; cursor: crosshair; }
    .vision-warn { font-size: 13px; line-height: 1.5; color: var(--text); background: var(--danger-bg); border: 1px solid var(--danger-line); border-radius: 14px; padding: 12px 14px; margin-top: 12px; }
    .crop-reset-row { display: flex; justify-content: center; margin-top: 8px; }''')

# 3) HTML: aviso visible, boton con candado, hoja de recorte
rep("<small>Cubre o recorta nombre, expediente y teléfono antes de enviar</small>",
    "<small>La foto no debe incluir nombre, expediente, CURP, NSS, fecha de nacimiento, teléfono, código de barras o QR. Al elegirla podrás recortarla; se envía solo el recorte, sin EXIF/GPS.</small>")
rep('<button type="button" class="btn btn-primary btn-block" id="btn-vis-run"><svg',
    '<button type="button" class="btn btn-primary btn-block" id="btn-vis-run" disabled="disabled"><svg')
rep('''  <!-- ======================================================
       MODAL 5: CONFIRMACIÓN PERSONALIZADA''', '''  <!-- Vision IA: recorte y privacidad antes de analizar (cero alert/confirm nativo) -->
  <div class="modal-backdrop" id="modal-vision-crop" role="dialog" aria-modal="true" aria-labelledby="vision-crop-title">
    <div class="modal">
      <div class="modal-grab"></div>
      <div class="modal-head"><h3 id="vision-crop-title"><svg class="ic gold"><use href="#i-shield"/></svg> Recorta la foto</h3><button type="button" class="icon-round" id="btn-vision-crop-x" aria-label="Cancelar"><svg class="ic"><use href="#i-x"/></svg></button></div>
      <div class="vision-warn"><strong>Antes de enviar:</strong> la foto no debe mostrar nombre, expediente, CURP, NSS, fecha de nacimiento, teléfono ni código de barras o QR. Recorta solo la zona que necesitas.</div>
      <div class="crop-wrap"><canvas id="vision-crop-canvas" aria-label="Recuadro de recorte"></canvas></div>
      <div class="crop-reset-row"><button type="button" class="btn btn-secondary btn-sm" id="btn-vision-crop-reset">Reiniciar recorte</button></div>
      <div class="btn-duo">
        <button type="button" class="btn btn-secondary" id="btn-vision-crop-cancel">Cancelar</button>
        <button type="button" class="btn btn-primary" id="btn-vision-crop-ok">Usar recorte</button>
      </div>
    </div>
  </div>

  <!-- ======================================================
       MODAL 5: CONFIRMACIÓN PERSONALIZADA''')

# 4) JS: estado en memoria, funciones y flujo
rep("      visionImage: null,\n", "")
old_handle = h[h.index("    function handleVisionFile(file) {"):h.index("    async function runVisionAI() {")]
assert old_handle.count("readAsDataURL") == 1 and old_handle.count("toDataURL") == 1
rep(old_handle, "    /* Vision IA: la foto vive solo en memoria (imagen + recuadro); nunca en localStorage ni en el historial */\n    " + FUNCS + '''

    function handleVisionFile(file) {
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
    }

''')
rep("      if (!state.visionImage) {", "      if (!visionCropImg || !visionCropRect) {")
rep('''        const res = await callWorkerAI({
          task: $("vis-task").value,''', '''        const visionJpeg = reencodeCropToJpeg(visionCropImg, visionCropRect); /* solo el area recortada, JPEG sin EXIF/GPS */
        const res = await callWorkerAI({
          task: $("vis-task").value,''')
rep('''          imageBase64: state.visionImage.b64,
          imageMimeType: state.visionImage.mime''', '''          imageBase64: buildVisionInline(visionJpeg).inlineData.data,
          imageMimeType: "image/jpeg"''')
rep('''      } finally {
        btn.disabled = false;
      }
    }

    // Historial TTL 24h''', '''      } finally {
        clearVisionImage(); /* la foto no se conserva: se limpia y se desmarca el candado tras cada envío */
      }
    }

    // Historial TTL 24h''')
rep('''      $("btn-vis-clear").addEventListener("click", () => {
        state.visionImage = null;
        $("vis-file").value = "";
        $("vis-preview-wrap").classList.add("hidden");
        $("vis-output").textContent = "";
      });
      $("btn-vis-run").addEventListener("click", runVisionAI);''', '''      $("btn-vis-clear").addEventListener("click", () => {
        clearVisionImage();
        $("vis-output").textContent = "";
      });
      $("btn-vis-run").addEventListener("click", runVisionAI);
      $("vis-no-pii").addEventListener("change", updateVisionRunGate);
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
        $("vis-preview-img").src = cropToJpegUrl(visionCropImg, visionCropRect, 320, 0.7); /* vista previa del recorte, solo en memoria */
        $("vis-file-info").textContent = "Recorte listo para análisis (se envía solo esta zona)";
        $("vis-preview-wrap").classList.remove("hidden");
        $("vis-no-pii").checked = false;
        closeVisionCropSheet();
        updateVisionRunGate();
      });''')

# 5) Prueba nueva (41 -> 42)
rep("RA_BK_ITER === 600000 && RA_BK_ITER_LEGACY === 120000;\n        }]\n      ];", r'''RA_BK_ITER === 600000 && RA_BK_ITER_LEGACY === 120000;
        }],
        ["42. v1.2: Vision IA re-codifica a JPEG (lado <= 1600 px) y mimeType siempre image/jpeg", () => {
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
        assert t.count(old) == 1, f"geri v1.2 {rel}: {old[:80]!r} -> {t.count(old)}"
        t = t.replace(old, new)
    f.write_text(t, encoding="utf-8")


# 6) sw.js
edit("apps/geri/sw.js", [("Geri Assist v1.0", "Geri Assist v1.2"), ('const CACHE_NAME = "geri-assist-v1.1";', 'const CACHE_NAME = "geri-assist-v1.2";')])

# 7) Hub
hub = (root / "index.html").read_text(encoding="utf-8")
i = hub.index('id: "geri",')
j = hub.index("\n        {", i) if "\n        {" in hub[i:] else hub.index("\n      ]", i)
card = hub[i:j]
assert card.count('version: "v1.1"') == 1 and card.count('"41 pruebas"') == 1, "geri: tarjeta del Hub"
card = card.replace('version: "v1.1"', 'version: "v1.2"').replace('"41 pruebas"', '"42 pruebas"')
(root / "index.html").write_text(hub[:i] + card + hub[j:], encoding="utf-8")

# 8) Documentos y e2e
edit("README.md", [("Geri Assist v1.1  (41 pruebas)", "Geri Assist v1.2  (42 pruebas)")])
edit("CLAUDE.md", [("| geri | Geri Assist | v1.1 | 41 |", "| geri | Geri Assist | v1.2 | 42 |")])
edit("docs/Resident-Assist-plan.md", [("| Geri | `apps/geri/` | v1.1 (41 pruebas) |", "| Geri | `apps/geri/` | v1.2 (42 pruebas, Vision IA con recorte) |"), ("Geri 41/41", "Geri 42/42 (v1.2, Vision IA con recorte)")])
edit("pruebas/e2e_ra.cjs", [("'geri-assist-v1.1'", "'geri-assist-v1.2'")])
print("geri v1.2: parche completo")
