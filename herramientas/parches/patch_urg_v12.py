#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Urg Assist v1.2: Vision IA puede enviar una foto al puente de IA (aprobado por el médico, 2 dic 2026).
- Candado LFPDPPP antes de enviar: hoja propia (CERO alert/confirm nativo) con la foto, el aviso de no
  identificar al paciente y una casilla obligatoria «Revisé que la foto no identifica al paciente»;
  el botón Enviar permanece deshabilitado hasta marcarla.
- Recorte rectangular simple en <canvas> (mouse + touch) con esquinas arrastrables y «Reiniciar».
- Reencode antes de enviar: recorta, reduce al lado mayor <= 1600 px, exporta JPEG calidad 0.85
  (quita EXIF/GPS). Si el cuerpo supera el límite del puente (8 MB), reduce calidad y tamaño.
- El payload que llega al puente es exactamente el contrato ya probado en tyoassist-v29 (v33):
  {specialty:"urgencias", action:"vision", modality, context, imageBase64, mimeType:"image/jpeg"}.
- Nunca se guarda la imagen: vive solo en memoria (canvas/variables), no en localStorage/IndexedDB/SW.
Uso: patch_urg_v12.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
p = root / "apps" / "urg" / "index.html"
h = p.read_text(encoding="utf-8")


def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"urg v1.2: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)


# ---------------------------------------------------------------------------
# 1) Versión visible
# ---------------------------------------------------------------------------
rep('  var APP_VERSION = "1.1.0";', '  var APP_VERSION = "1.2.0";')
rep('    /* ---------- Urg Assist v1.1 — Extensiones Base44 ---------- */', '    /* ---------- Urg Assist v1.2 — Extensiones Base44 ---------- */')
rep('<strong>Urg Assist v1.1 · Motor determinístico offline</strong>', '<strong>Urg Assist v1.2 · Motor determinístico offline</strong>')
rep('<div><strong>Urg Assist v1.1</strong> · Resident Assist', '<div><strong>Urg Assist v1.2</strong> · Resident Assist')
rep('<span class="ver-chip">Urg v1.1</span>', '<span class="ver-chip">Urg v1.2</span>')
rep('      <!-- Suite de 47 pruebas determinísticas -->', '      <!-- Suite de 49 pruebas determinísticas -->')
rep('<h4>Autodiagnóstico Clínico Determinístico (47 pruebas)</h4>', '<h4>Autodiagnóstico Clínico Determinístico (49 pruebas)</h4>')
rep('   * 11. SUITE DE 47 PRUEBAS DETERMINÍSTICAS (AJUSTES → AUTODIAGNÓSTICO)', '   * 11. SUITE DE 49 PRUEBAS DETERMINÍSTICAS (AJUSTES → AUTODIAGNÓSTICO)')

# ---------------------------------------------------------------------------
# 2) CSS: hoja de privacidad + lienzo de recorte
# ---------------------------------------------------------------------------
rep('''    .vision-preview { max-width: 100%; max-height: 260px; border-radius: 16px; border: 1px solid var(--line-2); margin-top: 10px; display: block; object-fit: contain; background: var(--inset); }''',
    '''    .vision-preview { max-width: 100%; max-height: 260px; border-radius: 16px; border: 1px solid var(--line-2); margin-top: 10px; display: block; object-fit: contain; background: var(--inset); }

    /* v1.2 · Vision IA: hoja de privacidad y recorte */
    #modal-vision-privacy .modal { max-width: 480px; }
    .crop-wrap { position: relative; width: 100%; max-width: 420px; margin: 10px auto 0; border-radius: 14px; overflow: hidden; background: #000; touch-action: none; }
    .crop-wrap canvas { display: block; width: 100%; height: auto; touch-action: none; }
    .vision-warn { font-size: 13px; line-height: 1.5; color: var(--text-2); background: var(--danger-bg); border: 1px solid var(--danger-line); border-radius: 14px; padding: 12px 14px; margin-top: 12px; }
    .vision-warn strong { color: var(--danger-ink); }
    .check-row.vision-gate { margin-top: 12px; padding: 10px 12px; border-radius: 12px; background: var(--inset); border: 1px solid var(--line); }''')
