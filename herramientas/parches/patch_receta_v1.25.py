# Parche reproducible para Recetario v1.25:
# Fase 2 del Expediente Clínico cifrado — Historia Clínica NOM-004 completa (RAHC 1.0.0)
# - Precarga ../../core/ra-hc-1.0.js en sw.js (receta-assist-v1.25)
# - Bóveda cifrada ra_v1_receta_hc (AES-GCM 256, folio HC-000001)
# - Modal #modal-hc con 12 acordeones NOM-004 (13 secciones RAHC), salto rápido,
#   Índice Tabáquico en vivo, IMC en vivo, 11 aparatos/sistemas, dx CIE-10 OMS,
#   PDF multipágina (buildHcPdfDoc), línea de tiempo en #modal-expediente,
#   pestaña en #tab-historial, botón en tarjeta de paciente y 5 autopruebas (110–114).
# - Actualiza index.html, pruebas/e2e_ra.cjs, CLAUDE.md y README.md.

from pathlib import Path

ROOT = Path(r"C:\Users\52445\residentassist")


def replace_exact(src: str, old: str, new: str, label: str) -> str:
    n = src.count(old)
    if n != 1:
        raise RuntimeError(f"Reemplazo [{label}] esperaba 1 coincidencia y halló {n}")
    return src.replace(old, new, 1)


def patch_sw() -> None:
    p = ROOT / "apps" / "receta" / "sw.js"
    s = p.read_text(encoding="utf-8")
    s = replace_exact(
        s,
        "// sw.js — Service Worker Offline-First para Recetario v1.24 (residentassist.app/apps/receta/)",
        "// sw.js — Service Worker Offline-First para Recetario v1.25 (residentassist.app/apps/receta/)",
        "sw header",
    )
    s = replace_exact(
        s,
        'const CACHE_NAME = "receta-assist-v1.24";',
        'const CACHE_NAME = "receta-assist-v1.25";',
        "sw cache name",
    )
    s = replace_exact(
        s,
        '  "../../core/ra-core-1.1.js"\n];',
        '  "../../core/ra-core-1.1.js",\n  "../../core/ra-hc-1.0.js"\n];',
        "sw core assets",
    )
    p.write_text(s, encoding="utf-8")


CSS_V125 = r"""    .nota-adenda-box {
      margin-top: 6px; padding: 8px 10px; border-radius: 10px; border: 1px dashed var(--gold-line);
      background: var(--gold-soft); font-size: 12.5px; color: var(--text);
    }
    .exp-ev.is-hc { border-left-color: var(--ok-ink); }
    .hc-jump {
      display: flex; flex-wrap: nowrap; gap: 6px; overflow-x: auto; padding: 4px 0 6px;
      scrollbar-width: thin; -webkit-overflow-scrolling: touch;
    }
    .hc-jump .pill { flex: 0 0 auto; white-space: nowrap; }
    .hc-acc {
      background: var(--inset); border: 1px solid var(--line); border-radius: 12px;
      padding: 8px 10px; display: flex; flex-direction: column; gap: 8px;
    }
    .hc-acc > summary {
      cursor: pointer; list-style: none; display: flex; align-items: center;
      justify-content: space-between; gap: 8px; font-weight: 700; font-size: 13.5px;
      color: var(--text); user-select: none; padding: 2px 0;
    }
    .hc-acc > summary::-webkit-details-marker { display: none; }
    .hc-acc[open] > summary { padding-bottom: 6px; border-bottom: 1px solid var(--line); }
    .hc-acc-body { display: flex; flex-direction: column; gap: 9px; padding-top: 4px; }
    .hc-sist-grid { display: flex; flex-direction: column; gap: 7px; }
    .hc-sist-row {
      display: grid; grid-template-columns: minmax(110px, 140px) minmax(0, 1fr); gap: 8px;
      align-items: center;
    }
    .hc-sist-row label { font-size: 12px; font-weight: 600; color: var(--text-2); margin: 0; }
    .hc-dx-list { display: flex; flex-wrap: wrap; gap: 6px; }
    .hc-dx-chip {
      display: inline-flex; align-items: center; gap: 6px; padding: 5px 9px;
      border-radius: 999px; background: var(--gold-soft); border: 1px solid var(--gold-line);
      font-size: 12px; color: var(--text); max-width: 100%; overflow-wrap: anywhere;
    }
    .hc-dx-chip button {
      border: 0; background: transparent; color: var(--muted); cursor: pointer;
      padding: 0 2px; font-weight: 700; font-size: 13px; line-height: 1;
    }
    .grid-4 { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 8px; }
    @media (max-width: 480px) {
      .grid-4 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
      .hc-sist-row { grid-template-columns: 1fr; gap: 4px; }
    }
  </style>"""

