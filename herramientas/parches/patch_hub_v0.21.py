# Parche reproducible Hub v0.21: publicación offline de Aviso de Privacidad, Términos de Uso y Aviso del Escriba (Fase 1-D, fila 115).
# Decisión: docs/DECISIONES-MEDICO.md fila 115 (aprobación del médico el 9 dic 2026).
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HTML_PATH = os.path.join(ROOT, "index.html")
SW_PATH = os.path.join(ROOT, "sw.js")


def rep(src, old, new, expected=1):
    n = src.count(old)
    assert n == expected, f"Se esperaba {expected} coincidencia(s) y hubo {n}: {old[:90]!r}"
    return src.replace(old, new)


def patch_file(path, fn):
    with io.open(path, encoding="utf-8", newline="") as f:
        raw = f.read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    s = raw.replace("\r\n", "\n")
    s = fn(s)
    out = s.replace("\n", nl)
    with io.open(path, "w", encoding="utf-8", newline="") as f:
        f.write(out)


def patch_sw(s):
    return rep(
        s,
        'const CACHE_NAME = "resident-assist-hub-v0.20";',
        'const CACHE_NAME = "resident-assist-hub-v0.21";',
        1,
    )


LEGAL_CSS = """    .search-sep { padding: 6px 12px 4px; font-family: var(--mono); font-size: 10px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: var(--gold-text); border-top: 1px solid var(--line); margin-top: 4px; }

    /* Modal legal offline */
    .legal-meta { padding: 12px 14px; border-radius: 14px; border: 1px solid var(--line); background: var(--tint-1); font-size: 12.5px; line-height: 1.55; color: var(--text-2); margin-top: 10px; overflow-wrap: anywhere; word-break: break-word; }
    .legal-meta strong { color: var(--text); }
    .legal-meta .legal-mono { font-family: var(--mono); font-size: 12px; }
    .legal-p { font-size: 13px; line-height: 1.55; color: var(--text-2); margin: 0 0 8px; overflow-wrap: anywhere; word-break: break-word; }
    .legal-p strong { color: var(--text); }
    .legal-list { margin: 0; padding-left: 18px; display: flex; flex-direction: column; gap: 6px; font-size: 13px; line-height: 1.55; color: var(--text-2); overflow-wrap: anywhere; word-break: break-word; }
    .legal-list li strong { color: var(--text); }
    .legal-quote { margin: 8px 0 0; padding: 12px 14px; border-left: 3px solid var(--gold-line); border-radius: 0 14px 14px 0; background: var(--tint-1); font-size: 13px; line-height: 1.55; color: var(--text); overflow-wrap: anywhere; word-break: break-word; }

    @media (prefers-reduced-motion: reduce) {"""


