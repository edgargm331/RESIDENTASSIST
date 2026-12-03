# -*- coding: utf-8 -*-
"""Vision IA con recorte y candado (plantilla A). Se ejecuta con exec() desde patch_<id>_vX.Y.py: usa rep, ANCLA_MODAL, NOMBRE_PRUEBA."""
# 2) CSS
rep('    .file-drop { position: relative;',
    '''    /* Vision IA: hoja de recorte y privacidad */
    #modal-vision-crop .modal { max-width: 480px; }
    .crop-wrap { position: relative; width: 100%; max-width: 420px; margin: 10px auto 0; border-radius: 14px; overflow: hidden; background: #000; touch-action: none; }
    .crop-wrap canvas { display: block; width: 100%; height: auto; touch-action: none; cursor: crosshair; }
    .vision-warn { font-size: 13px; line-height: 1.5; color: var(--text); background: var(--danger-bg); border: 1px solid var(--danger-line); border-radius: 14px; padding: 12px 14px; margin-top: 12px; }
    .crop-reset-row { display: flex; justify-content: center; margin-top: 8px; }
    .file-drop { position: relative;''')

# 3) HTML: aviso visible en la tarjeta, boton con candado, hoja de recorte
rep('Recorta nombre, expediente o CURP <strong>antes</strong> de subir la foto.',
    'La foto no debe incluir nombre, expediente, CURP, NSS, fecha de nacimiento, teléfono, código de barras o QR. Al elegirla podrás recortarla; se envía solo el recorte, sin EXIF/GPS.')
rep('<button type="button" class="btn btn-primary" id="btn-vision-run">Analizar con IA</button>',
    '<button type="button" class="btn btn-primary" id="btn-vision-run" disabled="disabled">Analizar con IA</button>')
rep(ANCLA_MODAL,
    '''  <!-- MODAL VISION IA: RECORTE Y PRIVACIDAD ANTES DE ANALIZAR (cero alert/confirm nativo) -->
  <div class="modal-backdrop" id="modal-vision-crop">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="vision-crop-title">
      <div class="modal-grab"></div>
      <div class="modal-head"><h3 id="vision-crop-title"><svg class="ic gold"><use href="#i-shield"/></svg> Recorta la foto</h3><button type="button" class="icon-round" id="btn-vision-crop-x" aria-label="Cancelar"><svg class="ic"><use href="#i-x"/></svg></button></div>
      <div class="vision-warn"><strong>Antes de enviar:</strong> la foto no debe mostrar nombre, expediente, CURP, NSS, fecha de nacimiento, teléfono ni código de barras o QR. Recorta solo la zona que necesitas.</div>
      <div class="crop-wrap"><canvas id="vision-crop-canvas" aria-label="Recuadro de recorte"></canvas></div>
      <div class="crop-reset-row"><button type="button" class="btn btn-secondary btn-sm" id="btn-vision-crop-reset"><svg class="ic"><use href="#i-refresh"/></svg>Reiniciar recorte</button></div>
      <div class="btn-duo" style="margin-top:14px">
        <button type="button" class="btn btn-secondary" id="btn-vision-crop-cancel">Cancelar</button>
        <button type="button" class="btn btn-primary" id="btn-vision-crop-ok">Usar recorte</button>
      </div>
    </div>
  </div>

''' + ANCLA_MODAL)