HTML_MODAL_HC = r"""  <!-- MODAL v1.24: ADENDA A NOTA CLÍNICA -->
  <div class="modal-backdrop" id="modal-nota-adenda">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="adenda-title">
      <div class="modal-head">
        <h3 id="adenda-title">Agregar adenda a nota</h3>
        <button type="button" class="icon-round" id="btn-adenda-close" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button>
      </div>
      <p class="muted" id="adenda-folio">Folio N-000001 · El texto original emitido permanece intacto.</p>
      <div><label class="mini-label" for="adenda-texto">Texto de la adenda / aclaración *</label><textarea id="adenda-texto" placeholder="Resultado revisado, aclaración clínica o ajuste..."></textarea></div>
      <div class="btn-duo">
        <button type="button" class="btn btn-primary" id="btn-adenda-save">Guardar adenda cifrada</button>
        <button type="button" class="btn btn-secondary" id="btn-adenda-cancel">Cancelar</button>
      </div>
    </div>
  </div>

  <!-- MODAL v1.25: HISTORIA CLÍNICA COMPLETA NOM-004-SSA3-2012 (RAHC 1.0.0) -->
  <div class="modal-backdrop" id="modal-hc">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="hc-title">
      <div class="modal-head">
        <h3 id="hc-title">Historia clínica NOM-004</h3>
        <div style="display:flex;align-items:center;gap:8px"><span class="badge gold tabular" id="hc-folio-badge">HC-000001</span><button type="button" class="icon-round" id="btn-hc-close" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button></div>
      </div>
      <div class="grid-2" style="align-items:end">
        <div><label class="mini-label" for="hc-px">Paciente *</label><select id="hc-px"></select></div>
        <div style="display:flex;justify-content:flex-end"><span class="badge ok" id="hc-progress-badge">0 / 11 secciones</span></div>
      </div>
      <div class="hc-jump" id="hc-jump-bar" aria-label="Ir a sección de historia clínica">
        <button type="button" class="pill" data-hcjump="hc-sec-id">1. Ficha</button>
        <button type="button" class="pill" data-hcjump="hc-sec-ahf">2. AHF</button>
        <button type="button" class="pill" data-hcjump="hc-sec-apnp">3. APNP</button>
        <button type="button" class="pill" data-hcjump="hc-sec-app">4. APP</button>
        <button type="button" class="pill" data-hcjump="hc-sec-ago">5. AGO</button>
        <button type="button" class="pill" data-hcjump="hc-sec-pa">6. Padecimiento</button>
        <button type="button" class="pill" data-hcjump="hc-sec-sis">7. Sistemas</button>
        <button type="button" class="pill" data-hcjump="hc-sec-ex">8. Exploración</button>
        <button type="button" class="pill" data-hcjump="hc-sec-res">9. Estudios</button>
        <button type="button" class="pill" data-hcjump="hc-sec-dx">10. Diagnósticos</button>
        <button type="button" class="pill" data-hcjump="hc-sec-plan">11. Plan</button>
        <button type="button" class="pill" data-hcjump="hc-sec-pron">12. Pronóstico</button>
      </div>

      <details class="hc-acc" id="hc-sec-id" open>
        <summary><span>1. Ficha de identificación (NOM-004 5.2 / 6.1)</span><span class="badge" id="hc-id-badge">Paciente</span></summary>
        <div class="hc-acc-body">
          <div class="grid-2">
            <div><label class="mini-label" for="hc-fnac">Fecha de nacimiento</label><input type="date" id="hc-fnac" /></div>
            <div><label class="mini-label" for="hc-grupo">Grupo sanguíneo / Rh</label><input type="text" id="hc-grupo" placeholder="O+" /></div>
            <div><label class="mini-label" for="hc-ocupacion">Ocupación</label><input type="text" id="hc-ocupacion" placeholder="Ej. Docente, comerciante" /></div>
            <div><label class="mini-label" for="hc-tel">Teléfono</label><input type="text" id="hc-tel" placeholder="10 dígitos" /></div>
          </div>
          <div><label class="mini-label" for="hc-domicilio">Domicilio</label><input type="text" id="hc-domicilio" placeholder="Calle, número, colonia, municipio" /></div>
          <div class="grid-2">
            <div><label class="mini-label" for="hc-curp">CURP / Identificador</label><input type="text" id="hc-curp" placeholder="Opcional, cifrado local" /></div>
            <div><label class="mini-label" for="hc-contacto">Contacto de emergencia / Tutor</label><input type="text" id="hc-contacto" placeholder="Nombre y teléfono" /></div>
          </div>
        </div>
      </details>

      <details class="hc-acc" id="hc-sec-ahf">
        <summary><span>2. Antecedentes heredofamiliares (AHF)</span><span class="badge" id="hc-b-ahf">no interrogado</span></summary>
        <div class="hc-acc-body">
          <div><label class="mini-label" for="hc-ahf-est">Estado</label><select id="hc-ahf-est" class="js-hc-est"><option value="no interrogado">No interrogado</option><option value="positivo">Positivo</option><option value="negado">Negado</option></select></div>
          <div><label class="mini-label" for="hc-ahf-txt">Detalle (DM2, HAS, cardiopatías, neoplasias, nefropatías)</label><textarea id="hc-ahf-txt" placeholder="Padre, madre, abuelos, hermanos..."></textarea></div>
        </div>
      </details>

      <details class="hc-acc" id="hc-sec-apnp">
        <summary><span>3. Antecedentes personales no patológicos (APNP)</span><span class="badge" id="hc-b-apnp">no interrogado</span></summary>
        <div class="hc-acc-body">
          <div class="sec-head" style="margin:0">
            <div style="flex:1"><label class="mini-label" for="hc-apnp-est">Estado</label><select id="hc-apnp-est" class="js-hc-est"><option value="no interrogado">No interrogado</option><option value="positivo">Positivo</option><option value="negado">Negado</option></select></div>
            <span class="imc-pill" id="hc-it-pill" style="margin-top:16px">IT: --</span>
          </div>
          <div class="grid-3">
            <div><label class="mini-label" for="hc-apnp-tab">Tabaquismo</label><input type="text" id="hc-apnp-tab" placeholder="Negado / Activo / Ex" /></div>
            <div><label class="mini-label" for="hc-apnp-cig">Cigarros / día</label><input type="number" id="hc-apnp-cig" min="0" step="1" placeholder="0" /></div>
            <div><label class="mini-label" for="hc-apnp-anios">Años fumando</label><input type="number" id="hc-apnp-anios" min="0" step="0.5" placeholder="0" /></div>
          </div>
          <div class="grid-2">
            <div><label class="mini-label" for="hc-apnp-alc">Alcoholismo</label><input type="text" id="hc-apnp-alc" placeholder="Negado / Social / Frecuente" /></div>
            <div><label class="mini-label" for="hc-apnp-drogas">Otras toxicomanías</label><input type="text" id="hc-apnp-drogas" placeholder="Negadas" /></div>
            <div><label class="mini-label" for="hc-apnp-vivienda">Vivienda y servicios</label><input type="text" id="hc-apnp-vivienda" placeholder="Urbana, agua, drenaje..." /></div>
            <div><label class="mini-label" for="hc-apnp-inmun">Inmunizaciones</label><input type="text" id="hc-apnp-inmun" placeholder="Esquema completo, influenza..." /></div>
          </div>
          <div><label class="mini-label" for="hc-apnp-act">Alimentación, sueño y actividad física</label><input type="text" id="hc-apnp-act" placeholder="Dieta, horas de sueño, ejercicio..." /></div>
          <div><label class="mini-label" for="hc-apnp-txt">Notas adicionales APNP</label><textarea id="hc-apnp-txt" placeholder="Zoonosis, viajes recientes, biomasas..."></textarea></div>
        </div>
      </details>

      <details class="hc-acc" id="hc-sec-app">
        <summary><span>4. Antecedentes personales patológicos (APP)</span><span class="badge" id="hc-b-app">no interrogado</span></summary>
        <div class="hc-acc-body">
          <div><label class="mini-label" for="hc-app-est">Estado</label><select id="hc-app-est" class="js-hc-est"><option value="no interrogado">No interrogado</option><option value="positivo">Positivo</option><option value="negado">Negado</option></select></div>
          <div class="grid-2">
            <div><label class="mini-label" for="hc-app-enf">Enfermedades previas / crónicas</label><input type="text" id="hc-app-enf" placeholder="HAS, DM2, asma..." /></div>
            <div><label class="mini-label" for="hc-app-qx">Quirúrgicos</label><input type="text" id="hc-app-qx" placeholder="Apendicectomía, negados..." /></div>
            <div><label class="mini-label" for="hc-app-hosp">Hospitalizaciones / Traumas</label><input type="text" id="hc-app-hosp" placeholder="Motivo y año" /></div>
            <div><label class="mini-label" for="hc-app-aler">Alergias</label><input type="text" id="hc-app-aler" placeholder="Fármacos, alimentos" /></div>
            <div><label class="mini-label" for="hc-app-transf">Transfusiones</label><input type="text" id="hc-app-transf" placeholder="Negadas / Fecha y reacción" /></div>
            <div><label class="mini-label" for="hc-app-tx">Tratamiento habitual</label><input type="text" id="hc-app-tx" placeholder="Fármacos y dosis actuales" /></div>
          </div>
          <div><label class="mini-label" for="hc-app-txt">Resumen APP</label><textarea id="hc-app-txt" placeholder="Detalles cronológicos relevantes..."></textarea></div>
        </div>
      </details>

      <details class="hc-acc" id="hc-sec-ago">
        <summary><span>5. Antecedentes gineco-obstétricos (AGO)</span><span class="badge" id="hc-b-ago">no interrogado</span></summary>
        <div class="hc-acc-body">
          <div><label class="mini-label" for="hc-ago-est">Estado</label><select id="hc-ago-est" class="js-hc-est"><option value="no interrogado">No interrogado</option><option value="positivo">Positivo</option><option value="negado">Negado</option><option value="no aplica">No aplica</option></select></div>
          <div class="grid-3">
            <div><label class="mini-label" for="hc-ago-men">Menarca (años)</label><input type="text" id="hc-ago-men" placeholder="12" /></div>
            <div><label class="mini-label" for="hc-ago-fum">FUM</label><input type="date" id="hc-ago-fum" /></div>
            <div><label class="mini-label" for="hc-ago-mpf">MPF</label><input type="text" id="hc-ago-mpf" placeholder="DIU, ACOS, ninguno" /></div>
          </div>
          <div class="grid-4">
            <div><label class="mini-label" for="hc-ago-g">G</label><input type="number" id="hc-ago-g" min="0" placeholder="0" /></div>
            <div><label class="mini-label" for="hc-ago-p">P</label><input type="number" id="hc-ago-p" min="0" placeholder="0" /></div>
            <div><label class="mini-label" for="hc-ago-c">C</label><input type="number" id="hc-ago-c" min="0" placeholder="0" /></div>
            <div><label class="mini-label" for="hc-ago-a">A</label><input type="number" id="hc-ago-a" min="0" placeholder="0" /></div>
          </div>
          <div><label class="mini-label" for="hc-ago-cit">Tamizaje (Papanicolaou / Mastografía) y notas AGO</label><textarea id="hc-ago-cit" placeholder="Último Papanicolaou, mastografía, ciclos..."></textarea></div>
        </div>
      </details>

      <details class="hc-acc" id="hc-sec-pa" open>
        <summary><span>6. Padecimiento actual</span><span class="badge" id="hc-b-pa">no interrogado</span></summary>
        <div class="hc-acc-body">
          <div class="grid-2">
            <div><label class="mini-label" for="hc-pa-motivo">Motivo de consulta</label><input type="text" id="hc-pa-motivo" placeholder="Síntoma o motivo principal" /></div>
            <div><label class="mini-label" for="hc-pa-evol">Tiempo de evolución</label><input type="text" id="hc-pa-evol" placeholder="Ej. 5 días, 3 meses" /></div>
          </div>
          <div><label class="mini-label" for="hc-pa-txt">Semiología completa (inicio, evolución, estado actual)</label><textarea id="hc-pa-txt" placeholder="Descripción cronológica del cuadro clínico..."></textarea></div>
        </div>
      </details>

      <details class="hc-acc" id="hc-sec-sis">
        <summary><span>7. Interrogatorio por aparatos y sistemas (11)</span><span class="badge" id="hc-b-sis">no interrogado</span></summary>
        <div class="hc-acc-body">
          <div><label class="mini-label" for="hc-sis-est">Estado general</label><select id="hc-sis-est" class="js-hc-est"><option value="no interrogado">No interrogado</option><option value="positivo">Con hallazgos positivos</option><option value="negado">Negado en los 11 aparatos</option></select></div>
          <div class="hc-sist-grid" id="hc-sis-grid"></div>
          <div><label class="mini-label" for="hc-sis-txt">Observaciones generales de sistemas</label><textarea id="hc-sis-txt" placeholder="Síntomas generales o comentarios adicionales..."></textarea></div>
        </div>
      </details>

      <details class="hc-acc" id="hc-sec-ex" open>
        <summary><span>8. Exploración física y signos vitales</span><span class="badge" id="hc-b-ex">no interrogado</span></summary>
        <div class="hc-acc-body">
          <div class="sec-head" style="margin:0">
            <div style="flex:1"><label class="mini-label" for="hc-ex-est">Estado</label><select id="hc-ex-est" class="js-hc-est"><option value="no interrogado">No interrogado</option><option value="positivo">Con hallazgos</option><option value="negado">Sin alteraciones</option></select></div>
            <span class="imc-pill" id="hc-imc-pill" style="margin-top:16px">IMC: --</span>
          </div>
          <div><label class="mini-label" for="hc-ex-hab">Habitus exterior</label><input type="text" id="hc-ex-hab" placeholder="Consciente, orientado, hidratado, cooperación adecuada..." /></div>
          <div class="grid-3">
            <div><label class="mini-label" for="hc-ex-ta">TA (mmHg)</label><input type="text" id="hc-ex-ta" placeholder="120/80" /></div>
            <div><label class="mini-label" for="hc-ex-fc">FC (lpm)</label><input type="number" id="hc-ex-fc" placeholder="76" /></div>
            <div><label class="mini-label" for="hc-ex-fr">FR (rpm)</label><input type="number" id="hc-ex-fr" placeholder="18" /></div>
            <div><label class="mini-label" for="hc-ex-temp">Temp (°C)</label><input type="number" id="hc-ex-temp" step="0.1" placeholder="36.6" /></div>
            <div><label class="mini-label" for="hc-ex-sat">SatO2 (%)</label><input type="number" id="hc-ex-sat" placeholder="97" /></div>
            <div><label class="mini-label" for="hc-ex-glu">Glucosa (mg/dL)</label><input type="number" id="hc-ex-glu" placeholder="95" /></div>
            <div><label class="mini-label" for="hc-ex-peso">Peso (kg)</label><input type="number" id="hc-ex-peso" step="0.1" placeholder="70" /></div>
            <div><label class="mini-label" for="hc-ex-talla">Talla (cm)</label><input type="number" id="hc-ex-talla" step="1" placeholder="170" /></div>
          </div>
          <div><label class="mini-label" for="hc-ex-reg">Exploración física por regiones (cabeza, cuello, tórax, abdomen, extremidades, neuro)</label><textarea id="hc-ex-reg" placeholder="Hallazgos por segmento corporal..."></textarea></div>
        </div>
      </details>

      <details class="hc-acc" id="hc-sec-res">
        <summary><span>9. Resultados previos y actuales de estudios</span><span class="badge" id="hc-b-res">no interrogado</span></summary>
        <div class="hc-acc-body">
          <div><label class="mini-label" for="hc-res-est">Estado</label><select id="hc-res-est" class="js-hc-est"><option value="no interrogado">No interrogado</option><option value="positivo">Con resultados</option><option value="negado">Sin estudios previos</option></select></div>
          <div><label class="mini-label" for="hc-res-lab">Laboratorio</label><textarea id="hc-res-lab" placeholder="BH, QS, EGO, perfil lipídico, HbA1c..."></textarea></div>
          <div><label class="mini-label" for="hc-res-img">Gabinete e imagen</label><textarea id="hc-res-img" placeholder="Rx, USG, TAC, ECG..."></textarea></div>
        </div>
      </details>

      <details class="hc-acc" id="hc-sec-dx" open>
        <summary><span>10. Diagnósticos clínicos y CIE-10</span><span class="badge" id="hc-b-dx">0 dx</span></summary>
        <div class="hc-acc-body">
          <div><label class="mini-label" for="hc-dx-est">Estado</label><select id="hc-dx-est" class="js-hc-est"><option value="no interrogado">Sin diagnóstico aún</option><option value="positivo">Diagnóstico establecido</option></select></div>
          <div class="grid-2" style="align-items:end">
            <div><label class="mini-label" for="hc-dx-input">Diagnóstico (busca CIE-10 OMS)</label><input type="text" id="hc-dx-input" placeholder="Escribe nombre o código CIE-10" /></div>
            <div><label class="mini-label" for="hc-dx-cie10">CIE-10</label><input type="text" id="hc-dx-cie10" placeholder="Ej. I10" /></div>
          </div>
          <button type="button" class="btn btn-secondary btn-sm" id="btn-hc-dx-add"><svg class="ic"><use href="#i-plus"/></svg> Agregar diagnóstico a la lista</button>
          <div class="hc-dx-list" id="hc-dx-list"></div>
          <div><label class="mini-label" for="hc-dx-txt">Razonamiento clínico / diagnósticos diferenciales</label><textarea id="hc-dx-txt" placeholder="Justificación diagnóstica..."></textarea></div>
        </div>
      </details>

      <details class="hc-acc" id="hc-sec-plan" open>
        <summary><span>11. Plan de estudio y tratamiento</span><span class="badge" id="hc-b-plan">no interrogado</span></summary>
        <div class="hc-acc-body">
          <div><label class="mini-label" for="hc-plan-est">Estado</label><select id="hc-plan-est" class="js-hc-est"><option value="no interrogado">Pendiente</option><option value="positivo">Establecido</option></select></div>
          <div><label class="mini-label" for="hc-plan-meds">Tratamiento farmacológico y no farmacológico</label><textarea id="hc-plan-meds" placeholder="Dieta, medidas higiénico-dietéticas, fármacos..."></textarea></div>
          <div class="grid-2">
            <div><label class="mini-label" for="hc-plan-estudios">Estudios solicitados</label><input type="text" id="hc-plan-estudios" placeholder="BH, HbA1c, perfil renal..." /></div>
            <div><label class="mini-label" for="hc-plan-indic">Seguimiento y datos de alarma</label><input type="text" id="hc-plan-indic" placeholder="Cita en 2 semanas, acudir a urgencias si..." /></div>
          </div>
        </div>
      </details>

      <details class="hc-acc" id="hc-sec-pron">
        <summary><span>12. Pronóstico (NOM-004 6.1.7)</span><span class="badge" id="hc-b-pron">no interrogado</span></summary>
        <div class="hc-acc-body">
          <div><label class="mini-label" for="hc-pron-est">Estado</label><select id="hc-pron-est" class="js-hc-est"><option value="no interrogado">Pendiente</option><option value="positivo">Establecido</option></select></div>
          <div><label class="mini-label" for="hc-pron-txt">Pronóstico</label><input type="text" id="hc-pron-txt" placeholder="Bueno para la vida y la función con apego terapéutico..." /></div>
        </div>
      </details>

      <div class="alert warn">NOM-004-SSA3-2012 · Todos los campos se cifran en AES-GCM 256 dentro de tu teléfono (<code>ra_v1_receta_hc</code>).</div>
      <div class="btn-duo">
        <button type="button" class="btn btn-primary" id="btn-hc-save"><svg class="ic"><use href="#i-pdf"/></svg> Guardar y PDF</button>
        <button type="button" class="btn btn-secondary" id="btn-hc-save-only">Solo guardar cifrada</button>
      </div>
      <button type="button" class="btn btn-secondary" id="btn-hc-cancel">Cerrar</button>
    </div>
  </div>"""

