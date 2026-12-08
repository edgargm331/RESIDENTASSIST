# Parche reproducible MG Assist v1.8: módulo Prevención del adulto
# (Tamizajes NOM-041/NOM-014/Colon/Próstata/Pulmón, Vacunación adulto y adulto mayor CENSIA/ACIP, Planificación familiar OMS MEC / NOM-005).
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "apps", "mg", "index.html")


def rep(src, old, new, expected=1):
    n = src.count(old)
    assert n == expected, f"Se esperaba {expected} coincidencia(s) y hubo {n}: {old[:90]!r}"
    return src.replace(old, new)


with io.open(PATH, encoding="utf-8", newline="") as f:
    raw = f.read()

nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")

# 1. Subir versión visible y APP_META v1.7 -> v1.8
s = rep(s, 'MG Assist v1.7 · Tema "Base44"', 'MG Assist v1.8 · Tema "Base44"', 1)
s = rep(s, '<h1>MG Assist <span class="spec-pill">MG · v1.7</span></h1>', '<h1>MG Assist <span class="spec-pill">MG · v1.8</span></h1>', 1)
s = rep(s, '<strong>MG Assist v1.7</strong>', '<strong>MG Assist v1.8</strong>', 1)
s = rep(s, 'version: "1.7"', 'version: "1.8"', 1)

# 2. Agregar bloque #prev-subnav debajo de #sm-subnav (preservando #cron-subnav en 3 y #sm-subnav en 5)
PREV_SUBNAV = r"""          <button type="button" class="tile" data-calc="ftnd" data-mod="calc-ftnd">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-alert"/></svg></span><span class="tile-val" id="tile-ftnd-val">--</span></div>
            <span class="tile-title">Fagerström + 5A</span><span class="tile-sub">Dependencia a nicotina</span>
          </button>
        </div>

        <div class="section-hdr no-print" style="margin-top:20px">
          <h2>Prevención del adulto (3)</h2>
        </div>
        <div class="tile-grid no-print" id="prev-subnav">
          <button type="button" class="tile" data-calc="tamizaje" data-mod="calc-tamizaje">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-shield"/></svg></span><span class="tile-val" id="tile-tamizaje-val">--</span></div>
            <span class="tile-title">Tamizajes</span><span class="tile-sub">Mama · CaCu · Colon · Próstata</span>
          </button>
          <button type="button" class="tile" data-calc="vacunas" data-mod="calc-vacunas">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-activity"/></svg></span><span class="tile-val" id="tile-vacunas-val">--</span></div>
            <span class="tile-title">Vacunación adulto</span><span class="tile-sub">CENSIA · embarazo · ≥ 60 años</span>
          </button>
          <button type="button" class="tile" data-calc="planfam" data-mod="calc-planfam">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-heart"/></svg></span><span class="tile-val" id="tile-planfam-val">--</span></div>
            <span class="tile-title">Planificación familiar</span><span class="tile-sub">Criterios OMS MEC · NOM-005</span>
          </button>
        </div>"""

s = rep(
    s,
    r"""          <button type="button" class="tile" data-calc="ftnd" data-mod="calc-ftnd">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-alert"/></svg></span><span class="tile-val" id="tile-ftnd-val">--</span></div>
            <span class="tile-title">Fagerström + 5A</span><span class="tile-sub">Dependencia a nicotina</span>
          </button>
        </div>""",
    PREV_SUBNAV,
    1,
)