LEGAL_MODAL = """      <div class="cie-meta" id="cie10-meta"></div>
      <div class="cie-list" id="cie10-results"></div>
    </div>
  </div>

  <div class="modal-backdrop" id="modal-legal">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="legal-title">
      <div class="modal-grab"></div>
      <div class="modal-head">
        <div style="display:flex;align-items:center;gap:8px;min-width:0;flex-wrap:wrap">
          <h3 id="legal-title">Aviso de Privacidad y Términos</h3>
          <span class="ver-pill">LFPDPPP · 9 dic 2026</span>
        </div>
        <button type="button" class="hbtn hbtn-round" id="btn-close-legal" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button>
      </div>

      <div class="legal-meta">
        <div><strong>Responsable:</strong> Dr. Edgar Leonardo Garduño Martínez</div>
        <div><strong>Domicilio:</strong> Calle Álvaro Obregón 366, Moroleón, Guanajuato, México</div>
        <div><strong>Contacto ARCO:</strong> <span class="legal-mono">edgargm331@gmail.com</span> · Tel. <span class="legal-mono">442 506 2370</span></div>
        <div><strong>Publicación y vigencia:</strong> 9 de diciembre de 2026 · residentassist.app</div>
      </div>

      <div class="modal-section" id="legal-privacidad">
        <h4>1. Aviso de privacidad para usuarios (médicos y estudiantes)</h4>
        <p class="legal-p"><strong>Responsable:</strong> Dr. Edgar Leonardo Garduño Martínez, con domicilio para oír y recibir notificaciones en Calle Álvaro Obregón 366, Moroleón, Guanajuato, México, teléfono 442 506 2370 y correo electrónico edgargm331@gmail.com.</p>
        <p class="legal-p"><strong>Datos que se tratan:</strong></p>
        <ul class="legal-list">
          <li><strong>Del usuario:</strong> nombre, cédula profesional, especialidad, unidad, domicilio y teléfono del consultorio que él captura para sus recetas. <strong>Se guardan solo en su teléfono</strong> (almacenamiento local en un solo origen residentassist.app). Los respaldos los genera el usuario cifrados (AES-GCM 256, PBKDF2-SHA256 600,000) y sin tokens ni claves de IA.</li>
          <li><strong>De sus pacientes:</strong> los que el médico captura en sus fichas, notas y recetas. <strong>Se guardan solo en su teléfono</strong>, cifrados donde la app lo indica. Resident Assist no los recibe ni almacena expedientes en servidor propio.</li>
          <li><strong>Texto o audio enviados opcionalmente a la IA:</strong> si el médico configura el puente de IA (Worker de Cloudflare operado por el responsable), el texto de la nota viaja <strong>después</strong> de quitar nombre, CURP, NSS, RFC, teléfono, correo, expediente, fecha de nacimiento y cama (RACore.pii.prepareForAi) y de mostrárselo al médico, sin guardarse en el puente. En Escriba 1.1, el audio se procesa únicamente con Whisper de Cloudflare Workers AI y no se envía al modelo redactor; el audio temporal permanece en IndexedDB local con borrado automático a las 24 horas y no se incluye en respaldos. Cloudflare y Google tratan las solicitudes transitorias conforme a sus respectivas políticas vigentes.</li>
        </ul>
        <p class="legal-p" style="margin-top:8px"><strong>Finalidades:</strong> primarias: funcionamiento de calculadoras, notas, recetas, estudio y respaldo. Secundarias: ninguna (no hay publicidad ni venta de datos).</p>
        <p class="legal-p"><strong>Transferencias:</strong> ninguna de datos identificables. El texto ya limpio se envía a proveedores de IA (Google, Cloudflare) exclusivamente para la redacción o transcripción solicitada por el médico.</p>
        <p class="legal-p"><strong>Derechos ARCO:</strong> como los datos están en el teléfono del usuario, puede consultarlos, corregirlos y borrarlos desde la app («Fin de guardia», borrar fichas, borrar respaldo). Para dudas o ejercicio de derechos ARCO: edgargm331@gmail.com, teléfono 442 506 2370 o domicilio en Calle Álvaro Obregón 366, Moroleón, Guanajuato, México.</p>
        <p class="legal-p" style="margin-bottom:0"><strong>Cambios al aviso:</strong> se publican en residentassist.app con fecha.</p>
      </div>

      <div class="modal-section" id="legal-terminos">
        <h4>2. Términos de uso</h4>
        <ol class="legal-list">
          <li><strong>Herramienta de apoyo:</strong> Resident Assist es apoyo documental, educativo y de consulta. <strong>No sustituye el juicio clínico</strong>, no diagnostica ni prescribe por sí sola y no es un dispositivo médico.</li>
          <li><strong>Responsabilidad del médico:</strong> quien usa la app revisa y firma sus notas y recetas (NOM-004-SSA3-2012) y responde por ellas.</li>
          <li><strong>Contenido:</strong> cada dosis y criterio cita su guía; el contenido aún marcado como pendiente de verificación o «borrador» no está aprobado.</li>
          <li><strong>IA:</strong> el borrador de la IA puede tener errores; la app marca cifras que no estaban en el dictado, pero la revisión es del médico.</li>
          <li><strong>Sin garantía de disponibilidad</strong> mientras sea gratuita; funciona sin red salvo la IA.</li>
          <li><strong>Estudio:</strong> ENARM, USMLE y MIR Assist no pertenecen a la CIFRHS, la NBME ni el Ministerio de Sanidad.</li>
          <li><strong>Ley aplicable y jurisdicción:</strong> Estados Unidos Mexicanos (LFPDPPP vigente publicada en el DOF el 20-03-2025, reforma DOF 14-11-2025; Secretaría Anticorrupción y Buen Gobierno) y jurisdicción en Moroleón, Guanajuato, México.</li>
        </ol>
      </div>

      <div class="modal-section" id="legal-pacientes">
        <h4>3. Aviso para pacientes (cuando el médico use el Escriba)</h4>
        <blockquote class="legal-quote">«Su médico usa una herramienta que le ayuda a redactar su nota clínica. Antes de usar inteligencia artificial, la herramienta intenta quitar los datos identificables del texto. Usted puede pedir que no se use. Si se activa el dictado con audio tras su autorización previa, la voz se envía al servicio de transcripción de Cloudflare para convertirla en texto; el audio se conserva temporalmente en el dispositivo y se elimina al purgarlo o al vencer el plazo de 24 horas. El texto transcrito se revisa y limpia antes de enviarse al servicio de redacción. La herramienta no guarda el audio en sus propios servidores.»</blockquote>
      </div>

      <div class="btn-row">
        <button type="button" class="btn btn-primary btn-sm" id="btn-close-legal-foot">Cerrar</button>
      </div>
    </div>
  </div>"""