HC_HELPERS_JS = r"""      /* --------------------------------------------------- v1.25 · Historia Clínica NOM-004 (RAHC 1.0.0) */
      function formatFolioHc(n) {
        return "HC-" + String(Math.max(1, Number(n) || 1)).padStart(6, "0");
      }

      function normalizeHcState(raw) {
        const nextFolio = raw && Number(raw.nextFolio) >= 1 ? Math.floor(Number(raw.nextFolio)) : 1;
        const src = raw && raw.items && typeof raw.items === "object" && !Array.isArray(raw.items) ? raw.items : {};
        const items = {};
        const eng = window.RAHC;
        Object.keys(src).forEach((pid) => {
          const d = src[pid];
          if (!d || typeof d !== "object") return;
          const norm = eng && typeof eng.normalizar === "function" ? eng.normalizar(d) : Object.assign({}, d);
          if (!norm.identificacion) norm.identificacion = {};
          norm.identificacion.extendida = null;
          if (!norm.firma) norm.firma = {};
          norm.firma.metodo = "ninguna";
          items[pid] = norm;
        });
        return { nextFolio, items };
      }

      function calcIndiceTabaquico(cigsDia, anios) {
        const c = Number(cigsDia), a = Number(anios);
        if (!Number.isFinite(c) || !Number.isFinite(a) || c <= 0 || a <= 0) return null;
        const it = Math.round(((c * a) / 20) * 10) / 10;
        let riesgo = "riesgo bajo";
        if (it >= 20) riesgo = "muy alto EPOC/CA";
        else if (it >= 15) riesgo = "alto EPOC";
        else if (it >= 5) riesgo = "moderado";
        return { it, riesgo };
      }

      function hcForPatient(pxId) {
        if (!pxId || !stateHc || !stateHc.items) return null;
        return stateHc.items[pxId] || null;
      }

      function hcCompletionStats(doc) {
        let respondidas = 0;
        const total = 11;
        if (!doc || typeof doc !== "object") return { respondidas: 0, total };
        ["ahf", "apnp", "app", "ago"].forEach((k) => {
          if (doc[k] && doc[k].estado && doc[k].estado !== "no interrogado") respondidas += 1;
        });
        const es = doc.estadoSecciones && typeof doc.estadoSecciones === "object" ? doc.estadoSecciones : {};
        ["padecimientoActual", "exploracion", "resultadosPrevios", "diagnosticos", "plan", "pronostico"].forEach((k) => {
          if (es[k] && es[k] !== "no interrogado") respondidas += 1;
        });
        const sisAny = (doc.extensiones && doc.extensiones.sistemasEstado && doc.extensiones.sistemasEstado !== "no interrogado") ||
          (window.RAHC && Array.isArray(window.RAHC.sistemas) && doc.sistemas && window.RAHC.sistemas.some(([sk]) => doc.sistemas[sk] && doc.sistemas[sk].estado !== "no interrogado"));
        if (sisAny) respondidas += 1;
        return { respondidas, total };
      }

      async function saveHcRecord(px, docInput) {
        requireCore();
        if (!vaultDek) throw new Error("Inicia sesión primero.");
        if (!px || !px.id) throw new Error("Selecciona un paciente.");
        if (!window.RAHC) throw new Error("Núcleo RAHC 1.0 no disponible.");
        const m = readMedico();
        const prev = stateHc.items[px.id];
        const folio = prev && prev.folio ? prev.folio : formatFolioHc(stateHc.nextFolio);
        const nowIso = new Date().toISOString();
        const base = window.RAHC.nuevo({
          ahoraMs: Date.now(),
          app: "receta",
          appVersion: VERSION,
          fichaId: px.id,
          nombre: (px.nombres + " " + px.apellidos).trim(),
          iniciales: (px.identificacion && px.identificacion.iniciales) || (px.nombres.slice(0, 1) + px.apellidos.slice(0, 1)).toUpperCase() || "PX",
          edad: px.edad || null,
          sexo: px.sexo || "",
          folio: folio,
          medico: m
        });
        const rawIn = Object.assign({}, base, docInput || {});
        if (docInput && docInput.identificacion) rawIn.identificacion = Object.assign({}, base.identificacion, docInput.identificacion, { folio, extendida: null });
        if (docInput && docInput.estadoSecciones) rawIn.estadoSecciones = Object.assign({}, base.estadoSecciones, docInput.estadoSecciones);
        rawIn.creada = (prev && prev.creada) || (docInput && docInput.creada) || nowIso;
        rawIn.actualizada = nowIso;
        rawIn.folio = folio;
        rawIn.pacienteId = px.id;
        rawIn.origen = { app: "receta", version: VERSION, fichaId: px.id };
        rawIn.medico = Object.assign({}, m);
        rawIn.firma = window.RAHC.firmaDesde(m, Date.now());
        const merged = window.RAHC.normalizar(rawIn);
        merged.identificacion.extendida = null;
        if (px.sexo === "M" && (!merged.ago || !merged.ago.estado || merged.ago.estado === "no interrogado")) {
          merged.ago.estado = "no aplica";
        }
        merged.firma = window.RAHC.firmaDesde(m, Date.now());
        const val = window.RAHC.validar(merged);
        if (!val.ok) throw new Error("Historia clínica inválida: " + val.errores.join("; "));
        const nextItems = Object.assign({}, stateHc.items);
        nextItems[px.id] = merged;
        const next = {
          nextFolio: prev && prev.folio ? stateHc.nextFolio : stateHc.nextFolio + 1,
          items: nextItems
        };
        await persistSection("hc", next);
        stateHc = next;
        return merged;
      }

      function buildHcPdfDoc(hcDoc, px, sigDataUrl, membreteId, imgs) {
        if (!window.RAHC) throw new Error("Núcleo RAHC 1.0 no disponible.");
        const m = hcDoc.medico || readMedico();
        const sg = (hcDoc.exploracion && hcDoc.exploracion.signos) || {};
        const alItems = hcDoc.app && hcDoc.app.alergias && Array.isArray(hcDoc.app.alergias.items) ? hcDoc.app.alergias.items.map((x) => x.agente).filter(Boolean).join(", ") : "";
        const pxCopy = px ? docPacienteCopy(px) : {
          nombreCompleto: (hcDoc.identificacion && hcDoc.identificacion.nombre) || "Paciente",
          edad: hcDoc.identificacion && hcDoc.identificacion.edad && hcDoc.identificacion.edad.valor != null ? hcDoc.identificacion.edad.valor : "",
          sexo: (hcDoc.identificacion && hcDoc.identificacion.sexo) || "",
          peso: sg.peso_kg || "",
          alergias: alItems || "Negadas"
        };
        const pseudoRec = {
          folio: hcDoc.folio || "HC-000001",
          fecha: String(hcDoc.actualizada || hcDoc.creada || new Date().toISOString()).slice(0, 10),
          medico: m,
          paciente: pxCopy
        };
        const ctx = pdfDocBegin(pseudoRec, "HISTORIA CLÍNICA NOM-004-SSA3-2012", membreteId, imgs);
        pdfPatientBlock(ctx);
        const ext = (hcDoc.extensiones && hcDoc.extensiones.contacto) || {};
        const extTxt = [
          (hcDoc.identificacion && hcDoc.identificacion.fnac) || ext.fechaNac ? "Fecha nac.: " + ((hcDoc.identificacion && hcDoc.identificacion.fnac) || ext.fechaNac) : "",
          ext.grupo ? "Grupo/Rh: " + ext.grupo : "",
          (hcDoc.identificacion && hcDoc.identificacion.ocupacion) || ext.ocupacion ? "Ocupación: " + ((hcDoc.identificacion && hcDoc.identificacion.ocupacion) || ext.ocupacion) : "",
          ext.tel ? "Tel.: " + ext.tel : "",
          ext.domicilio ? "Domicilio: " + ext.domicilio : "",
          ext.curp ? "CURP: " + ext.curp : "",
          ext.contacto ? "Contacto emergencia: " + ext.contacto : ""
        ].filter(Boolean).join("  ·  ");
        if (extTxt) pdfField(ctx, "Identificación complementaria (bóveda local cifrada)", extTxt);

        const mod = window.RAHC.modelo(hcDoc);
        mod.secciones.forEach((sec) => {
          if (sec.id === "identificacion" || sec.id === "firma") return;
          const head = sec.etiqueta + (sec.estadoEtiqueta ? " [" + sec.estadoEtiqueta + "]" : "");
          const linesOut = [];
          (sec.filas || []).forEach(([lbl, val]) => {
            if (val === null || val === undefined || val === "" || val === "—") return;
            linesOut.push((lbl ? lbl + ": " : "") + String(val));
          });
          if (sec.id === "exploracion" && hcDoc.extensiones && hcDoc.extensiones.exRegional) linesOut.push("Por regiones: " + hcDoc.extensiones.exRegional);
          if (sec.id === "diagnosticos" && hcDoc.extensiones && hcDoc.extensiones.dxRazonamiento) linesOut.push("Razonamiento clínico: " + hcDoc.extensiones.dxRazonamiento);
          if (sec.id === "sistemas" && hcDoc.extensiones && hcDoc.extensiones.sistemasNota) linesOut.push("Observaciones: " + hcDoc.extensiones.sistemasNota);
          if (!linesOut.length && sec.estado === "no interrogado") return;
          pdfField(ctx, head, linesOut.length ? linesOut.join("\n") : sec.estadoEtiqueta || "Sin hallazgos");
        });
        return pdfDocFinish(ctx, sigDataUrl, "NOM-004-SSA3-2012 · Historia clínica");
      }

"""