# 3. Insertar los 3 paneles .calc-panel justo después de #calc-ftnd
PREV_PANELS = r"""            <div class="ref-text">Heatherton TF, Br J Addict 1991;86:1119-1127 · GPC CENETEC prevención, diagnóstico y tratamiento del consumo de tabaco (clave y año POR PRECISAR).</div>
          </div>
        </div>

        <!-- 17. PREVENCIÓN · TAMIZAJES ONCOLÓGICOS DEL ADULTO (v1.8) -->
        <div id="calc-tamizaje" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-shield"/></svg>Tamizajes oncológicos por edad y sexo</h3><span class="badge" id="tamizaje-badge">--</span></div>
            <div class="inset">
              <div class="grid-2">
                <label class="field">Edad (años)<input type="number" class="prev-in" id="tam-edad" inputmode="numeric" min="18" max="110" placeholder="45" /></label>
                <label class="field">Sexo biológico<span class="select-wrap"><select class="prev-in" id="tam-sexo"><option value="">Elegir...</option><option value="F">Femenino</option><option value="M">Masculino</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
              </div>
              <label class="field" style="margin-top:10px">Índice tabáquico (paquetes-año si fuma o dejó hace &lt; 15 años)<input type="number" class="prev-in" id="tam-pq" inputmode="decimal" min="0" max="200" step="1" placeholder="0" /></label>
              <div class="mini-label" style="margin-top:10px">Antecedente heredofamiliar de 1.er grado</div>
              <div class="checks">
                <label class="check-pill"><input type="checkbox" class="prev-in" id="tam-fam-mama" /> Cáncer de mama</label>
                <label class="check-pill"><input type="checkbox" class="prev-in" id="tam-fam-colon" /> Cáncer colorrectal</label>
                <label class="check-pill"><input type="checkbox" class="prev-in" id="tam-fam-prost" /> Cáncer de próstata</label>
              </div>
            </div>
            <div id="tamizaje-res"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-tamizaje-note"><svg class="ic"><use href="#i-clip"/></svg>Agregar a Nota clínica</button>
              <button type="button" class="btn btn-secondary btn-lg" id="btn-tamizaje-clear">Limpiar</button>
            </div>
            <div class="ref-text">NOM-041-SSA2-2011 (mama) · NOM-014-SSA2-1994 (cervicouterino; actualización GPC POR PRECISAR) · USPSTF 2021/2024 (mama, colon, pulmón) · NOM-048-SSA2-2017 / AUA 2023 (próstata).</div>
          </div>
        </div>

        <!-- 18. PREVENCIÓN · VACUNACIÓN DEL ADULTO Y ADULTO MAYOR (v1.8) -->
        <div id="calc-vacunas" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-activity"/></svg>Vacunación del adulto y adulto mayor</h3><span class="badge" id="vacunas-badge">--</span></div>
            <div class="inset">
              <div class="grid-2">
                <label class="field">Edad (años)<input type="number" class="prev-in" id="vac-edad" inputmode="numeric" min="18" max="110" placeholder="65" /></label>
                <label class="field">Sexo biológico<span class="select-wrap"><select class="prev-in" id="vac-sexo"><option value="">Elegir...</option><option value="F">Femenino</option><option value="M">Masculino</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
              </div>
              <div class="mini-label" style="margin-top:10px">Condiciones prioritarias</div>
              <div class="checks">
                <label class="check-pill danger-pill"><input type="checkbox" class="prev-in" id="vac-emb" /> Embarazo</label>
                <label class="check-pill danger-pill"><input type="checkbox" class="prev-in" id="vac-inmuno" /> Inmunocompromiso grave</label>
                <label class="check-pill"><input type="checkbox" class="prev-in" id="vac-cronico" /> Enfermedad crónica (DM / cardiopatía / EPOC / ERC)</label>
                <label class="check-pill"><input type="checkbox" class="prev-in" id="vac-salud" /> Personal de salud</label>
              </div>
            </div>
            <div id="vacunas-res"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-vacunas-note"><svg class="ic"><use href="#i-clip"/></svg>Agregar a Nota clínica</button>
              <button type="button" class="btn btn-secondary btn-lg" id="btn-vacunas-clear">Limpiar</button>
            </div>
            <div class="ref-text">Lineamientos CENSIA México · ACIP Adult Immunization Schedule 2024/2025 · Disponibilidad sectorial de RZV, PCV20/21 y VSR: POR PRECISAR.</div>
          </div>
        </div>

        <!-- 19. PREVENCIÓN · PLANIFICACIÓN FAMILIAR OMS MEC / NOM-005 (v1.8) -->
        <div id="calc-planfam" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-heart"/></svg>Planificación familiar · Criterios OMS MEC</h3><span class="badge" id="planfam-badge">--</span></div>
            <div class="inset">
              <div class="mini-label">Marque condiciones médicas presentes (OMS MEC · NOM-005-SSA2-1993)</div>
              <div class="checks">
                <label class="check-pill danger-pill"><input type="checkbox" class="prev-in" id="pf-emb" /> Embarazo confirmado o sospechado</label>
                <label class="check-pill"><input type="checkbox" class="prev-in" id="pf-lac-6s" /> Posparto en lactancia &lt; 6 semanas</label>
                <label class="check-pill"><input type="checkbox" class="prev-in" id="pf-lac-6m" /> Lactancia 6 semanas a &lt; 6 meses</label>
                <label class="check-pill danger-pill"><input type="checkbox" class="prev-in" id="pf-tab-35" /> Tabaquismo ≥ 15 cig/día y edad ≥ 35 años</label>
                <label class="check-pill danger-pill"><input type="checkbox" class="prev-in" id="pf-hta-160" /> HTA ≥ 160/100 mmHg o enfermedad vascular</label>
                <label class="check-pill danger-pill"><input type="checkbox" class="prev-in" id="pf-migrana-aura" /> Migraña con aura (cualquier edad)</label>
                <label class="check-pill danger-pill"><input type="checkbox" class="prev-in" id="pf-etv" /> TVP / TEP aguda o antecedente</label>
                <label class="check-pill danger-pill"><input type="checkbox" class="prev-in" id="pf-ca-mama" /> Cáncer de mama actual o antecedente</label>
                <label class="check-pill danger-pill"><input type="checkbox" class="prev-in" id="pf-hepato" /> Hepatopatía grave / tumor hepático</label>
                <label class="check-pill danger-pill"><input type="checkbox" class="prev-in" id="pf-epi" /> EPI o cervicitis purulenta activa</label>
              </div>
            </div>
            <div id="planfam-res"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-planfam-note"><svg class="ic"><use href="#i-clip"/></svg>Agregar a Nota clínica</button>
              <button type="button" class="btn btn-secondary btn-lg" id="btn-planfam-clear">Limpiar</button>
            </div>
            <div class="ref-text">OMS Medical Eligibility Criteria (MEC, 5.ª ed. 2015) · NOM-005-SSA2-1993 de planificación familiar. Presentaciones y abasto del Compendio Nacional: POR PRECISAR en Recetario.</div>
          </div>
        </div>
      </div>"""

