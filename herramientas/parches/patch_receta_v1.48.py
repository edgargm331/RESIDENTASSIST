# -*- coding: utf-8 -*-
"""Recetario v1.48 · Bloque 5 del Pulido Final (fila 124): viaje redondo con MG, lado del Expediente (docs/PLAN-VIAJE-REDONDO.md).

Un solo cambio, el lado del Recetario del viaje redondo Especialidad ↔ Expediente (se publica junto con MG v1.20):
  - Ida: en el Expediente, «Atender en MG» deja en sessionStorage["ra_v1_receta_atender"] (contrato ra-atender 1.0.0,
    10 minutos, se borra al leerlo) los datos mínimos del paciente —pacienteId, nombre, edad, sexo, peso, talla,
    alergias, embarazo/lactancia/hepatopatía, TFG y hasta 3 diagnósticos— y abre ../mg/#atender. Nunca folio, CURP,
    teléfono ni fecha de nacimiento.
  - Vuelta: la nota y la receta que manda la especialidad pueden traer paciente.pacienteId; si existe ese paciente, el
    Recetario lo elige solo («Es el mismo paciente del Expediente») en lugar de comparar nombres.
  - Consulta completa: al guardar una nota que llegó de una especialidad, si esa misma especialidad dejó también una
    receta pendiente para ese mismo paciente, se abre de inmediato su importación (nada se emite solo).
Sin claves nuevas en localStorage; sin cambios clínicos. +1 prueba (156), tarjeta del Hub, caché receta-assist-v1.48,
e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.48.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.47</span></h1>', '<h1>Recetario <span class="spec-pill">v1.48</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (155 pruebas)", "Autodiagnóstico determinístico (156 pruebas)", 1)

d.rep('''        <button type="button" class="btn btn-primary btn-sm" id="btn-exp-nota"><svg class="ic"><use href="#i-plus"/></svg> Nueva consulta</button>
''', '''        <button type="button" class="btn btn-primary btn-sm" id="btn-exp-nota"><svg class="ic"><use href="#i-plus"/></svg> Nueva consulta</button>
        <button type="button" class="btn btn-secondary btn-sm" id="btn-exp-atender">Atender en MG</button>
''', 1)

# Ida: contrato ra-atender 1.0.0
d.rep('''      function openExpediente(pxId) {
''', '''      /* v1.48 · Bloque 5: viaje redondo con las especialidades (docs/PLAN-VIAJE-REDONDO.md). «Atender en MG» deja los datos
         mínimos del paciente en sessionStorage (contrato ra-atender 1.0.0, 10 minutos, la especialidad lo borra al leerlo) y
         abre ../mg/#atender. Nunca folio, CURP, teléfono ni fecha de nacimiento. Solo apps que ya entienden #atender. */
      const ATENDER_KEY = "ra_v1_receta_atender";
      const ATENDER_APPS = { mg: "MG" };
      function buildAtenderPayload(px, destino, ahoraMs) {
        if (!px || !px.id || !Object.prototype.hasOwnProperty.call(ATENDER_APPS, destino)) return null;
        const now = Number.isFinite(ahoraMs) ? ahoraMs : Date.now();
        const pos = (v, max) => { const n = Number(v); return Number.isFinite(n) && n > 0 && n <= max ? n : null; };
        const dx = ((stateNotas && stateNotas.items) || [])
          .filter((n) => n && n.paciente && n.paciente.id === px.id && n.estado !== "anulada" && n.diagnostico)
          .slice(0, 3).map((n) => String(n.diagnostico).slice(0, 120));
        return {
          formato: "ra-atender", version: "1.0.0", id: "at_" + randomId(10),
          creado: new Date(now).toISOString(), expira: new Date(now + INBOX_TTL_MS).toISOString(),
          destino,
          paciente: {
            pacienteId: String(px.id),
            nombre: ((px.nombres || "") + " " + (px.apellidos || "")).trim().slice(0, 120),
            edad: pos(px.edad, 120), sexo: px.sexo === "F" || px.sexo === "M" ? px.sexo : "",
            pesoKg: pos(px.peso, 500), tallaCm: pos(px.talla, 300),
            alergias: { clases: (Array.isArray(px.alergiasClases) ? px.alergiasClases : []).slice(0, 12), texto: String(px.alergiasTexto || "").slice(0, 300) },
            embarazo: !!px.embarazo, lactancia: !!px.lactancia, hepatopatia: !!px.hepatopatia, tfg: pos(px.tfg, 250)
          },
          contexto: { diagnosticos: dx }
        };
      }
      $("btn-exp-atender").addEventListener("click", () => {
        const px = statePacientes.find((p) => p.id === expPxId) || null;
        const b = buildAtenderPayload(px, "mg");
        if (!b) { showToast("Abre primero el expediente de un paciente."); return; }
        try { sessionStorage.setItem(ATENDER_KEY, JSON.stringify(b)); }
        catch (_) { showToast("Este navegador no permite pasar el paciente a la especialidad."); return; }
        window.location.assign("../mg/#atender");
      });
      function openExpediente(pxId) {
''', 1)

# Vuelta: pacienteId opcional en los dos borradores
d.rep('''          const paciente = {
            nombre: txt(P.nombre, 120),
            edad: nul(P.edad, 120, "edad"), edadMeses: nul(P.edadMeses, 1440, "edad en meses"),''', '''          const paciente = {
            nombre: txt(P.nombre, 120),
            pacienteId: typeof P.pacienteId === "string" && /^[A-Za-z0-9_-]{2,64}$/.test(P.pacienteId) ? P.pacienteId : "", /* v1.48 */
            edad: nul(P.edad, 120, "edad"), edadMeses: nul(P.edadMeses, 1440, "edad en meses"),''', 1)
d.rep('''              paciente: {
                nombre: txt(P.nombre, 120),
                edad: num(P.edad, 120),''', '''              paciente: {
                nombre: txt(P.nombre, 120),
                pacienteId: typeof P.pacienteId === "string" && /^[A-Za-z0-9_-]{2,64}$/.test(P.pacienteId) ? P.pacienteId : "", /* v1.48 */
                edad: num(P.edad, 120),''', 1)

d.rep('''      function matchPacienteBorrador(b, lista) {
''', '''      function matchPacienteBorrador(b, lista) {
        const pid = b && b.paciente ? b.paciente.pacienteId : ""; /* v1.48: el mismo paciente del Expediente gana al nombre */
        const porId = pid ? (lista || []).find((p) => p.id === pid) : null;
        if (porId) return { tipo: "id", lista: [porId] };
''', 1)
d.rep('''        sel.value = mt.tipo === "unico" ? mt.lista[0].id : (mt.tipo === "ninguno" ? "__nuevo__" : "");
        $("imp-match").innerHTML = mt.tipo === "unico"''', '''        sel.value = mt.tipo === "unico" || mt.tipo === "id" ? mt.lista[0].id : (mt.tipo === "ninguno" ? "__nuevo__" : "");
        $("imp-match").innerHTML = mt.tipo === "id"
          ? `<div class="alert ok">Es el mismo paciente del Expediente: <strong>${esc((mt.lista[0].nombres + " " + mt.lista[0].apellidos).trim())}</strong>.</div>`
          : mt.tipo === "unico"''', 1)

d.rep('''        const bp = nb.paciente || {};
        const nom = String(bp.nombre || "").trim().toLowerCase();
        const matches = nom ? statePacientes.filter((p) => (p.nombres + " " + p.apellidos).trim().toLowerCase() === nom) : [];''', '''        const bp = nb.paciente || {};
        const nom = String(bp.nombre || "").trim().toLowerCase();
        const porId = bp.pacienteId ? statePacientes.find((p) => p.id === bp.pacienteId) || null : null; /* v1.48 */
        const matches = porId ? [porId] : (nom ? statePacientes.filter((p) => (p.nombres + " " + p.apellidos).trim().toLowerCase() === nom) : []);''', 1)
d.rep('''          ? `<div class="alert ok">Coincide por nombre con <strong>${esc((matches[0].nombres + " " + matches[0].apellidos).trim())}</strong>.</div>`''',
      '''          ? `<div class="alert ok">${porId ? "Es el mismo paciente del Expediente:" : "Coincide por nombre con"} <strong>${esc((matches[0].nombres + " " + matches[0].apellidos).trim())}</strong>.</div>`''', 1)

# Consulta completa: tras guardar la nota importada, la receta de la misma especialidad se abre sola
d.rep('''          activePxId = px.id;
          if (goReceta) {
            $("rx-diag").value = rec.diagnostico; $("rx-cie10").value = rec.cie10 || "";''', '''          activePxId = px.id;
          /* v1.48 · consulta completa: si la misma especialidad dejó también la receta, se abre enseguida para este paciente */
          const rdc = notaVolverCtx && !goReceta ? readInbox() : { ok: false };
          const sigueReceta = !!(rdc.ok && notaVolverCtx && rdc.b.origen.app === notaVolverCtx.app && (!rdc.b.paciente.pacienteId || rdc.b.paciente.pacienteId === px.id));
          if (goReceta) {
            $("rx-diag").value = rec.diagnostico; $("rx-cie10").value = rec.cie10 || "";''', 1)
d.rep('''          renderAll();
          showToast(`Nota ${rec.folio} emitida y guardada cifrada.`);
        } catch (e) { showToast(e.message || "Error al emitir la nota."); }''', '''          renderAll();
          showToast(`Nota ${rec.folio} emitida y guardada cifrada.`);
          if (sigueReceta) setTimeout(openImportSheet, 0);
        } catch (e) { showToast(e.message || "Error al emitir la nota."); }''', 1)

d.rep('          get "nombreParaPacientes"() { return nombreParaPacientes; },', '''          get "nombreParaPacientes"() { return nombreParaPacientes; },
          get "buildAtenderPayload"() { return buildAtenderPayload; },
          get "ATENDER_KEY"() { return ATENDER_KEY; },''', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep("        const passCount = res.filter((x) => x.pass).length;", r'''        t("156. v1.48 Viaje redondo: «Atender en MG» con datos mínimos y pacienteId; la nota y la receta de vuelta eligen al mismo paciente", () => {
          const px = normalizePaciente({ id: "px_vr1", nombres: "Ana", apellidos: "Ruiz Prueba", edad: 40, sexo: "F", peso: 60, talla: 160,
            alergiasClases: ["betalactamico_penicilina"], alergiasTexto: "Penicilina", curp: "CURP_SECRETA", telefono: "4451234567", fnac: "1986-01-01" });
          const b = buildAtenderPayload(px, "mg", Date.parse("2026-12-15T10:00:00Z"));
          const txt = JSON.stringify(b);
          const ahora = Date.now(), en5 = new Date(ahora + 5 * 60000).toISOString(), ya = new Date(ahora).toISOString();
          const nb = validateNotaBorrador(JSON.stringify({ formato: "ra-nota-borrador", version: "1.0.0", id: "nb_prueba01", creado: ya, expira: en5,
            origen: { app: "mg", nombre: "MG Assist", version: "1.20" }, paciente: { pacienteId: "px_vr1", nombre: "Otro Nombre" }, nota: { diagnostico: "Dx" } }), ahora);
          const rb = validateBorrador(JSON.stringify({ formato: "ra-receta-borrador", version: "1.0.0", id: "b_prueba01", creado: ya, expira: en5,
            origen: { app: "mg", nombre: "MG Assist", version: "1.20" }, paciente: { pacienteId: "px_vr1", nombre: "X", alergias: { clases: [], texto: "" } },
            items: [{ gen: "Paracetamol", catId: "paracetamol" }] }), ahora);
          const malo = validateNotaBorrador(JSON.stringify({ formato: "ra-nota-borrador", version: "1.0.0", id: "nb_prueba02", creado: ya, expira: en5,
            origen: { app: "mg" }, paciente: { pacienteId: "<script>", nombre: "X" }, nota: { diagnostico: "Dx" } }), ahora);
          const mt = matchPacienteBorrador({ paciente: { pacienteId: "px_vr1", nombre: "Nombre distinto" } }, [px]);
          const mtNo = matchPacienteBorrador({ paciente: { pacienteId: "px_noexiste", nombre: "Ana Ruiz Prueba" } }, [px]);
          return !!b && b.formato === "ra-atender" && b.version === "1.0.0" && b.destino === "mg" && b.paciente.pacienteId === "px_vr1" && b.paciente.nombre === "Ana Ruiz Prueba" &&
            b.paciente.edad === 40 && b.paciente.sexo === "F" && b.paciente.alergias.clases.includes("betalactamico_penicilina") && Date.parse(b.expira) - Date.parse(b.creado) === 10 * 60000 &&
            !/CURP_SECRETA|4451234567|1986-01-01/.test(txt) && buildAtenderPayload(px, "otra") === null && buildAtenderPayload(null, "mg") === null &&
            nb.ok && nb.b.paciente.pacienteId === "px_vr1" && rb.ok && rb.b.paciente.pacienteId === "px_vr1" && malo.ok && malo.b.paciente.pacienteId === "" &&
            mt.tipo === "id" && mt.lista[0].id === "px_vr1" && mtNo.tipo === "unico" && ATENDER_KEY === "ra_v1_receta_atender" && !!document.getElementById("btn-exp-atender");
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.47", "Recetario v1.48", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.47";', 'const CACHE_NAME = "receta-assist-v1.48";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.47"', 'version: "v1.48"', 1).replace('"155 pruebas"', '"156 pruebas"', 1)
assert nb != blk and 'v1.48' in nb and '156 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.47'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.47'", "'receta-assist-v1.48'")
e.rep("Recetario v1.47: 65 plantillas", "Recetario v1.48: 65 plantillas", 1)
e.rep("y 155/155 pruebas (Consultorio Lite", "y 156/156 pruebas (Consultorio Lite", 1)
e.rep("/155\\/155 pruebas aprobadas/", "/156\\/156 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.47 | 155 |", "| receta | Recetario | v1.48 | 156 |", 1)
c.rep("código QR y cartel PDF del enlace de citas [`core/ra-qr-1.0.js` RAQR 1.0, sin librerías] +",
      "código QR y cartel PDF del enlace de citas [`core/ra-qr-1.0.js` RAQR 1.0, sin librerías] + viaje redondo con MG [«Atender en MG» por `sessionStorage[\"ra_v1_receta_atender\"]` contrato `ra-atender 1.0.0`; nota y receta de vuelta con `pacienteId`; consulta completa nota → receta; `docs/PLAN-VIAJE-REDONDO.md`] +", 1)
c.save()