MODAL_HC_JS = r"""      /* --------------------------------------------------- v1.25 · UI Historia Clínica NOM-004 */
      let hcDxDraft = [];

      function refreshHcImcPill() {
        const res = calcImcNota($("hc-ex-peso").value, $("hc-ex-talla").value);
        const pill = $("hc-imc-pill");
        if (!pill) return;
        if (!res) { pill.textContent = "IMC: --"; pill.className = "imc-pill"; return; }
        pill.textContent = "IMC: " + res.imc + " (" + res.cat + ")";
        pill.className = "imc-pill " + res.cls;
      }

      function refreshHcItPill() {
        const res = calcIndiceTabaquico($("hc-apnp-cig").value, $("hc-apnp-anios").value);
        const pill = $("hc-it-pill");
        if (!pill) return;
        if (!res) { pill.textContent = "IT: --"; pill.className = "imc-pill"; return; }
        pill.textContent = "IT: " + res.it + " pq-año (" + res.riesgo + ")";
        pill.className = "imc-pill " + (res.it >= 15 ? "danger" : (res.it >= 5 ? "warn" : "ok"));
      }

      function renderHcSistemasGrid(valores) {
        const host = $("hc-sis-grid");
        if (!host || !window.RAHC || !Array.isArray(window.RAHC.sistemas)) return;
        const map = valores && typeof valores === "object" ? valores : {};
        host.innerHTML = "";
        window.RAHC.sistemas.forEach(([key, label]) => {
          const row = document.createElement("div");
          row.className = "hc-sist-row";
          const lbl = document.createElement("label");
          lbl.setAttribute("for", "hc-sis-item-" + key);
          lbl.textContent = label;
          const inp = document.createElement("input");
          inp.type = "text";
          inp.id = "hc-sis-item-" + key;
          inp.dataset.sisKey = key;
          inp.placeholder = "Negado / Hallazgos...";
          inp.value = map[key] ? String(map[key]) : "";
          row.appendChild(lbl);
          row.appendChild(inp);
          host.appendChild(row);
        });
      }

      function renderHcDxList() {
        const host = $("hc-dx-list");
        if (!host) return;
        host.innerHTML = "";
        hcDxDraft.forEach((dx, idx) => {
          const chip = document.createElement("span");
          chip.className = "hc-dx-chip";
          const lbl = dx.nombre + (dx.cie10 ? " (" + dx.cie10 + ")" : "");
          chip.innerHTML = `<span>${esc(lbl)}</span>`;
          const del = document.createElement("button");
          del.type = "button";
          del.className = "js-dx-del";
          del.setAttribute("aria-label", "Quitar diagnóstico");
          del.textContent = "×";
          del.onclick = () => {
            hcDxDraft.splice(idx, 1);
            renderHcDxList();
            refreshHcBadges();
          };
          chip.appendChild(del);
          host.appendChild(chip);
        });
        if ($("hc-b-dx")) $("hc-b-dx").textContent = hcDxDraft.length + (hcDxDraft.length === 1 ? " dx" : " dx");
      }

      function refreshHcBadges() {
        const pairs = [
          ["hc-ahf-est", "hc-b-ahf"], ["hc-apnp-est", "hc-b-apnp"], ["hc-app-est", "hc-b-app"],
          ["hc-ago-est", "hc-b-ago"], ["hc-sis-est", "hc-b-sis"], ["hc-ex-est", "hc-b-ex"],
          ["hc-res-est", "hc-b-res"], ["hc-plan-est", "hc-b-plan"], ["hc-pron-est", "hc-b-pron"]
        ];
        let done = 0;
        pairs.forEach(([selId, badgeId]) => {
          const sel = $(selId), b = $(badgeId);
          if (sel && b) {
            b.textContent = sel.value;
            b.className = "badge " + (sel.value === "positivo" ? "warn" : (sel.value === "negado" ? "ok" : ""));
            if (sel.value !== "no interrogado") done += 1;
          }
        });
        const hasPa = $("hc-pa-motivo").value.trim() || $("hc-pa-txt").value.trim();
        if ($("hc-b-pa")) {
          $("hc-b-pa").textContent = hasPa ? "positivo" : "no interrogado";
          $("hc-b-pa").className = "badge " + (hasPa ? "ok" : "");
        }
        if (hasPa) done += 1;
        const hasDx = $("hc-dx-est").value !== "no interrogado" || hcDxDraft.length > 0;
        if (hasDx) done += 1;
        if ($("hc-progress-badge")) $("hc-progress-badge").textContent = done + " / 11 secciones";
      }

      function loadHcFormFromPatient(pxId) {
        const px = statePacientes.find((p) => p.id === pxId);
        const existing = px ? hcForPatient(px.id) : null;
        const doc = existing || (window.RAHC && px ? window.RAHC.nuevo({
          ahoraMs: Date.now(), app: "receta", appVersion: VERSION, fichaId: px.id,
          nombre: (px.nombres + " " + px.apellidos).trim(),
          edad: px.edad || null, sexo: px.sexo || "",
          folio: formatFolioHc(stateHc.nextFolio), medico: readMedico()
        }) : {});
        const g = (id, v) => { if ($(id)) $(id).value = v == null ? "" : String(v); };
        $("hc-folio-badge").textContent = (existing && existing.folio) || formatFolioHc(stateHc.nextFolio);
        $("hc-id-badge").textContent = px ? [(px.edad ? px.edad + " a" : ""), px.sexo].filter(Boolean).join(" · ") || "Paciente" : "Paciente";
        const ext = (doc.extensiones && doc.extensiones.contacto) || {};
        g("hc-fnac", (doc.identificacion && doc.identificacion.fnac) || ext.fechaNac || (px && px.fnac) || "");
        g("hc-grupo", ext.grupo || "");
        g("hc-ocupacion", (doc.identificacion && doc.identificacion.ocupacion) || ext.ocupacion || "");
        g("hc-tel", ext.tel || (px && px.tel) || "");
        g("hc-domicilio", ext.domicilio || "");
        g("hc-curp", ext.curp || "");
        g("hc-contacto", ext.contacto || "");

        const ahf = doc.ahf || {};
        $("hc-ahf-est").value = ahf.estado || "no interrogado";
        g("hc-ahf-txt", ahf.texto || "");

        const apnp = doc.apnp || {};
        const tab = apnp.tabaquismo && typeof apnp.tabaquismo === "object" ? apnp.tabaquismo : {};
        $("hc-apnp-est").value = apnp.estado || "no interrogado";
        g("hc-apnp-tab", tab.estado || "");
        g("hc-apnp-cig", tab.cigDia != null ? tab.cigDia : "");
        g("hc-apnp-anios", tab.anios != null ? tab.anios : "");
        g("hc-apnp-alc", apnp.alcohol && typeof apnp.alcohol === "object" ? (apnp.alcohol.texto || apnp.alcohol.estado || "") : "");
        g("hc-apnp-drogas", apnp.sustancias && typeof apnp.sustancias === "object" ? (apnp.sustancias.texto || apnp.sustancias.estado || "") : "");
        g("hc-apnp-vivienda", apnp.vivienda || "");
        g("hc-apnp-inmun", apnp.inmunizaciones || "");
        g("hc-apnp-act", apnp.actividadFisica || "");
        g("hc-apnp-txt", apnp.texto || "");

        const app = doc.app || {};
        $("hc-app-est").value = app.estado || "no interrogado";
        g("hc-app-enf", Array.isArray(app.cronicos) ? app.cronicos.map((x) => (x && x.texto) || "").filter(Boolean).join("; ") : "");
        g("hc-app-qx", Array.isArray(app.quirurgicos) ? app.quirurgicos.map((x) => (x && x.texto) || x || "").filter(Boolean).join("; ") : "");
        g("hc-app-hosp", Array.isArray(app.hospitalizaciones) ? app.hospitalizaciones.map((x) => (x && x.texto) || x || "").filter(Boolean).join("; ") : "");
        const alList = app.alergias && Array.isArray(app.alergias.items) ? app.alergias.items.map((x) => (x && x.agente) || "").filter(Boolean).join(", ") : "";
        g("hc-app-aler", alList || (px ? pxAlergiasTxt(px) : ""));
        g("hc-app-transf", Array.isArray(app.transfusionales) ? app.transfusionales.map((x) => (x && x.texto) || x || "").filter(Boolean).join("; ") : "");
        g("hc-app-tx", Array.isArray(app.medicamentos) ? app.medicamentos.map((x) => (x && x.nombre) || "").filter(Boolean).join("; ") : "");
        g("hc-app-txt", app.texto || "");

        const ago = doc.ago || {};
        $("hc-ago-est").value = ago.estado || (px && px.sexo === "M" ? "no aplica" : "no interrogado");
        g("hc-ago-men", ago.menarca != null ? ago.menarca : "");
        g("hc-ago-fum", ago.fum || "");
        g("hc-ago-mpf", ago.mpf || "");
        g("hc-ago-g", ago.g != null ? ago.g : "");
        g("hc-ago-p", ago.p != null ? ago.p : "");
        g("hc-ago-c", ago.c != null ? ago.c : "");
        g("hc-ago-a", ago.a != null ? ago.a : "");
        g("hc-ago-cit", [ago.citologia, ago.texto].filter(Boolean).join("\n"));

        const pa = doc.padecimientoActual || {};
        const es = doc.estadoSecciones && typeof doc.estadoSecciones === "object" ? doc.estadoSecciones : {};
        const paExt = (doc.extensiones && doc.extensiones.pa) || {};
        g("hc-pa-motivo", paExt.motivo != null ? paExt.motivo : "");
        g("hc-pa-evol", paExt.evolucion != null ? paExt.evolucion : (pa.inicio || ""));
        g("hc-pa-txt", paExt.texto != null ? paExt.texto : (pa.texto || ""));

        const sis = doc.sistemas && typeof doc.sistemas === "object" ? doc.sistemas : {};
        const sisMap = {};
        if (window.RAHC && Array.isArray(window.RAHC.sistemas)) {
          window.RAHC.sistemas.forEach(([sk]) => {
            if (sis[sk] && sis[sk].texto) sisMap[sk] = sis[sk].texto;
          });
        }
        $("hc-sis-est").value = (doc.extensiones && doc.extensiones.sistemasEstado) || "no interrogado";
        renderHcSistemasGrid(sisMap);
        g("hc-sis-txt", (doc.extensiones && doc.extensiones.sistemasNota) || "");

        const ex = doc.exploracion || {};
        const sg = ex.signos || {};
        $("hc-ex-est").value = es.exploracion || "no interrogado";
        g("hc-ex-hab", ex.habitus || "");
        const taVal = sg.taS != null || sg.taD != null ? (sg.taS != null ? sg.taS : "--") + "/" + (sg.taD != null ? sg.taD : "--") : ((doc.extensiones && doc.extensiones.taTexto) || "");
        g("hc-ex-ta", taVal);
        g("hc-ex-fc", sg.fc != null ? sg.fc : "");
        g("hc-ex-fr", sg.fr != null ? sg.fr : "");
        g("hc-ex-temp", sg.temp_c != null ? sg.temp_c : "");
        g("hc-ex-sat", sg.spo2 != null ? sg.spo2 : "");
        g("hc-ex-glu", sg.glucosa_mgdl != null ? sg.glucosa_mgdl : "");
        g("hc-ex-peso", sg.peso_kg != null ? sg.peso_kg : (px && px.peso ? px.peso : ""));
        g("hc-ex-talla", sg.talla_cm != null ? sg.talla_cm : (px && px.talla ? px.talla : ""));
        g("hc-ex-reg", (doc.extensiones && doc.extensiones.exRegional) || "");

        const resArr = Array.isArray(doc.resultadosPrevios) ? doc.resultadosPrevios : [];
        const resLab = resArr.filter((r) => r && /lab/i.test(r.estudio || "")).map((r) => r.resultado).join("\n");
        const resImg = resArr.filter((r) => r && !/lab/i.test(r.estudio || "")).map((r) => r.resultado).join("\n");
        $("hc-res-est").value = es.resultadosPrevios || "no interrogado";
        g("hc-res-lab", resLab);
        g("hc-res-img", resImg);

        const dxArr = Array.isArray(doc.diagnosticos) ? doc.diagnosticos : [];
        $("hc-dx-est").value = es.diagnosticos || (dxArr.length ? "positivo" : "no interrogado");
        hcDxDraft = dxArr.map((x) => ({
          nombre: (x && x.texto) || "",
          cie10: (x && x.cie10 && x.cie10.codigo) || "",
          certeza: (x && x.certeza) || "presuntivo"
        }));
        g("hc-dx-input", "");
        g("hc-dx-cie10", "");
        g("hc-dx-txt", (doc.extensiones && doc.extensiones.dxRazonamiento) || "");
        renderHcDxList();

        const plan = doc.plan || {};
        $("hc-plan-est").value = es.plan || "no interrogado";
        g("hc-plan-meds", plan.tratamiento || "");
        g("hc-plan-estudios", plan.estudios || "");
        g("hc-plan-indic", plan.texto || "");

        const pron = doc.pronostico || {};
        $("hc-pron-est").value = es.pronostico || "no interrogado";
        g("hc-pron-txt", pron.texto || "");

        refreshHcImcPill();
        refreshHcItPill();
        refreshHcBadges();
      }

      function readHcForm() {
        const v = (id) => ($(id) ? $(id).value.trim() : "");
        const num = (id) => { const s = v(id); if (!s) return null; const n = Number(s); return Number.isFinite(n) ? n : null; };
        const sisEst = $("hc-sis-est").value;
        const sisObj = {};
        let anySisTxt = false;
        document.querySelectorAll("#hc-sis-grid [data-sis-key]").forEach((inp) => {
          const val = inp.value.trim();
          if (val) anySisTxt = true;
          sisObj[inp.dataset.sisKey] = {
            estado: val ? "positivo" : (sisEst === "negado" ? "negado" : "no interrogado"),
            texto: val
          };
        });
        const pendingDx = v("hc-dx-input");
        const dxItems = hcDxDraft.slice();
        if (pendingDx) dxItems.push({ nombre: pendingDx, cie10: v("hc-dx-cie10"), certeza: "presuntivo" });
        const dxCanonical = dxItems.map((x, idx) => ({
          texto: x.nombre,
          cie10: { codigo: x.cie10 || "", texto: x.nombre },
          tipo: idx === 0 ? "principal" : "secundario",
          certeza: x.certeza || "presuntivo"
        }));
        const cigs = num("hc-apnp-cig"), anios = num("hc-apnp-anios");
        const itObj = calcIndiceTabaquico(cigs, anios);
        const tabEstTxt = v("hc-apnp-tab") || (cigs > 0 && anios > 0 ? "Activo" : "");
        const autoEst = (selEst, hasData) => (selEst === "no interrogado" && hasData ? "positivo" : selEst);

        const ahfHas = Boolean(v("hc-ahf-txt"));
        const apnpHas = Boolean(tabEstTxt || cigs || anios || v("hc-apnp-alc") || v("hc-apnp-drogas") || v("hc-apnp-vivienda") || v("hc-apnp-inmun") || v("hc-apnp-act") || v("hc-apnp-txt"));
        const enf = v("hc-app-enf"), qx = v("hc-app-qx"), hosp = v("hc-app-hosp"), aler = v("hc-app-aler"), transf = v("hc-app-transf"), tx = v("hc-app-tx"), appTxt = v("hc-app-txt");
        const appHas = Boolean(enf || qx || hosp || aler || transf || tx || appTxt);
        const agoHas = Boolean(v("hc-ago-men") || v("hc-ago-fum") || v("hc-ago-mpf") || v("hc-ago-cit") || v("hc-ago-g") || v("hc-ago-p") || v("hc-ago-c") || v("hc-ago-a"));
        const paMot = v("hc-pa-motivo"), paEv = v("hc-pa-evol"), paTxt = v("hc-pa-txt");
        const paHas = Boolean(paMot || paEv || paTxt);

        const taRaw = v("hc-ex-ta");
        const taParts = taRaw.match(/^(\d{2,3})\s*\/\s*(\d{2,3})$/);
        const pesoKg = num("hc-ex-peso"), tallaCm = num("hc-ex-talla");
        const imcCalc = window.RAHC ? window.RAHC.calcIMC(pesoKg, tallaCm) : null;
        const exReg = v("hc-ex-reg"), exHab = v("hc-ex-hab");
        const exHas = Boolean(taRaw || num("hc-ex-fc") || num("hc-ex-fr") || num("hc-ex-temp") || num("hc-ex-sat") || num("hc-ex-glu") || pesoKg || tallaCm || exHab || exReg);

        const resLab = v("hc-res-lab"), resImg = v("hc-res-img"), todayStr = new Date().toISOString().slice(0, 10);
        const resArr = [];
        if (resLab) resArr.push({ fecha: todayStr, estudio: "Laboratorio", resultado: resLab });
        if (resImg) resArr.push({ fecha: todayStr, estudio: "Gabinete e imagen", resultado: resImg });
        const dxRaz = v("hc-dx-txt");
        const planMeds = v("hc-plan-meds"), planEst = v("hc-plan-estudios"), planInd = v("hc-plan-indic");
        const planHas = Boolean(planMeds || planEst || planInd);
        const pronTxt = v("hc-pron-txt");
        const sisFinalEst = anySisTxt && sisEst === "no interrogado" ? "positivo" : sisEst;

        return {
          identificacion: { fnac: v("hc-fnac"), ocupacion: v("hc-ocupacion"), extendida: null },
          ahf: { estado: autoEst($("hc-ahf-est").value, ahfHas), items: [], texto: v("hc-ahf-txt") },
          apnp: {
            estado: autoEst($("hc-apnp-est").value, apnpHas),
            tabaquismo: { estado: tabEstTxt, cigDia: cigs, anios: anios, it: itObj ? itObj.it : null },
            alcohol: { estado: v("hc-apnp-alc") ? "positivo" : "", texto: v("hc-apnp-alc") },
            sustancias: { estado: v("hc-apnp-drogas") ? "positivo" : "", texto: v("hc-apnp-drogas") },
            vivienda: v("hc-apnp-vivienda"), alimentacion: "", actividadFisica: v("hc-apnp-act"),
            inmunizaciones: v("hc-apnp-inmun"), zoonosis: "", texto: v("hc-apnp-txt")
          },
          app: {
            estado: autoEst($("hc-app-est").value, appHas),
            cronicos: enf ? [{ texto: enf, cie10: { codigo: "", texto: "" }, desde: "", tratamiento: "" }] : [],
            quirurgicos: qx ? [{ texto: qx, fecha: "", detalle: "" }] : [],
            traumaticos: [],
            transfusionales: transf ? [{ texto: transf, fecha: "", detalle: "" }] : [],
            hospitalizaciones: hosp ? [{ texto: hosp, fecha: "", detalle: "" }] : [],
            alergias: { estado: aler && !/^negad/i.test(aler) ? "positivo" : (aler ? "negadas" : "no interrogado"), items: aler && !/^negad/i.test(aler) ? [{ agente: aler, reaccion: "", gravedad: "" }] : [] },
            medicamentos: tx ? [{ nombre: tx, dosis: "", via: "", frecuencia: "" }] : [],
            texto: appTxt
          },
          ago: {
            estado: autoEst($("hc-ago-est").value, agoHas), menarca: num("hc-ago-men"), ritmo: "", fum: v("hc-ago-fum"),
            ivsa: null, g: num("hc-ago-g"), p: num("hc-ago-p"), c: num("hc-ago-c"), a: num("hc-ago-a"), e: null,
            mpf: v("hc-ago-mpf"), citologia: v("hc-ago-cit"), mastografia: "", menopausia: null, texto: ""
          },
          padecimientoActual: { inicio: paEv, texto: [paMot, paTxt].filter(Boolean).join("\n") },
          sistemas: sisObj,
          exploracion: {
            signos: {
              taS: taParts ? Number(taParts[1]) : null, taD: taParts ? Number(taParts[2]) : null,
              fc: num("hc-ex-fc"), fr: num("hc-ex-fr"), temp_c: num("hc-ex-temp"), spo2: num("hc-ex-sat"),
              glucosa_mgdl: num("hc-ex-glu"), peso_kg: pesoKg, talla_cm: tallaCm, imc: imcCalc
            },
            habitus: exHab, cabeza: "", cuello: "", torax: "", abdomen: "", genitales: "", extremidades: "", neurologico: "", piel: ""
          },
          resultadosPrevios: resArr,
          diagnosticos: dxCanonical,
          plan: { texto: planInd, estudios: planEst, interconsultas: "", tratamiento: planMeds },
          pronostico: { vida: "", funcion: "", texto: pronTxt },
          estadoSecciones: {
            padecimientoActual: paHas ? "positivo" : "no interrogado",
            exploracion: autoEst($("hc-ex-est").value, exHas),
            resultadosPrevios: autoEst($("hc-res-est").value, resArr.length > 0),
            diagnosticos: dxCanonical.length || dxRaz ? "positivo" : $("hc-dx-est").value,
            plan: autoEst($("hc-plan-est").value, planHas),
            pronostico: autoEst($("hc-pron-est").value, Boolean(pronTxt))
          },
          extensiones: {
            contacto: {
              fechaNac: v("hc-fnac"), grupo: v("hc-grupo"), ocupacion: v("hc-ocupacion"),
              tel: v("hc-tel"), domicilio: v("hc-domicilio"), curp: v("hc-curp"), contacto: v("hc-contacto")
            },
            pa: { motivo: paMot, evolucion: paEv, texto: paTxt },
            sistemasEstado: sisFinalEst,
            sistemasNota: v("hc-sis-txt"),
            taTexto: taRaw,
            exRegional: exReg,
            dxRazonamiento: dxRaz
          }
        };
      }

      function openHc(preferPxId) {
        if (!docUiReady()) return;
        const pid = preferPxId || expPxId || activePxId;
        fillPxSelect($("hc-px"), pid);
        loadHcFormFromPatient($("hc-px").value);
        $("modal-hc").classList.add("open");
      }

      if ($("btn-go-hc")) $("btn-go-hc").addEventListener("click", () => openHc(null));
      if ($("btn-exp-hc")) $("btn-exp-hc").addEventListener("click", () => openHc(expPxId));
      $("btn-hc-close").addEventListener("click", () => $("modal-hc").classList.remove("open"));
      $("btn-hc-cancel").addEventListener("click", () => $("modal-hc").classList.remove("open"));
      $("hc-px").addEventListener("change", () => loadHcFormFromPatient($("hc-px").value));
      $("hc-ex-peso").addEventListener("input", refreshHcImcPill);
      $("hc-ex-talla").addEventListener("input", refreshHcImcPill);
      $("hc-apnp-cig").addEventListener("input", refreshHcItPill);
      $("hc-apnp-anios").addEventListener("input", refreshHcItPill);
      document.querySelectorAll("#hc-jump-bar [data-hcjump]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const target = $(btn.dataset.hcjump);
          if (!target) return;
          target.open = true;
          target.scrollIntoView({ behavior: "smooth", block: "nearest" });
        });
      });
      document.querySelectorAll("#modal-hc .js-hc-est, #hc-pa-motivo, #hc-pa-txt").forEach((el) => {
        el.addEventListener("change", refreshHcBadges);
      });
      $("btn-hc-dx-add").addEventListener("click", () => {
        const nom = $("hc-dx-input").value.trim();
        const code = $("hc-dx-cie10").value.trim();
        if (!nom) { showToast("Escribe un diagnóstico antes de agregar."); return; }
        hcDxDraft.push({ nombre: nom, cie10: code, certeza: "presuntivo" });
        $("hc-dx-input").value = "";
        $("hc-dx-cie10").value = "";
        if ($("hc-dx-est").value === "no interrogado") $("hc-dx-est").value = "positivo";
        renderHcDxList();
        refreshHcBadges();
      });

      async function handleSaveHc(emitPdf) {
        if (!vaultDek) { showToast("Inicia sesión primero."); return; }
        const px = statePacientes.find((p) => p.id === $("hc-px").value);
        if (!px) { showToast("Selecciona un paciente."); return; }
        const payload = readHcForm();
        try {
          const saved = await saveHcRecord(px, payload);
          if (emitPdf) {
            const pdf = buildHcPdfDoc(saved, px, stateFirma, readMembrete(), stateImgs);
            pdf.save((saved.folio || "HC-000001") + ".pdf");
          }
          activePxId = px.id;
          $("modal-hc").classList.remove("open");
          renderAll();
          showToast(`Historia clínica ${saved.folio} guardada cifrada.`);
        } catch (e) {
          showToast(e.message || "No se pudo guardar la historia clínica.");
        }
      }
      $("btn-hc-save").addEventListener("click", () => handleSaveHc(true));
      $("btn-hc-save-only").addEventListener("click", () => handleSaveHc(false));"""