rep('    label.btn.btn-file { position: relative; overflow: hidden; cursor: pointer; }',
    '    label.btn.btn-file { position: relative; overflow: hidden; cursor: pointer; }\n    .crop-reset-row { display: flex; justify-content: center; margin-top: 8px; }')

# ---------------------------------------------------------------------------
# 3) HTML: input de cámara/galería + hoja de privacidad y recorte
# ---------------------------------------------------------------------------
rep('<label class="btn btn-secondary btn-sm btn-file"><svg class="ic"><use href="#i-camera"/></svg> Elegir / Tomar foto<input type="file" id="vision-file" accept="image/*" /></label>',
    '<label class="btn btn-secondary btn-sm btn-file"><svg class="ic"><use href="#i-camera"/></svg> Foto a IA (cámara o galería)<input type="file" id="vision-file" accept="image/*" capture="environment" /></label>')

rep('''  <!-- MODAL 5: CONFIRMACIÓN PROPIA (CERO window.confirm NATIVO) -->
  <div class="modal-backdrop" id="modal-confirm">''', '''  <!-- MODAL 4B: VISION IA — PRIVACIDAD Y RECORTE ANTES DE ENVIAR (CERO alert/confirm NATIVO) -->
  <div class="modal-backdrop" id="modal-vision-privacy">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="vision-privacy-title">
      <div class="modal-grab" aria-hidden="true"></div>
      <div class="modal-head">
        <h3 id="vision-privacy-title"><svg class="ic gold"><use href="#i-shield"/></svg> Antes de enviar a IA</h3>
        <button type="button" class="icon-round" id="btn-vision-privacy-x" aria-label="Cancelar"><svg class="ic"><use href="#i-x"/></svg></button>
      </div>
      <div class="vision-warn"><strong>Antes de enviar:</strong> la foto no debe mostrar nombre, expediente, CURP, NSS, fecha de nacimiento, teléfono ni código de barras o QR. Recorta la zona que necesitas.</div>
      <div class="crop-wrap" id="crop-wrap">
        <canvas id="crop-canvas"></canvas>
      </div>
      <div class="crop-reset-row">
        <button type="button" class="btn btn-secondary btn-sm" id="btn-crop-reset"><svg class="ic"><use href="#i-refresh"/></svg> Reiniciar recorte</button>
      </div>
      <label class="field" style="margin-top:12px;">¿Qué quieres que revise? (opcional, solo iniciales)
        <input type="text" id="vision-privacy-ctx" placeholder="Ej. Masc 58a dolor torácico 1h" />
      </label>
      <label class="check-row vision-gate"><input type="checkbox" id="vision-privacy-ok" /> Revisé que la foto no identifica al paciente</label>
      <div class="btn-row" style="margin-top:14px;">
        <button type="button" class="btn btn-primary btn-sm" id="btn-vision-privacy-send" disabled="disabled"><svg class="ic"><use href="#i-sparkles"/></svg> Enviar a Vision IA</button>
        <button type="button" class="btn btn-secondary btn-sm" id="btn-vision-privacy-cancel">Cancelar</button>
      </div>
    </div>
  </div>

  <!-- MODAL 5: CONFIRMACIÓN PROPIA (CERO window.confirm NATIVO) -->
  <div class="modal-backdrop" id="modal-confirm">''')

# ---------------------------------------------------------------------------
# 4) Estado: campos de recorte en memoria (nunca a localStorage)
# ---------------------------------------------------------------------------
rep('''    visionBase64: "",
    visionMime: "image/jpeg",''', '''    visionBase64: "",
    visionMime: "image/jpeg",
    visionCropImg: null,
    visionCropRect: null,
    visionCropDrag: null,''')

