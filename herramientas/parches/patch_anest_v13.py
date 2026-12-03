#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Anest Assist v1.3: privacidad de la foto que se envia a Vision IA (mismo criterio que MG/Urg/Geri).
Antes: compressImageToDataURL(file, 1600) re-codificaba la imagen completa a JPEG al pulsar Analizar,
sin recorte ni candado de privacidad. Ahora: hoja modal propia con recorte y aviso de datos personales
(sin alert/confirm nativo); se re-codifica SOLO el area recortada (lado <= 1600 px, JPEG, sin EXIF/GPS);
nuevo candado #vis-pii que deshabilita el envio hasta marcarlo y se desmarca tras cada envio o al
cambiar de foto; la imagen vive solo en memoria. Contrato intacto: callBridgeAI({systemText, userParts:
[{text},{inlineData:{mimeType:"image/jpeg", data}}]}). Pruebas 47 -> 48.
Uso: patch_anest_v13.py <repo residentassist>
"""
import pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from _vision_crop_js import funciones

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
p = root / "apps" / "anest" / "index.html"
h = p.read_text(encoding="utf-8")


def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"anest v1.3: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)


# Funciones JS compartidas; Anest redibuja su vista de Vision IA, por eso el acceso al DOM es tolerante a nodos ausentes
FUNCS = funciones(pii="vis-pii", prev="vis-prev", wrap="vis-prev-wrap", archivo="vis-file", run="btn-vis-run", sangria=2)

# 1) Version visible, configuracion y contador (47 -> 48)
rep("<title>Anest Assist v1.2 —", "<title>Anest Assist v1.3 —")
rep('/* Anest Assist v1.2 · Tema "Base44"', '/* Anest Assist v1.3 · Tema "Base44"')
rep('<span class="badge accent">v1.2</span>', '<span class="badge accent">v1.3</span>')
rep("Rol de guardias y Autodiagnóstico (47 pruebas).", "Rol de guardias y Autodiagnóstico (48 pruebas).")
rep('data-gview="tests">Pruebas (47)</button>', 'data-gview="tests">Pruebas (48)</button>')
rep("Anest Assist v1.2 · Anestesiología (México) · Caché <code>anest-assist-v1.2</code>", "Anest Assist v1.3 · Anestesiología (México) · Caché <code>anest-assist-v1.3</code>")
rep('    version: "1.2",\n    specialty: "anest",', '    version: "1.3",\n    specialty: "anest",')
rep('cacheName: "anest-assist-v1.2",', 'cacheName: "anest-assist-v1.3",')
rep("ROL · 47 PRUEBAS", "ROL · 48 PRUEBAS")
rep("DETERMINÍSTICO (47 PRUEBAS)", "DETERMINÍSTICO (48 PRUEBAS)")
rep("PRODID:-//Anest Assist v1.2//ES-MX//EN", "PRODID:-//Anest Assist v1.3//ES-MX//EN")
rep("""t("01. CACHE_NAME === 'anest-assist-v1.2'", ANEST_CFG.cacheName === "anest-assist-v1.2");""",
    """t("01. CACHE_NAME === 'anest-assist-v1.3'", ANEST_CFG.cacheName === "anest-assist-v1.3");""")
rep('raPick(null, null, "x") === "x" && ANEST_CFG.version === "1.2");', 'raPick(null, null, "x") === "x" && ANEST_CFG.version === "1.3");')

# 2) CSS
rep("    .modal-hd { display: flex; align-items: center; justify-content: space-between; margin-bottom: 12px; }",
    """    .modal-hd { display: flex; align-items: center; justify-content: space-between; margin-bottom: 12px; }
    /* Vision IA: hoja de recorte y privacidad */
    #modal-vision-crop .modal { max-width: 480px; }
    .crop-wrap { position: relative; width: 100%; max-width: 420px; margin: 10px auto 0; border-radius: 14px; overflow: hidden; background: #000; touch-action: none; }
    .crop-wrap canvas { display: block; width: 100%; height: auto; touch-action: none; cursor: crosshair; }
    .crop-reset-row { display: flex; justify-content: center; margin-top: 8px; }""")

# 3) HTML: hoja de recorte (estatica) y vista de Vision IA con candado
rep('  <div class="toast" id="toast" role="status" aria-live="polite"></div>',
    """  <!-- Vision IA: recorte y privacidad antes de analizar (cero alert/confirm nativo) -->
  <div class="modal-bg" id="modal-vision-crop" role="dialog" aria-modal="true" aria-labelledby="vision-crop-title">
    <div class="modal">
      <div class="modal-hd">
        <h2 id="vision-crop-title" style="font-size:17px">Recorta la foto</h2>
        <button class="btn sm" id="btn-vision-crop-x" type="button">Cancelar</button>
      </div>
      <div class="res-box warn" style="margin-top:0;font-size:12.5px"><strong>Antes de enviar:</strong> la foto no debe mostrar nombre, expediente, CURP, NSS, fecha de nacimiento, teléfono ni código de barras o QR. Recorta solo la zona que necesitas.</div>
      <div class="crop-wrap"><canvas id="vision-crop-canvas" aria-label="Recuadro de recorte"></canvas></div>
      <div class="crop-reset-row"><button class="btn sm" id="btn-vision-crop-reset" type="button">Reiniciar recorte</button></div>
      <div class="btn-row">
        <button class="btn" id="btn-vision-crop-cancel" type="button">Cancelar</button>
        <button class="btn primary" id="btn-vision-crop-ok" type="button">Usar recorte</button>
      </div>
    </div>
  </div>

  <div class="toast" id="toast" role="status" aria-live="polite"></div>""")
rep("Recorta o cubre el nombre, expediente y fecha de nacimiento antes de tomar la foto. La imagen se comprime localmente a máx. 1600 px.",
    "La foto no debe incluir nombre, expediente, CURP, NSS, fecha de nacimiento, teléfono, código de barras o QR. Al elegirla podrás recortarla; se envía solo el recorte (JPEG de máx. 1600 px, sin EXIF/GPS).")
rep('<div class="field"><label>Foto del estudio</label><input id="vis-file" type="file" accept="image/*" capture="environment"/></div>',
    '''<div class="field"><label>Foto del estudio</label><input id="vis-file" type="file" accept="image/*" capture="environment"/></div>
        <div id="vis-prev-wrap" class="hidden" style="margin-bottom:10px"><img id="vis-prev" alt="Vista previa del recorte" style="max-width:150px;max-height:170px;border-radius:12px;border:1px solid var(--line);display:block;margin-bottom:8px"/><button class="btn sm" id="btn-vis-clear" type="button">Quitar imagen</button></div>
        <label class="check-row"><input type="checkbox" id="vis-pii"/> Confirmo que la foto NO muestra datos personales del paciente (LFPDPPP)</label>''')
rep('<button class="btn primary" id="btn-vis-run" type="button">Analizar con Vision IA</button>',
    '<button class="btn primary" id="btn-vis-run" type="button" disabled="disabled">Analizar con Vision IA</button>')

# 4) JS: reemplaza compressImageToDataURL por el recorte + re-codificacion del area recortada
ini = h.index("  // Compresión local de imagen para Vision IA (máx. 1600 px)")
fin = h.index("\n  /* =====", ini)
viejo = h[ini:fin]
assert viejo.count("function compressImageToDataURL") == 1 and viejo.count("readAsDataURL") == 1 and h.count("compressImageToDataURL") == 2
rep(viejo, "  /* Vision IA: la foto vive solo en memoria (imagen + recuadro); nunca en localStorage ni en el historial */\n  " + FUNCS + '''

  function openVisionCrop(file) {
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
    img.onerror = () => { URL.revokeObjectURL(url); clearVisionImage(); showToast("No se pudo leer la imagen"); };
    img.src = url;
  }
  (() => {
    const cv = $("vision-crop-canvas");
    cv.addEventListener("pointerdown", cropPointerDown);
    cv.addEventListener("pointermove", cropPointerMove);
    cv.addEventListener("pointerup", cropPointerUp);
    cv.addEventListener("pointercancel", cropPointerUp);
    $("btn-vision-crop-reset").addEventListener("click", resetCropRect);
    $("btn-vision-crop-x").addEventListener("click", cancelVisionCrop);
    $("btn-vision-crop-cancel").addEventListener("click", cancelVisionCrop);
    $("modal-vision-crop").addEventListener("click", (ev) => { if (ev.target === ev.currentTarget) cancelVisionCrop(); });
    $("btn-vision-crop-ok").addEventListener("click", () => {
      if (!visionPending || !visionDraw) return;
      const sx = (visionPending.naturalWidth || visionPending.width) / cv.width, sy = (visionPending.naturalHeight || visionPending.height) / cv.height;
      visionCropImg = visionPending;
      visionCropRect = { x: visionDraw.x * sx, y: visionDraw.y * sy, w: visionDraw.w * sx, h: visionDraw.h * sy };
      visionPending = null; visionDraw = null; visionDrag = null;
      cv.width = 0; cv.height = 0;
      const prev = $("vis-prev"), wrap = $("vis-prev-wrap"), pii = $("vis-pii");
      if (prev) prev.src = cropToJpegUrl(visionCropImg, visionCropRect, 320, 0.7); /* vista previa del recorte, solo en memoria */
      if (wrap) wrap.classList.remove("hidden");
      if (pii) pii.checked = false;
      closeVisionCropSheet();
      updateVisionRunGate();
    });
  })();''')
rep('''      $("btn-vis-run").addEventListener("click", async () => {
        const f = $("vis-file").files && $("vis-file").files[0];
        if (!f) { showToast("Selecciona o toma una foto primero"); return; }
        const outEl = $("vis-out"); outEl.classList.remove("hidden"); outEl.textContent = "Comprimiendo imagen y enviando al puente IA (specialty: anest)...";
        try {
          const dataUrl = await compressImageToDataURL(f, 1600);
          const b64 = dataUrl.split(",")[1];''', '''      clearVisionImage(); /* vista nueva: sin foto previa y con el candado desmarcado */
      $("vis-file").addEventListener("change", () => { const f = $("vis-file").files && $("vis-file").files[0]; if (f) openVisionCrop(f); });
      $("vis-pii").addEventListener("change", updateVisionRunGate);
      $("btn-vis-clear").addEventListener("click", clearVisionImage);
      $("btn-vis-run").addEventListener("click", async () => {
        if (!visionCropImg || !visionCropRect) { showToast("Selecciona o toma una foto primero"); return; }
        if (!$("vis-pii").checked) { showToast("Confirma que la foto no contiene datos personales (LFPDPPP)"); return; }
        const outEl = $("vis-out"); outEl.classList.remove("hidden"); outEl.textContent = "Re-codificando el recorte y enviando al puente IA (specialty: anest)...";
        try {
          const dataUrl = reencodeCropToJpeg(visionCropImg, visionCropRect); /* solo el area recortada, JPEG sin EXIF/GPS */
          const b64 = buildVisionInline(dataUrl).inlineData.data;''')
rep('        } catch (e) { outEl.textContent = "Error: " + (e.message || e); }\n',
    '        } catch (e) { outEl.textContent = "Error: " + (e.message || e); }\n        finally { clearVisionImage(); } /* la foto no se conserva: se limpia y se desmarca el candado tras cada envío */\n')

# 5) Prueba nueva (47 -> 48)
rep("    return res;\n  }\n\n  let activeGView", r'''    t("48. v1.3: Vision IA re-codifica a JPEG (lado <= 1600 px) y mimeType siempre image/jpeg", (() => {
      const a = capLongSide(3200, 2400, 1600), b = capLongSide(640, 480, 1600), c = document.createElement("canvas"); c.width = 40; c.height = 30;
      const url = reencodeCropToJpeg(c, { x: 0, y: 0, w: 40, h: 30 }), inl = buildVisionInline("data:image/png;base64,QUJD").inlineData;
      return a.w === 1600 && a.h === 1200 && b.w === 640 && b.h === 480 && /^data:image\/jpeg;base64,/.test(url) && inl.mimeType === "image/jpeg" && inl.data === "QUJD" && buildVisionInline("QUJD").inlineData.data === "QUJD";
    })());

    return res;
  }

  let activeGView''')

p.write_text(h, encoding="utf-8")


def edit(rel, pairs):
    f = root / rel
    t = f.read_text(encoding="utf-8")
    for old, new in pairs:
        assert t.count(old) == 1, f"anest v1.3 {rel}: {old[:80]!r} -> {t.count(old)}"
        t = t.replace(old, new)
    f.write_text(t, encoding="utf-8")


# 6) sw.js
edit("apps/anest/sw.js", [("Anest Assist v1.2", "Anest Assist v1.3"), ('const CACHE_NAME = "anest-assist-v1.2";', 'const CACHE_NAME = "anest-assist-v1.3";')])

# 7) Hub
hub = (root / "index.html").read_text(encoding="utf-8")
i = hub.index('id: "anest",')
j = hub.index("\n        {", i)
card = hub[i:j]
assert card.count('version: "v1.2"') == 1 and card.count('"47 pruebas"') == 1, "anest: tarjeta del Hub"
card = card.replace('version: "v1.2"', 'version: "v1.3"').replace('"47 pruebas"', '"48 pruebas"')
(root / "index.html").write_text(hub[:i] + card + hub[j:], encoding="utf-8")

# 8) Documentos y e2e
edit("README.md", [("Anest Assist v1.2 (47 pruebas, tema Base44)", "Anest Assist v1.3 (48 pruebas, tema Base44)")])
edit("CLAUDE.md", [("| anest | Anest Assist | v1.2 | 47 |", "| anest | Anest Assist | v1.3 | 48 |")])
edit("docs/Resident-Assist-plan.md", [("| Anest | `apps/anest/` | v1.2 (47 pruebas), Base44 completo: encabezado y barra iguales a Cx; SOS conservado |",
                                       "| Anest | `apps/anest/` | v1.3 (48 pruebas), Vision IA con recorte y candado de privacidad; Base44 completo, SOS conservado |"),
                                      ("Anest 47/47 (v1.2, 2 dic)", "Anest 48/48 (v1.3, Vision IA con recorte)")])
edit("pruebas/e2e_ra.cjs", [("'anest-assist-v1.2'", "'anest-assist-v1.3'")])
print("anest v1.3: parche completo")