NEW_TESTS_110_114 = r"""        /* v1.25 · Fase 2 Expediente: Historia clínica NOM-004 (RAHC 1.0.0) */
        t("110. v1.25: núcleo RAHC 1.0.0 cargado y cálculo de Índice Tabáquico exacto", () => {
          const eng = window.RAHC;
          const it10 = calcIndiceTabaquico(20, 10);
          const it25 = calcIndiceTabaquico(25, 20);
          const imc = eng && eng.calcIMC(70, 170);
          return !!eng && eng.VERSION === "1.0.0" && Array.isArray(eng.sistemas) && eng.sistemas.length === 11 &&
            !!it10 && it10.it === 10 && it10.riesgo === "moderado" &&
            !!it25 && it25.it === 25 && it25.riesgo === "muy alto EPOC/CA" &&
            imc === 24.2 && calcIndiceTabaquico(0, 10) === null;
        });

        await ta("111. v1.25: guarda Historia clínica cifrada en ra_v1_receta_hc (HC-000001) y RAHC.validar ok", () => scratch("clave-hc-111-segura", async () => {
          await createVault("clave-hc-111-segura");
          const px = normalizePaciente({ id: "px_hc1", nombres: "Lucía", apellidos: "Mendoza", edad: 42, sexo: "F", alergias: "Negadas", peso: 66, talla: 162 });
          await persistSection("pacientes", [px]);
          statePacientes = [px];
          const saved = await saveHcRecord(px, {
            ahf: { estado: "positivo", items: [], texto: "Madre con DM2" },
            apnp: { estado: "positivo", tabaquismo: { estado: "Exfumadora", cigDia: 20, anios: 10, it: 10 }, alcohol: { estado: "negado", texto: "" }, sustancias: { estado: "negado", texto: "" }, vivienda: "Urbana", alimentacion: "", inmunizaciones: "Completas", actividadFisica: "Caminata", zoonosis: "", texto: "" },
            app: { estado: "negado", cronicos: [], quirurgicos: [], traumaticos: [], transfusionales: [], hospitalizaciones: [], alergias: { estado: "negadas", items: [] }, medicamentos: [], texto: "Sin crónicos" },
            padecimientoActual: { inicio: "7 días", texto: "Dolor lumbar 111\nSecuencia clínica confidencial SECRET_HC_111" },
            diagnosticos: [{ texto: "Lumbago no especificado", cie10: { codigo: "M54.5", texto: "Lumbago no especificado" }, tipo: "principal", certeza: "presuntivo" }],
            estadoSecciones: { padecimientoActual: "positivo", diagnosticos: "positivo" }
          });
          const rawLs = localStorage.getItem(RK("hc")) || "";
          const checkVal = window.RAHC.validar(saved);
          const stats = hcCompletionStats(saved);
          stateHc = { nextFolio: 1, items: {} };
          await unlockVault("clave-hc-111-segura", false);
          const recov = hcForPatient("px_hc1");
          return checkVal.ok && Object.keys((saved.extra && saved.extra.conflictos) || {}).length === 0 &&
            saved.folio === "HC-000001" && saved.identificacion.extendida === null &&
            saved.firma.metodo === "ninguna" && stats.respondidas === 5 &&
            rawLs.length > 40 && !/SECRET_HC_111|M54\.5|Lumbago/i.test(rawLs) &&
            !!recov && recov.folio === "HC-000001" && /Dolor lumbar 111/.test(recov.padecimientoActual.texto);
        }));

        t("112. v1.25: buildHcPdfDoc genera PDF multipágina válido con modelo NOM-004 y sin firma embebida inválida", () => {
          if (!window.RAHC || !window.jspdf) return false;
          const m = { nombre: "Dra. Elena Ruiz", tituloProf: "Médica Cirujana", cedula: "11223344", especialidad: "Medicina General", cedulaEsp: "", titulo: "UNAM", unidad: "Consultorio", domicilio: "Centro", tel: "4450000000" };
          const px = { id: "px_pdf", nombres: "Carlos", apellidos: "Ruiz", edad: 50, sexo: "M", peso: 82, alergias: "Negadas", identificacion: { iniciales: "CR" } };
          const largo = Array(28).fill("Hallazgo evolutivo detallado en múltiples sistemas para verificar salto automático de página en jsPDF.").join(" ");
          const doc = window.RAHC.nuevo({ ahoraMs: Date.now(), app: "receta", appVersion: VERSION, fichaId: "px_pdf", nombre: "Carlos Ruiz", iniciales: "CR", edad: 50, sexo: "M", folio: "HC-000001", medico: m });
          doc.ahf.estado = "positivo"; doc.ahf.texto = largo;
          doc.apnp.estado = "positivo"; doc.apnp.tabaquismo = { estado: "Activo", cigDia: 15, anios: 20, it: 15 }; doc.apnp.texto = largo;
          doc.app.estado = "positivo"; doc.app.texto = largo;
          doc.padecimientoActual = { inicio: "2 meses", texto: largo };
          doc.exploracion.habitus = largo; doc.exploracion.torax = largo;
          doc.exploracion.signos = Object.assign(doc.exploracion.signos, { taS: 128, taD: 82, fc: 74, peso_kg: 82, talla_cm: 175 });
          doc.plan = { texto: largo, estudios: "BH, QS, HbA1c", interconsultas: "", tratamiento: largo };
          doc.estadoSecciones = { padecimientoActual: "positivo", exploracion: "positivo", resultadosPrevios: "no interrogado", diagnosticos: "no interrogado", plan: "positivo", pronostico: "no interrogado" };
          const pdf = buildHcPdfDoc(doc, px, null, "marino", {});
          return !!pdf && pdf.getNumberOfPages() >= 2 && pdf.output("arraybuffer").byteLength > 1500;
        });

        t("113. v1.25: timeline del expediente integra tipoEv 'hc' y filtra por 'hc'", () => {
          const fakeHc = window.RAHC.nuevo({ ahoraMs: Date.now(), app: "receta", appVersion: VERSION, fichaId: "px_t", nombre: "Ana", iniciales: "AN", edad: 30, sexo: "F", folio: "HC-000001" });
          fakeHc.actualizada = "2026-04-02T12:00:00.000Z";
          fakeHc.padecimientoActual = { inicio: "3 d", texto: "Cefalea tensional" };
          fakeHc.estadoSecciones.padecimientoActual = "positivo";
          const src = {
            hc: { px_t: fakeHc },
            notas: [{ folio: "N-000001", fecha: "2026-04-01", hora: "10:00", creada: "2026-04-01T10:00:00Z", paciente: { id: "px_t" }, tipo: "Consulta externa", diagnostico: "Cefalea", estado: "emitida" }],
            recetas: [{ folio: "R-000001", fecha: "2026-04-01", hora: "10:05", creada: "2026-04-01T10:05:00Z", paciente: { id: "px_t" }, items: [{ gen: "Paracetamol" }], diagnostico: "Cefalea", estado: "emitida" }],
            estudios: [], refs: [], agenda: []
          };
          const all = buildPatientTimeline("px_t", "todo", src);
          const onlyHc = buildPatientTimeline("px_t", "hc", src);
          return all.length === 3 && all[0].tipoEv === "hc" && all[0].folio === "HC-000001" &&
            onlyHc.length === 1 && onlyHc[0].tipoEv === "hc";
        });

        await ta("114. v1.25: UI #modal-hc (CIE-10 conectado en #hc-dx-input) y respaldo cifrado a-v2 conserva ra_v1_receta_hc", () => scratch("clave-hc-114-segura", async () => {
          await createVault("clave-hc-114-segura");
          const px = normalizePaciente({ id: "px_bkhc", nombres: "Rosa", apellidos: "Salinas", edad: 29, sexo: "F", peso: 60, talla: 165 });
          await persistSection("pacientes", [px]);
          statePacientes = [px];
          await saveHcRecord(px, {
            padecimientoActual: { inicio: "1 mes", texto: "Control prenatal HC" },
            diagnosticos: [{ texto: "Supervisión de embarazo normal", cie10: { codigo: "Z34", texto: "Supervisión de embarazo normal" }, tipo: "principal", certeza: "definitivo" }],
            estadoSecciones: { padecimientoActual: "positivo", diagnosticos: "positivo" }
          });
          const env = await exportRecetaBackup("respaldo-hc-114");
          localStorage.removeItem(RK("hc"));
          stateHc = { nextFolio: 1, items: {} };
          await importRecetaBackup(env, "respaldo-hc-114");
          await unlockVault("clave-hc-114-segura", false);
          const rec = hcForPatient("px_bkhc");
          return $("hc-dx-input").dataset.cie10Attached === "1" && !!$("modal-hc") && !!$("btn-exp-hc") &&
            !!$("hc-apnp-cig") && !!$("hc-ex-peso") &&
            !!rec && rec.folio === "HC-000001" && Array.isArray(rec.diagnosticos) &&
            !!rec.diagnosticos[0] && rec.diagnosticos[0].cie10 && rec.diagnosticos[0].cie10.codigo === "Z34";
        }));"""