# ---------------------------------------------------------------------------
# 5) JS: reemplaza compressImageFile por las funciones puras de Vision IA v1.2
#    (recorte + reencode + payload) y el cargador de imagen para el lienzo.
# ---------------------------------------------------------------------------
rep('''  function compressImageFile(file) {
    return new Promise(function (resolve, reject) {
      var reader = new FileReader();
      reader.onerror = function () { reject(new Error("No se pudo leer la imagen.")); };
      reader.onload = function (ev) {
        var img = new Image();
        img.onerror = function () { reject(new Error("Formato de imagen inválido.")); };
        img.onload = function () {
          var maxSide = 1280;
          var w = img.width;
          var h = img.height;
          if (w > maxSide || h > maxSide) {
            if (w >= h) { h = Math.round(h * (maxSide / w)); w = maxSide; }
            else { w = Math.round(w * (maxSide / h)); h = maxSide; }
          }
          var canvas = document.createElement("canvas");
          canvas.width = w;
          canvas.height = h;
          canvas.getContext("2d").drawImage(img, 0, 0, w, h);
          var dataUrl = canvas.toDataURL("image/jpeg", 0.82);
          resolve(dataUrl);
        };
        img.src = ev.target.result;
      };
      reader.readAsDataURL(file);
    });
  }''', '''  /* v1.2 · Vision IA: límite del puente (8 MB, ver tyoassist-v29/index.js BODY_LIMIT_BYTES) y
     tope de reencode (1600 px de lado mayor) para que la foto nunca viaje con EXIF/GPS. */
  var VISION_MAX_SIDE = 1600;
  var VISION_MAX_BYTES = 7 * 1024 * 1024; /* margen bajo los 8 MB del puente, el payload JSON agrega overhead */

  /* Pura: devuelve {w,h} con el lado mayor acotado a maxSide (sin deformar). */
  function capLongSide(w, h, maxSide) {
    w = Math.max(1, Math.round(Number(w) || 1));
    h = Math.max(1, Math.round(Number(h) || 1));
    maxSide = Math.max(1, Number(maxSide) || VISION_MAX_SIDE);
    if (w <= maxSide && h <= maxSide) return { w: w, h: h };
    if (w >= h) return { w: maxSide, h: Math.max(1, Math.round(h * (maxSide / w))) };
    return { w: Math.max(1, Math.round(w * (maxSide / h))), h: maxSide };
  }

  /* Pura: payload exacto que espera el puente para Urg (contrato v33: action vision + imageBase64 + mimeType). */
  function buildVisionPayload(modality, ctxRaw, base64, mime) {
    return {
      action: "vision",
      modality: String(modality || "").trim(),
      context: scrubPiiPure(String(ctxRaw || "")),
      imageBase64: String(base64 || ""),
      mimeType: String(mime || "image/jpeg")
    };
  }

  function loadImageFromFile(file) {
    return new Promise(function (resolve, reject) {
      var reader = new FileReader();
      reader.onerror = function () { reject(new Error("No se pudo leer la imagen.")); };
      reader.onload = function (ev) {
        var img = new Image();
        img.onerror = function () { reject(new Error("Formato de imagen inválido.")); };
        img.onload = function () { resolve({ img: img, url: ev.target.result }); };
        img.src = ev.target.result;
      };
      reader.readAsDataURL(file);
    });
  }

  /* Recorta img según rect (coords en px naturales de la imagen), reduce al tope y exporta JPEG.
     Baja calidad y tamaño en pasos si el resultado no cabe en VISION_MAX_BYTES (red muy lenta / foto grande). */
  function reencodeCropToJpeg(img, rect) {
    var sx = Math.max(0, Math.round(rect.x));
    var sy = Math.max(0, Math.round(rect.y));
    var sw = Math.max(1, Math.round(rect.w));
    var sh = Math.max(1, Math.round(rect.h));
    var steps = [[VISION_MAX_SIDE, 0.85], [1280, 0.8], [1024, 0.72], [800, 0.6]];
    for (var i = 0; i < steps.length; i++) {
      var maxSide = steps[i][0], q = steps[i][1];
      var dim = capLongSide(sw, sh, maxSide);
      var canvas = document.createElement("canvas");
      canvas.width = dim.w;
      canvas.height = dim.h;
      var ctx = canvas.getContext("2d");
      ctx.drawImage(img, sx, sy, sw, sh, 0, 0, dim.w, dim.h);
      var dataUrl = canvas.toDataURL("image/jpeg", q);
      canvas.width = 0;
      canvas.height = 0;
      if (dataUrl.length <= VISION_MAX_BYTES || i === steps.length - 1) return dataUrl;
    }
  }''')