# 4) JS: estado y funciones
rep('let visionImgBase64 = "", visionImgMime = "image/jpeg", visionCleanNote = "";',
    '''let visionCleanNote = "";
      /* la foto vive solo en memoria (imagen + recuadro); nunca en localStorage/historial */
      let visionCropImg = null, visionCropRect = null, visionPending = null, visionDraw = null, visionDrag = null;
      const VISION_MAX_SIDE = 1600, VISION_MAX_B64 = 7 * 1024 * 1024;
      /* Pura: acota el lado mayor sin deformar */
      function capLongSide(w, h, maxSide) {
        w = Math.max(1, Math.round(Number(w) || 1)); h = Math.max(1, Math.round(Number(h) || 1));
        maxSide = Math.max(1, Number(maxSide) || VISION_MAX_SIDE);
        if (w <= maxSide && h <= maxSide) return { w, h };
        return w >= h ? { w: maxSide, h: Math.max(1, Math.round(h * (maxSide / w))) } : { w: Math.max(1, Math.round(w * (maxSide / h))), h: maxSide };
      }
      /* Pura: contrato inlineData hacia el puente; mimeType siempre image/jpeg, solo base64 sin prefijo */
      function buildVisionInline(dataUrlOrB64) {
        const s = String(dataUrlOrB64 || "");
        const m = s.match(/^data:[^;]+;base64,(.*)$/i);
        return { inlineData: { mimeType: "image/jpeg", data: m ? m[1] : s } };
      }
      function cropToJpegUrl(img, rect, maxSide, q) {
        const sw = Math.max(1, Math.round(rect.w)), sh = Math.max(1, Math.round(rect.h));
        const d = capLongSide(sw, sh, maxSide);
        const c = document.createElement("canvas"); c.width = d.w; c.height = d.h;
        c.getContext("2d").drawImage(img, Math.max(0, Math.round(rect.x)), Math.max(0, Math.round(rect.y)), sw, sh, 0, 0, d.w, d.h);
        const url = c.toDataURL("image/jpeg", q);
        c.width = 0; c.height = 0;
        return url;
      }
      /* Recorta, reduce a <= 1600 px y exporta JPEG (quita EXIF/GPS); baja calidad/tamaño si excede el tope */
      function reencodeCropToJpeg(img, rect) {
        const steps = [[VISION_MAX_SIDE, 0.85], [1280, 0.8], [1024, 0.72], [800, 0.6]];
        let url = "";
        for (let i = 0; i < steps.length; i++) {
          url = cropToJpegUrl(img, rect, steps[i][0], steps[i][1]);
          if (url.length <= VISION_MAX_B64) break;
        }
        return url;
      }
      function updateVisionRunGate() {
        $("btn-vision-run").disabled = !(visionCropImg && visionCropRect && $("vision-pii-confirm").checked);
      }
      /* Limpia imagen, recuadro, lienzos, vista previa y desmarca el candado */
      function clearVisionImage() {
        visionCropImg = null; visionCropRect = null; visionPending = null; visionDraw = null; visionDrag = null;
        $("vision-pii-confirm").checked = false;
        $("vision-preview").removeAttribute("src");
        $("vision-preview-wrap").classList.add("hidden");
        const cv = $("vision-crop-canvas"); cv.width = 0; cv.height = 0;
        $("vision-file").value = "";
        updateVisionRunGate();
      }
      function closeVisionCropSheet() { $("modal-vision-crop").classList.remove("open"); }
      function cancelVisionCrop() { closeVisionCropSheet(); clearVisionImage(); }
      function drawVisionCrop() {
        const cv = $("vision-crop-canvas"), r = visionDraw;
        if (!visionPending || !r || !cv.width) return;
        const ctx = cv.getContext("2d");
        ctx.clearRect(0, 0, cv.width, cv.height);
        ctx.drawImage(visionPending, 0, 0, cv.width, cv.height);
        ctx.fillStyle = "rgba(0,0,0,0.55)";
        ctx.fillRect(0, 0, cv.width, r.y);
        ctx.fillRect(0, r.y + r.h, cv.width, cv.height - r.y - r.h);
        ctx.fillRect(0, r.y, r.x, r.h);
        ctx.fillRect(r.x + r.w, r.y, cv.width - r.x - r.w, r.h);
        const gold = getComputedStyle(document.body).getPropertyValue("--gold").trim() || "#d6a540";
        ctx.strokeStyle = gold; ctx.lineWidth = 2; ctx.strokeRect(r.x, r.y, r.w, r.h);
        ctx.fillStyle = gold;
        [[r.x, r.y], [r.x + r.w, r.y], [r.x, r.y + r.h], [r.x + r.w, r.y + r.h]].forEach((c) => ctx.fillRect(c[0] - 6, c[1] - 6, 12, 12));
      }
      function resetCropRect() {
        const cv = $("vision-crop-canvas"); if (!cv.width) return;
        const m = Math.round(Math.min(cv.width, cv.height) * 0.08);
        visionDraw = { x: m, y: m, w: cv.width - 2 * m, h: cv.height - 2 * m };
        drawVisionCrop();
      }
      function clampCropRect(r, W, H) {
        const min = Math.max(24, Math.min(W, H) * 0.12);
        r.w = Math.max(min, Math.min(r.w, W)); r.h = Math.max(min, Math.min(r.h, H));
        r.x = Math.max(0, Math.min(r.x, W - r.w)); r.y = Math.max(0, Math.min(r.y, H - r.h));
        return r;
      }
      function cropPointerPos(e, cv) {
        const b = cv.getBoundingClientRect();
        return { x: (e.clientX - b.left) * (cv.width / b.width), y: (e.clientY - b.top) * (cv.height / b.height) };
      }
      function cropHit(p, r) {
        const tol = Math.max(18, r.w * 0.08);
        const cs = { nw: [r.x, r.y], ne: [r.x + r.w, r.y], sw: [r.x, r.y + r.h], se: [r.x + r.w, r.y + r.h] };
        for (const k of Object.keys(cs)) if (Math.abs(p.x - cs[k][0]) <= tol && Math.abs(p.y - cs[k][1]) <= tol) return k;
        return (p.x >= r.x && p.x <= r.x + r.w && p.y >= r.y && p.y <= r.y + r.h) ? "move" : null;
      }
      function cropPointerDown(e) {
        const cv = $("vision-crop-canvas"); if (!visionDraw) return;
        e.preventDefault();
        const p = cropPointerPos(e, cv), hd = cropHit(p, visionDraw);
        if (!hd) return;
        visionDrag = { hd, p0: p, r0: { ...visionDraw } };
        try { cv.setPointerCapture(e.pointerId); } catch {}
      }
      function cropPointerMove(e) {
        if (!visionDrag) return;
        e.preventDefault();
        const cv = $("vision-crop-canvas"), p = cropPointerPos(e, cv), dx = p.x - visionDrag.p0.x, dy = p.y - visionDrag.p0.y, r0 = visionDrag.r0, r = { ...r0 };
        if (visionDrag.hd === "move") { r.x = r0.x + dx; r.y = r0.y + dy; }
        else if (visionDrag.hd === "nw") { r.x = r0.x + dx; r.y = r0.y + dy; r.w = r0.w - dx; r.h = r0.h - dy; }
        else if (visionDrag.hd === "ne") { r.y = r0.y + dy; r.w = r0.w + dx; r.h = r0.h - dy; }
        else if (visionDrag.hd === "sw") { r.x = r0.x + dx; r.w = r0.w - dx; r.h = r0.h + dy; }
        else if (visionDrag.hd === "se") { r.w = r0.w + dx; r.h = r0.h + dy; }
        visionDraw = clampCropRect(r, cv.width, cv.height);
        drawVisionCrop();
      }
      function cropPointerUp() { visionDrag = null; }''')