def patch_receta_html() -> None:
    p = ROOT / "apps" / "receta" / "index.html"
    s = p.read_text(encoding="utf-8")

    # 1. Version strings
    s = replace_exact(
        s,
        "/* Recetario v1.24 · Expediente clínico y Recetario · Tema Base44 (Resident Assist, 100 % offline, sin IA) */",
        "/* Recetario v1.25 · Expediente clínico, HC NOM-004 y Recetario · Tema Base44 (Resident Assist, 100 % offline, sin IA) */",
        "css banner",
    )
    s = replace_exact(s, "<h1>Recetario <span class=\"spec-pill\">v1.24</span></h1>", "<h1>Recetario <span class=\"spec-pill\">v1.25</span></h1>", "h1 version")
    s = replace_exact(s, "<h3>Autodiagnóstico determinístico (109 pruebas)</h3>", "<h3>Autodiagnóstico determinístico (114 pruebas)</h3>", "selftest h3")
    s = replace_exact(s, '<svg class="ic gold"><use href="#i-check"/></svg> Ejecutar pruebas (109)</button>', '<svg class="ic gold"><use href="#i-check"/></svg> Ejecutar pruebas (114)</button>', "selftest btn")
    s = replace_exact(s, '      const VERSION = "1.24";', '      const VERSION = "1.25";', "const VERSION")

    # 2. CSS
    s = replace_exact(
        s,
        "    .nota-adenda-box {\n      margin-top: 6px; padding: 8px 10px; border-radius: 10px; border: 1px dashed var(--gold-line);\n      background: var(--gold-soft); font-size: 12.5px; color: var(--text);\n    }\n  </style>",
        CSS_V125,
        "css v1.25",
    )

    # 3. Inicio button + Historial tab pill + Expediente modal actions/filter + #modal-hc + script tag
    s = replace_exact(
        s,
        '          <div class="btn-duo">\n            <button type="button" class="btn btn-secondary" id="btn-go-estudios"><svg class="ic"><use href="#i-pdf"/></svg> Solicitud de estudios</button>\n            <button type="button" class="btn btn-secondary" id="btn-go-ref"><svg class="ic"><use href="#i-pdf"/></svg> Hoja de referencia</button>\n          </div>',
        '          <div class="btn-duo">\n            <button type="button" class="btn btn-secondary" id="btn-go-estudios"><svg class="ic"><use href="#i-pdf"/></svg> Solicitud de estudios</button>\n            <button type="button" class="btn btn-secondary" id="btn-go-ref"><svg class="ic"><use href="#i-pdf"/></svg> Hoja de referencia</button>\n          </div>\n          <button type="button" class="btn btn-secondary" id="btn-go-hc"><svg class="ic"><use href="#i-pdf"/></svg> Historia clínica (NOM-004)</button>',
        "inicio btn-go-hc",
    )
    s = replace_exact(
        s,
        '            <button type="button" class="pill active" data-kind="recetas">Recetas</button>\n            <button type="button" class="pill" data-kind="notas">Notas</button>',
        '            <button type="button" class="pill active" data-kind="recetas">Recetas</button>\n            <button type="button" class="pill" data-kind="notas">Notas</button>\n            <button type="button" class="pill" data-kind="hc">Hist. clínica</button>',
        "hist kind hc",
    )
    s = replace_exact(
        s,
        '      <div class="exp-actions">\n        <button type="button" class="btn btn-primary btn-sm" id="btn-exp-nota"><svg class="ic"><use href="#i-plus"/></svg> Nota SOAP</button>',
        '      <div class="exp-actions">\n        <button type="button" class="btn btn-primary btn-sm" id="btn-exp-nota"><svg class="ic"><use href="#i-plus"/></svg> Nota SOAP</button>\n        <button type="button" class="btn btn-secondary btn-sm" id="btn-exp-hc">Historia clínica</button>',
        "exp actions hc",
    )
    s = replace_exact(
        s,
        '        <button type="button" class="pill active" data-efilt="todo">Todo</button>\n        <button type="button" class="pill" data-efilt="nota">Notas</button>',
        '        <button type="button" class="pill active" data-efilt="todo">Todo</button>\n        <button type="button" class="pill" data-efilt="hc">Hist. clínica</button>\n        <button type="button" class="pill" data-efilt="nota">Notas</button>',
        "exp filter hc",
    )
    s = replace_exact(
        s,
        '  <!-- MODAL v1.24: ADENDA A NOTA CLÍNICA -->\n  <div class="modal-backdrop" id="modal-nota-adenda">\n    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="adenda-title">\n      <div class="modal-head">\n        <h3 id="adenda-title">Agregar adenda a nota</h3>\n        <button type="button" class="icon-round" id="btn-adenda-close" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button>\n      </div>\n      <p class="muted" id="adenda-folio">Folio N-000001 · El texto original emitido permanece intacto.</p>\n      <div><label class="mini-label" for="adenda-texto">Texto de la adenda / aclaración *</label><textarea id="adenda-texto" placeholder="Resultado revisado, aclaración clínica o ajuste..."></textarea></div>\n      <div class="btn-duo">\n        <button type="button" class="btn btn-primary" id="btn-adenda-save">Guardar adenda cifrada</button>\n        <button type="button" class="btn btn-secondary" id="btn-adenda-cancel">Cancelar</button>\n      </div>\n    </div>\n  </div>',
        HTML_MODAL_HC,
        "modal hc html",
    )
    s = replace_exact(
        s,
        '  <script src="../../core/ra-core-1.1.js"></script>\n  <script src="../../core/ra-cie10-1.0.js"></script>',
        '  <script src="../../core/ra-core-1.1.js"></script>\n  <script src="../../core/ra-cie10-1.0.js"></script>\n  <script src="../../core/ra-hc-1.0.js"></script>',
        "script src ra-hc-1.0.js",
    )

    # 4. State & Vault lifecycle
    s = replace_exact(
        s,
        '      let stateNotas = { nextFolio: 1, items: [] }; // v1.24 · ra_v1_receta_notas (cifrada)',
        '      let stateNotas = { nextFolio: 1, items: [] }; // v1.24 · ra_v1_receta_notas (cifrada)\n      let stateHc = { nextFolio: 1, items: {} }; // v1.25 · ra_v1_receta_hc (cifrada, NOM-004)',
        "stateHc var",
    )
    s = replace_exact(
        s,
        '        return [RK("boveda"), RK("pacientes"), RK("recetas"), RK("firma"), RK("imgs"), RK("estudios"), RK("referencias"), RK("agenda"), RK("plantillas"), RK("notas")];',
        '        return [RK("boveda"), RK("pacientes"), RK("recetas"), RK("firma"), RK("imgs"), RK("estudios"), RK("referencias"), RK("agenda"), RK("plantillas"), RK("notas"), RK("hc")];',
        "vaultKeyList",
    )
    s = replace_exact(
        s,
        '        let wrapPass, wrapRec, dek, encPx, encRx, encSig, encImgs, encEst, encRef, encAg, encTpl, encNotas, pinTok = null;',
        '        let wrapPass, wrapRec, dek, encPx, encRx, encSig, encImgs, encEst, encRef, encAg, encTpl, encNotas, encHc, pinTok = null;',
        "createVault decl",
    )
    s = replace_exact(
        s,
        '          encNotas = await encryptSection("notas", { nextFolio: 1, items: [] }, dek, vId);',
        '          encNotas = await encryptSection("notas", { nextFolio: 1, items: [] }, dek, vId);\n          encHc = await encryptSection("hc", { nextFolio: 1, items: {} }, dek, vId);',
        "createVault encHc",
    )
    s = replace_exact(
        s,
        '          safeSet(RK("notas"), encNotas);',
        '          safeSet(RK("notas"), encNotas);\n          safeSet(RK("hc"), encHc);',
        "createVault safeSet hc",
    )
    s = replace_exact(
        s,
        '        statePlantillas = { items: [] };\n        stateNotas = { nextFolio: 1, items: [] };',
        '        statePlantillas = { items: [] };\n        stateNotas = { nextFolio: 1, items: [] };\n        stateHc = { nextFolio: 1, items: {} };',
        "createVault stateHc",
    )
    s = replace_exact(
        s,
        '        const notas = await decryptSection("notas", localStorage.getItem(RK("notas")), dek, meta.vaultId, { nextFolio: 1, items: [] });',
        '        const notas = await decryptSection("notas", localStorage.getItem(RK("notas")), dek, meta.vaultId, { nextFolio: 1, items: [] });\n        const hcRaw = await decryptSection("hc", localStorage.getItem(RK("hc")), dek, meta.vaultId, { nextFolio: 1, items: {} });',
        "openWithRawDek decrypt hc",
    )
    s = replace_exact(
        s,
        '        stateNotas = normalizeDocState(notas);',
        '        stateNotas = normalizeDocState(notas);\n        stateHc = normalizeHcState(hcRaw);',
        "openWithRawDek stateHc",
    )
    s = replace_exact(
        s,
        '        stateNotas = { nextFolio: 1, items: [] }; expPxId = null; expFilter = "todo"; adendaFolio = null;',
        '        stateNotas = { nextFolio: 1, items: [] }; stateHc = { nextFolio: 1, items: {} }; expPxId = null; expFilter = "todo"; adendaFolio = null;',
        "lockVault reset stateHc",
    )
    s = replace_exact(
        s,
        '        ["modal-estudios", "modal-referencia", "modal-agenda", "modal-cita-acc", "modal-cita", "modal-expediente", "modal-nota", "modal-nota-adenda"].forEach((id) => { const m = $(id); if (m) m.classList.remove("open"); });',
        '        ["modal-estudios", "modal-referencia", "modal-agenda", "modal-cita-acc", "modal-cita", "modal-expediente", "modal-nota", "modal-nota-adenda", "modal-hc"].forEach((id) => { const m = $(id); if (m) m.classList.remove("open"); });',
        "lockVault close modal-hc",
    )

    # 5. HC helpers + timeline
    s = replace_exact(
        s,
        '      function evTsFrom(rec, fecha, hora) {',
        HC_HELPERS_JS + '      function evTsFrom(rec, fecha, hora) {',
        "insert HC_HELPERS_JS",
    )
    s = replace_exact(
        s,
        '        const d = src || {\n          notas: stateNotas.items, recetas: stateRecetas.items,\n          estudios: stateEstudios.items, refs: stateRefs.items, agenda: stateAgenda.items\n        };\n        const out = [];',
        '        const d = src || {\n          hc: stateHc.items, notas: stateNotas.items, recetas: stateRecetas.items,\n          estudios: stateEstudios.items, refs: stateRefs.items, agenda: stateAgenda.items\n        };\n        const out = [];\n        const hcDoc = d.hc && typeof d.hc === "object" ? d.hc[pxId] : null;\n        if (hcDoc) {\n          const hIso = String(hcDoc.actualizada || hcDoc.creada || "");\n          const hF = hIso.slice(0, 10), hH = hIso.slice(11, 16);\n          const st = hcCompletionStats(hcDoc);\n          const dx1 = Array.isArray(hcDoc.diagnosticos) && hcDoc.diagnosticos[0] ? hcDoc.diagnosticos[0].texto + (hcDoc.diagnosticos[0].cie10 && hcDoc.diagnosticos[0].cie10.codigo ? " (" + hcDoc.diagnosticos[0].cie10.codigo + ")" : "") : "";\n          const hSg = hcDoc.exploracion && hcDoc.exploracion.signos;\n          const hImc = hSg && window.RAHC ? window.RAHC.calcIMC(hSg.peso_kg, hSg.talla_cm) : null;\n          const paMot = (hcDoc.extensiones && hcDoc.extensiones.pa && hcDoc.extensiones.pa.motivo) || (hcDoc.padecimientoActual && hcDoc.padecimientoActual.texto) || "";\n          out.push({\n            tipoEv: "hc", ts: evTsFrom({ creada: hIso }, hF, hH), fecha: hF, hora: hH,\n            folio: hcDoc.folio || "HC-000001",\n            titulo: `Historia clínica NOM-004 (${st.respondidas}/${st.total} secciones)` + (dx1 ? " · " + dx1 : ""),\n            resumen: [paMot, hImc ? "IMC " + hImc : ""].filter(Boolean).join(" — "),\n            estado: "registrada", raw: hcDoc\n          });\n        }',
        "buildPatientTimeline hc",
    )

    # 6. Pacientes card button + Historial HC + Expediente badge/event + #modal-hc UI wiring
    s = replace_exact(
        s,
        '              <button type="button" class="btn btn-secondary btn-sm js-px-nota">Nota</button>\n              <button type="button" class="btn btn-secondary btn-sm js-px-edit">Editar</button>',
        '              <button type="button" class="btn btn-secondary btn-sm js-px-nota">Nota</button>\n              <button type="button" class="btn btn-secondary btn-sm js-px-hc">HC</button>\n              <button type="button" class="btn btn-secondary btn-sm js-px-edit">Editar</button>',
        "px card btn hc",
    )
    s = replace_exact(
        s,
        '          el.querySelector(".js-px-nota").onclick = () => { activePxId = p.id; openNota(null, p.id); };\n          el.querySelector(".js-px-edit").onclick = () => { activePxId = p.id; fillPxForm(p); renderAll(); };',
        '          el.querySelector(".js-px-nota").onclick = () => { activePxId = p.id; openNota(null, p.id); };\n          el.querySelector(".js-px-hc").onclick = () => { activePxId = p.id; openHc(p.id); };\n          el.querySelector(".js-px-edit").onclick = () => { activePxId = p.id; fillPxForm(p); renderAll(); };',
        "px card onclick hc",
    )
    s = replace_exact(
        s,
        '        const n = histKind === "estudios" ? stateEstudios.items.length : histKind === "referencias" ? stateRefs.items.length : histKind === "notas" ? stateNotas.items.length : stateRecetas.items.length;',
        '        const n = histKind === "estudios" ? stateEstudios.items.length : histKind === "referencias" ? stateRefs.items.length : histKind === "notas" ? stateNotas.items.length : histKind === "hc" ? Object.keys(stateHc.items || {}).length : stateRecetas.items.length;',
        "updateHistBadge hc",
    )
    s = replace_exact(
        s,
        '          : histKind === "notas"\n            ? "Nota clínica NOM-004: inmutable tras emitirse. Puedes generar su PDF, agregar adenda fechada, duplicarla o anularla."',
        '          : histKind === "notas"\n            ? "Nota clínica NOM-004: inmutable tras emitirse. Puedes generar su PDF, agregar adenda fechada, duplicarla o anularla."\n            : histKind === "hc"\n              ? "Historia clínica NOM-004 por paciente (13 secciones cifradas): ábrela para actualizarla o exporta su PDF completo."',
        "updateHistBadge hint hc",
    )
    s = replace_exact(
        s,
        """      function renderHistorialDocs() {
        const q = $("hist-search").value.trim().toLowerCase();
        const isE = histKind === "estudios", isN = histKind === "notas";
        const host = $("hist-list");
        const src = isN ? stateNotas.items : (isE ? stateEstudios.items : stateRefs.items);
        const list = src.filter((r) => !q || (r.folio + " " + r.paciente.nombreCompleto + " " + r.diagnostico).toLowerCase().includes(q));
        host.innerHTML = list.length ? "" : `<p class="muted">${isN ? "Sin notas clínicas emitidas aún." : (isE ? "Sin solicitudes de estudios emitidas aún." : "Sin hojas de referencia emitidas aún.")}</p>`;""",
        """      function renderHistorialDocs() {
        const q = $("hist-search").value.trim().toLowerCase();
        const isH = histKind === "hc", isE = histKind === "estudios", isN = histKind === "notas";
        const host = $("hist-list");
        if (isH) {
          const hcs = Object.keys(stateHc.items || {}).map((pid) => ({ pid, doc: stateHc.items[pid], px: statePacientes.find((p) => p.id === pid) }));
          const list = hcs.filter(({ doc, px }) => {
            const nom = (px ? px.nombres + " " + px.apellidos : (doc.identificacion && doc.identificacion.nombre) || "").trim();
            const dx = (Array.isArray(doc.diagnosticos) ? doc.diagnosticos : []).map((x) => (x.texto || "") + " " + ((x.cie10 && x.cie10.codigo) || "")).join(" ");
            return !q || ((doc.folio || "") + " " + nom + " " + dx).toLowerCase().includes(q);
          }).sort((a, b) => String(b.doc.actualizada || b.doc.creada || "").localeCompare(String(a.doc.actualizada || a.doc.creada || "")));
          host.innerHTML = list.length ? "" : '<p class="muted">Sin historias clínicas registradas aún.</p>';
          list.forEach(({ pid, doc, px }) => {
            const nom = (px ? px.nombres + " " + px.apellidos : (doc.identificacion && doc.identificacion.nombre) || "Paciente").trim();
            const st = hcCompletionStats(doc);
            const dx = (Array.isArray(doc.diagnosticos) && doc.diagnosticos[0]) ? doc.diagnosticos[0].texto : ((doc.extensiones && doc.extensiones.pa && doc.extensiones.pa.motivo) || (doc.padecimientoActual && doc.padecimientoActual.texto) || "Sin motivo registrado");
            const el = document.createElement("div");
            el.className = "list-item";
            el.innerHTML = `<div class="sec-head"><strong>${esc(doc.folio || "HC-000001")} · ${esc(nom)}</strong><span class="badge ok">${st.respondidas}/${st.total} secciones</span></div>
              <div class="muted">${esc(String(doc.actualizada || doc.creada || "").slice(0, 10))} · ${esc(dx)}</div>
              <div class="btn-row">
                <button type="button" class="btn btn-primary btn-sm js-h-pdf">PDF</button>
                <button type="button" class="btn btn-secondary btn-sm js-h-edit">Abrir / Editar</button>
              </div>`;
            el.querySelector(".js-h-pdf").onclick = () => { try { buildHcPdfDoc(doc, px, stateFirma, readMembrete(), stateImgs).save((doc.folio || "HC-000001") + ".pdf"); } catch (e) { showToast(e.message); } };
            el.querySelector(".js-h-edit").onclick = () => openHc(pid);
            host.appendChild(el);
          });
          return;
        }
        const src = isN ? stateNotas.items : (isE ? stateEstudios.items : stateRefs.items);
        const list = src.filter((r) => !q || (r.folio + " " + r.paciente.nombreCompleto + " " + r.diagnostico).toLowerCase().includes(q));
        host.innerHTML = list.length ? "" : `<p class="muted">${isN ? "Sin notas clínicas emitidas aún." : (isE ? "Sin solicitudes de estudios emitidas aún." : "Sin hojas de referencia emitidas aún.")}</p>`;""",
        "renderHistorialDocs hc",
    )

    s = replace_exact(
        s,
        '        if (px.hepatopatia) chips.push(\'<span class="badge danger">Hepatopatía</span>\');\n        const alTxt = pxAlergiasTxt(px);',
        '        if (px.hepatopatia) chips.push(\'<span class="badge danger">Hepatopatía</span>\');\n        const hcPx = hcForPatient(px.id);\n        if (hcPx) { const hs = hcCompletionStats(hcPx); chips.push(`<span class="badge ok">HC ${hs.respondidas}/${hs.total}</span>`); }\n        const alTxt = pxAlergiasTxt(px);',
        "renderExpediente hc chip",
    )
    s = replace_exact(
        s,
        '          if (ev.tipoEv === "nota") {',
        '          if (ev.tipoEv === "hc") {\n            const bPdf = document.createElement("button"); bPdf.type = "button"; bPdf.className = "btn btn-primary btn-sm"; bPdf.textContent = "PDF";\n            bPdf.onclick = () => { try { buildHcPdfDoc(ev.raw, px, stateFirma, readMembrete(), stateImgs).save((ev.folio || "HC-000001") + ".pdf"); } catch (e) { showToast(e.message); } };\n            const bEd = document.createElement("button"); bEd.type = "button"; bEd.className = "btn btn-secondary btn-sm"; bEd.textContent = "Editar HC";\n            bEd.onclick = () => openHc(px.id);\n            act.appendChild(bPdf); act.appendChild(bEd);\n          } else if (ev.tipoEv === "nota") {',
        "renderExpediente ev hc actions",
    )
    s = replace_exact(
        s,
        '      $("btn-adenda-cancel").addEventListener("click", () => $("modal-nota-adenda").classList.remove("open"));',
        '      $("btn-adenda-cancel").addEventListener("click", () => $("modal-nota-adenda").classList.remove("open"));\n\n' + MODAL_HC_JS,
        "insert MODAL_HC_JS",
    )

    # 7. memSnapshot / memRestore
    s = replace_exact(
        s,
        '          notas: stateNotas, expPxId: expPxId, expFilter: expFilter, adendaFolio: adendaFolio, estDraft: estDraft, histKind: histKind, sig: stateFirma, imgs: stateImgs, act: activePxId,',
        '          notas: stateNotas, hc: stateHc, expPxId: expPxId, expFilter: expFilter, adendaFolio: adendaFolio, estDraft: estDraft, histKind: histKind, sig: stateFirma, imgs: stateImgs, act: activePxId,',
        "memSnapshot hc",
    )
    s = replace_exact(
        s,
        '        stateNotas = s.notas || { nextFolio: 1, items: [] }; expPxId = s.expPxId; expFilter = s.expFilter; adendaFolio = s.adendaFolio; estDraft = s.estDraft; histKind = s.histKind; stateFirma = s.sig; stateImgs = s.imgs; activePxId = s.act;',
        '        stateNotas = s.notas || { nextFolio: 1, items: [] }; stateHc = normalizeHcState(s.hc); expPxId = s.expPxId; expFilter = s.expFilter; adendaFolio = s.adendaFolio; estDraft = s.estDraft; histKind = s.histKind; stateFirma = s.sig; stateImgs = s.imgs; activePxId = s.act;',
        "memRestore hc",
    )

    # 8. Self tests 110-114 & CIE-10 attach
    s = replace_exact(
        s,
        '        const passCount = res.filter((x) => x.pass).length;',
        NEW_TESTS_110_114 + '\n\n        const passCount = res.filter((x) => x.pass).length;',
        "insert tests 110-114",
    )
    s = replace_exact(
        s,
        '        window.RACIE10.attach({ diagInput: $("nota-diag"), codeInput: $("nota-cie10") });',
        '        window.RACIE10.attach({ diagInput: $("nota-diag"), codeInput: $("nota-cie10") });\n        window.RACIE10.attach({ diagInput: $("hc-dx-input"), codeInput: $("hc-dx-cie10") });',
        "RACIE10 attach hc-dx-input",
    )

    p.write_text(s, encoding="utf-8")