# ---------------------------------------------------------------------------
# 6) JS: lienzo de recorte (mouse + touch) y flujo de envío con candado de privacidad
# ---------------------------------------------------------------------------
rep('''    $("vision-file").addEventListener("change", async function () {
      var file = $("vision-file").files && $("vision-file").files[0];
      if (!file) return;
      try {
        var dataUrl = await compressImageFile(file);
        state.visionBase64 = dataUrl;
        state.visionMime = "image/jpeg";
        var img = $("vision-preview-img");
        img.src = dataUrl;
        img.classList.remove("hidden");
        $("vision-status").className = "alert ok";
        $("vision-status").textContent = "Imagen comprimida localmente lista para Vision IA (verifica que no muestre nombre ni expediente).";
      } catch (err) {
        $("vision-status").className = "alert danger";
        $("vision-status").textContent = err.message;
      }
    });
    $("btn-vision-run").addEventListener("click", async function () {
      if (!state.visionBase64) { showToast("Selecciona o toma una foto primero."); return; }
      var btn = $("btn-vision-run");
      btn.disabled = true;
      $("vision-status").className = "alert warn";
      $("vision-status").textContent = "Analizando imagen con Puente Gemini (Urgencias)...";
      try {
        var res = await callAiBridge({
          action: "vision",
          modality: $("vision-modality").value,
          context: scrubPiiPure($("vision-ctx").value),
          imageBase64: state.visionBase64,
          mimeType: state.visionMime
        });
        $("vision-output").textContent = res.text;
        $("vision-status").className = "alert ok";
        $("vision-status").textContent = "Lectura completada (" + res.model + "). Correlaciona siempre con la clínica.";
      } catch (err) {
        $("vision-status").className = "alert danger";
        $("vision-status").textContent = "Error Vision IA: " + err.message;
      } finally {
        btn.disabled = false;
      }
    });''', '''    /* v1.2 · Vision IA: lienzo de recorte (candado de privacidad, cero alert/confirm nativo) */
    function cropCanvasEls() {
      return { canvas: $("crop-canvas"), wrap: $("crop-wrap") };
    }
    function clampCropRect(r, maxW, maxH) {
      var minSize = Math.max(24, Math.min(maxW, maxH) * 0.12);
      r.w = Math.max(minSize, Math.min(r.w, maxW));
      r.h = Math.max(minSize, Math.min(r.h, maxH));
      r.x = Math.max(0, Math.min(r.x, maxW - r.w));
      r.y = Math.max(0, Math.min(r.y, maxH - r.h));
      return r;
    }
    function drawCrop() {
      var els = cropCanvasEls();
      var img = state.visionCropImg;
      var r = state.visionCropRect;
      if (!els.canvas || !img || !r) return;
      var ctx = els.canvas.getContext("2d");
      ctx.clearRect(0, 0, els.canvas.width, els.canvas.height);
      ctx.drawImage(img, 0, 0, els.canvas.width, els.canvas.height);
      ctx.save();
      ctx.fillStyle = "rgba(0,0,0,0.55)";
      ctx.fillRect(0, 0, els.canvas.width, r.y);
      ctx.fillRect(0, r.y + r.h, els.canvas.width, els.canvas.height - r.y - r.h);
      ctx.fillRect(0, r.y, r.x, r.h);
      ctx.fillRect(r.x + r.w, r.y, els.canvas.width - r.x - r.w, r.h);
      ctx.restore();
      ctx.strokeStyle = "#d6a540";
      ctx.lineWidth = 2;
      ctx.strokeRect(r.x, r.y, r.w, r.h);
      var hs = 10;
      ctx.fillStyle = "#d6a540";
      [[r.x, r.y], [r.x + r.w, r.y], [r.x, r.y + r.h], [r.x + r.w, r.y + r.h]].forEach(function (c) {
        ctx.fillRect(c[0] - hs / 2, c[1] - hs / 2, hs, hs);
      });
    }
    function resetCropRect() {
      var els = cropCanvasEls();
      if (!els.canvas) return;
      var m = Math.round(Math.min(els.canvas.width, els.canvas.height) * 0.08);
      state.visionCropRect = { x: m, y: m, w: els.canvas.width - 2 * m, h: els.canvas.height - 2 * m };
      drawCrop();
    }
    function cropPointerPos(evt, canvas) {
      var rect = canvas.getBoundingClientRect();
      var cx = (evt.touches && evt.touches[0] ? evt.touches[0].clientX : evt.clientX);
      var cy = (evt.touches && evt.touches[0] ? evt.touches[0].clientY : evt.clientY);
      var scaleX = canvas.width / rect.width;
      var scaleY = canvas.height / rect.height;
      return { x: (cx - rect.left) * scaleX, y: (cy - rect.top) * scaleY };
    }
    function hitHandle(p, r) {
      var tol = Math.max(18, r.w * 0.08);
      var corners = { nw: [r.x, r.y], ne: [r.x + r.w, r.y], sw: [r.x, r.y + r.h], se: [r.x + r.w, r.y + r.h] };
      var hit = null;
      Object.keys(corners).forEach(function (k) {
        var c = corners[k];
        if (Math.abs(p.x - c[0]) <= tol && Math.abs(p.y - c[1]) <= tol) hit = k;
      });
      if (hit) return hit;
      if (p.x >= r.x && p.x <= r.x + r.w && p.y >= r.y && p.y <= r.y + r.h) return "move";
      return null;
    }
    function cropPointerDown(evt) {
      var els = cropCanvasEls();
      if (!els.canvas || !state.visionCropRect) return;
      evt.preventDefault();
      var p = cropPointerPos(evt, els.canvas);
      var handle = hitHandle(p, state.visionCropRect);
      if (!handle) return;
      state.visionCropDrag = { handle: handle, startP: p, startRect: Object.assign({}, state.visionCropRect) };
    }
    function cropPointerMove(evt) {
      var drag = state.visionCropDrag;
      var els = cropCanvasEls();
      if (!drag || !els.canvas) return;
      evt.preventDefault();
      var p = cropPointerPos(evt, els.canvas);
      var dx = p.x - drag.startP.x;
      var dy = p.y - drag.startP.y;
      var r0 = drag.startRect;
      var r = Object.assign({}, r0);
      if (drag.handle === "move") { r.x = r0.x + dx; r.y = r0.y + dy; }
      else {
        if (drag.handle === "nw") { r.x = r0.x + dx; r.y = r0.y + dy; r.w = r0.w - dx; r.h = r0.h - dy; }
        else if (drag.handle === "ne") { r.y = r0.y + dy; r.w = r0.w + dx; r.h = r0.h - dy; }
        else if (drag.handle === "sw") { r.x = r0.x + dx; r.w = r0.w - dx; r.h = r0.h + dy; }
        else if (drag.handle === "se") { r.w = r0.w + dx; r.h = r0.h + dy; }
      }
      state.visionCropRect = clampCropRect(r, els.canvas.width, els.canvas.height);
      drawCrop();
    }
    function cropPointerUp() { state.visionCropDrag = null; }

    function updateVisionSendGate() {
      var ok = $("vision-privacy-ok").checked;
      $("btn-vision-privacy-send").disabled = !ok;
    }
    function closeVisionPrivacySheet() {
      closeModal("modal-vision-privacy");
      state.visionCropImg = null;
      state.visionCropRect = null;
      state.visionCropDrag = null;
      state.visionBase64 = "";
      $("vision-privacy-ok").checked = false;
      $("vision-privacy-ctx").value = "";
      var canvas = $("crop-canvas");
      if (canvas) { canvas.width = 0; canvas.height = 0; }
      var fileInput = $("vision-file");
      if (fileInput) fileInput.value = "";
    }

    $("vision-file").addEventListener("change", async function () {
      var file = $("vision-file").files && $("vision-file").files[0];
      if (!file) return;
      try {
        var loaded = await loadImageFromFile(file);
        state.visionCropImg = loaded.img;
        var canvas = $("crop-canvas");
        var maxCanvas = 640;
        var dim = capLongSide(loaded.img.naturalWidth || loaded.img.width, loaded.img.naturalHeight || loaded.img.height, maxCanvas);
        canvas.width = dim.w;
        canvas.height = dim.h;
        $("vision-privacy-ctx").value = $("vision-ctx").value || "";
        resetCropRect();
        updateVisionSendGate();
        openModal("modal-vision-privacy");
      } catch (err) {
        $("vision-status").className = "alert danger";
        $("vision-status").textContent = err.message;
      } finally {
        $("vision-file").value = "";
      }
    });
    (function () {
      var canvas = $("crop-canvas");
      canvas.addEventListener("mousedown", cropPointerDown);
      window.addEventListener("mousemove", cropPointerMove);
      window.addEventListener("mouseup", cropPointerUp);
      canvas.addEventListener("touchstart", cropPointerDown, { passive: false });
      canvas.addEventListener("touchmove", cropPointerMove, { passive: false });
      canvas.addEventListener("touchend", cropPointerUp);
    })();
    $("btn-crop-reset").addEventListener("click", resetCropRect);
    $("vision-privacy-ok").addEventListener("change", updateVisionSendGate);
    $("btn-vision-privacy-x").addEventListener("click", closeVisionPrivacySheet);
    $("btn-vision-privacy-cancel").addEventListener("click", closeVisionPrivacySheet);
    $("btn-vision-privacy-send").addEventListener("click", async function () {
      if (!$("vision-privacy-ok").checked || !state.visionCropImg || !state.visionCropRect) return;
      if (navigator.onLine === false) {
        $("vision-status").className = "alert danger";
        $("vision-status").textContent = "Sin conexión: la foto no se envía. Vuelve a intentar con internet disponible.";
        return;
      }
      var btn = $("btn-vision-privacy-send");
      btn.disabled = true;
      $("vision-status").className = "alert warn";
      $("vision-status").textContent = "Analizando imagen con Puente Gemini (Urgencias)...";
      try {
        var jpegUrl = reencodeCropToJpeg(state.visionCropImg, state.visionCropRect);
        var m = jpegUrl.match(/^data:([^;]+);base64,(.+)$/i);
        var base64 = m ? m[2] : "";
        var ctxVal = $("vision-privacy-ctx").value;
        var modality = $("vision-modality").value;
        $("vision-ctx").value = ctxVal;
        closeVisionPrivacySheet();
        var payload = buildVisionPayload(modality, ctxVal, base64, "image/jpeg");
        var res = await callAiBridge(payload);
        $("vision-output").textContent = res.text;
        $("vision-status").className = "alert ok";
        $("vision-status").textContent = "Lectura completada (" + res.model + "). Correlaciona siempre con la clínica.";
      } catch (err) {
        $("vision-status").className = "alert danger";
        $("vision-status").textContent = "Error Vision IA: " + err.message;
      } finally {
        btn.disabled = false;
      }
    });''')

