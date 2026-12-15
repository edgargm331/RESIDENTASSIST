# -*- coding: utf-8 -*-
"""Anest Assist v1.27 · viaje redondo con el Expediente (fase C 3/3, parte 2; docs/PLAN-VIAJE-REDONDO.md).

Un solo cambio, adaptado a Anest (plantilla E), que guarda solo iniciales por paciente (fichas_v1):
  - #atender: lee sessionStorage["ra_v1_receta_atender"] (ra-atender 1.0.0, destino "anest", 10 min, se borra al leerlo).
    El Recetario manda iniciales; si llegara un nombre, se convierte en iniciales. La ficha se busca SOLO por pacienteId.
    Si es nueva, toma edad, sexo, peso, talla, alergias y embarazo del Expediente; lo que falte queda con los valores de la
    ficha de Anest (45 años, 75 kg, 170 cm, Cr 0.9) y se agrega un pendiente «Verificar …» porque esos valores mueven las
    dosis. Se activa como al elegirla en la lista (nota segura) y guarda rxPacienteId; editar la ficha lo conserva.
  - La nota y la receta que Anest manda al Recetario llevan paciente.pacienteId.
  En Anest la receta se arma con la selección de la pestaña Receta, así que no lleva el botón de consulta completa: la nota
  y la receta se mandan con sus botones de siempre y el Recetario las asigna al mismo paciente.
Sin claves nuevas; sin cambios clínicos ni de dosis. +1 prueba (96), tarjeta del Hub, caché anest-assist-v1.27, e2e y
CLAUDE.md.

Uso:  python herramientas/parches/patch_anest_v1.27.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/anest/index.html")
d.rep("Anest Assist v1.26", "Anest Assist v1.27", 4)
d.rep('<span class="badge accent">v1.26</span>', '<span class="badge accent">v1.27</span>', 1)
d.rep("anest-assist-v1.26", "anest-assist-v1.27", 2)
d.rep('version: "1.26",', 'version: "1.27",', 1)
d.rep("Autodiagnóstico (95 pru", "Autodiagnóstico (96 pru", 1)
d.rep("Pruebas (95)</button>", "Pruebas (96)</button>", 1)

# La ficha editada conserva rxPacienteId
d.rep('''        emb: $("f-emb").checked,
        anticoag: $("f-anticoag").checked
      };
      const idx = list.findIndex((p) => p.id === rec.id);''', '''        emb: $("f-emb").checked,
        anticoag: $("f-anticoag").checked
      };
      const prevRec = list.find((p) => p.id === rec.id);
      if (prevRec && prevRec.rxPacienteId) rec.rxPacienteId = prevRec.rxPacienteId; /* v1.27: viaje redondo */
      if (prevRec && Array.isArray(prevRec.pendientes)) rec.pendientes = prevRec.pendientes;
      const idx = list.findIndex((p) => p.id === rec.id);''', 1)

# pacienteId en receta y nota
d.rep('''    const typed = String(s.nombre || "").trim();
    return {
      formato: "ra-receta-borrador", version: "1.0.0", id: "b_" + rid,''', '''    const typed = String(s.nombre || "").trim();
    const borr = {
      formato: "ra-receta-borrador", version: "1.0.0", id: "b_" + rid,''', 1)
d.rep('''      items: items, indicaciones: v.ordinarios.length ? RX_ALARMA_TXT : "",
      alertasOrigen: v.alerts.map((a) => a.msg)
    };
  }''', '''      items: items, indicaciones: v.ordinarios.length ? RX_ALARMA_TXT : "",
      alertasOrigen: v.alerts.map((a) => a.msg)
    };
    if (px && !px.isDemo && px.rxPacienteId) borr.paciente.pacienteId = String(px.rxPacienteId); /* v1.27: el mismo paciente del Expediente */
    return borr;
  }''', 1)
n0 = d.txt.index("  function raBuildNotaInboxPayload(src) {")
i0 = d.txt.index("    return {\n      formato: \"ra-nota-borrador\",", n0)
d.txt = d.txt[:i0] + "    const nb = {\n      formato: \"ra-nota-borrador\"," + d.txt[i0 + len("    return {\n      formato: \"ra-nota-borrador\","):]
i1 = d.txt.index("\n    };\n  }\n", n0)
d.txt = d.txt[:i1] + "\n    };\n    if (px && !px.isDemo && px.rxPacienteId) nb.paciente.pacienteId = String(px.rxPacienteId); /* v1.27: el mismo paciente del Expediente */\n    return nb;\n  }\n" + d.txt[i1 + len("\n    };\n  }\n"):]

d.rep('''  function raSendNotaToExpediente(src) {''', '''  /* v1.27 · Bloque 5: viaje redondo con el Expediente del Recetario (docs/PLAN-VIAJE-REDONDO.md). Anest guarda solo
     iniciales: el nombre no se guarda aquí y la ficha se busca solo por pacienteId (las iniciales se repiten). */
  const RA_ATENDER_KEY = "ra_v1_receta_atender";
  const RA_ALERGIA_TXT = { betalactamico_penicilina: "Penicilinas", betalactamico_cefalosporina: "Cefalosporinas", sulfonamida: "Sulfonamidas", aine: "AINE",
    salicilato: "Salicilatos", pirazolona: "Metamizol (pirazolonas)", opioide: "Opioides", macrolido: "Macrólidos", fluoroquinolona: "Fluoroquinolonas", tetraciclina: "Tetraciclinas" };
  function raIniciales(nombre) {
    const t = String(nombre || "").trim(), junto = t.replace(/\\s+/g, "");
    if (/^([A-Za-zÁÉÍÓÚÑáéíóúñ]\\.){1,6}$/.test(junto)) return junto.toUpperCase();
    return t.split(/\\s+/).filter(Boolean).slice(0, 5).map((w) => w.charAt(0).toUpperCase() + ".").join("");
  }
  function raLeerAtender(raw, nowMs) {
    const now = Number.isFinite(nowMs) ? nowMs : Date.now();
    const fail = (motivo) => ({ ok: false, motivo });
    let o = null;
    try { o = typeof raw === "string" ? (raw.length > 8192 ? null : JSON.parse(raw)) : raw; } catch (_) { o = null; }
    if (!o || typeof o !== "object" || Array.isArray(o) || o.formato !== "ra-atender") return fail("Los datos del Expediente no se reconocen.");
    if (typeof o.version !== "string" || !/^1\\.\\d{1,3}\\.\\d{1,3}$/.test(o.version)) return fail("Versión de datos del Expediente no compatible.");
    if (o.destino !== "anest") return fail("Estos datos eran para otra especialidad.");
    const creado = Date.parse(o.creado), expira = Date.parse(o.expira);
    if (!Number.isFinite(creado) || !Number.isFinite(expira) || expira <= now || expira - now > RA_INBOX_TTL + 60000) return fail("Los datos del Expediente caducaron (duran 10 minutos). Vuelve a tocar «Atender en Anest».");
    const P = o.paciente && typeof o.paciente === "object" ? o.paciente : {};
    const txt = (s, max) => (typeof s === "string" ? s.replace(/[\\u0000-\\u001F\\u007F-\\u009F]/g, " ").trim().slice(0, max) : "");
    const pos = (v, max) => (typeof v === "number" && Number.isFinite(v) && v > 0 && v <= max ? v : null);
    const pid = typeof P.pacienteId === "string" && /^[A-Za-z0-9_-]{2,64}$/.test(P.pacienteId) ? P.pacienteId : "";
    const ini = raIniciales(txt(P.nombre, 120)).slice(0, 12);
    if (!pid || !ini) return fail("Faltan datos del paciente.");
    const A = P.alergias && typeof P.alergias === "object" ? P.alergias : {};
    const clases = Array.isArray(A.clases) ? A.clases.filter((c) => typeof c === "string" && /^[a-z_]{2,40}$/.test(c)).slice(0, 12) : [];
    return { ok: true, p: { pacienteId: pid, ini, edad: pos(P.edad, 120), sexo: P.sexo === "F" || P.sexo === "M" ? P.sexo : "", pesoKg: pos(P.pesoKg, 300), tallaCm: pos(P.tallaCm, 250),
      alergias: txt(A.texto, 300) || clases.map((c) => RA_ALERGIA_TXT[c] || c).join(", "), embarazo: P.embarazo === true } };
  }
  /* Pura: la ficha que se usará (la misma solo si coincide el pacienteId; si no, una nueva). Lo que falte queda con los valores
     de la ficha de Anest y con un pendiente para verificarlo (mueven las dosis). */
  function raFichaDesdeAtender(p, lista, ahoraMs) {
    const now = Number.isFinite(ahoraMs) ? ahoraMs : Date.now();
    const L = Array.isArray(lista) ? lista : [];
    const prev = L.find((f) => f && f.rxPacienteId === p.pacienteId) || null;
    if (prev) return { ficha: Object.assign({}, prev, { rxPacienteId: p.pacienteId }), nueva: false, faltan: [] };
    const faltan = [];
    if (!p.edad) faltan.push("edad");
    if (!p.pesoKg) faltan.push("peso");
    if (!p.tallaCm) faltan.push("talla");
    faltan.push("creatinina");
    const f = { id: "px_" + now, ini: p.ini, sala: "Qx", edad: p.edad || 45, sexo: p.sexo || "M", peso: p.pesoKg || 75, talla: p.tallaCm || 170, cr: 0.9, asa: "II",
      cx: "Procedimiento quirúrgico", alergias: p.alergias || "", emb: !!p.embarazo, anticoag: false, rxPacienteId: p.pacienteId,
      pendientes: ["Verificar " + faltan.join(", ") + " (no venían del Expediente; mueven las dosis)."] };
    return { ficha: f, nueva: true, faltan };
  }
  function raAtenderDesdeExpediente() {
    let raw = null;
    try { raw = sessionStorage.getItem(RA_ATENDER_KEY); sessionStorage.removeItem(RA_ATENDER_KEY); } catch (_) {}
    if (!raw) { showToast("No llegaron datos del Expediente (duran 10 minutos). Vuelve a tocar «Atender en Anest»."); return false; }
    const v = raLeerAtender(raw, Date.now());
    if (!v.ok) { showToast(v.motivo); return false; }
    let list = [];
    try { list = JSON.parse(lsGet("fichas_v1", "[]")); } catch (_) { list = []; }
    const r = raFichaDesdeAtender(v.p, list, Date.now());
    raScribePurge();
    const idx = list.findIndex((x) => x.id === r.ficha.id);
    if (idx >= 0) list[idx] = r.ficha; else list.unshift(r.ficha);
    lsSet("fichas_v1", JSON.stringify(list.slice(0, 30)));
    lsSet("ficha_active_id", r.ficha.id);
    updatePatientStrip(); renderMotor(); renderCrisis(); renderRxTab();
    showToast((r.nueva ? "Ficha creada desde tu Expediente: " : "Atendiendo desde tu Expediente: ") + r.ficha.ini + (r.nueva ? ". Verifica " + r.faltan.join(", ") + " antes de dosificar." : "."));
    return true;
  }
  function raAtenderHash() {
    if (location.hash !== "#atender") return;
    try { history.replaceState(null, "", location.pathname + location.search); } catch (_) {}
    raAtenderDesdeExpediente();
  }
  function raSendNotaToExpediente(src) {''', 1)

d.rep('''    updatePatientStrip();
    renderMotor("c-pesos");

    // Registro Service Worker Offline-First''', '''    updatePatientStrip();
    renderMotor("c-pesos");
    raAtenderHash(); /* v1.27 · «Atender en Anest» desde el Expediente del Recetario */
    window.addEventListener("hashchange", raAtenderHash);

    // Registro Service Worker Offline-First''', 1)

d.rep('          get "raBuildNotaInboxPayload"() { return raBuildNotaInboxPayload; },', '''          get "raBuildNotaInboxPayload"() { return raBuildNotaInboxPayload; },
          get "raLeerAtender"() { return raLeerAtender; },
          get "raFichaDesdeAtender"() { return raFichaDesdeAtender; },
          get "raIniciales"() { return raIniciales; },''', 1)
d.save()

s = Doc("apps/anest/selftest.js")
s.rep('t("01. CACHE_NAME === \'anest-assist-v1.26\'", ANEST_CFG.cacheName === "anest-assist-v1.26");',
      't("01. CACHE_NAME === \'anest-assist-v1.27\'", ANEST_CFG.cacheName === "anest-assist-v1.27");', 1)
s.rep('ANEST_CFG.version === "1.26"', 'ANEST_CFG.version === "1.27"', 1)
s.rep("    return res;\n  };\n  }\n};", '''    t("96. v1.27 Viaje redondo: «Atender en Anest» crea la ficha solo con iniciales y pendientes por verificar, la busca por pacienteId y la nota regresa con él", (function () {
      const now = Date.now();
      const base = { formato: "ra-atender", version: "1.0.0", id: "at_prueba0001", creado: new Date(now).toISOString(), expira: new Date(now + 5 * 60000).toISOString(), destino: "anest",
        paciente: { pacienteId: "px_vr11", nombre: "L.M.", edad: 52, sexo: "F", pesoKg: 68, alergias: { clases: ["opioide"], texto: "" }, embarazo: false } };
      const ok = raLeerAtender(JSON.stringify(base), now);
      const conNombre = raLeerAtender(JSON.stringify(Object.assign({}, base, { paciente: Object.assign({}, base.paciente, { nombre: "Laura Martínez" }) })), now);
      const otra = raLeerAtender(JSON.stringify(Object.assign({}, base, { destino: "mg" })), now);
      if (!ok.ok || !conNombre.ok || otra.ok) return false;
      const r = raFichaDesdeAtender(ok.p, [], now), nueva = r.ficha;
      const misma = raFichaDesdeAtender(ok.p, [{ id: "px_1", ini: "L.M.", edad: 53, peso: 70, rxPacienteId: "px_vr11" }], now);
      const mismasIni = raFichaDesdeAtender(ok.p, [{ id: "px_otro", ini: "L.M.", edad: 30 }], now);
      const nota = raBuildNotaInboxPayload({ px: nueva, texto: "Valoración preanestésica sin incidencias.", dx: "Colecistectomía" });
      return nueva.ini === "L.M." && nueva.edad === 52 && nueva.sexo === "F" && nueva.peso === 68 && nueva.talla === 170 && nueva.alergias === "Opioides" && nueva.rxPacienteId === "px_vr11" &&
        /talla/.test(nueva.pendientes[0]) && /creatinina/.test(nueva.pendientes[0]) && !/peso/.test(nueva.pendientes[0]) && conNombre.p.ini === "L.M." && JSON.stringify(nueva).indexOf("Laura") < 0 &&
        misma.nueva === false && misma.ficha.edad === 53 && mismasIni.nueva === true && !!nota && nota.paciente.pacienteId === "px_vr11";
    })());
    return res;
  };
  }
};''', 1)
s.save()

w = Doc("apps/anest/sw.js")
w.rep("Anest Assist v1.26", "Anest Assist v1.27", 1)
w.rep('const CACHE_NAME = "anest-assist-v1.26";', 'const CACHE_NAME = "anest-assist-v1.27";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('          id: "anest",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.26"', 'version: "v1.27"', 1).replace('"95 pruebas"', '"96 pruebas"', 1)
assert nb != blk and 'v1.27' in nb and '96 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'anest-assist-v1.26'") >= 1
e.txt = e.txt.replace("'anest-assist-v1.26'", "'anest-assist-v1.27'")
e.save()

c = Doc("CLAUDE.md")
c.rep("| anest | Anest Assist | v1.26 | 95 |", "| anest | Anest Assist | v1.27 | 96 |", 1)
c.rep("SW drain + nota a Expediente + «Estudiar este tema» `RAStudyLink 1.0`) |\n| ritmo |",
      "SW drain + nota a Expediente + viaje redondo con el Recetario [`#atender` solo con iniciales, busca por `pacienteId`; pendientes «Verificar peso/talla/creatinina»] + «Estudiar este tema» `RAStudyLink 1.0`) |\n| ritmo |", 1)
c.save()