def patch_hub_and_docs() -> None:
    # index.html
    hub = ROOT / "index.html"
    hs = hub.read_text(encoding="utf-8")
    hs = replace_exact(
        hs,
        '          id: "receta",\n          name: "Recetario",\n          appName: "Recetario",\n          version: "v1.24",',
        '          id: "receta",\n          name: "Recetario",\n          appName: "Recetario",\n          version: "v1.25",',
        "hub version",
    )
    hs = replace_exact(
        hs,
        '          tags: ["Expediente NOM-004", "403 genéricos", "65 plantillas · 11 esp.", "CIE-10 offline", "PIN / Face ID", "Estudios · Referencia", "109 pruebas"],',
        '          tags: ["Expediente + HC NOM-004", "403 genéricos", "65 plantillas · 11 esp.", "CIE-10 offline", "PIN / Face ID", "Estudios · Referencia", "114 pruebas"],',
        "hub tags",
    )
    hub.write_text(hs, encoding="utf-8")

    # CLAUDE.md
    cl = ROOT / "CLAUDE.md"
    cs = cl.read_text(encoding="utf-8")
    cs = replace_exact(
        cs,
        '| receta | Recetario | v1.24 | 109 | Propia offline (`ra_v1_receta_*` cifrada, Expediente clínico Fase 1 (vista por paciente, línea de tiempo y notas SOAP NOM-004 cifradas con adenda y PDF), 65 plantillas por padecimiento en 11 especialidades vía `plantillas.js` + «Mis plantillas» cifradas, firma/logo/sello/marca, estudios, referencia, agenda de citas, autocompletado CIE-10 OMS y recepción de recetas de las especialidades por `sessionStorage["ra_v1_receta_inbox"]` (10 min), RACore 1.1, RACIE10 1.0, jsPDF; sin IA) |',
        '| receta | Recetario | v1.25 | 114 | Propia offline (`ra_v1_receta_*` cifrada, Expediente clínico Fase 1 + Fase 2: vista por paciente, línea de tiempo, notas SOAP NOM-004 con adenda e Historia clínica completa de 13 secciones `RAHC 1.0` con Índice Tabáquico, IMC y PDF multipágina en `ra_v1_receta_hc`, 65 plantillas por padecimiento en 11 especialidades vía `plantillas.js` + «Mis plantillas» cifradas, firma/logo/sello/marca, estudios, referencia, agenda, CIE-10 OMS y recepción desde especialidades por `sessionStorage["ra_v1_receta_inbox"]`, RACore 1.1, RACIE10 1.0, RAHC 1.0, jsPDF; sin IA) |',
        "claude receta row",
    )
    cl.write_text(cs, encoding="utf-8")

    # README.md
    rm = ROOT / "README.md"
    rs = rm.read_text(encoding="utf-8")
    rs = replace_exact(
        rs,
        '    ├── receta/ Recetario v1.24     (109 pruebas, Expediente NOM-004, notas SOAP con adenda y PDF, bóveda cifrada, 65 plantillas por padecimiento en 11 especialidades vía plantillas.js + «Mis plantillas», autocompletado CIE-10 OMS, recibe recetas de las especialidades, agenda de citas, estudios y referencia, logo/sello/marca en PDF, 403 genéricos, sin IA)',
        '    ├── receta/ Recetario v1.25     (114 pruebas, Expediente + Historia clínica NOM-004 de 13 secciones, notas SOAP con adenda y PDF, bóveda cifrada, 65 plantillas por padecimiento en 11 especialidades vía plantillas.js + «Mis plantillas», autocompletado CIE-10 OMS, recibe recetas de las especialidades, agenda de citas, estudios y referencia, logo/sello/marca en PDF, 403 genéricos, sin IA)',
        "readme receta row",
    )
    rm.write_text(rs, encoding="utf-8")


