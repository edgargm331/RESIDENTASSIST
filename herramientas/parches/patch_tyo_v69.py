#!/usr/bin/env python3
"""
Parche reproducible: TyO Assist v68 -> v69 (87 pruebas).
Mejora el Atlas Visual de Clasificación de Fracturas con:
- Lienzo anatómico ampliado viewBox="0 0 360 220" y prefijos de <defs> sin colisión DOM.
- Degradados corticales/medulares, cartílago articular (--blue), trazos óseos
  dentados realistas, líneas de referencia, ligamentos, red vascular y vectores
  de desplazamiento con puntas de flecha en las 18 familias anatómicas (95 subtipos).
- Botón «Ampliar» (#btn-clf-zoom) + modal interactivo (#modal-clf-zoom) con cambio
  en vivo de subtipos y criterios para comparar fracturas lado a lado.
- Autodiagnóstico v69 (87 pruebas) verificando los 95 SVGs offline y el modal zoom.
"""
from pathlib import Path

TYO_ROOT = Path(r"C:\Users\52445\tyoassist")
HTML_PATH = TYO_ROOT / "index.html"
SW_PATH = TYO_ROOT / "sw.js"


def rep(src: str, old: str, new: str, label: str) -> str:
    n = src.count(old)
    assert n == 1, f"[{label}] se esperaba 1 coincidencia, hay {n}"
    return src.replace(old, new, 1)


NEW_CLF_CSS = """    .clf-svg-box {
      margin-top: 12px; padding: 12px; border-radius: 18px;
      background: var(--inset); border: 1px solid var(--line);
    }
    .clf-svg-head {
      display: flex; align-items: center; justify-content: space-between;
      gap: 8px; margin-bottom: 6px;
    }
    .clf-svg-cap {
      font-size: 11.5px; font-weight: 700; letter-spacing: 0.04em;
      text-transform: uppercase; color: var(--muted);
    }
    .clf-zoom-btn {
      padding: 5px 10px !important; font-size: 12px !important; gap: 5px;
    }
    .clf-svg {
      display: block; width: 100%; max-width: 440px; height: auto; margin: 0 auto;
    }
    .clf-legend {
      display: flex; flex-wrap: wrap; justify-content: center; gap: 6px 12px;
      margin-top: 8px; padding-top: 8px; border-top: 1px dashed var(--line);
      font-size: 11.5px; color: var(--muted);
    }
    .clf-lg { display: inline-flex; align-items: center; gap: 5px; }
    .clf-sw { width: 10px; height: 10px; border-radius: 3px; display: inline-block; }
    .clf-sw.bone { background: var(--card-2); border: 1.5px solid var(--text-2); }
    .clf-sw.cart { background: var(--blue); opacity: 0.85; }
    .clf-sw.fx { background: var(--danger-ink); }
    .clf-sw.ref { background: var(--gold); }
    .clf-zoom-modal { max-width: 640px !important; }
    .clf-zoom-meta {
      display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin-bottom: 10px;
    }
    .clf-zoom-sub {
      font-size: 13.5px; font-weight: 700; color: var(--text);
    }
    .clf-zoom-stage {
      padding: 12px; border-radius: 18px; background: var(--inset);
      border: 1px solid var(--line); margin-bottom: 10px;
    }
    .clf-zoom-stage .clf-svg { max-width: 580px; }
    .clf-zoom-subs {
      display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 10px;
    }
    .clf-zoom-subs .clf-st-btn {
      flex: 1 1 auto; text-align: center; padding: 7px 10px; font-size: 12.5px;
    }"""

OLD_CLF_CSS = """    .clf-svg-box {
      margin-top: 12px; padding: 12px; border-radius: 18px;
      background: var(--inset); border: 1px solid var(--line);
    }
    .clf-svg {
      display: block; width: 100%; max-width: 320px; height: auto; margin: 0 auto;
    }
    .clf-legend {
      display: flex; flex-wrap: wrap; justify-content: center; gap: 6px 14px;
      margin-top: 8px; padding-top: 8px; border-top: 1px dashed var(--line);
      font-size: 11.5px; color: var(--muted);
    }
    .clf-lg { display: inline-flex; align-items: center; gap: 5px; }
    .clf-sw { width: 10px; height: 10px; border-radius: 3px; display: inline-block; }
    .clf-sw.bone { background: var(--card-2); border: 1.5px solid var(--text-2); }
    .clf-sw.fx { background: var(--danger-ink); }
    .clf-sw.ref { background: var(--gold); }"""


OLD_SVG_BOX_HTML = """              <div class="clf-svg-box">
                <div id="clf-svg-wrap"></div>
                <div class="clf-legend" id="clf-legend">
                  <span class="clf-lg"><span class="clf-sw bone"></span>Hueso / carilla</span>
                  <span class="clf-lg"><span class="clf-sw fx"></span>Trazo / lesión</span>
                  <span class="clf-lg"><span class="clf-sw ref"></span>Referencia / fisis / ligamento</span>
                </div>
              </div>"""

NEW_SVG_BOX_HTML = """              <div class="clf-svg-box">
                <div class="clf-svg-head">
                  <span class="clf-svg-cap" id="clf-svg-cap">Atlas anatómico offline</span>
                  <button type="button" class="btn btn-secondary btn-sm clf-zoom-btn" id="btn-clf-zoom" aria-label="Ampliar esquema anatómico"><svg class="ic"><use href="#i-scan"/></svg>Ampliar</button>
                </div>
                <div id="clf-svg-wrap"></div>
                <div class="clf-legend" id="clf-legend">
                  <span class="clf-lg"><span class="clf-sw bone"></span>Hueso / cortical</span>
                  <span class="clf-lg"><span class="clf-sw cart"></span>Cartílago / articulación</span>
                  <span class="clf-lg"><span class="clf-sw fx"></span>Trazo / lesión</span>
                  <span class="clf-lg"><span class="clf-sw ref"></span>Referencia / ligamento</span>
                </div>
              </div>"""


ZOOM_MODAL_HTML = """  <div class="modal-backdrop" id="modal-glossary">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="glossary-title">
      <div class="modal-grab" aria-hidden="true"></div>
      <div class="modal-head">
        <h3 id="glossary-title">Glosario de jerga TyO (NOM-004 5.11)</h3>
        <button type="button" class="icon-round" id="btn-close-glossary" aria-label="Cerrar glosario"><svg class="ic"><use href="#i-x"/></svg></button>
      </div>
      <p class="modal-intro">Las abreviaturas del dictado o de los campos de texto se expanden de forma determinística (sin alterar los bloques auditados de Recetas ni Calculadoras) y se le indican al modelo de IA.</p>
      <div class="glossary-grid" id="glossary-list"></div>
    </div>
  </div>

  <!-- MODAL AMPLIACIÓN ATLAS ANATÓMICO (v69) -->
  <div class="modal-backdrop" id="modal-clf-zoom">
    <div class="modal clf-zoom-modal" role="dialog" aria-modal="true" aria-labelledby="clf-zoom-title">
      <div class="modal-grab" aria-hidden="true"></div>
      <div class="modal-head">
        <h3 id="clf-zoom-title">Esquema anatómico</h3>
        <button type="button" class="icon-round" id="btn-close-clf-zoom" aria-label="Cerrar esquema ampliado"><svg class="ic"><use href="#i-x"/></svg></button>
      </div>
      <div class="clf-zoom-meta">
        <span class="clf-ao" id="clf-zoom-ao">--</span>
        <span class="clf-zoom-sub" id="clf-zoom-sub-lbl">--</span>
      </div>
      <div class="clf-zoom-stage">
        <div id="clf-zoom-svg-wrap"></div>
        <div class="clf-legend">
          <span class="clf-lg"><span class="clf-sw bone"></span>Hueso / cortical</span>
          <span class="clf-lg"><span class="clf-sw cart"></span>Cartílago / articulación</span>
          <span class="clf-lg"><span class="clf-sw fx"></span>Trazo / lesión</span>
          <span class="clf-lg"><span class="clf-sw ref"></span>Referencia / ligamento</span>
        </div>
      </div>
      <div class="clf-zoom-subs" id="clf-zoom-subtypes" role="tablist" aria-label="Comparar subtipos"></div>
      <div class="clf-box"><strong>Criterios clave:</strong> <span id="clf-zoom-crit">--</span></div>
    </div>
  </div>"""