rep('''      $("vision-file").addEventListener("change", (e) => {
        const file = e.target.files?.[0]; if (!file) return;
        visionImgMime = file.type || "image/jpeg";
        const r = new FileReader();
        r.onload = () => {
          const dataUrl = String(r.result || "");
          visionImgBase64 = dataUrl.split(",")[1] || "";
          $("vision-preview").src = dataUrl; $("vision-preview-wrap").classList.remove("hidden");
        };
        r.readAsDataURL(file);
      });''', '''      $("vision-file").addEventListener("change", (e) => {
        const file = e.target.files?.[0]; if (!file) return;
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
          $("modal-vision-crop").classList.add("open");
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
      $("btn-vision-crop-ok").addEventListener("click", () => {
        if (!visionPending || !visionDraw) return;
        const cv = $("vision-crop-canvas"), sx = (visionPending.naturalWidth || visionPending.width) / cv.width, sy = (visionPending.naturalHeight || visionPending.height) / cv.height;
        visionCropImg = visionPending;
        visionCropRect = { x: visionDraw.x * sx, y: visionDraw.y * sy, w: visionDraw.w * sx, h: visionDraw.h * sy };
        visionPending = null; visionDraw = null; visionDrag = null;
        cv.width = 0; cv.height = 0;
        $("vision-preview").src = cropToJpegUrl(visionCropImg, visionCropRect, 320, 0.7); /* vista previa del recorte, solo en memoria */
        $("vision-preview-wrap").classList.remove("hidden");
        $("vision-pii-confirm").checked = false;
        closeVisionCropSheet();
        updateVisionRunGate();
      });
      $("vision-pii-confirm").addEventListener("change", updateVisionRunGate);''')

rep('        if (!visionImgBase64) { showToast("Selecciona una imagen primero."); return; }',
    '        if (!visionCropImg || !visionCropRect) { showToast("Selecciona una imagen primero."); return; }')
rep('{ inlineData: { mimeType: visionImgMime, data: visionImgBase64 } }',
    'buildVisionInline(reencodeCropToJpeg(visionCropImg, visionCropRect))')
rep('        finally { $("btn-vision-run").disabled = false; }',
    '        finally { clearVisionImage(); } /* la foto no se conserva: se limpia y se desmarca el candado tras cada envío */')

# 5) Prueba nueva (34 -> 35)
rep(''']
        ];
        let ok = 0; const fails = [];''', '''],
          ["''' + NOMBRE_PRUEBA + ''' Vision IA re-codifica a JPEG (lado <= 1600 px) y mimeType siempre image/jpeg", () => {
            const a = capLongSide(3200, 2400, 1600), b = capLongSide(640, 480, 1600), c = document.createElement("canvas"); c.width = 40; c.height = 30;
            const url = reencodeCropToJpeg(c, { x: 0, y: 0, w: 40, h: 30 }), inl = buildVisionInline("data:image/png;base64,QUJD").inlineData;
            return a.w === 1600 && a.h === 1200 && b.w === 640 && b.h === 480 && /^data:image\\/jpeg;base64,/.test(url) && inl.mimeType === "image/jpeg" && inl.data === "QUJD" && buildVisionInline("QUJD").inlineData.data === "QUJD";
          }]
        ];
        let ok = 0; const fails = [];''')