LEGAL_JS = """      if ($("cie10-results")) $("cie10-results").addEventListener("click", (e) => {
        const b = e.target.closest("[data-cie-copy]");
        if (!b) return;
        const txt = b.getAttribute("data-cie-copy");
        copyTextOffline(txt, "Copiado: " + (txt.length > 44 ? txt.slice(0, 44) + "…" : txt));
      });

      /* ---------- Aviso de Privacidad y Términos (offline) ---------- */
      function openLegalModal() {
        const m = $("modal-legal");
        if (!m) return;
        if ($("modal-settings")) $("modal-settings").classList.remove("open");
        m.classList.add("open");
        const dlg = m.querySelector(".modal");
        if (dlg) dlg.scrollTop = 0;
        setTimeout(() => { try { if ($("btn-close-legal")) $("btn-close-legal").focus(); } catch {} }, 40);
      }
      function closeLegalModal() {
        if ($("modal-legal")) $("modal-legal").classList.remove("open");
      }
      if ($("foot-open-legal")) $("foot-open-legal").addEventListener("click", openLegalModal);
      if ($("btn-open-legal")) $("btn-open-legal").addEventListener("click", openLegalModal);
      if ($("btn-close-legal")) $("btn-close-legal").addEventListener("click", closeLegalModal);
      if ($("btn-close-legal-foot")) $("btn-close-legal-foot").addEventListener("click", closeLegalModal);
      if ($("modal-legal")) $("modal-legal").addEventListener("click", (e) => { if (e.target === $("modal-legal")) closeLegalModal(); });
      document.addEventListener("keydown", (e) => {
        if (e.key === "Escape" && $("modal-legal") && $("modal-legal").classList.contains("open")) {
          closeLegalModal();
        }
      });"""


def patch_html(s):
    s = rep(
        s,
        '    .search-sep { padding: 6px 12px 4px; font-family: var(--mono); font-size: 10px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: var(--gold-text); border-top: 1px solid var(--line); margin-top: 4px; }\n\n    @media (prefers-reduced-motion: reduce) {',
        LEGAL_CSS,
        1,
    )
    s = rep(
        s,
        '<h1><span class="brand-name">Resident Assist</span> <span class="ver-pill">v0.20</span></h1>',
        '<h1><span class="brand-name">Resident Assist</span> <span class="ver-pill">v0.21</span></h1>',
        1,
    )
    s = rep(
        s,
        '<div class="foot-brand">Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.20</span></div>',
        '<div class="foot-brand">Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.21</span></div>',
        1,
    )
    s = rep(
        s,
        '        <button type="button" id="foot-open-settings">Ajustes globales y respaldo</button>\n      </div>',
        '        <button type="button" id="foot-open-settings">Ajustes globales y respaldo</button>\n        <button type="button" id="foot-open-legal">Aviso de Privacidad y Términos</button>\n      </div>',
        1,
    )
    s = rep(
        s,
        """            <button type="button" class="btn btn-secondary btn-sm" id="btn-piloto-reset-cancel">Cancelar</button>
          </div>
        </div>
      </div>
    </div>
  </div>""",
        """            <button type="button" class="btn btn-secondary btn-sm" id="btn-piloto-reset-cancel">Cancelar</button>
          </div>
        </div>
      </div>

      <div class="modal-section" id="sec-legal-link">
        <h4>Aviso de Privacidad, Términos y Escriba</h4>
        <p class="cfg-help">Consulta los avisos legales vigentes de Resident Assist (LFPDPPP, términos de uso y aviso para pacientes del Escriba) 100 % offline.</p>
        <div class="btn-row">
          <button type="button" class="btn btn-secondary btn-sm" id="btn-open-legal">Consultar aviso legal completo</button>
        </div>
      </div>
    </div>
  </div>""",
        1,
    )
    s = rep(
        s,
        '      <div class="cie-meta" id="cie10-meta"></div>\n      <div class="cie-list" id="cie10-results"></div>\n    </div>\n  </div>',
        LEGAL_MODAL,
        1,
    )
    s = rep(
        s,
        """      if ($("cie10-results")) $("cie10-results").addEventListener("click", (e) => {
        const b = e.target.closest("[data-cie-copy]");
        if (!b) return;
        const txt = b.getAttribute("data-cie-copy");
        copyTextOffline(txt, "Copiado: " + (txt.length > 44 ? txt.slice(0, 44) + "…" : txt));
      });""",
        LEGAL_JS,
        1,
    )
    return s


if __name__ == "__main__":
    patch_file(SW_PATH, patch_sw)
    patch_file(HTML_PATH, patch_html)
    print("Hub v0.21 aplicado en index.html y sw.js")
