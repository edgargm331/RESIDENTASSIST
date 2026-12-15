# -*- coding: utf-8 -*-
"""TyO Assist v79 · viaje redondo con el Expediente (fase C, la última app; docs/PLAN-VIAJE-REDONDO.md §5).

Un solo cambio, con los cuatro cuidados del plan:
  1. rxPacienteId va en el item de tyo_fichas_v2 (no en data: normalizeFicha la filtra). saveFicha y la lista lo conservan.
  2. La nota al Recetario lo toma del item (loadFicha devuelve una vista sin campos extra) y lleva paciente.pacienteId.
  3. #atender cambia de paciente con switchFichaPatient (guarda en snap la nota y los laboratorios del anterior). Si en
     pantalla hay nota o laboratorios SIN paciente, no se llega al confirm nativo: se avisa y no se cambia nada.
  4. Ficha nueva con los campos de normalizeFicha (nombre, edad en años, sexo, peso, talla, dx, alergias). Sin alergias en el
     Expediente, alergiaEstado queda vacío (nunca «niega»); embarazo vacío si no viene. Respeta el tope de 20 pacientes.
TyO guarda nombre completo, así que el Recetario le manda el nombre (como a MG). La ficha se busca por pacienteId o por nombre.
TyO no arma receta para el Recetario: la vuelta es la nota con pacienteId. Sin claves nuevas; sin cambios clínicos.
+1 prueba (109), tarjeta del Hub, caché tyo-assist-v79, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_tyo_v79.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/tyo/index.html")
d.rep('<span id="foot-version">v78 Intuitiva</span>', '<span id="foot-version">v79 Intuitiva</span>', 1)
d.rep('<h3 id="cfg-title">Ajustes <span class="ver-chip">v78</span></h3>', '<h3 id="cfg-title">Ajustes <span class="ver-chip">v79</span></h3>', 1)
d.rep('      version: "78",\n      versionLabel: "v78 Intuitiva",', '      version: "79",\n      versionLabel: "v79 Intuitiva",', 1)
d.rep("Autodiagnóstico determinístico (108 pruebas)", "Autodiagnóstico determinístico (109 pruebas)", 1)
d.rep("Ejecutar pruebas (108)", "Ejecutar pruebas (109)", 1)

# 2. pacienteId en la nota (tomado del item de la lista)
n0 = d.txt.index("      function raBuildNotaInboxPayload() {")
i0 = d.txt.index('        return {\n          formato: "ra-nota-borrador",', n0)
d.txt = d.txt[:i0] + '        const nb = {\n          formato: "ra-nota-borrador",' + d.txt[i0 + len('        return {\n          formato: "ra-nota-borrador",'):]
i1 = d.txt.index("\n        };\n      }\n", i0)
d.txt = d.txt[:i1] + '''
        };
        /* v79: el mismo paciente del Expediente (rxPacienteId vive en el item de tyo_fichas_v2) */
        try { const it = fiRec && typeof loadFichaStore === "function" ? loadFichaStore().items.find((x) => x.id === fiRec.id) : null; if (it && it.rxPacienteId) nb.paciente.pacienteId = String(it.rxPacienteId); } catch (_) {}
        return nb;
      }
''' + d.txt[i1 + len("\n        };\n      }\n"):]

# 1, 3 y 4: receptor de #atender junto al cambio de paciente
d.rep('''      function fichaInitials(nombre) {''', '''      /* v79 · Bloque 5: viaje redondo con el Expediente del Recetario (docs/PLAN-VIAJE-REDONDO.md §5). «Atender en TyO» deja
         los datos mínimos del paciente en sessionStorage (ra-atender 1.0.0, 10 min) y abre #atender: se leen una vez, se borran
         y se crea o elige su ficha en la lista de la guardia. */
      const RA_ATENDER_KEY = "ra_v1_receta_atender";
      const RA_ALERGIA_TXT = { betalactamico_penicilina: "Penicilinas", betalactamico_cefalosporina: "Cefalosporinas", sulfonamida: "Sulfonamidas", aine: "AINE",
        salicilato: "Salicilatos", pirazolona: "Metamizol (pirazolonas)", opioide: "Opioides", macrolido: "Macrólidos", fluoroquinolona: "Fluoroquinolonas", tetraciclina: "Tetraciclinas" };
      function raLeerAtender(raw, nowMs) {
        const now = Number.isFinite(nowMs) ? nowMs : Date.now();
        const fail = (motivo) => ({ ok: false, motivo });
        let o = null;
        try { o = typeof raw === "string" ? (raw.length > 8192 ? null : JSON.parse(raw)) : raw; } catch (_) { o = null; }
        if (!o || typeof o !== "object" || Array.isArray(o) || o.formato !== "ra-atender") return fail("Los datos del Expediente no se reconocen.");
        if (typeof o.version !== "string" || !/^1\\.\\d{1,3}\\.\\d{1,3}$/.test(o.version)) return fail("Versión de datos del Expediente no compatible.");
        if (o.destino !== "tyo") return fail("Estos datos eran para otra especialidad.");
        const creado = Date.parse(o.creado), expira = Date.parse(o.expira);
        if (!Number.isFinite(creado) || !Number.isFinite(expira) || expira <= now || expira - now > RA_NOTA_INBOX_TTL + 60000) return fail("Los datos del Expediente caducaron (duran 10 minutos). Vuelve a tocar «Atender en TyO».");
        const P = o.paciente && typeof o.paciente === "object" ? o.paciente : {};
        const txt = (s, max) => (typeof s === "string" ? s.replace(/[\\u0000-\\u001F\\u007F-\\u009F]/g, " ").trim().slice(0, max) : "");
        const pos = (v, max) => (typeof v === "number" && Number.isFinite(v) && v > 0 && v <= max ? v : null);
        const pid = typeof P.pacienteId === "string" && /^[A-Za-z0-9_-]{2,64}$/.test(P.pacienteId) ? P.pacienteId : "";
        const nombre = txt(P.nombre, 80);
        if (!pid || !nombre) return fail("Faltan datos del paciente.");
        const A = P.alergias && typeof P.alergias === "object" ? P.alergias : {};
        const clases = Array.isArray(A.clases) ? A.clases.filter((c) => typeof c === "string" && /^[a-z_]{2,40}$/.test(c)).slice(0, 12) : [];
        const C = o.contexto && typeof o.contexto === "object" ? o.contexto : {};
        const dx = Array.isArray(C.diagnosticos) ? C.diagnosticos.map((x) => txt(x, 120)).filter(Boolean) : [];
        return { ok: true, p: { pacienteId: pid, nombre, edad: pos(P.edad, 120), sexo: P.sexo === "F" || P.sexo === "M" ? P.sexo : "", pesoKg: pos(P.pesoKg, 300), tallaCm: pos(P.tallaCm, 250),
          alergias: (txt(A.texto, 120) || clases.map((c) => RA_ALERGIA_TXT[c] || c).join(", ")).slice(0, 120), alergiaBL: clases.some((c) => /^betalactamico/.test(c)),
          embarazo: P.embarazo === true, lactancia: P.lactancia === true, dx: dx[0] || "" } };
      }
      /* Pura sobre una copia de la lista: el item que se usará (el mismo por pacienteId o nombre; si no, uno nuevo). Completa lo
         que falte sin borrar; sin alergias en el Expediente no marca «niega». */
      function raItemDesdeAtender(p, store, ahoraMs) {
        const now = Number.isFinite(ahoraMs) ? ahoraMs : Date.now();
        const norm = (s) => String(s || "").normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").toLowerCase().replace(/\\s+/g, " ").trim();
        const items = store && Array.isArray(store.items) ? store.items : [];
        const prev = items.find((it) => it && it.rxPacienteId === p.pacienteId) || items.find((it) => it && it.data && norm(it.data.nombre) === norm(p.nombre)) || null;
        if (prev) {
          const dd = normalizeFicha(prev.data);
          if (dd.edad === "" && p.edad) { dd.edad = p.edad; dd.edadUnidad = "a"; }
          if (!dd.sexo && p.sexo) dd.sexo = p.sexo;
          if (dd.peso === "" && p.pesoKg) dd.peso = p.pesoKg;
          if (dd.talla === "" && p.tallaCm) dd.talla = p.tallaCm;
          if (!dd.dx && p.dx) dd.dx = p.dx;
          if (!dd.alergiaEstado && p.alergias) { dd.alergiaEstado = "si"; dd.alergias = p.alergias; dd.alergiaBetalact = p.alergiaBL; }
          return { item: Object.assign({}, prev, { data: dd, rxPacienteId: p.pacienteId }), nuevo: false };
        }
        if (items.length >= FICHA_MAX_PATIENTS) return { error: "Tu lista de pacientes está llena (" + FICHA_MAX_PATIENTS + "). Da de alta a alguno y vuelve a tocar «Atender en TyO»." };
        const data = normalizeFicha({ nombre: p.nombre, edad: p.edad || "", edadUnidad: "a", sexo: p.sexo, peso: p.pesoKg || "", talla: p.tallaCm || "", dx: p.dx,
          alergiaEstado: p.alergias ? "si" : "", alergias: p.alergias, alergiaBetalact: p.alergiaBL,
          embarazo: p.sexo === "F" ? (p.embarazo ? "embarazo" : (p.lactancia ? "lactancia" : "")) : "" });
        return { item: { id: fichaNewId(), savedAt: now, ttlHours: 24, data, rxPacienteId: p.pacienteId }, nuevo: true };
      }
      function raAtenderDesdeExpediente() {
        let raw = null;
        try { raw = sessionStorage.getItem(RA_ATENDER_KEY); sessionStorage.removeItem(RA_ATENDER_KEY); } catch (_) {}
        if (!raw) { showToast("No llegaron datos del Expediente (duran 10 minutos). Vuelve a tocar «Atender en TyO»."); return false; }
        const v = raLeerAtender(raw, Date.now());
        if (!v.ok) { showToast(v.motivo); return false; }
        const store = loadFichaStore();
        const current = store.items.find((x) => x.id === store.activeId);
        if (!current && snapshotHasData(captureWorkSnapshot())) {
          showToast("Tienes una nota o laboratorios sin paciente en pantalla. Guárdalos en una ficha o bórralos, y vuelve a tocar «Atender en TyO» en el Expediente.");
          return false;
        }
        const r = raItemDesdeAtender(v.p, store, Date.now());
        if (r.error) { showToast(r.error); return false; }
        const idx = store.items.findIndex((x) => x.id === r.item.id);
        if (idx >= 0) store.items[idx] = r.item; else store.items.push(r.item);
        saveFichaStore(store);
        raScribePurge();
        if (store.activeId !== r.item.id) {
          if (!switchFichaPatient(r.item.id)) return false;
        } else {
          applyFichaToApp(normalizeFicha(r.item.data), true);
          updateFichaChip();
        }
        showToast((r.nuevo ? "Paciente agregado desde tu Expediente: " : "Atendiendo desde tu Expediente: ") + r.item.data.nombre + ".");
        return true;
      }
      function raAtenderHash() {
        if (location.hash !== "#atender") return;
        try { history.replaceState(null, "", location.pathname + location.search); } catch (_) {}
        raAtenderDesdeExpediente();
      }
      function initAtenderV79() {
        raAtenderHash();
        window.addEventListener("hashchange", raAtenderHash);
      }

      function fichaInitials(nombre) {''', 1)

d.rep('          get "normalizeFicha"() { return normalizeFicha; },', '''          get "normalizeFicha"() { return normalizeFicha; },
          get "raLeerAtender"() { return raLeerAtender; },
          get "raItemDesdeAtender"() { return raItemDesdeAtender; },
          get "initAtenderV79"() { return initAtenderV79; },
          get "FICHA_MAX_PATIENTS"() { return FICHA_MAX_PATIENTS; },''', 1)
d.rep('''        ["Módulos v26", initModulesV26] /* siempre al final */''', '''        ["Viaje redondo v79", initAtenderV79],
        ["Módulos v26", initModulesV26] /* siempre al final */''', 1)
d.save()

s = Doc("apps/tyo/selftest.js")
T = r'''
        addTest("109. v79 Viaje redondo: «Atender en TyO» crea o elige al paciente (rxPacienteId en el item, sin «niega» en alergias) y la nota regresa con su pacienteId",
          (() => {
            const now = Date.now();
            const base = { formato: "ra-atender", version: "1.0.0", id: "at_prueba0001", creado: new Date(now).toISOString(), expira: new Date(now + 5 * 60000).toISOString(), destino: "tyo",
              paciente: { pacienteId: "px_vr13", nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", pesoKg: 60, tallaCm: 160, alergias: { clases: ["betalactamico_penicilina"], texto: "" } },
              contexto: { diagnosticos: ["Fractura de radio distal"] } };
            const ok = raLeerAtender(JSON.stringify(base), now), otra = raLeerAtender(JSON.stringify(Object.assign({}, base, { destino: "mg" })), now);
            if (!ok.ok || otra.ok) return false;
            const nuevo = raItemDesdeAtender(ok.p, { items: [] }, now);
            const sinAlg = raItemDesdeAtender(raLeerAtender(JSON.stringify(Object.assign({}, base, { paciente: { pacienteId: "px_vr14", nombre: "Luis Prueba", sexo: "M" } })), now).p, { items: [] }, now);
            const mismo = raItemDesdeAtender(ok.p, { items: [{ id: "p1", savedAt: now, ttlHours: 24, data: { nombre: "ana ruiz  prueba", edad: 41, alergiaEstado: "niega" } }] }, now);
            const lleno = raItemDesdeAtender(ok.p, { items: Array.from({ length: FICHA_MAX_PATIENTS }, (_, i) => ({ id: "x" + i, savedAt: now, ttlHours: 24, data: { nombre: "P" + i } })) }, now);
            const d0 = nuevo.item.data;
            return nuevo.nuevo && nuevo.item.rxPacienteId === "px_vr13" && d0.nombre === "Ana Ruiz Prueba" && d0.edad === 40 && d0.edadUnidad === "a" && d0.sexo === "F" &&
              d0.peso === 60 && d0.talla === 160 && d0.alergiaEstado === "si" && d0.alergias === "Penicilinas" && d0.alergiaBetalact === true && d0.dx === "Fractura de radio distal" &&
              d0.embarazo === "" && sinAlg.item.data.alergiaEstado === "" && !mismo.nuevo && mismo.item.id === "p1" && mismo.item.data.edad === 41 &&
              mismo.item.data.alergiaEstado === "niega" && mismo.item.rxPacienteId === "px_vr13" && !!lleno.error && typeof initAtenderV79 === "function";
          })(), "");'''
i = s.txt.index('addTest("108. v78')
j = s.txt.index('"");', i) + len('"");')
s.txt = s.txt[:j] + T + s.txt[j:]
s.save()

w = Doc("apps/tyo/sw.js")
w.rep('const CACHE_NAME = "tyo-assist-v78";', 'const CACHE_NAME = "tyo-assist-v79";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "TyO Assist",')
j = h.txt.index('\n        {\n          id:', i) if h.txt.find('\n        {\n          id:', i) != -1 else h.txt.index('\n      ];', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v78"', 'version: "v79"', 1).replace('"108 pruebas"', '"109 pruebas"', 1)
assert nb != blk and 'v79' in nb and '109 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'tyo-assist-v78'") >= 1
e.txt = e.txt.replace("'tyo-assist-v78'", "'tyo-assist-v79'")
e.save()

c = Doc("CLAUDE.md")
c.rep("| tyo | TyO Assist | v78 | 108 |", "| tyo | TyO Assist | v79 | 109 |", 1)
c.rep("nota a Expediente + «Estudiar este tema» `RAStudyLink 1.0`) |\n\n**Fuera de este repo:**",
      "nota a Expediente + viaje redondo con el Recetario [`#atender`, `rxPacienteId` en el item de `tyo_fichas_v2`; la nota regresa con `pacienteId`] + «Estudiar este tema» `RAStudyLink 1.0`) |\n\n**Fuera de este repo:**", 1)
c.save()