NEW_RENDER_SVG_JS = r"""      // Esquemas anatómicos SVG 100% offline v69 (viewBox 360x220 · sin URLs externas)
      function clfRenderSvg(cls, sub, pfx) {
        const sk = (sub && sub.svgKey) || "";
        const idP = (pfx || "m") + "-clf-";
        const gBone = `url(#${idP}bone)`;
        const gMed = `url(#${idP}med)`;
        const gFx = `url(#${idP}fx)`;
        const mArrR = `url(#${idP}arr-r)`;
        const mArrG = `url(#${idP}arr-g)`;

        const cort = `fill="${gBone}" stroke="var(--text-2)" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"`;
        const cortThin = `fill="${gBone}" stroke="var(--muted)" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.86"`;
        const med = `fill="${gMed}" stroke="var(--line-2)" stroke-width="1" stroke-dasharray="3 2" opacity="0.9"`;
        const trab = `fill="none" stroke="var(--muted)" stroke-width="1.15" stroke-dasharray="2.5 2.5" opacity="0.68"`;
        const cart = `fill="none" stroke="var(--blue)" stroke-width="3.4" stroke-linecap="round" opacity="0.85"`;
        const cartFill = `fill="var(--blue)" fill-opacity="0.18" stroke="var(--blue)" stroke-width="1.5"`;
        const fx = `fill="none" stroke="var(--danger-ink)" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round"`;
        const fxThin = `fill="none" stroke="var(--danger-ink)" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"`;
        const fxFill = `fill="${gFx}" stroke="var(--danger-ink)" stroke-width="2" stroke-linejoin="round"`;
        const vec = `fill="none" stroke="var(--danger-ink)" stroke-width="2" stroke-linecap="round" marker-end="${mArrR}"`;
        const vecG = `fill="none" stroke="var(--gold)" stroke-width="1.9" stroke-linecap="round" marker-end="${mArrG}"`;
        const lig = `fill="none" stroke="var(--gold)" stroke-width="2.2" stroke-dasharray="4 3" stroke-linecap="round"`;
        const ligOk = `fill="none" stroke="var(--ok-ink)" stroke-width="2" stroke-linecap="round"`;
        const ligTorn = `fill="none" stroke="var(--danger-ink)" stroke-width="2.1" stroke-dasharray="3 3" stroke-linecap="round"`;
        const ref = `fill="none" stroke="var(--gold)" stroke-width="1.6" stroke-dasharray="5 3" stroke-linecap="round"`;
        const mutedLbl = `fill="var(--muted)" font-size="10.2" font-weight="600" font-family="system-ui,sans-serif"`;

        function fxJagged(x1, y1, x2, y2, amp, clsAttr) {
          const steps = 5;
          const dx = (x2 - x1) / steps;
          const dy = (y2 - y1) / steps;
          const len = Math.hypot(x2 - x1, y2 - y1) || 1;
          const nx = -(y2 - y1) / len;
          const ny = (x2 - x1) / len;
          const a = amp == null ? 3.2 : amp;
          let d = `M${x1.toFixed(1)} ${y1.toFixed(1)}`;
          for (let i = 1; i < steps; i++) {
            const sign = i % 2 === 1 ? 1 : -1;
            const px = x1 + dx * i + nx * sign * a;
            const py = y1 + dy * i + ny * sign * a;
            d += ` L${px.toFixed(1)} ${py.toFixed(1)}`;
          }
          d += ` L${x2.toFixed(1)} ${y2.toFixed(1)}`;
          return `<path d="${d}" ${clsAttr || fx}/>`;
        }

        function projBadge(label) {
          const w = Math.min(140, Math.max(52, Math.round(label.length * 5.6 + 14)));
          return `<g><rect x="8" y="8" width="${w}" height="17" rx="5.5" fill="var(--card)" fill-opacity="0.94" stroke="var(--line-2)" stroke-width="1"/><text x="15" y="19.5" fill="var(--muted)" font-size="9.4" font-weight="700" font-family="system-ui,sans-serif">${escapeHtml(label)}</text></g>`;
        }

        function badgeBox(x, y, label, tone) {
          const w = Math.min(162, Math.max(44, Math.round(label.length * 5.6 + 14)));
          const cx = Math.max(8, Math.min(352 - w, x));
          const cy = Math.max(8, Math.min(194, y));
          let bg = "var(--card)", bd = "var(--line-2)", tx = "var(--text-2)";
          if (tone === "danger") { bg = "var(--danger-bg)"; bd = "var(--danger-line)"; tx = "var(--danger-ink)"; }
          else if (tone === "gold") { bg = "var(--gold-soft)"; bd = "var(--gold-line)"; tx = "var(--gold-text)"; }
          else if (tone === "ok") { bg = "var(--ok-bg)"; bd = "var(--ok-line)"; tx = "var(--ok-ink)"; }
          const svg = `<g><rect x="${cx}" y="${cy}" width="${w}" height="18" rx="6.5" fill="${bg}" stroke="${bd}" stroke-width="1"/><text x="${cx + w / 2}" y="${cy + 12.2}" text-anchor="middle" fill="${tx}" font-size="9.6" font-weight="700" font-family="system-ui,sans-serif">${escapeHtml(label)}</text></g>`;
          return { svg, cx, cy, w };
        }

        function badge(x, y, label, tone) {
          return badgeBox(x, y, label, tone).svg;
        }

        function callout(tx, ty, x, y, label, tone) {
          const stroke = tone === "danger" ? "var(--danger-ink)" : tone === "gold" ? "var(--gold)" : "var(--muted)";
          const b = badgeBox(x, y - 9, label, tone);
          const lx = tx <= b.cx ? b.cx : tx >= b.cx + b.w ? b.cx + b.w : b.cx + b.w / 2;
          return `<circle cx="${tx}" cy="${ty}" r="2.7" fill="${stroke}"/><line x1="${tx}" y1="${ty}" x2="${lx}" y2="${b.cy + 9}" stroke="${stroke}" stroke-width="1.2" stroke-dasharray="2.5 2"/>` + b.svg;
        }

        const defs = `<defs>` +
          `<linearGradient id="${idP}bone" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="var(--card)"/><stop offset="0.55" stop-color="var(--card-2)"/><stop offset="1" stop-color="var(--inset)"/></linearGradient>` +
          `<linearGradient id="${idP}med" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--inset)"/><stop offset="1" stop-color="var(--line)"/></linearGradient>` +
          `<linearGradient id="${idP}fx" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="var(--danger-bg)" stop-opacity="0.95"/><stop offset="1" stop-color="var(--danger-bg)" stop-opacity="0.65"/></linearGradient>` +
          `<marker id="${idP}arr-r" viewBox="0 0 8 8" refX="6" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1 L7 4 L1 7 z" fill="var(--danger-ink)"/></marker>` +
          `<marker id="${idP}arr-g" viewBox="0 0 8 8" refX="6" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1 L7 4 L1 7 z" fill="var(--gold)"/></marker>` +
          `</defs>`;

        let body = "";

        if (sk.startsWith("garden-") || sk.startsWith("pauwels-") || sk.startsWith("ao31a-") || sk.startsWith("pipkin-")) {
          // Cadera / fémur proximal + acetábulo anatómico (despeja projBadge arriba-izq y columna derecha x>=214)
          const projTxt = sk.startsWith("pipkin") ? "AP / TAC luxación" : "AP cadera";
          const pelvisBg = `<path d="M44 32 C38 52 40 82 52 106 C56 116 48 134 44 150 L68 154 C74 136 82 126 90 120 C78 102 82 70 110 56 C120 50 126 40 124 30 Z" ${cortThin}/>` +
            `<path d="M86 122 A34 34 0 0 1 112 56" ${cart}/>`;
          if (sk.startsWith("pipkin-")) {
            const p34 = sk === "pipkin-3" || sk === "pipkin-4";
            body = projBadge(projTxt) + pelvisBg +
              `<path d="M92 152 L92 212 L130 212 L130 148 L148 132 L158 110 L138 98 L122 114 L102 98 L80 112 L92 134 Z" ${cort}/>` +
              `<path d="M100 158 L100 208 L122 208 L122 158 Z" ${med}/>`;
            const hx = 166, hy = 58;
            body += `<circle cx="${hx}" cy="${hy}" r="24" ${cort}/>` +
              `<path d="M145 47 A24 24 0 0 1 187 49" ${cart}/>` +
              `<circle cx="${hx - 13}" cy="${hy - 3}" r="3.2" fill="var(--gold)"/>` +
              `<path d="M110 86 L152 64" ${ligTorn}/>` +
              `<path d="M116 80 L150 58" ${vec}/>`;
            if (sk === "pipkin-1") {
              body += fxJagged(155, 66, 184, 76, 2.4) +
                `<path d="M157 69 A24 24 0 0 0 185 72 L172 82 Z" ${fxFill}/>` +
                badge(212, 46, "Fragm. infrafoveal", "warn");
            } else if (sk === "pipkin-2") {
              body += fxJagged(156, 39, 185, 66, 2.4) +
                `<path d="M156 39 A24 24 0 0 1 188 62 L172 56 Z" ${fxFill}/>` +
                badge(210, 46, "Suprafoveal (carga)", "danger");
            } else if (sk === "pipkin-3") {
              body += fxJagged(128, 100, 152, 128, 3) +
                badge(210, 46, "Cabeza + cuello", "danger") +
                callout(142, 114, 212, 116, "Fx cuello femoral", "danger");
            } else {
              body += `<path d="M108 50 L128 38 L126 68 Z" ${fxFill}/>` + fxJagged(106, 46, 128, 68, 2.4) +
                badge(210, 44, "+ Pared acetabular", "danger") +
                (p34 ? `<path d="M120 38 L142 30" ${vec}/>` : "");
            }
            body += `<text x="94" y="192" ${mutedLbl}>Fémur</text>`;
          } else {
            const rot = sk === "garden-3" ? "rotate(-15 108 80) translate(-3 5)" : sk === "garden-4" ? "rotate(6 108 80) translate(-12 2)" : sk === "garden-1" ? "rotate(10 108 80)" : "";
            const shaftShift = sk === "garden-4" ? ' transform="translate(8,-10)"' : "";
            body = projBadge(projTxt) + pelvisBg +
              `<g${shaftShift}>` +
              `<path d="M132 86 L156 96 C164 98 170 88 176 88 C184 88 190 100 190 116 L184 164 L184 210 L140 210 L140 158 L126 150 L136 138 L120 118 Z" ${cort}/>` +
              `<path d="M150 142 L174 142 L174 208 L150 208 Z" ${med}/>` +
              `<text x="144" y="196" ${mutedLbl}>Diáf.</text>` +
              `</g>` +
              `<g transform="${rot}">` +
              `<circle cx="110" cy="82" r="25" ${cort}/>` +
              `<path d="M88 70 A25 25 0 0 1 131 65" ${cart}/>` +
              `<path d="M97 100 C105 85 112 73 122 60 M104 104 C112 91 120 79 128 66" ${trab}/>` +
              `<path d="M123 99 Q138 103 140 116" ${sk === "garden-3" || sk === "garden-4" || sk === "pauwels-3" ? ligTorn : ligOk}/>` +
              `</g>`;

            if (sk.startsWith("garden-")) {
              if (sk === "garden-1") {
                body += fxJagged(129, 74, 134, 94, 2.2) +
                  badge(212, 48, "Incompleta · Valgo >160°", "ok") +
                  callout(132, 80, 214, 102, "Impactación sup.", "gold");
              } else if (sk === "garden-2") {
                body += fxJagged(126, 70, 138, 108, 2.6) +
                  badge(212, 48, "Completa sin despl.", "warn") +
                  `<path d="M124 104 Q138 104 146 110" ${ligOk}/>`;
              } else if (sk === "garden-3") {
                body += fxJagged(124, 70, 140, 108, 3) +
                  `<path d="M119 94 A15 15 0 0 1 110 108" ${vec}/>` +
                  badge(212, 48, "Despl. parcial · Varo", "danger") +
                  callout(132, 102, 212, 120, "Trabéculas rotas", "danger");
              } else {
                body += fxJagged(124, 68, 140, 108, 3.2) +
                  `<path d="M174 128 L182 104" ${vec}/>` +
                  badge(210, 48, "Despl. total · Ascenso", "danger") +
                  callout(134, 94, 212, 120, "Retináculo roto (AVN)", "danger");
              }
            } else if (sk.startsWith("pauwels-")) {
              body += `<line x1="78" y1="56" x2="202" y2="56" ${ref}/>` +
                `<text x="168" y="51" fill="var(--gold-text)" font-size="9" font-weight="700" font-family="system-ui,sans-serif">0° horiz.</text>`;
              if (sk === "pauwels-1") {
                body += fxJagged(126, 82, 152, 102, 2.2) + badge(210, 72, "28° (<30° Compres.)", "ok");
              } else if (sk === "pauwels-2") {
                body += fxJagged(130, 74, 146, 110, 2.6) + badge(210, 72, "46° (30–50° Mixta)", "warn");
              } else {
                body += fxJagged(136, 66, 138, 118, 3) +
                  `<path d="M142 118 L142 142" ${vec}/>` +
                  badge(208, 72, "68° (>50° Cizalla ↑)", "danger");
              }
            } else {
              if (sk === "ao31a-1") {
                body += fxJagged(180, 92, 136, 146, 2.8) + badge(212, 62, "31A1 · Simple 2 frag.", "ok") +
                  callout(150, 140, 214, 138, "Calcar íntegro", "ok");
              } else if (sk === "ao31a-2") {
                body += `<polygon points="134,130 156,122 140,158 122,148" ${fxFill}/>` +
                  fxJagged(182, 92, 136, 148, 3) +
                  badge(210, 62, "31A2 · Calcar conmin.", "warn") +
                  callout(140, 150, 214, 142, "Troc. menor suelto", "danger");
              } else {
                body += fxJagged(134, 108, 190, 146, 3.2) +
                  `<path d="M188 158 L210 158" ${vec}/>` +
                  badge(210, 62, "31A3 · Oblicua inversa", "danger") +
                  callout(186, 138, 214, 120, "Pared lat. rota", "danger");
              }
            }
          }
        } else if (sk.startsWith("weber-") || sk.startsWith("lauge-")) {
          // Tobillo AP mortaja completa (tibia distal + maléolo medial, peroné + maléolo lateral, astrágalo, sindesmosis y lig. deltoideo)
          const fibShift = (sk === "weber-c" || sk === "lauge-per") ? 9 : 0;
          const talShift = (sk === "weber-c" || sk === "lauge-per" || sk === "lauge-ser") ? 5 : 0;
          body = projBadge("Mortaja AP") +
            // Tibia distal + maléolo medial
            `<path d="M114 16 L114 146 C114 154 124 156 128 148 L130 128 C148 134 172 134 188 126 L188 16 Z" ${cort}/>` +
            `<path d="M132 18 L132 110 L172 110 L172 18 Z" ${med}/>` +
            `<path d="M130 128 Q158 135 188 126" ${cart}/>` +
            // Línea de plafón tibial
            `<line x1="92" y1="126" x2="242" y2="126" ${ref}/>` +
            `<text x="92" y="121" fill="var(--gold-text)" font-size="9" font-weight="700" font-family="system-ui,sans-serif">Plafón</text>` +
            // Peroné + maléolo lateral
            `<g transform="translate(${fibShift},0)">` +
            `<path d="M194 16 L216 16 L218 124 L222 156 C222 166 206 170 202 158 L194 126 Z" ${cort}/>` +
            `<path d="M201 20 L209 20 L210 118 L202 118 Z" ${med}/>` +
            `<path d="M196 130 L199 156" ${cart}/>` +
            `</g>` +
            // Astrágalo + ligamento deltoideo + sindesmosis
            `<g transform="translate(${talShift},0)">` +
            `<path d="M134 138 Q160 132 188 138 L192 178 C192 188 132 188 132 178 Z" ${cort}/>` +
            `<path d="M136 138 Q160 132 186 138" ${cart}/>` +
            `<text x="144" y="168" ${mutedLbl}>Astrág.</text>` +
            `</g>` +
            // Sindesmosis
            `<path d="M185 112 L198 118 M185 120 L198 124" ${(sk === "weber-c" || sk === "lauge-per") ? ligTorn : (sk === "weber-b" || sk === "lauge-ser") ? `fill="none" stroke="var(--danger-ink)" stroke-width="2" stroke-dasharray="2 2"` : ligOk}/>` +
            // Ligamento deltoideo medial
            `<path d="M120 149 L136 156 M120 154 L136 165" ${(sk === "weber-c" || sk === "lauge-per") ? ligTorn : lig}/>`;

          if (sk === "weber-a") {
            body += fxJagged(194, 144, 222, 144, 2.2) +
              badge(234, 134, "Infrasindesmal", "ok") +
              badge(234, 86, "Sindesmosis íntegra", "ok");
          } else if (sk === "weber-b") {
            body += fxJagged(194, 132, 220, 108, 2.8) +
              callout(192, 118, 250, 94, "Al nivel del plafón", "warn") +
              badge(234, 144, "Espiroidea obl.", "warn");
          } else if (sk === "weber-c") {
            body += fxJagged(192, 68, 218, 78, 3) +
              `<path d="M188 116 L208 116" ${vec}/>` +
              callout(205, 73, 244, 52, "Suprasindesmal", "danger") +
              callout(194, 118, 244, 110, "Sindesmosis rota", "danger") +
              callout(128, 158, 52, 182, "Deltoideo / claro ↑", "danger");
          } else if (sk === "lauge-ser") {
            body += fxJagged(195, 132, 219, 104, 2.6) +
              `<path d="M148 128 L178 134" ${fxThin}/>` +
              badge(232, 74, "SER · +Maléolo post.", "warn") +
              badge(232, 102, "I→IV rotación ext.", "gold");
          } else if (sk === "lauge-sad") {
            body += fxJagged(195, 144, 222, 144, 2.2) +
              fxJagged(126, 126, 126, 152, 2.2) +
              badge(232, 84, "SAD · Shear medial", "warn") +
              callout(126, 138, 44, 156, "Trazo vertical med.", "danger");
          } else if (sk === "lauge-per") {
            body += fxJagged(193, 62, 218, 74, 3) +
              fxJagged(112, 140, 130, 144, 2) +
              `<path d="M188 116 L208 116" ${vec}/>` +
              badge(232, 64, "PER · Peroné alto", "danger") +
              callout(120, 152, 42, 178, "Avulsión medial", "danger");
          } else {
            body += `<polygon points="196,108 218,92 218,124" ${fxFill}/>` +
              fxJagged(112, 140, 130, 140, 2) +
              badge(232, 74, "PAB · Cuña lat. conmin.", "danger") +
              callout(120, 142, 42, 178, "Transversa medial", "warn");
          }
        } else if (sk.startsWith("schatzker-")) {
          // Rodilla / Meseta tibial AP compacta izq-centro (deja x>=214 libre para etiquetas)
          body = projBadge("AP meseta") +
            // Cóndilos femorales (x=96..176)
            `<path d="M98 16 L98 42 C98 62 126 66 134 52 L144 52 C152 66 180 62 180 42 L180 16 Z" ${cortThin}/>` +
            `<path d="M102 52 Q118 62 134 52 M144 52 Q162 62 178 52" ${cart}/>` +
            // Mesetas medial/lateral + espinas tibiales
            `<path d="M90 72 L130 72 L135 62 L140 72 L146 62 L151 72 L190 72 C198 72 200 94 186 112 L168 138 L168 208 L112 208 L112 138 L94 112 C80 94 82 72 90 72 Z" ${cort}/>` +
            `<path d="M124 132 L158 132 L158 206 L124 206 Z" ${med}/>` +
            `<path d="M90 72 L128 72 M153 72 L190 72" ${cart}/>` +
            // Cabeza peroné lateral
            `<path d="M190 96 C200 94 206 108 202 128 L202 206 L186 206 L186 124 Z" ${cortThin}/>` +
            `<text x="128" y="182" ${mutedLbl}>Tibia</text>`;

          if (sk === "schatzker-1") {
            body += fxJagged(160, 72, 182, 126, 2.6) +
              `<path d="M180 86 L196 94" ${vec}/>` +
              badge(216, 62, "I · Cizalla lateral", "ok");
          } else if (sk === "schatzker-2") {
            body += `<polygon points="156,72 188,72 180,92 156,86" ${fxFill}/>` +
              fxJagged(158, 72, 180, 130, 2.6) +
              `<path d="M172 64 L172 84" ${vec}/>` +
              badge(216, 62, "II · Split + hundim.", "warn");
          } else if (sk === "schatzker-3") {
            body += `<path d="M158 72 L162 94 L180 94 L182 72 Z" ${fxFill}/>` +
              `<path d="M170 62 L170 86" ${vec}/>` +
              badge(216, 62, "III · Hundimiento puro", "warn") +
              callout(190, 92, 222, 120, "Cortical lat. intacta", "ok");
          } else if (sk === "schatzker-4") {
            body += fxJagged(130, 68, 100, 130, 2.8) +
              `<path d="M106 106 L82 114" ${vec}/>` +
              badge(212, 62, "IV · Cóndilo medial", "danger");
          } else if (sk === "schatzker-5") {
            body += fxJagged(130, 68, 114, 132, 2.6) + fxJagged(150, 68, 166, 132, 2.6) +
              badge(216, 62, "V · Bicondílea", "danger") +
              callout(140, 138, 222, 120, "Diáfisis continua", "gold");
          } else {
            body += fxJagged(128, 70, 116, 126, 2.6) + fxJagged(150, 70, 164, 126, 2.6) +
              fxJagged(106, 134, 174, 142, 3) +
              badge(214, 62, "VI · Disociación diaf.", "danger") +
              callout(140, 138, 222, 120, "Trazo metafisario", "danger");
          }
        } else if (sk.startsWith("ao33-")) {
          // Fémur distal AP
          body = projBadge("AP fémur distal") +
            `<path d="M132 16 L188 16 L188 94 L214 148 C218 162 198 176 176 168 L166 156 L154 156 L144 168 C122 176 102 162 106 148 L132 94 Z" ${cort}/>` +
            `<path d="M144 20 L176 20 L176 102 L144 102 Z" ${med}/>` +
            `<path d="M110 158 Q134 176 154 156 M166 156 Q186 176 210 158" ${cart}/>` +
            `<rect x="108" y="182" width="104" height="24" rx="8" ${cortThin}/>` +
            `<path d="M114 182 L206 182" ${cart}/>`;
          if (sk === "ao33-a") {
            body += fxJagged(122, 114, 198, 122, 3.2) + badge(224, 96, "33A · Extraarticular", "ok");
          } else if (sk === "ao33-b") {
            body += fxJagged(184, 100, 160, 162, 2.8) +
              `<path d="M196 138 L216 148" ${vec}/>` +
              badge(224, 96, "33B · Unicondílea", "warn");
          } else {
            body += fxJagged(122, 108, 198, 114, 3.2) + fxJagged(160, 112, 160, 160, 2.8) +
              `<polygon points="138,108 184,112 174,132 146,132" ${fxFill}/>` +
              badge(222, 92, "33C · T/Y conminuta", "danger");
          }
        } else if (sk.startsWith("ruedi-")) {
          // Pilón tibial AP
          body = projBadge("AP pilón tibial") +
            `<path d="M126 16 L186 16 L186 116 L196 148 L128 148 L116 164 C108 164 106 144 114 132 L126 98 Z" ${cort}/>` +
            `<path d="M138 20 L172 20 L172 110 L138 110 Z" ${med}/>` +
            `<path d="M128 148 L194 148" ${cart}/>` +
            `<path d="M202 18 L220 18 L222 172 C222 180 206 182 204 170 Z" ${cortThin}/>` +
            `<path d="M130 162 Q160 156 192 162 L192 198 L130 198 Z" ${cortThin}/>` +
            `<path d="M134 162 Q160 156 188 162" ${cart}/>`;
          if (sk === "ruedi-1") {
            body += fxJagged(142, 114, 146, 150, 2.2) + fxJagged(168, 118, 174, 150, 2.2) +
              badge(232, 92, "Tipo I · Sin escalón", "ok");
          } else if (sk === "ruedi-2") {
            body += fxJagged(134, 104, 156, 152, 2.8) + fxJagged(166, 114, 184, 150, 2.6) +
              `<path d="M146 154 L146 138" ${vec}/>` +
              badge(232, 92, "Tipo II · Escalón artic.", "warn");
          } else {
            body += `<polygon points="128,118 192,118 196,152 126,152" ${fxFill}/>` +
              fxJagged(134, 112, 154, 152, 2.6) + fxJagged(182, 112, 166, 152, 2.6) +
              fxJagged(202, 118, 222, 126, 2.8) +
              `<path d="M160 176 L160 154" ${vec}/>` +
              badge(230, 86, "Tipo III · Conminución", "danger");
          }
        } else if (sk.startsWith("neer-")) {
          // Húmero proximal AP con glena, acromion, troquíter, troquín, cuello anatómico y quirúrgico
          const drop = sk === "neer-2" ? " translate(-8,8) rotate(-14 148 118)" : "";
          body = projBadge("AP hombro") +
            // Acromion + glena
            `<path d="M56 32 C84 22 122 24 146 42 L132 52 C112 38 82 36 58 46 Z" ${cortThin}/>` +
            `<path d="M62 66 L94 66 C100 84 100 108 92 126 L62 126 Z" ${cortThin}/>` +
            `<path d="M96 68 Q103 96 94 124" ${cart}/>` +
            // Diáfisis humeral
            `<g transform="${drop}">` +
            `<path d="M126 122 L176 118 L172 208 L130 208 Z" ${cort}/>` +
            `<path d="M140 130 L162 130 L162 204 L140 204 Z" ${med}/>` +
            `</g>`;
          if (sk === "neer-4") {
            // 4 fragmentos separados
            body += `<path d="M108 58 A30 30 0 0 1 144 98 L112 108 Z" ${fxFill} transform="translate(-12,18) rotate(32 124 84)"/>` +
              `<path d="M108 58 A30 30 0 0 1 144 98" ${cart} transform="translate(-12,18) rotate(32 124 84)"/>` +
              `<polygon points="154,60 186,74 180,104 152,96" ${fxFill} transform="translate(18,-10)"/>` +
              `<polygon points="128,84 150,86 146,112 124,108" ${fxFill}/>` +
              `<path d="M168 82 L198 66" ${vec}/>` +
              badge(212, 46, "4 partes · Riesgo AVN", "danger") +
              callout(116, 102, 224, 128, "Cabeza extruida", "danger");
          } else {
            body += `<path d="M106 96 C102 68 124 52 148 56 L176 74 C184 88 180 108 176 118 L126 122 Z" ${cort}/>` +
              `<path d="M106 96 C102 68 124 52 146 56" ${cart}/>` +
              `<line x1="146" y1="62" x2="146" y2="112" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="3 3"/>`;
            if (sk === "neer-1") {
              body += `<path d="M126 114 L174 114" ${fxThin}/>` +
                badge(210, 62, "1 parte (<1 cm, <45°)", "ok");
            } else if (sk === "neer-2") {
              body += fxJagged(124, 118, 178, 114, 3.2) +
                `<path d="M148 148 L126 154" ${vec}/>` +
                badge(210, 62, "2 partes · Cuello quir.", "warn");
            } else {
              body += fxJagged(124, 118, 178, 114, 3) + fxJagged(152, 60, 178, 108, 2.8) +
                `<path d="M174 82 L202 68" ${vec}/>` +
                badge(208, 60, "3 partes (+ troquíter)", "danger") +
                callout(172, 78, 224, 118, "Supraespinoso tracc.", "gold");
            }
          }
        } else if (sk.startsWith("mason-")) {
          // Codo lateral: cóndilo humeral (capitellum), cabeza radial, olécranon/coronoides
          const elbLux = sk === "mason-4" ? " translate(24,-12)" : "";
          body = projBadge("Codo lat./AP") +
            // Húmero distal + capitellum
            `<path d="M68 18 L120 18 L122 86 C136 92 140 116 124 128 C104 140 80 130 74 110 Z" ${cort}/>` +
            `<path d="M126 94 A22 22 0 0 1 92 128" ${cart}/>` +
            // Cúbito / olécranon + coronoides
            `<g transform="${elbLux}">` +
            `<path d="M122 144 L212 162 L212 194 L112 178 L86 152 L106 136 L124 148 Z" ${cortThin}/>` +
            // Radio proximal (cúpula + cuello + tuberosidad bicipital)
            `<path d="M132 108 L158 102 L156 130 L218 142 L214 166 L150 152 L134 134 Z" ${cort}/>` +
            `<path d="M132 108 L134 134" ${cart}/>` +
            `</g>`;
          if (sk === "mason-1") {
            body += fxJagged(134, 108, 148, 120, 2) + badge(220, 56, "I · Marginal <2 mm", "ok");
          } else if (sk === "mason-2") {
            body += `<polygon points="134,104 156,100 152,118 134,116" ${fxFill} transform="translate(4,-10)"/>` +
              `<path d="M146 112 L156 90" ${vec}/>` +
              badge(220, 56, "II · Escalón >2 mm", "warn");
          } else if (sk === "mason-3") {
            body += `<polygon points="132,102 158,98 158,136 132,136" ${fxFill}/>` +
              fxJagged(132, 114, 158, 120, 2.2) + fxJagged(144, 100, 146, 136, 2.2) +
              badge(216, 56, "III · Cúpula conminuta", "danger");
          } else {
            body += `<polygon points="154,90 182,88 182,124 154,122" ${fxFill}/>` +
              `<path d="M134 128 L174 114" ${vec}/>` +
              badge(210, 50, "IV · + Luxación codo", "danger") +
              callout(140, 138, 224, 148, "Desplaz. posterior", "danger");
          }
        } else if (sk.startsWith("fernandez-")) {
          // Radio distal perfil lateral + inclinación palmar 11° + semilunar
          body = projBadge("Perfil lat. muñeca") +
            `<line x1="158" y1="30" x2="158" y2="176" ${ref}/>` +
            // Semilunar / carpo arriba
            `<path d="M126 30 C130 16 170 16 174 30 L170 50 C158 58 140 58 128 50 Z" ${cortThin}/>` +
            `<path d="M130 50 Q150 58 170 50" ${cart}/>` +
            // Radio distal perfil lateral
            `<path d="M124 62 Q150 74 178 60 L176 114 L172 204 L132 204 L128 114 Z" ${cort}/>` +
            `<path d="M138 118 L164 118 L164 200 L138 200 Z" ${med}/>` +
            `<path d="M125 63 Q150 74 177 61" ${cart}/>` +
            `<text x="100" y="92" ${mutedLbl}>Volar</text><text x="184" y="92" ${mutedLbl}>Dorsal</text>`;
          if (sk === "fernandez-1") {
            body += fxJagged(124, 102, 178, 92, 3) +
              `<path d="M168 62 L192 50" ${vec}/>` +
              badge(216, 48, "I · Flexión (Colles/Smith)", "warn");
          } else if (sk === "fernandez-2") {
            body += fxJagged(144, 68, 126, 114, 2.8) +
              `<path d="M130 78 L110 56" ${vec}/>` +
              badge(216, 48, "II · Cizalla (Barton)", "danger");
          } else if (sk === "fernandez-3") {
            body += `<path d="M142 66 L144 90 L164 90 L166 64 Z" ${fxFill}/>` +
              `<path d="M154 46 L154 78" ${vec}/>` +
              badge(216, 48, "III · Compresión articular", "danger");
          } else if (sk === "fernandez-4") {
            body += fxJagged(124, 72, 144, 68, 2.2) + fxJagged(162, 66, 178, 72, 2.2) +
              `<path d="M150 42 L182 32" ${vec}/>` +
              badge(212, 46, "IV · Avulsión + luxación", "danger");
          } else {
            body += `<polygon points="124,62 178,60 176,112 126,112" ${fxFill}/>` +
              fxJagged(124, 90, 178, 86, 3) + fxJagged(152, 66, 148, 112, 2.6) +
              `<path d="M174 58 L200 44" ${vec}/>` +
              badge(210, 48, "V · Alta energía combinada", "danger");
          }
        } else if (sk.startsWith("herbert-")) {
          // Escafoides carpiano PA con vascularización retrógrada desde polo distal
          body = projBadge("PA escafoides (vascular)") +
            // Radio distal abajo-izquierda + hueso grande arriba-derecha
            `<path d="M58 144 L148 168 L138 206 L52 206 Z" ${cortThin}/>` +
            `<path d="M62 145 L146 167" ${cart}/>` +
            `<path d="M178 44 C198 40 218 56 218 82 L212 128 L168 122 Z" ${cortThin}/>` +
            // Cuerpo escafoides (polo distal abajo-izq → cintura → polo proximal arriba-der)
            `<path d="M88 122 C76 138 92 158 114 148 C134 138 148 122 164 102 C180 82 178 52 156 48 C134 44 120 72 108 92 Z" ${cort}/>` +
            // Arteria retrógrada entrando distalmente
            `<path d="M98 134 C112 122 124 106 136 90 C144 80 152 70 156 64" ${ligOk}/>` +
            `<text x="158" y="42" ${mutedLbl}>Polo prox.</text><text x="64" y="122" ${mutedLbl}>Distal</text>`;
          if (sk === "herbert-a") {
            body += fxJagged(84, 134, 108, 148, 2) + badge(220, 62, "A · Estable (tubérculo)", "ok");
          } else if (sk === "herbert-b") {
            body += fxJagged(116, 86, 152, 116, 2.8) +
              `<path d="M136 90 L156 64" ${ligTorn}/>` +
              badge(216, 62, "B · Inestable cintura", "danger") +
              callout(146, 72, 226, 108, "Riesgo isquemia prox.", "danger");
          } else if (sk === "herbert-c") {
            body += `<rect x="122" y="88" width="22" height="22" rx="4" transform="rotate(-35 133 99)" ${fxFill}/>` +
              badge(216, 62, "C · Retardo consolid.", "warn");
          } else {
            body += `<path d="M138 56 C158 46 176 58 170 86 L154 102 L126 78 Z" ${fxFill}/>` +
              fxJagged(118, 82, 156, 108, 2.8) +
              badge(212, 58, "D · Pseudoartrosis / NAV", "danger");
          }
        } else if (sk.startsWith("salter-")) {
          // Fisis pediátrica SALTER-HARRIS centrada a la izquierda (x=82..174, y>=30) -> derecha libre x>=196
          const sh = sk === "salter-1" ? 10 : sk === "salter-2" ? 7 : 0;
          body = projBadge("Fisis (SALTER)") +
            // Metáfisis/diáfisis superior
            `<path d="M98 30 L158 30 L174 114 L82 114 Z" ${cort}/>` +
            `<path d="M110 34 L146 34 L156 108 L100 108 Z" ${med}/>` +
            `<text x="104" y="74" ${mutedLbl}>Metáfisis</text>` +
            // Placa de crecimiento (fisis)
            `<rect x="82" y="116" width="92" height="${sk === "salter-5" ? 5 : 13}" rx="4" fill="var(--gold-soft)" stroke="var(--gold)" stroke-width="1.8"/>` +
            // Epífisis inferior
            `<g transform="translate(${sh},0)">` +
            `<path d="M82 134 L174 134 C178 164 156 184 128 184 C100 184 78 164 82 134 Z" ${cort}/>` +
            `<path d="M88 166 Q128 192 168 166" ${cart}/>` +
            `<text x="88" y="160" ${mutedLbl}>Epífisis</text>` +
            `</g>`;
          if (sk === "salter-1") {
            body += fxJagged(78, 122, 182, 122, 2.2) +
              `<path d="M164 148 L190 148" ${vec}/>` +
              badge(198, 72, "SH I · Solo fisis (S)", "ok");
          } else if (sk === "salter-2") {
            body += `<polygon points="150,82 170,114 144,114" ${fxFill} transform="translate(7,0)"/>` +
              fxJagged(80, 122, 150, 122, 2.2) + fxJagged(150, 122, 164, 80, 2.4) +
              badge(198, 70, "SH II · Thurston-Holl. (A)", "ok");
          } else if (sk === "salter-3") {
            body += fxJagged(80, 122, 128, 122, 2.2) + fxJagged(128, 122, 128, 184, 2.6) +
              `<path d="M110 166 L90 172" ${vec}/>` +
              badge(198, 70, "SH III · Intraarticular (L)", "warn");
          } else if (sk === "salter-4") {
            body += fxJagged(148, 76, 126, 184, 2.6) +
              `<path d="M148 152 L162 166" ${vec}/>` +
              badge(198, 70, "SH IV · M + F + E (TE)", "danger");
          } else {
            body += `<rect x="82" y="114" width="92" height="8" rx="2" ${fxFill}/>` +
              `<path d="M108 90 L108 112 M148 90 L148 112 M128 164 L128 134" ${vec}/>` +
              badge(196, 70, "SH V · Aplastamiento (ER)", "danger");
          }
        } else if (sk.startsWith("gartland-")) {
          // Codo pediátrico lateral (húmero distal + cóndilo, línea humeral anterior, arteria braquial)
          const post = sk === "gartland-1" ? 0 : sk === "gartland-2a" ? 8 : sk === "gartland-2b" ? 13 : 24;
          const rot = sk === "gartland-1" ? 0 : sk === "gartland-2a" ? 18 : sk === "gartland-2b" ? 26 : 36;
          body = projBadge("Lat. supracondílea") +
            // Línea humeral anterior
            `<line x1="122" y1="16" x2="122" y2="188" ${ref}/>` +
            `<text x="48" y="42" fill="var(--gold-text)" font-size="9" font-weight="700" font-family="system-ui,sans-serif">Línea hum. ant.</text>` +
            // Diáfisis humeral distal
            `<path d="M122 14 L156 14 L156 106 L122 106 Z" ${cort}/>` +
            `<path d="M132 18 L146 18 L146 98 L132 98 Z" ${med}/>` +
            // Arteria braquial anterior
            `<path d="M108 18 L108 98 C108 112 ${114 + post * 0.4} 118 106 168" ${sk === "gartland-3" || sk === "gartland-4" ? ligTorn : ligOk}/>` +
            // Fragmento distal cóndilo/tróclea
            `<g transform="translate(${post},0) rotate(${rot} 142 112)">` +
            `<path d="M120 110 L158 110 L152 146 C140 164 114 156 112 136 Z" ${cort}/>` +
            `<circle cx="126" cy="144" r="14" ${cort}/>` +
            `<path d="M114 138 A14 14 0 0 0 138 152" ${cart}/>` +
            `</g>`;
          if (sk === "gartland-1") {
            body += fxJagged(120, 108, 158, 108, 1.8) +
              `<path d="M118 78 Q106 94 118 106 Z" ${cartFill}/>` +
              badge(210, 62, "Tipo I · Sin despl. (vela post.)", "ok");
          } else if (sk === "gartland-2a") {
            body += fxJagged(120, 108, 158, 108, 2.2) +
              `<circle cx="158" cy="108" r="3" fill="var(--ok-ink)"/>` +
              `<path d="M140 156 L166 150" ${vec}/>` +
              badge(210, 62, "Tipo IIA · Bisagra post. intacta", "warn");
          } else if (sk === "gartland-2b") {
            body += fxJagged(120, 108, 158, 108, 2.6) +
              `<path d="M144 156 L174 146" ${vec}/>` +
              badge(210, 62, "Tipo IIB · + Rotación", "warn");
          } else if (sk === "gartland-3") {
            body += fxJagged(118, 106, 160, 106, 3) +
              `<path d="M144 152 L182 132" ${vec}/>` +
              badge(206, 56, "Tipo III · Despl. completo", "danger") +
              callout(108, 108, 224, 108, "Riesgo art. braquial / NIA", "danger");
          } else {
            body += fxJagged(118, 106, 160, 106, 3.2) +
              `<path d="M172 136 L194 124 M120 136 L98 124" ${vec}/>` +
              badge(204, 56, "Tipo IV · Inestab. 360°", "danger");
          }
        } else if (sk.startsWith("spine-")) {
          // Columna toracolumbar lateral (T12-L1-L2 desplazada abajo de projBadge)
          const dx = sk === "spine-c" ? 16 : 0;
          body = projBadge("Perfil lat. columna") +
            `<rect x="136" y="30" width="22" height="172" rx="4" fill="var(--tint-1)" stroke="var(--line-2)" stroke-width="1"/>` +
            `<line x1="147" y1="34" x2="147" y2="198" stroke="var(--gold)" stroke-width="2" stroke-dasharray="4 3" opacity="0.7"/>` +
            // Vértebra superior (T12)
            `<g transform="translate(${dx},0)">` +
            `<rect x="64" y="34" width="66" height="38" rx="5" ${cort}/>` +
            `<path d="M132 42 L176 46 L176 58 L132 56 Z" ${cortThin}/>` +
            `<rect x="68" y="74" width="58" height="8" rx="3" ${cartFill}/>` +
            `</g>` +
            // Vértebra inferior (L2)
            `<rect x="64" y="144" width="66" height="38" rx="5" ${cort}/>` +
            `<path d="M132 152 L176 156 L176 168 L132 166 Z" ${cortThin}/>` +
            `<rect x="68" y="132" width="58" height="8" rx="3" ${cartFill}/>` +
            // PLC posterior
            `<path d="M168 58 L168 100 M168 112 L168 156" ${(sk === "spine-b" || sk === "spine-c") ? ligTorn : ligOk}/>`;

          if (sk === "spine-a1") {
            body += `<polygon points="64,92 130,86 130,126 64,122" ${cort}/>` +
              fxJagged(64, 98, 96, 110, 2.2) +
              badge(196, 70, "A1 · Cuña ant. (muro OK)", "ok");
          } else if (sk === "spine-a4") {
            body += `<rect x="64" y="86" width="66" height="40" rx="4" ${fxFill}/>` +
              `<polygon points="128,94 150,98 148,114 128,118" ${fxFill}/>` +
              `<path d="M126 105 L146 105" ${vec}/>` +
              fxJagged(74, 86, 118, 126, 2.5) +
              badge(196, 64, "A4 · Estallido completo", "danger") +
              callout(146, 105, 198, 114, "Retropulsión al canal", "danger");
          } else if (sk === "spine-b") {
            body += `<rect x="64" y="86" width="66" height="40" rx="5" ${cort}/>` +
              fxJagged(66, 106, 178, 114, 2.6) +
              `<path d="M168 94 L168 78 M168 118 L168 136" ${vec}/>` +
              badge(196, 64, "B · Distracción / Chance", "danger") +
              callout(168, 110, 198, 118, "Ruptura PLC posterior", "danger");
          } else {
            body += `<rect x="74" y="86" width="66" height="40" rx="5" ${fxFill}/>` +
              fxJagged(62, 128, 184, 130, 3) +
              `<path d="M98 62 L132 62" ${vec}/>` +
              badge(194, 64, "C · Translación / Lux.", "danger") +
              callout(148, 130, 198, 120, "Lesión 3 columnas", "danger");
          }
        } else if (sk.startsWith("odont-")) {
          // C1-C2 AP (masas laterales C1, ligamento transverso y alares, apófisis odontoides y cuerpo C2)
          body = projBadge("AP C1–C2 odontoides") +
            // Masas laterales de C1
            `<path d="M74 52 L114 48 L114 96 L74 96 Z" ${cortThin}/>` +
            `<path d="M174 48 L214 52 L214 96 L174 96 Z" ${cortThin}/>` +
            `<path d="M78 96 L112 96 M176 96 L210 96" ${cart}/>` +
            // Ligamentos alares y transverso
            `<path d="M114 48 L138 36 M174 48 L150 36" ${lig}/>` +
            `<path d="M110 78 Q144 88 178 78" ${ligOk}/>` +
            // Axis (C2): odontoides + cuerpo + facetas superiores
            `<path d="M128 96 L132 48 C132 30 156 30 156 48 L160 96 L206 106 L206 154 L164 166 L144 176 L124 166 L82 154 L82 106 Z" ${cort}/>` +
            `<path d="M104 112 L184 112 L184 150 L104 150 Z" ${med}/>` +
            `<path d="M84 104 L118 100 M170 100 L204 104" ${cart}/>` +
            `<text x="128" y="136" ${mutedLbl}>C2</text>`;
          if (sk === "odont-1") {
            body += fxJagged(134, 40, 154, 48, 1.8) + badge(220, 48, "Tipo I · Punta (alar)", "ok");
          } else if (sk === "odont-2") {
            body += fxJagged(126, 94, 162, 96, 2.6) +
              badge(216, 48, "Tipo II · Base (zona avasc.)", "danger") +
              callout(146, 95, 228, 98, "Alta seudoartrosis (~60%)", "danger");
          } else {
            body += fxJagged(112, 104, 166, 134, 2.8) + badge(218, 48, "Tipo III · Cuerpo esponjoso C2", "warn");
          }
        } else if (sk.startsWith("tile-")) {
          // Pelvis AP compacta a la izquierda (x=46..210) -> derecha libre x>=222
          const rShift = sk === "tile-c" ? " translate(8,-14)" : sk === "tile-b1" ? " translate(8,0) rotate(5 168 92)" : sk === "tile-b2" ? " translate(-6,0) rotate(-5 168 92)" : "";
          body = projBadge("AP anillo pélvico") +
            `<path d="M110 42 L152 42 L142 110 L120 110 Z" ${cortThin}/>` +
            `<path d="M108 46 C78 28 48 42 52 82 L68 116 C54 130 64 156 88 160 L124 158 L124 144 L94 144 L88 122 C102 108 108 82 108 46 Z" ${cort}/>` +
            `<path d="M106 50 L106 88" ${lig}/>` +
            `<g transform="${rShift}">` +
            `<path d="M154 46 C184 28 214 42 210 82 L194 116 C208 130 198 156 174 160 L138 158 L138 144 L168 144 L174 122 C160 108 154 82 154 46 Z" ${cort}/>` +
            `<path d="M156 50 L156 88" ${(sk === "tile-b1" || sk === "tile-c") ? ligTorn : lig}/>` +
            `</g>` +
            `<line x1="131" y1="142" x2="131" y2="160" ${cart}/>`;
          if (sk === "tile-a") {
            body += fxJagged(198, 56, 210, 78, 2.2) + badge(222, 62, "Tile A · Anillo estable", "ok");
          } else if (sk === "tile-b1") {
            body += `<rect x="125" y="140" width="16" height="22" rx="3" ${fxFill}/>` +
              `<path d="M134 152 L160 152" ${vec}/>` +
              badge(222, 60, "B1 · Libro abierto", "warn") +
              callout(134, 152, 222, 148, "Sínfisis >2.5 cm", "danger");
          } else if (sk === "tile-b2") {
            body += fxJagged(144, 140, 150, 162, 2.4) + fxJagged(154, 52, 154, 82, 2.4) +
              `<path d="M210 94 L186 98" ${vec}/>` +
              badge(222, 62, "B2 · Compresión lat.", "warn");
          } else {
            body += fxJagged(152, 44, 158, 90, 2.8) + fxJagged(129, 138, 139, 164, 2.6) +
              `<path d="M196 78 L196 46" ${vec}/>` +
              badge(222, 62, "Tile C · Ascenso vert.", "danger");
          }
        } else if (sk.startsWith("sanders-")) {
          // Calcáneo corte coronal posterior TAC (astrágalo, carilla posterior, sustentáculo medial)
          body = projBadge("TAC coronal calcáneo") +
            // Astrágalo sobre calcáneo
            `<path d="M108 32 L188 32 L192 78 C178 90 120 90 104 78 Z" ${cortThin}/>` +
            `<path d="M108 78 Q148 88 188 78" ${cart}/>` +
            // Calcáneo cuerpo + sustentaculum tali (medial izq) + pared lateral (der)
            `<path d="M88 92 L120 92 L122 84 L188 90 L194 118 L184 182 C164 192 128 192 114 182 L106 122 L88 112 Z" ${cort}/>` +
            `<path d="M126 86 Q156 92 186 90" ${cart}/>` +
            `<text x="64" y="128" ${mutedLbl}>Sustentác.</text>`;
          if (sk === "sanders-1") {
            body += fxJagged(148, 88, 148, 134, 1.8) + badge(212, 66, "I · Sin despl. <2 mm (1 frag.)", "ok");
          } else if (sk === "sanders-2") {
            body += fxJagged(152, 86, 178, 144, 2.6) +
              `<path d="M170 92 L170 112" ${vec}/>` +
              badge(212, 66, "II · 2 fragmentos (1 línea)", "warn");
          } else if (sk === "sanders-3") {
            body += fxJagged(138, 86, 152, 146, 2.4) + fxJagged(170, 88, 182, 144, 2.4) +
              `<rect x="148" y="92" width="22" height="26" rx="3" ${fxFill}/>` +
              badge(210, 66, "III · 3 fragmentos (depresión)", "danger");
          } else {
            body += `<polygon points="122,86 190,88 186,136 120,136" ${fxFill}/>` +
              fxJagged(134, 86, 144, 136, 2.2) + fxJagged(156, 86, 158, 138, 2.2) + fxJagged(178, 88, 174, 136, 2.2) +
              badge(208, 66, "IV · >=4 fragm. conminuta", "danger");
          }
        } else if (sk.startsWith("hawkins-")) {
          // Astrágalo lateral + tibia distal + escafoides + calcáneo + red vascular retrógrada
          const subDis = sk === "hawkins-2" || sk === "hawkins-3" || sk === "hawkins-4";
          const tibDis = sk === "hawkins-3" || sk === "hawkins-4";
          const navDis = sk === "hawkins-4";
          const bodyShift = tibDis ? " translate(24,-10) rotate(22 108 112)" : subDis ? " translate(10,-4)" : "";
          body = projBadge("Lat. cuello astrágalo") +
            // Tibia distal arriba
            `<path d="M84 18 L138 18 L138 78 L84 78 Z" ${cortThin}/>` +
            `<path d="M86 78 Q111 84 136 78" ${cart}/>` +
            // Calcáneo abajo
            `<path d="M52 146 L184 138 L184 184 L52 184 Z" ${cortThin}/>` +
            // Escafoides distal (der)
            `<g transform="${navDis ? "translate(14,12) rotate(14 196 108)" : ""}">` +
            `<path d="M188 86 L216 86 L216 132 L188 132 Z" ${cortThin}/>` +
            `<path d="M188 88 L188 130" ${cart}/>` +
            `</g>` +
            // Cuerpo astrágalo (proximal izq) + cuello/cabeza (distal der)
            `<g transform="${bodyShift}">` +
            `<path d="M78 96 C88 82 128 82 136 96 L132 138 L78 138 Z" ${cort}/>` +
            `<path d="M84 90 Q110 82 134 92" ${cart}/>` +
            `</g>` +
            `<path d="M136 96 L184 92 C192 104 190 124 178 132 L134 134 Z" ${cort}/>` +
            // Trazo cuello astrágalo
            fxJagged(134, 92, 134, 136, 2.8) +
            `<path d="M148 132 L112 114" ${sk === "hawkins-1" ? ligOk : ligTorn}/>`;
          if (sk === "hawkins-1") {
            body += badge(220, 56, "I · No desplazada (~10% NAV)", "ok");
          } else if (sk === "hawkins-2") {
            body += `<path d="M114 142 L134 128" ${vec}/>` +
              badge(220, 56, "II · + Lux. subastrag. (~40%)", "warn");
          } else if (sk === "hawkins-3") {
            body += `<path d="M108 112 L134 94" ${vec}/>` +
              badge(216, 54, "III · + Tibioastrag. (~90% NAV)", "danger");
          } else {
            body += `<path d="M108 112 L134 94 M180 112 L202 122" ${vec}/>` +
              badge(214, 54, "IV · + Astragaloescafoidea", "danger");
          }
        } else if (sk.startsWith("lisfranc-")) {
          // Mediopié AP (cuneiformes C1,C2,C3 + cuboides + bases M1..M5 + ligamento de Lisfranc C1->M2)
          const shM1 = (sk === "lisfranc-a" || sk === "lisfranc-b1" || sk === "lisfranc-c") ? (sk === "lisfranc-a" ? 16 : -12) : 0;
          const shLat = (sk === "lisfranc-a" || sk === "lisfranc-b2" || sk === "lisfranc-c") ? 18 : 0;
          body = projBadge("Dorso-plantar Lisfranc") +
            // Tarso fila distal (C1, C2, C3, Cub)
            `<rect x="74" y="132" width="38" height="44" rx="5" ${cortThin}/>` +
            `<rect x="116" y="138" width="28" height="38" rx="5" ${cortThin}/>` +
            `<rect x="148" y="132" width="28" height="44" rx="5" ${cortThin}/>` +
            `<rect x="180" y="130" width="44" height="46" rx="5" ${cortThin}/>` +
            `<text x="86" y="160" ${mutedLbl}>C1</text><text x="124" y="160" ${mutedLbl}>C2</text><text x="192" y="160" ${mutedLbl}>Cub</text>` +
            // M1
            `<g transform="translate(${shM1},-6)"><rect x="74" y="48" width="36" height="72" rx="6" ${cort}/><path d="M76 118 L108 118" ${cart}/><text x="84" y="88" ${mutedLbl}>M1</text></g>` +
            // M2-M5
            `<g transform="translate(${shLat},-4)">` +
            `<rect x="116" y="38" width="26" height="92" rx="5" ${cort}/><path d="M118 128 L140 128" ${cart}/><text x="122" y="84" ${mutedLbl}>M2</text>` +
            `<rect x="146" y="42" width="24" height="82" rx="5" ${cort}/><text x="150" y="86" ${mutedLbl}>M3</text>` +
            `<rect x="174" y="48" width="22" height="76" rx="5" ${cort}/><text x="178" y="88" ${mutedLbl}>M4</text>` +
            `<rect x="200" y="54" width="22" height="72" rx="5" ${cort}/><text x="204" y="90" ${mutedLbl}>M5</text>` +
            `</g>` +
            // Ligamento de Lisfranc C1 -> base M2 roto
            `<path d="M108 140 L124 126" ${ligTorn}/>` +
            `<text x="64" y="200" fill="var(--danger-ink)" font-size="10" font-weight="700" font-family="system-ui,sans-serif">Lig. Lisfranc (C1–M2) lesionado</text>`;
          if (sk === "lisfranc-a") {
            body += `<path d="M84 44 L112 44 M156 36 L184 36" ${vec}/>` + badge(236, 62, "A · Incongruencia total", "danger");
          } else if (sk === "lisfranc-b1") {
            body += `<path d="M84 44 L56 44" ${vec}/>` + badge(236, 62, "B1 · Parcial medial (M1)", "warn");
          } else if (sk === "lisfranc-b2") {
            body += `<path d="M150 34 L178 34" ${vec}/>` + badge(236, 62, "B2 · Parcial lat. (M2–M5)", "danger");
          } else {
            body += `<path d="M84 44 L56 44 M150 34 L178 34" ${vec}/>` + badge(236, 62, "C · Divergente", "danger");
          }
        } else if (sk.startsWith("gustilo-") || sk.startsWith("tscherne-")) {
          // Partes blandas + dermis + compartimento muscular + diáfisis ósea + eje arterial profundo
          const isG = sk.startsWith("gustilo-");
          body = projBadge(isG ? "Expuesta (partes blandas)" : "Cerrada (tejido blando)") +
            // Contorno piel y fascia muscular
            `<rect x="44" y="42" width="272" height="136" rx="34" fill="var(--tint-1)" stroke="var(--muted)" stroke-width="2" stroke-dasharray="${isG ? "7 4" : "none"}"/>` +
            `<rect x="58" y="54" width="244" height="112" rx="26" fill="var(--tint-2)" stroke="var(--line-2)" stroke-width="1"/>` +
            // Hueso fragmento izquierdo y derecho con canal medular
            `<path d="M72 88 L170 88 L176 132 L72 132 Z" ${cort}/>` +
            `<path d="M78 100 L166 100 L168 120 L78 120 Z" ${med}/>` +
            `<path d="M188 88 L288 88 L288 132 L182 132 Z" ${cort}/>` +
            `<path d="M190 100 L282 100 L282 120 L190 120 Z" ${med}/>` +
            fxJagged(172, 86, 184, 134, 3) +
            // Eje arterial profundo
            `<path d="M58 150 L298 150" ${sk === "gustilo-3c" ? ligTorn : `fill="none" stroke="var(--danger-ink)" stroke-width="2.4" opacity="0.55"`}/>` +
            `<text x="64" y="144" ${mutedLbl}>Eje arterial</text>`;

          if (sk === "gustilo-1") {
            body += `<line x1="170" y1="42" x2="188" y2="42" stroke="var(--danger-ink)" stroke-width="5" stroke-linecap="round"/>` +
              badge(110, 12, "Herida <1 cm · Baja energía", "ok");
          } else if (sk === "gustilo-2") {
            body += `<line x1="142" y1="42" x2="218" y2="42" stroke="var(--danger-ink)" stroke-width="5.5" stroke-linecap="round"/>` +
              badge(104, 12, "Herida 1–10 cm · Daño mod.", "warn");
          } else if (sk === "gustilo-3a") {
            body += `<rect x="108" y="36" width="144" height="13" rx="5" ${fxFill}/>` +
              badge(96, 12, "IIIA · >10 cm con cobertura ósea", "danger");
          } else if (sk === "gustilo-3b") {
            body += `<rect x="102" y="34" width="156" height="58" rx="8" ${fxFill}/>` +
              callout(180, 88, 250, 22, "Pérdida periostio (colgajo)", "danger");
          } else if (sk === "gustilo-3c") {
            body += `<rect x="116" y="36" width="128" height="16" rx="5" ${fxFill}/>` +
              `<path d="M174 140 L186 160 M186 140 L174 160" ${fx}/>` +
              `<path d="M196 150 L238 150" ${vec}/>` +
              callout(180, 150, 240, 22, "IIIC · Lesión arterial crítica", "danger");
          } else if (sk === "tscherne-0") {
            body += badge(126, 14, "C0 · Piel e hipodermis intactas", "ok");
          } else if (sk === "tscherne-1") {
            body += `<ellipse cx="178" cy="54" rx="34" ry="9" fill="var(--gold-soft)" stroke="var(--gold)" stroke-width="1.8"/>` +
              badge(118, 12, "C1 · Abrasión / contusión leve", "warn");
          } else if (sk === "tscherne-2") {
            body += `<ellipse cx="178" cy="56" rx="64" ry="16" ${fxFill}/>` +
              badge(104, 12, "C2 · Flictenas + hematoma tenso", "danger");
          } else {
            body += `<rect x="78" y="54" width="204" height="106" rx="18" ${fxFill}/>` +
              `<path d="M180 62 L180 42 M180 154 L180 174" ${vec}/>` +
              badge(96, 12, "C3 · Aplastamiento / Compartimental", "danger");
          }
        } else {
          // AO/OTA diáfisis tubular cortical + canal medular
          body = projBadge("Principio AO/OTA diáfisis") +
            `<path d="M126 22 L194 22 L194 94 L126 94 Z" ${cort}/>` +
            `<path d="M140 24 L180 24 L180 92 L140 92 Z" ${med}/>` +
            `<path d="M126 112 L194 112 L194 196 L126 196 Z" ${cort}/>` +
            `<path d="M140 114 L180 114 L180 194 L140 194 Z" ${med}/>` +
            `<text x="148" y="64" ${mutedLbl}>Prox.</text><text x="148" y="164" ${mutedLbl}>Dist.</text>`;
          if (sk === "ao-a") {
            body += fxJagged(122, 92, 198, 114, 2.8) +
              badge(216, 86, "Tipo A · Trazo simple (2 fragm.)", "ok");
          } else if (sk === "ao-b") {
            body += `<polygon points="126,94 172,103 126,114" ${fxFill}/>` +
              fxJagged(124, 92, 196, 102, 2.4) + fxJagged(124, 116, 196, 104, 2.4) +
              badge(212, 86, "Tipo B · Cuña / ala mariposa", "warn");
          } else {
            body += `<polygon points="126,90 194,90 194,120 126,120" ${fxFill}/>` +
              fxJagged(124, 92, 196, 118, 2.6) + fxJagged(196, 92, 124, 118, 2.6) +
              badge(208, 86, "Tipo C · Segmentaria / conminuta", "danger");
          }
        }

        const aria = escapeHtml((cls ? cls.name : "") + " " + (sub ? sub.code : ""));
        return `<svg viewBox="0 0 360 220" xmlns="http://www.w3.org/2000/svg" class="clf-svg" role="img" aria-label="${aria}">${defs}${body}</svg>`;
      }"""


