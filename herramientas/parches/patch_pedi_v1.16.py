# Pedi Assist v1.15 -> v1.16: Vision IA con aviso obligatorio de recorte/privacidad igual al de Anest.
# DECISIONES-MEDICO fila 63 («aprobado todo, adelante», 6 dic 2026). Sin cambios clínicos ni claves nuevas de localStorage.
# Pedi ya tenía hoja de recorte con aviso y casilla; ahora: tocar fuera de la hoja la cancela y descarta la foto (como Anest),
# la casilla dice «Confirmo que la foto NO muestra datos personales del paciente (LFPDPPP)» y la puerta de envío es una función pura
# (visionEnvioPermitido: foto recortada + casilla marcada). 64 -> 65 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol, bump, add_test

H = os.path.join(ROOT, "apps", "pedi", "index.html"); W = os.path.join(ROOT, "apps", "pedi", "sw.js")
s = rd(H)

# versión y contador
s = bump(s, [
    ('Pedi Assist v1.15 · Tema "Base44"', 'Pedi Assist v1.16 · Tema "Base44"'),
    ('<span class="pill-pre">PEDI · </span>v1.15</span>', '<span class="pill-pre">PEDI · </span>v1.16</span>'),
    ("<strong>Pedi Assist v1.15</strong>", "<strong>Pedi Assist v1.16</strong>"),
    ("Ajustes · Pedi Assist v1.15", "Ajustes · Pedi Assist v1.16"),
    ('version: "1.15", prefix: "ra_v1_"', 'version: "1.16", prefix: "ra_v1_"'),
    ("Autodiagnóstico determinístico (64 pruebas)", "Autodiagnóstico determinístico (65 pruebas)"),
    ("Ejecutar pruebas (63)", "Ejecutar pruebas (65)"),
    ("& 63 PRUEBAS", "& 65 PRUEBAS"),
    ("// 63 Pruebas Determinísticas", "// 65 Pruebas Determinísticas"),
])

# casilla de confirmación con el texto de Anest
s = rep(s, '<input type="checkbox" id="vision-pii-confirm" /> Confirmo foto sin datos personales</label>',
        '<input type="checkbox" id="vision-pii-confirm" /> Confirmo que la foto NO muestra datos personales del paciente (LFPDPPP)</label>')

# puerta de envío pura
s = rep(s, eol(s, "      function updateVisionRunGate() {\n"),
        eol(s, "      /* Pura (v1.16): solo se envía una foto ya recortada y con la casilla de privacidad marcada */\n"
               "      function visionEnvioPermitido(img, rect, confirmado) { return !!(img && rect && confirmado === true); }\n"
               "      function updateVisionRunGate() {\n"))
s = rep(s, '$("btn-vision-run").disabled = !(visionCropImg && visionCropRect && $("vision-pii-confirm").checked);',
        '$("btn-vision-run").disabled = !visionEnvioPermitido(visionCropImg, visionCropRect, $("vision-pii-confirm").checked);')
s = rep(s, 'if (!$("vision-pii-confirm").checked) { showToast("Confirma foto sin datos personales (LFPDPPP)."); return; }',
        'if (!visionEnvioPermitido(visionCropImg, visionCropRect, $("vision-pii-confirm").checked)) { showToast("Confirma foto sin datos personales (LFPDPPP)."); return; }')

# tocar fuera de la hoja cancela y descarta la foto
s = rep(s, '      $("btn-vision-crop-cancel").addEventListener("click", cancelVisionCrop);',
        '      $("btn-vision-crop-cancel").addEventListener("click", cancelVisionCrop);\n'
        '      $("modal-vision-crop").addEventListener("click", (ev) => { if (ev.target === ev.currentTarget) cancelVisionCrop(); });'.replace("\n", "\r\n" if "\r\n" in s else "\n"))

# prueba nueva
test = ('          ["v1.16 Vision IA: aviso obligatorio de recorte/privacidad antes de enviar (como Anest): la hoja trae el aviso, la casilla dice «NO muestra datos personales» '
        'y solo se envía con foto recortada y casilla marcada", () => {\n'
        '            const hoja = $("modal-vision-crop"), cas = $("vision-pii-confirm").parentNode.textContent;\n'
        '            return !!hoja && hoja.textContent.indexOf("Antes de enviar") >= 0 && hoja.textContent.indexOf("código de barras o QR") >= 0 &&\n'
        '              cas.indexOf("NO muestra datos personales del paciente") >= 0 &&\n'
        '              visionEnvioPermitido({}, { x: 0, y: 0, w: 1, h: 1 }, true) === true && visionEnvioPermitido({}, { x: 0, y: 0, w: 1, h: 1 }, false) === false &&\n'
        '              visionEnvioPermitido(null, { x: 0, y: 0, w: 1, h: 1 }, true) === false && visionEnvioPermitido({}, null, true) === false && visionEnvioPermitido({}, {}, undefined) === false;\n'
        '          }],\n')
s = add_test(s, "        const tests = [\n", test)
wr(H, s)

w = rd(W)
w = rep(w, "Pedi Assist v1.15 (Núcleo", "Pedi Assist v1.16 (Núcleo")
w = rep(w, 'const CACHE_NAME = "pedi-assist-v1.15";', 'const CACHE_NAME = "pedi-assist-v1.16";')
wr(W, w)
print("ok pedi v1.16 (65 pruebas)")