print("urg v1.2: lienzo de recorte y flujo de envío OK (continúa...)")

# ---------------------------------------------------------------------------
# 7) Texto de ayuda: refleja recorte + candado de privacidad (ya no "se comprime")
# ---------------------------------------------------------------------------
rep('<p class="cfg-help">Tapa nombre, expediente y fecha de nacimiento antes de tomar la foto. La imagen se comprime localmente antes de enviarse a tu Puente Gemini.</p>',
    '<p class="cfg-help">Tapa nombre, expediente y fecha de nacimiento antes de tomar la foto. Antes de enviarla podrás recortarla y debes confirmar que no identifica al paciente; se reduce y se quita el EXIF localmente antes de llegar a tu Puente Gemini.</p>')

# ---------------------------------------------------------------------------
# 7b) Autodiagnóstico: 2 pruebas nuevas de Vision IA (recorte/payload), 47 -> 49
# ---------------------------------------------------------------------------
rep('''    check("47. v1.1: datos propios (ra_v1_urg_*) y perfil, puente y rol compartidos",
      KEYS.patients === "ra_v1_urg_patients" && KEYS.activePx === "ra_v1_urg_active_patient" && KEYS.rol === "ra_v1_rol" &&
      dm.name === "Dra. Nueva" && dm.ced === "1234567" && dm.spec === "Urgencias" && !("inst" in dm) &&
      ru.pattern === 3 && ru.anchor === "2026-12-01" && rm.cada === 5 && rm.inicio === "2026-12-04" && rm.turno === "N" && rm.nombre === "A-C",
      "claves y mezcla OK");

    var passed = results.filter(function (r) { return r.pass; }).length;''',
    '''    check("47. v1.1: datos propios (ra_v1_urg_*) y perfil, puente y rol compartidos",
      KEYS.patients === "ra_v1_urg_patients" && KEYS.activePx === "ra_v1_urg_active_patient" && KEYS.rol === "ra_v1_rol" &&
      dm.name === "Dra. Nueva" && dm.ced === "1234567" && dm.spec === "Urgencias" && !("inst" in dm) &&
      ru.pattern === 3 && ru.anchor === "2026-12-01" && rm.cada === 5 && rm.inicio === "2026-12-04" && rm.turno === "N" && rm.nombre === "A-C",
      "claves y mezcla OK");

    /* 48: v1.2 · Vision IA: el reencode acota el lado mayor a 1600 px sin deformar, y no toca imágenes ya pequeñas */
    var cap1 = capLongSide(3200, 2400, 1600);
    var cap2 = capLongSide(640, 480, 1600);
    check("48. v1.2: capLongSide acota el lado mayor a 1600 px conservando proporción",
      cap1.w === 1600 && cap1.h === 1200 && cap2.w === 640 && cap2.h === 480,
      cap1.w + "x" + cap1.h + " / " + cap2.w + "x" + cap2.h);

    /* 49: v1.2 · Vision IA: el payload llega con los campos del puente (contrato v33) y sin el nombre crudo del paciente */
    var vp = buildVisionPayload("ECG 12 derivaciones", "Paciente: Juan Pérez, dolor torácico", "QUBASE64DATA==", "image/jpeg");
    check("49. v1.2: payload Vision IA trae action/imageBase64/mimeType del puente y sin nombre crudo",
      vp.action === "vision" && vp.mimeType === "image/jpeg" && vp.imageBase64 === "QUBASE64DATA==" &&
      vp.context.indexOf("Juan Pérez") === -1 && vp.context.indexOf("J.P.") !== -1 &&
      Object.keys(KEYS).every(function (k) { return String(KEYS[k]).toLowerCase().indexOf("vision") === -1; }),
      "payload OK, sin nombre crudo, sin clave de almacenamiento para la imagen");

    var passed = results.filter(function (r) { return r.pass; }).length;''')

p.write_text(h, encoding="utf-8")

# ---------------------------------------------------------------------------
# 8) sw.js: CACHE_NAME v1.1 -> v1.2 (limpieza sigue acotada a CACHE_PREFIX "urg-assist-")
# ---------------------------------------------------------------------------
sw = root / "apps" / "urg" / "sw.js"
sj = sw.read_text(encoding="utf-8")
assert sj.count('const CACHE_NAME = "urg-assist-v1.1";') == 1, "urg v1.2: sw.js CACHE_NAME v1.1 no encontrado"
sj = sj.replace('const CACHE_NAME = "urg-assist-v1.1";', 'const CACHE_NAME = "urg-assist-v1.2";')
sw.write_text(sj, encoding="utf-8")

print("urg v1.2: sw.js CACHE_NAME -> urg-assist-v1.2 OK")
print("urg v1.2: parche completo")