s = rep(
    s,
    r"""            <div class="ref-text">Heatherton TF, Br J Addict 1991;86:1119-1127 · GPC CENETEC prevención, diagnóstico y tratamiento del consumo de tabaco (clave y año POR PRECISAR).</div>
          </div>
        </div>
      </div>""",
    PREV_PANELS,
    1,
)

# 4. Incluir #prev-subnav en listener de tiles
s = rep(
    s,
    'document.querySelectorAll("#calc-subnav button, #cron-subnav button, #sm-subnav button, #urg-subnav button").forEach((b) => b.addEventListener("click", () => switchCalcPanel(b.dataset.calc)));',
    'document.querySelectorAll("#calc-subnav button, #cron-subnav button, #sm-subnav button, #prev-subnav button, #urg-subnav button").forEach((b) => b.addEventListener("click", () => switchCalcPanel(b.dataset.calc)));',
    1,
)

# 5. Motor puro + render + handlers de Prevención del adulto justo después de #btn-ftnd-clear
PREV_JS = r"""      $("btn-ftnd-clear").addEventListener("click", () => { [1,2,3,4,5,6].forEach((i) => { $("ftnd-q" + i).value = ""; }); calcFtnd(); });

      /* =======================================================
         PREVENCIÓN DEL ADULTO (v1.8: TAMIZAJES, VACUNAS, OMS MEC)
      ======================================================= */
      function evalTamizajeAdulto(ctx) {
        const edad = Number(ctx && ctx.edad);
        const sexo = (ctx && ctx.sexo) || "";
        const pq = Number((ctx && ctx.tabaquismoPq) || 0);
        if (!Number.isFinite(edad) || edad < 18 || !sexo) {
          return { completo: false, items: [] };
        }
        const items = [];
        if (sexo === "F") {
          if (edad >= 40 && edad <= 69) {
            items.push({ tema: "Cáncer de mama", detalle: "Mastografía cada 2 años (40–69 años, NOM-041-SSA2-2011; USPSTF 2024 amplía hasta 74 años) + exploración clínica anual." });
          } else if (edad >= 70 && edad <= 74) {
            items.push({ tema: "Cáncer de mama", detalle: "NOM-041-SSA2-2011 cubre 40–69 años; USPSTF 2024 sugiere mastografía bienal hasta los 74 años según expectativa de vida." });
          } else if (edad >= 25) {
            items.push({ tema: "Cáncer de mama", detalle: "Exploración clínica mamaria anual desde los 25 años y autoexploración desde los 20 años (NOM-041-SSA2-2011)." });
          }
          if (ctx.famMama) {
            items.push({ tema: "Riesgo familiar mama", detalle: "Antecedente de 1.er grado: individualizar inicio temprano de imagen y valoración genética." });
          }
          if (edad >= 25 && edad <= 34) {
            items.push({ tema: "Cáncer cervicouterino", detalle: "Citología cervical (Papanicolaou) conforme a NOM-014-SSA2-1994 (anual × 2 normales → cada 3 años; actualización GPC POR PRECISAR)." });
          } else if (edad >= 35 && edad <= 64) {
            items.push({ tema: "Cáncer cervicouterino", detalle: "Tamizaje con prueba de VPH cada 5 años (o citología cada 3 años; NOM-014-SSA2-1994)." });
          } else if (edad >= 65) {
            items.push({ tema: "Cáncer cervicouterino", detalle: "≥ 65 años: suspender solo si cuenta con tamizaje previo adecuado negativo en los últimos 10 años." });
          }
        }
        if (edad >= 45 && edad <= 75) {
          items.push({ tema: "Cáncer colorrectal", detalle: "Tamizaje 45–75 años (USPSTF 2021; GPC CENETEC clave/año POR PRECISAR): sangre oculta inmunoquímica (FIT) anual o colonoscopia cada 10 años." });
        } else if (edad >= 76 && edad <= 85) {
          items.push({ tema: "Cáncer colorrectal", detalle: "76–85 años: decisión individualizada según tamizajes previos y expectativa de vida." });
        }
        if (ctx.famColon && edad < 45) {
          items.push({ tema: "Riesgo familiar colon", detalle: "Antecedente de 1.er grado: valorar colonoscopia desde los 40 años o 10 años antes del caso índice." });
        }
        if (sexo === "M") {
          if (edad >= 55 && edad <= 69) {
            items.push({ tema: "Cáncer de próstata", detalle: "Decisión compartida (55–69 años) antes de solicitar APE y tacto rectal (USPSTF 2018 / AUA 2023 / NOM-048-SSA2-2017)." });
          } else if (ctx.famProst && edad >= 45 && edad < 55) {
            items.push({ tema: "Riesgo familiar próstata", detalle: "Antecedente de 1.er grado: considerar discusión temprana de APE desde los 45–50 años." });
          } else if (edad >= 70) {
            items.push({ tema: "Cáncer de próstata", detalle: "≥ 70 años: no se recomienda tamizaje de rutina en población asintomática." });
          }
        }
        if (edad >= 50 && edad <= 80 && Number.isFinite(pq) && pq >= 20) {
          items.push({ tema: "Cáncer pulmonar", detalle: "Tabaquismo ≥ 20 paquetes-año (50–80 años): considerar TC de tórax dosis baja anual (USPSTF 2021; disponibilidad institucional POR PRECISAR)." });
        }
        return { completo: true, edad, sexo, items };
      }

      function evalVacunasAdulto(ctx) {
        const edad = Number(ctx && ctx.edad);
        const emb = !!(ctx && ctx.embarazo);
        const inmuno = !!(ctx && ctx.inmuno);
        const cronico = !!(ctx && ctx.cronico);
        const salud = !!(ctx && ctx.salud);
        if (!emb && (!Number.isFinite(edad) || edad < 18)) {
          return { completo: false, vacunas: [], contraindicadas: [] };
        }
        const vacunas = [];
        const contraindicadas = [];
        if (emb || inmuno) {
          contraindicadas.push("⛔ CONTRAINDICADAS vacunas vivas atenuadas (SRP, varicela, fiebre amarilla) por " + (emb ? "embarazo" : "inmunocompromiso grave") + ".");
        }
        vacunas.push("Influenza inactivada: anual" + (emb ? " (prioritaria en cualquier trimestre del embarazo)." : (edad >= 60 || cronico || salud ? " (grupo prioritario)." : ".")));
        if (emb) {
          vacunas.push("Tdpa: dosis en cada embarazo a partir de la semana 20 (idealmente 27–36 SDG, CENSIA / ACOG).");
        } else {
          vacunas.push("Td / Tdpa: verificar esquema completo y aplicar refuerzo cada 10 años.");
        }
        if ((Number.isFinite(edad) && edad >= 60) || cronico || inmuno) {
          vacunas.push("Neumococo: indicada en ≥ 60 años (CENSIA MX; ACIP 2024 desde 50 años) o adultos con comorbilidad crónica/inmunocompromiso (esquema conjugado PCV15/PCV20/PCV21 vs PPSV23 según abasto POR PRECISAR).");
        }
        if (!emb && !inmuno && Number.isFinite(edad) && edad <= 49) {
          vacunas.push("SRP (sarampión-rubéola-parotiditis): verificar 2 dosis o aplicar dosis si no cuenta con antecedente vacunal (no aplicar si hay embarazo).");
        }
        if (salud || cronico || inmuno) {
          vacunas.push("Hepatitis B: verificar esquema completo (personal de salud, diabetes, ERC o factores de riesgo).");
        }
        if ((Number.isFinite(edad) && edad >= 50) || inmuno) {
          vacunas.push("Herpes zóster recombinante (RZV): recomendada ≥ 50 años o inmunocompromiso ≥ 19 años (disponibilidad sector público POR PRECISAR).");
        }
        vacunas.push("COVID-19 / VSR: seguir lineamiento sectorial vigente (esquema y temporada POR PRECISAR).");
        return { completo: true, edad: Number.isFinite(edad) ? edad : null, vacunas, contraindicadas };
      }

      function evalPlanFam(ctx) {
        const c = ctx || {};
        if (c.emb) {
          return {
            globalBloqueo: true,
            nivel: "danger",
            etiqueta: "⛔ Embarazo (Cat. 4)",
            resumen: "⛔ Categoría 4 OMS MEC (Embarazo confirmado/sospechado): NO iniciar anticonceptivos hormonales ni DIU; descartar gestación y brindar control prenatal / métodos de barrera.",
            combinados: { cat: 4, txt: "⛔ Categoría 4 — Contraindicado en embarazo." },
            progestina: { cat: 4, txt: "⛔ Categoría 4 — Contraindicado en embarazo." },
            diuCu: { cat: 4, txt: "⛔ Categoría 4 — Contraindicado en embarazo." },
            barrera: { cat: 1, txt: "Categoría 1 — Condón para prevención de ITS." }
          };
        }
        const combMot = [];
        if (c.migranaAura) combMot.push("migraña con aura");
        if (c.tab35) combMot.push("tabaquismo ≥ 15/d y ≥ 35 años");
        if (c.hta160) combMot.push("HTA ≥ 160/100 o enf. vascular");
        if (c.etv) combMot.push("TVP/TEP");
        if (c.caMama) combMot.push("cáncer de mama");
        if (c.hepato) combMot.push("hepatopatía grave");
        if (c.lac6s) combMot.push("lactancia < 6 semanas");

        let combinados;
        if (combMot.length) {
          combinados = { cat: 4, txt: "⛔ Categoría 4 (Contraindicado) por: " + combMot.join(", ") + "." };
        } else if (c.lac6m) {
          combinados = { cat: 3, txt: "⚠️ Categoría 3 (evitar si hay alternativas) por lactancia de 6 semanas a < 6 meses." };
        } else {
          combinados = { cat: 1, txt: "✅ Categoría 1–2 (elegible)." };
        }

        let progestina;
        if (c.caMama) {
          progestina = { cat: 4, txt: "⛔ Categoría 4 (Contraindicado) por cáncer de mama." };
        } else if (c.hepato || c.etv) {
          const m = [];
          if (c.hepato) m.push("hepatopatía grave");
          if (c.etv) m.push("TVP/TEP (Cat. 3 si evento agudo; valorar si antecedente estable)");
          progestina = { cat: 3, txt: "⚠️ Categoría 3 (valoración individual) por: " + m.join(", ") + "." };
        } else {
          progestina = { cat: 2, txt: "✅ Categoría 1–2 (elegible; si HTA grave preferir implante/POP/SIU-LNG frente a DMPA)." };
        }

        let diuCu;
        if (c.epi) {
          diuCu = { cat: 4, txt: "⛔ Categoría 4 (Contraindicado iniciar) por EPI o cervicitis purulenta activa." };
        } else {
          diuCu = { cat: 1, txt: "✅ Categoría 1–2 (elegible; opción no hormonal de alta eficacia)." };
        }

        const worstCat = Math.max(combinados.cat, progestina.cat, diuCu.cat);
        return {
          globalBloqueo: false,
          nivel: worstCat === 4 ? "warn" : "ok",
          etiqueta: worstCat === 4 ? "Con restricciones Cat. 4" : (worstCat === 3 ? "Precaución Cat. 3" : "Sin restricciones"),
          resumen: "OMS MEC / NOM-005-SSA2-1993: Combinados Cat. " + combinados.cat + " · Solo progestina Cat. " + progestina.cat + " · DIU cobre Cat. " + diuCu.cat + " · Barrera Cat. 1 (doble protección ITS).",
          combinados,
          progestina,
          diuCu,
          barrera: { cat: 1, txt: "✅ Categoría 1 — Condón siempre recomendado como doble protección contra ITS." }
        };
      }

      function calcTamizaje() {
        const r = evalTamizajeAdulto({
          edad: $("tam-edad").value,
          sexo: $("tam-sexo").value,
          tabaquismoPq: $("tam-pq").value,
          famMama: $("tam-fam-mama").checked,
          famColon: $("tam-fam-colon").checked,
          famProst: $("tam-fam-prost").checked
        });
        if (!r.completo) {
          $("tamizaje-badge").textContent = "--";
          $("tamizaje-badge").className = "badge";
          $("tile-tamizaje-val").textContent = "--";
          $("tile-tamizaje-val").className = "tile-val";
          $("tamizaje-res").innerHTML = '<div class="alert warn">Captura edad (≥ 18) y sexo biológico para ver los tamizajes indicados.</div>';
          calcSummaries.tamizaje = "";
          return;
        }
        $("tamizaje-badge").textContent = r.items.length + " recs";
        $("tamizaje-badge").className = "badge ok";
        $("tile-tamizaje-val").textContent = r.items.length + " recs";
        $("tile-tamizaje-val").className = "tile-val";
        $("tamizaje-res").innerHTML = r.items.length
          ? '<div class="alert ok"><strong>Tamizajes indicados (' + r.edad + ' a · ' + (r.sexo === "F" ? "Mujer" : "Hombre") + '):</strong><ul style="margin:6px 0 0 18px">' +
            r.items.map((x) => "<li><strong>" + escapeHtml(x.tema) + ":</strong> " + escapeHtml(x.detalle) + "</li>").join("") + "</ul></div>"
          : '<div class="alert ok">Sin tamizajes oncológicos por edad en este momento; reforzar prevención primaria.</div>';
        calcSummaries.tamizaje = "Tamizajes preventivos (" + r.edad + " años, sexo " + r.sexo + "): " + r.items.map((x) => x.tema + " — " + x.detalle).join(" | ");
      }

      function calcVacunas() {
        const r = evalVacunasAdulto({
          edad: $("vac-edad").value,
          sexo: $("vac-sexo").value,
          embarazo: $("vac-emb").checked,
          inmuno: $("vac-inmuno").checked,
          cronico: $("vac-cronico").checked,
          salud: $("vac-salud").checked
        });
        if (!r.completo) {
          $("vacunas-badge").textContent = "--";
          $("vacunas-badge").className = "badge";
          $("tile-vacunas-val").textContent = "--";
          $("tile-vacunas-val").className = "tile-val";
          $("vacunas-res").innerHTML = '<div class="alert warn">Captura edad (≥ 18) o marca embarazo para generar el esquema del adulto.</div>';
          calcSummaries.vacunas = "";
          return;
        }
        const hasContra = r.contraindicadas.length > 0;
        $("vacunas-badge").textContent = hasContra ? "⛔ Sin vivas" : r.vacunas.length + " vacunas";
        $("vacunas-badge").className = "badge " + (hasContra ? "danger" : "ok");
        $("tile-vacunas-val").textContent = hasContra ? "⛔ Vivas" : r.vacunas.length + " vac";
        $("tile-vacunas-val").className = "tile-val" + (hasContra ? " lvl-danger" : "");
        const blocks = [];
        if (hasContra) blocks.push('<div class="alert danger">' + escapeHtml(r.contraindicadas.join(" ")) + "</div>");
        blocks.push('<div class="alert ok"><strong>Vacunación del adulto recomendada:</strong><ul style="margin:6px 0 0 18px">' + r.vacunas.map((v) => "<li>" + escapeHtml(v) + "</li>").join("") + "</ul></div>");
        $("vacunas-res").innerHTML = blocks.join("");
        calcSummaries.vacunas = "Vacunación adulto (" + (r.edad || "gestante") + "): " + (hasContra ? r.contraindicadas.join(" ") + " " : "") + r.vacunas.join(" | ");
      }

      function calcPlanFam() {
        const r = evalPlanFam({
          emb: $("pf-emb").checked,
          lac6s: $("pf-lac-6s").checked,
          lac6m: $("pf-lac-6m").checked,
          tab35: $("pf-tab-35").checked,
          hta160: $("pf-hta-160").checked,
          migranaAura: $("pf-migrana-aura").checked,
          etv: $("pf-etv").checked,
          caMama: $("pf-ca-mama").checked,
          hepato: $("pf-hepato").checked,
          epi: $("pf-epi").checked
        });
        $("planfam-badge").textContent = r.etiqueta;
        $("planfam-badge").className = "badge " + r.nivel;
        $("tile-planfam-val").textContent = r.globalBloqueo ? "⛔ Cat. 4" : ("MEC " + r.combinados.cat + "/" + r.progestina.cat + "/" + r.diuCu.cat);
        $("tile-planfam-val").className = "tile-val" + (r.nivel === "danger" ? " lvl-danger" : r.nivel === "warn" ? " lvl-warn" : "");
        $("planfam-res").innerHTML = (r.globalBloqueo ? '<div class="alert danger">' + escapeHtml(r.resumen) + "</div>" : "") +
          '<div class="alert ' + r.nivel + '"><strong>Elegibilidad OMS MEC / NOM-005-SSA2-1993:</strong><ul style="margin:6px 0 0 18px">' +
          "<li><strong>Hormonales combinados:</strong> " + escapeHtml(r.combinados.txt) + "</li>" +
          "<li><strong>Solo progestina (implante, POP, DMPA, SIU-LNG):</strong> " + escapeHtml(r.progestina.txt) + "</li>" +
          "<li><strong>DIU de cobre:</strong> " + escapeHtml(r.diuCu.txt) + "</li>" +
          "<li><strong>Barrera (condón):</strong> " + escapeHtml(r.barrera.txt) + "</li>" +
          "</ul></div>";
        calcSummaries.planfam = "Planificación familiar (OMS MEC / NOM-005): " + r.resumen + " Combinados: " + r.combinados.txt + " Solo progestina: " + r.progestina.txt + " DIU cobre: " + r.diuCu.txt;
      }

      document.querySelectorAll("#calc-tamizaje .prev-in").forEach((e) => { e.addEventListener("input", calcTamizaje); e.addEventListener("change", calcTamizaje); });
      document.querySelectorAll("#calc-vacunas .prev-in").forEach((e) => { e.addEventListener("input", calcVacunas); e.addEventListener("change", calcVacunas); });
      document.querySelectorAll("#calc-planfam .prev-in").forEach((e) => { e.addEventListener("change", calcPlanFam); });

      [["btn-tamizaje-note", "tamizaje", "Captura edad y sexo en Tamizajes."],
       ["btn-vacunas-note", "vacunas", "Captura edad o embarazo en Vacunación adulto."],
       ["btn-planfam-note", "planfam", "Revisa criterios de Planificación familiar."]
      ].forEach(([btnId, key, emptyMsg]) => {
        $(btnId).addEventListener("click", () => {
          if (!calcSummaries[key]) { showToast(emptyMsg); return; }
          appendToNota(calcSummaries[key]);
        });
      });

      $("btn-tamizaje-clear").addEventListener("click", () => {
        $("tam-edad").value = ""; $("tam-sexo").value = ""; $("tam-pq").value = "";
        ["tam-fam-mama", "tam-fam-colon", "tam-fam-prost"].forEach((id) => { $(id).checked = false; });
        calcTamizaje();
      });
      $("btn-vacunas-clear").addEventListener("click", () => {
        $("vac-edad").value = ""; $("vac-sexo").value = "";
        ["vac-emb", "vac-inmuno", "vac-cronico", "vac-salud"].forEach((id) => { $(id).checked = false; });
        calcVacunas();
      });
      $("btn-planfam-clear").addEventListener("click", () => {
        ["pf-emb", "pf-lac-6s", "pf-lac-6m", "pf-tab-35", "pf-hta-160", "pf-migrana-aura", "pf-etv", "pf-ca-mama", "pf-hepato", "pf-epi"].forEach((id) => { $(id).checked = false; });
        calcPlanFam();
      });
      calcPlanFam();"""