def patch_e2e() -> None:
    p = ROOT / "pruebas" / "e2e_ra.cjs"
    s = p.read_text(encoding="utf-8")
    old_block = r"""  await recPage.click('#btn-exp-close');
  ok('Recetario v1.24: abre Expediente, emite Nota N-000001 con IMC y PDF cifrado en ra_v1_receta_notas sin claro', !!dlNota && /N-000001/.test(expSt.tl) && /E2ENOTA99/.test(expSt.tl) && /IMC:\s*24\.2/.test(expSt.imcTxt) && expSt.lsNotas.length > 30 && !/E2ENOTA99|losart/i.test(expSt.lsNotas), JSON.stringify({ dl: !!dlNota, imc: expSt.imcTxt, hasN: /N-000001/.test(expSt.tl) }));
  const recSelf = await recPage.evaluate(() => { document.querySelector('[data-tab="perfil"]').click(); document.getElementById('btn-run-selftest').click(); });
  await recPage.waitForFunction(() => /\d+\/\d+ pruebas aprobadas/.test((document.getElementById('selftest-output') || {}).textContent || ''), { timeout: 15000 }).catch(() => {});
  const recSelfTxt = await recPage.evaluate(() => (document.getElementById('selftest-output') || {}).textContent || '');
  ok('Recetario v1.24: 65 plantillas en 11 esp., Expediente + Nota NOM-004 y 109/109 pruebas', tplDermaN.n === 7 && tplTyoN.n === 7 && /109\/109 pruebas aprobadas/.test(recSelfTxt), JSON.stringify({ tplDermaN, tplTyoN, recSelfTxt: recSelfTxt.slice(0, 80) }));
  await recPage.reload(); await recPage.waitForTimeout(800);
  const recCacheKeys = await recPage.evaluate(async () => { try { return (await (await caches.open('receta-assist-v1.24')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
  ok('Recetario: caché receta-assist-v1.24 contiene ra-core-1.1, ra-cie10-1.0, catalogo.js, plantillas.js y jspdf', ['/core/ra-core-1.1.js', '/core/ra-cie10-1.0.js', '/apps/receta/catalogo.js', '/apps/receta/plantillas.js', '/apps/receta/jspdf.umd.min.js'].every((p) => recCacheKeys.includes(p)), recCacheKeys.join(', '));
  await ctx.setOffline(true);
  let recOff = 'sin datos';
  try { await recPage.reload(); await recPage.waitForTimeout(600); recOff = await recPage.evaluate(() => typeof window.RACore + ' ' + (window.RACore && window.RACore.version) + ' ' + (window.RECETA_CATALOGO && window.RECETA_CATALOGO.length) + ' ' + (window.RECETA_PLANTILLAS && window.RECETA_PLANTILLAS.length) + ' ' + Boolean(window.jspdf && window.jspdf.jsPDF)); } catch (x) { recOff = 'error: ' + x.message; }
  await ctx.setOffline(false);
  ok('Recetario sin red: recarga con RACore 1.1, 403 genéricos, 56 plantillas adulto y jsPDF', /^object 1\.1\..* 403 56 true$/.test(recOff), recOff);
  const ctxRecSw = await b.newContext({ viewport: { width: 390, height: 844 } });
  await ctxRecSw.route('**/core/**', (q) => q.abort());
  const pRecSw = await ctxRecSw.newPage();
  await pRecSw.goto(BASE + '/apps/receta/'); await pRecSw.waitForTimeout(1200);
  const recSwAtomic = await pRecSw.evaluate(async () => { try { return !(await caches.keys()).includes('receta-assist-v1.24'); } catch (_) { return false; } });"""

    new_block = r"""  // Recetario v1.25: Historia Clínica NOM-004 (RAHC 1.0.0) desde Expediente -> ra_v1_receta_hc
  await recPage.click('#btn-exp-hc');
  await recPage.waitForSelector('#modal-hc.open', { timeout: 5000 });
  await recPage.fill('#hc-pa-motivo', 'E2EHC99 control integral');
  await recPage.fill('#hc-ex-peso', '70'); await recPage.fill('#hc-ex-talla', '170');
  await recPage.click('#hc-jump-bar [data-hcjump="hc-sec-apnp"]');
  await recPage.fill('#hc-apnp-cig', '20'); await recPage.fill('#hc-apnp-anios', '10');
  await recPage.fill('#hc-dx-input', 'Hipertensión esencial (primaria)'); await recPage.fill('#hc-dx-cie10', 'I10');
  await recPage.click('#btn-hc-dx-add');
  const [dlHc] = await Promise.all([recPage.waitForEvent('download', { timeout: 15000 }).catch(() => null), recPage.click('#btn-hc-save')]);
  await recPage.waitForTimeout(600);
  const hcSt = await recPage.evaluate(() => ({
    tl: (document.getElementById('exp-timeline') || {}).innerText || '',
    sum: (document.getElementById('exp-summary') || {}).innerText || '',
    lsHc: localStorage.getItem('ra_v1_receta_hc') || '',
    itTxt: (document.getElementById('hc-it-pill') || {}).textContent || '',
    imcTxt: (document.getElementById('hc-imc-pill') || {}).textContent || ''
  }));
  await recPage.click('#btn-exp-close');
  ok('Recetario v1.24: abre Expediente, emite Nota N-000001 con IMC y PDF cifrado en ra_v1_receta_notas sin claro', !!dlNota && /N-000001/.test(expSt.tl) && /E2ENOTA99/.test(expSt.tl) && /IMC:\s*24\.2/.test(expSt.imcTxt) && expSt.lsNotas.length > 30 && !/E2ENOTA99|losart/i.test(expSt.lsNotas), JSON.stringify({ dl: !!dlNota, imc: expSt.imcTxt, hasN: /N-000001/.test(expSt.tl) }));
  ok('Recetario v1.25: Historia clínica HC-000001 con IT 10 pq-año, IMC 24.2 y PDF cifrada en ra_v1_receta_hc', !!dlHc && /HC-000001/.test(hcSt.tl) && /HC \d+\/11/.test(hcSt.sum) && /IT:\s*10/.test(hcSt.itTxt) && /IMC:\s*24\.2/.test(hcSt.imcTxt) && hcSt.lsHc.length > 40 && !/E2EHC99/i.test(hcSt.lsHc), JSON.stringify({ dl: !!dlHc, it: hcSt.itTxt, hasHc: /HC-000001/.test(hcSt.tl) }));
  const recSelf = await recPage.evaluate(() => { document.querySelector('[data-tab="perfil"]').click(); document.getElementById('btn-run-selftest').click(); });
  await recPage.waitForFunction(() => /\d+\/\d+ pruebas aprobadas/.test((document.getElementById('selftest-output') || {}).textContent || ''), { timeout: 45000 }).catch(() => {});
  const recSelfTxt = await recPage.evaluate(() => (document.getElementById('selftest-output') || {}).textContent || '');
  ok('Recetario v1.25: 65 plantillas en 11 esp., Expediente + HC NOM-004 y 114/114 pruebas', tplDermaN.n === 7 && tplTyoN.n === 7 && /114\/114 pruebas aprobadas/.test(recSelfTxt), JSON.stringify({ tplDermaN, tplTyoN, recSelfTxt: recSelfTxt.slice(0, 80) }));
  await recPage.reload(); await recPage.waitForTimeout(800);
  const recCacheKeys = await recPage.evaluate(async () => { try { return (await (await caches.open('receta-assist-v1.25')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
  ok('Recetario: caché receta-assist-v1.25 contiene ra-core-1.1, ra-hc-1.0, ra-cie10-1.0, catalogo.js, plantillas.js y jspdf', ['/core/ra-core-1.1.js', '/core/ra-hc-1.0.js', '/core/ra-cie10-1.0.js', '/apps/receta/catalogo.js', '/apps/receta/plantillas.js', '/apps/receta/jspdf.umd.min.js'].every((p) => recCacheKeys.includes(p)), recCacheKeys.join(', '));
  await ctx.setOffline(true);
  let recOff = 'sin datos';
  try { await recPage.reload(); await recPage.waitForTimeout(600); recOff = await recPage.evaluate(() => typeof window.RACore + ' ' + (window.RACore && window.RACore.version) + ' ' + typeof window.RAHC + ' ' + (window.RECETA_CATALOGO && window.RECETA_CATALOGO.length) + ' ' + (window.RECETA_PLANTILLAS && window.RECETA_PLANTILLAS.length) + ' ' + Boolean(window.jspdf && window.jspdf.jsPDF)); } catch (x) { recOff = 'error: ' + x.message; }
  await ctx.setOffline(false);
  ok('Recetario sin red: recarga con RACore 1.1, RAHC 1.0, 403 genéricos, 56 plantillas adulto y jsPDF', /^object 1\.1\..* object 403 56 true$/.test(recOff), recOff);
  const ctxRecSw = await b.newContext({ viewport: { width: 390, height: 844 } });
  await ctxRecSw.route('**/core/**', (q) => q.abort());
  const pRecSw = await ctxRecSw.newPage();
  await pRecSw.goto(BASE + '/apps/receta/'); await pRecSw.waitForTimeout(1200);
  const recSwAtomic = await pRecSw.evaluate(async () => { try { return !(await caches.keys()).includes('receta-assist-v1.25'); } catch (_) { return false; } });"""

    s = replace_exact(s, old_block, new_block, "e2e receta v1.25")
    p.write_text(s, encoding="utf-8")


def main() -> None:
    patch_sw()
    patch_receta_html()
    patch_hub_and_docs()
    patch_e2e()
    print("PATCH RECETA v1.25 OK")


if __name__ == "__main__":
    main()