def main():
    html = HTML_PATH.read_text(encoding="utf-8")

    # 1. Version strings v68 -> v69 & selftest count 86 -> 87
    html = rep(html, 'TyO Assist v68 · Tema "Base44"', 'TyO Assist v69 · Tema "Base44"', "top css comment")
    html = rep(html, '<span id="foot-version">v68 Intuitiva</span>', '<span id="foot-version">v69 Intuitiva</span>', "footer version")
    html = rep(html, '<h3 id="cfg-title">Ajustes <span class="ver-chip">v68</span></h3>', '<h3 id="cfg-title">Ajustes <span class="ver-chip">v69</span></h3>', "settings chip")
    html = rep(html, '<h4>Autodiagnóstico determinístico (86 pruebas)</h4>', '<h4>Autodiagnóstico determinístico (87 pruebas)</h4>', "selftest heading")
    html = rep(html, '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (86)</button>', '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (87)</button>', "selftest button")
    html = rep(html, 'CONFIGURACIÓN CENTRAL (v68 · Interfaz Base44)', 'CONFIGURACIÓN CENTRAL (v69 · Interfaz Base44)', "config comment")
    html = rep(html, '      version: "68",\n      versionLabel: "v68 Intuitiva",', '      version: "69",\n      versionLabel: "v69 Intuitiva",', "TYO_CONFIG")

    # 2. CSS upgrade
    html = rep(html, OLD_CLF_CSS, NEW_CLF_CSS, "clf CSS")

    # 3. HTML SVG box + 4th legend + modal zoom
    html = rep(html, OLD_SVG_BOX_HTML, NEW_SVG_BOX_HTML, "clf svg-box HTML")
    old_glossary = """  <div class="modal-backdrop" id="modal-glossary">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="glossary-title">
      <div class="modal-grab" aria-hidden="true"></div>
      <div class="modal-head">
        <h3 id="glossary-title">Glosario de jerga TyO (NOM-004 5.11)</h3>
        <button type="button" class="icon-round" id="btn-close-glossary" aria-label="Cerrar glosario"><svg class="ic"><use href="#i-x"/></svg></button>
      </div>
      <p class="modal-intro">Las abreviaturas del dictado o de los campos de texto se expanden de forma determinística (sin alterar los bloques auditados de Recetas ni Calculadoras) y se le indican al modelo de IA.</p>
      <div class="glossary-grid" id="glossary-list"></div>
    </div>
  </div>"""
    html = rep(html, old_glossary, ZOOM_MODAL_HTML, "modal-clf-zoom HTML")

    # 4. Self-test 85 update + Test 87 addition
    old_t85 = """        // 85. v68: esquemas SVG offline para todos los subtipos (sin URLs externas ni scripts)
        let ok85 = false, det85 = "";
        try {
          let totalSub85 = 0, validSub85 = 0;
          FRACTURE_CLASSIFICATIONS.forEach((c) => c.subtypes.forEach((s) => {
            totalSub85++;
            const svg = clfRenderSvg(c, s);
            if (/^<svg[^>]+viewBox="0 0 300 164"/.test(svg) && /<\\/svg>$/.test(svg) && !/<script|onerror=|href\\s*=|src\\s*=|https?:\\/\\/(?!www\\.w3\\.org\\/2000\\/svg)/i.test(svg)) validSub85++;
          }));
          ok85 = totalSub85 >= 80 && validSub85 === totalSub85;
          det85 = validSub85 + "/" + totalSub85 + " esquemas SVG válidos offline";
        } catch (e) { det85 = "Error: " + e.message; }
        addTest("85. v68: esquemas SVG offline para todos los subtipos (sin URLs externas ni scripts)", ok85, det85);"""

    new_t85 = """        // 85. v69: esquemas anatómicos SVG 360x220 offline para todos los subtipos (sin URLs externas ni scripts)
        let ok85 = false, det85 = "";
        try {
          let totalSub85 = 0, validSub85 = 0;
          FRACTURE_CLASSIFICATIONS.forEach((c) => c.subtypes.forEach((s) => {
            totalSub85++;
            const svg = clfRenderSvg(c, s, "t");
            if (/^<svg[^>]+viewBox="0 0 360 220"/.test(svg) && /t-clf-bone/.test(svg) && /<\\/svg>$/.test(svg) && !/<script|onerror=|href\\s*=|src\\s*=|https?:\\/\\/(?!www\\.w3\\.org\\/2000\\/svg)/i.test(svg)) validSub85++;
          }));
          ok85 = totalSub85 >= 80 && validSub85 === totalSub85;
          det85 = validSub85 + "/" + totalSub85 + " esquemas anatómicos 360x220 válidos offline";
        } catch (e) { det85 = "Error: " + e.message; }
        addTest("85. v69: esquemas anatómicos SVG (360x220) para los 95 subtipos (100% offline)", ok85, det85);"""

    html = rep(html, old_t85, new_t85, "self-test 85")

    old_t86_end = """        addTest("86. v68: nota clínica limpia (pdfSafeText) y montaje DOM de Clasificación de fracturas", ok86, det86);"""
    new_t86_t87 = """        addTest("86. v68: nota clínica limpia (pdfSafeText) y montaje DOM de Clasificación de fracturas", ok86, det86);

        // 87. v69: modal interactivo de ampliación anatómica (#modal-clf-zoom) sin colisión de IDs SVG
        let ok87 = false, det87 = "";
        try {
          const prevId87 = clfState.id, prevSub87 = clfState.subIdx;
          const btnZ = $("btn-clf-zoom"), modZ = $("modal-clf-zoom"), btnCZ = $("btn-close-clf-zoom");
          if (btnZ && modZ && btnCZ) {
            btnZ.click();
            const opened87 = modZ.classList.contains("open");
            const zSvg = document.querySelector("#clf-zoom-svg-wrap svg");
            const hasZDefs = !!zSvg && /z-clf-bone/.test(zSvg.outerHTML) && !/m-clf-bone/.test(zSvg.outerHTML);
            const subBtns87 = document.querySelectorAll("#clf-zoom-subtypes button[data-subidx]");
            if (subBtns87.length > 1) subBtns87[1].click();
            const switched87 = clfState.subIdx === (subBtns87.length > 1 ? 1 : 0);
            btnCZ.click();
            const closed87 = !modZ.classList.contains("open");
            clfSelect(prevId87, prevSub87);
            ok87 = opened87 && !!zSvg && hasZDefs && switched87 && closed87;
            det87 = "abre " + opened87 + " · IDs SVG aislados " + hasZDefs + " · cambio subtipo " + switched87 + " · cierra " + closed87;
          } else {
            det87 = "Faltan controles de zoom";
          }
        } catch (e) { det87 = "Error: " + e.message; }
        addTest("87. v69: modal interactivo de ampliación anatómica y comparación de subtipos", ok87, det87);"""

    html = rep(html, old_t86_end, new_t86_t87, "self-test 87")

    # 5. Replace clfRenderSvg entirely
    s_idx = html.index("      // Esquemas SVG 100% offline con variables de tema Base44 (oscuro + claro)")
    e_marker = "\n\n      const clfState = { region: \"all\", query: \"\", id: \"garden\", subIdx: 0, lat: \"\" };"
    e_idx = html.index(e_marker, s_idx)
    html = html[:s_idx] + NEW_RENDER_SVG_JS + html[e_idx:]

    # 6. Wire clfRenderZoom inside clfRender() and initClasifV68()
    old_clf_render_svg = '        if ($("clf-svg-wrap")) $("clf-svg-wrap").innerHTML = clfRenderSvg(cls, sub);'
    new_clf_render_svg = """        if ($("clf-svg-wrap")) $("clf-svg-wrap").innerHTML = clfRenderSvg(cls, sub, "m");
        if ($("clf-svg-cap")) $("clf-svg-cap").textContent = cls.bone + " · " + sub.code;
        clfSyncZoomModal(cls, sub);"""
    html = rep(html, old_clf_render_svg, new_clf_render_svg, "clfRender svg wrap")

    old_clf_select_fn = """      function clfSelect(clsId, subIdx) {"""
    new_clf_select_fn = """      function clfSyncZoomModal(cls, sub) {
        const mz = $("modal-clf-zoom");
        if (!mz || !cls || !sub) return;
        if ($("clf-zoom-title")) $("clf-zoom-title").textContent = cls.name;
        if ($("clf-zoom-ao")) $("clf-zoom-ao").textContent = sub.ao;
        if ($("clf-zoom-sub-lbl")) $("clf-zoom-sub-lbl").textContent = sub.label;
        if ($("clf-zoom-crit")) $("clf-zoom-crit").textContent = sub.criteria;
        if ($("clf-zoom-svg-wrap")) $("clf-zoom-svg-wrap").innerHTML = clfRenderSvg(cls, sub, "z");
        if ($("clf-zoom-subtypes")) {
          $("clf-zoom-subtypes").innerHTML = cls.subtypes.map((s, idx) =>
            '<button type="button" class="clf-st-btn' + (idx === clfState.subIdx ? " active" : "") + '" data-subidx="' + idx + '">' + escapeHtml(s.code) + '</button>'
          ).join("");
        }
      }

      function clfSelect(clsId, subIdx) {"""
    html = rep(html, old_clf_select_fn, new_clf_select_fn, "clfSyncZoomModal helper")

    old_init_end = """            } else if (rtype === "urg") {
              switchTab("tab-urg");
              switchCalcPanel(rtarget);
            }
          });
        }
        clfRender();
      }"""

    new_init_end = """            } else if (rtype === "urg") {
              switchTab("tab-urg");
              switchCalcPanel(rtarget);
            }
          });
        }
        if ($("btn-clf-zoom") && $("modal-clf-zoom")) {
          $("btn-clf-zoom").addEventListener("click", () => {
            const cls = clfGetById(clfState.id);
            const sub = cls.subtypes[Math.max(0, Math.min(cls.subtypes.length - 1, clfState.subIdx))];
            clfSyncZoomModal(cls, sub);
            $("modal-clf-zoom").classList.add("open");
          });
        }
        if ($("btn-close-clf-zoom") && $("modal-clf-zoom")) {
          $("btn-close-clf-zoom").addEventListener("click", () => $("modal-clf-zoom").classList.remove("open"));
          $("modal-clf-zoom").addEventListener("click", (e) => {
            if (e.target === $("modal-clf-zoom")) $("modal-clf-zoom").classList.remove("open");
          });
        }
        if ($("clf-zoom-subtypes")) {
          $("clf-zoom-subtypes").addEventListener("click", (e) => {
            const b = e.target.closest("button[data-subidx]");
            if (!b) return;
            clfState.subIdx = parseInt(b.dataset.subidx, 10) || 0;
            clfRender();
          });
        }
        clfRender();
      }"""
    html = rep(html, old_init_end, new_init_end, "initClasifV68 zoom listeners")

    HTML_PATH.write_text(html, encoding="utf-8")

    # 7. Bump sw.js in tyoassist
    sw = SW_PATH.read_text(encoding="utf-8")
    sw = rep(sw, 'const CACHE_NAME = "tyo-assist-v68";', 'const CACHE_NAME = "tyo-assist-v69";', "tyoassist sw.js")
    SW_PATH.write_text(sw, encoding="utf-8")

    print("OK: TyO Assist actualizado a v69 (87 pruebas)")


if __name__ == "__main__":
    main()