s = rep(
    s,
    '      $("btn-ftnd-clear").addEventListener("click", () => { [1,2,3,4,5,6].forEach((i) => { $("ftnd-q" + i).value = ""; }); calcFtnd(); });',
    PREV_JS,
    1,
)

# 6. Agregar las 3 entradas de Prevención en JUMP_ITEMS después de Fagerström
s = rep(
    s,
    '        { lbl: "Fagerström (FTND) + Consejería 5A (tabaquismo)", tag: "Salud mental", fn: () => { switchTab("tab-calc"); switchCalcPanel("ftnd"); } },',
    r"""        { lbl: "Fagerström (FTND) + Consejería 5A (tabaquismo)", tag: "Salud mental", fn: () => { switchTab("tab-calc"); switchCalcPanel("ftnd"); } },
        { lbl: "Tamizajes oncológicos · Mama NOM-041, CaCu NOM-014, Colon, Próstata", tag: "Prevención", fn: () => { switchTab("tab-calc"); switchCalcPanel("tamizaje"); } },
        { lbl: "Vacunación del adulto y adulto mayor (CENSIA · embarazo · ≥ 60 años)", tag: "Prevención", fn: () => { switchTab("tab-calc"); switchCalcPanel("vacunas"); } },
        { lbl: "Planificación familiar · Criterios OMS MEC / NOM-005", tag: "Prevención", fn: () => { switchTab("tab-calc"); switchCalcPanel("planfam"); } },""",
    1,
)

# 7. Agregar 5 pruebas en runSelfTest (126 -> 131)
PREV_TESTS = r""",
          ["v1.8 Prevención UI: #prev-subnav con 3 módulos, #cron-subnav (3) y #sm-subnav (5) intactos, y búsqueda rápida", () => {
            const prev = Array.from(document.querySelectorAll("#prev-subnav .tile[data-calc]")).map((x) => x.dataset.calc);
            const cron = document.querySelectorAll("#cron-subnav .tile[data-calc]").length;
            const sm = document.querySelectorAll("#sm-subnav .tile[data-calc]").length;
            return prev.join(",") === "tamizaje,vacunas,planfam" &&
              prev.every((k) => !!$("calc-" + k)) && cron === 3 && sm === 5 &&
              JUMP_ITEMS.some((x) => /NOM-041/.test(x.lbl)) && JUMP_ITEMS.some((x) => /OMS MEC/.test(x.lbl));
          }],
          ["v1.8 Prevención Tamizajes: vacío, mujer 45a (NOM-041 + NOM-014 + colon), hombre 60a (próstata + colon) y LDCT ≥ 20 pq-año", () => {
            const v = evalTamizajeAdulto({ edad: "", sexo: "F" });
            const f45 = evalTamizajeAdulto({ edad: 45, sexo: "F", tabaquismoPq: 0 });
            const m60 = evalTamizajeAdulto({ edad: 60, sexo: "M", tabaquismoPq: 25 });
            const ft = f45.items.map((x) => x.tema + " " + x.detalle).join(" | ");
            const mt = m60.items.map((x) => x.tema + " " + x.detalle).join(" | ");
            return !v.completo && /NOM-041/.test(ft) && /NOM-014/.test(ft) && /colorrectal/i.test(ft) && !/próstata/i.test(ft) &&
              /próstata/i.test(mt) && /colorrectal/i.test(mt) && /TC de tórax dosis baja/.test(mt) && !/NOM-041/.test(mt);
          }],
          ["v1.8 Prevención Vacunación adulto: embarazo bloquea vacunas vivas + indica Tdpa; ≥ 60 años incluye neumococo, influenza y RZV POR PRECISAR", () => {
            const vacio = evalVacunasAdulto({ edad: "", embarazo: false });
            const emb = evalVacunasAdulto({ edad: 28, sexo: "F", embarazo: true });
            const am = evalVacunasAdulto({ edad: 65, sexo: "M", cronico: true });
            const inm = evalVacunasAdulto({ edad: 32, inmuno: true });
            return !vacio.completo && emb.contraindicadas.some((x) => /CONTRAINDICADAS.*vivas/.test(x)) &&
              emb.vacunas.some((x) => /Tdpa/.test(x)) &&
              am.vacunas.some((x) => /Neumococo/.test(x)) && am.vacunas.some((x) => /RZV.*POR PRECISAR/.test(x)) &&
              inm.contraindicadas.some((x) => /SRP/.test(x));
          }],
          ["v1.8 Prevención Planificación familiar OMS MEC: migraña con aura (comb Cat. 4 / DIU 1–2), Ca mama, EPI y embarazo Cat. 4", () => {
            const aura = evalPlanFam({ migranaAura: true });
            const ca = evalPlanFam({ caMama: true });
            const epi = evalPlanFam({ epi: true });
            const emb = evalPlanFam({ emb: true });
            return aura.combinados.cat === 4 && aura.diuCu.cat === 1 && aura.progestina.cat <= 2 &&
              ca.combinados.cat === 4 && ca.progestina.cat === 4 && ca.diuCu.cat === 1 &&
              epi.diuCu.cat === 4 && emb.globalBloqueo === true && emb.combinados.cat === 4;
          }],
          ["v1.8 Prevención Nota clínica: UI de tamizaje, vacunas y planfam genera resúmenes limpios y agrega a nota sin error", () => {
            const pEdad = $("tam-edad").value, pSexo = $("tam-sexo").value, pVacE = $("vac-edad").value, pAura = $("pf-migrana-aura").checked, pNota = $("nota-input").value;
            try {
              $("tam-edad").value = "45"; $("tam-sexo").value = "F"; calcTamizaje();
              $("vac-edad").value = "65"; calcVacunas();
              $("pf-migrana-aura").checked = true; calcPlanFam();
              $("nota-input").value = ""; $("btn-planfam-note").click();
              return /NOM-041/.test(calcSummaries.tamizaje) && /Neumococo/.test(calcSummaries.vacunas) &&
                /OMS MEC/.test(calcSummaries.planfam) && /OMS MEC/.test($("nota-input").value);
            } finally {
              $("tam-edad").value = pEdad; $("tam-sexo").value = pSexo; calcTamizaje();
              $("vac-edad").value = pVacE; calcVacunas();
              $("pf-migrana-aura").checked = pAura; calcPlanFam();
              $("nota-input").value = pNota;
            }
          }]
        ];"""

s = rep(
    s,
    r"""              /Averiguar/.test(ma.consejeria5A) && /POR PRECISAR/.test(ma.farmacoNota);
          }]
        ];""",
    r"""              /Averiguar/.test(ma.consejeria5A) && /POR PRECISAR/.test(ma.farmacoNota);
          }]""" + PREV_TESTS,
    1,
)

out = s.replace("\n", nl)
with io.open(PATH, "w", encoding="utf-8", newline="") as f:
    f.write(out)
print("OK MG Assist v1.8 parcheada.")
