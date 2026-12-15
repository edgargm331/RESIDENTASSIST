# -*- coding: utf-8 -*-
"""Viaje redondo con el Expediente (fase C 2/3, docs/PLAN-VIAJE-REDONDO.md) en GyO v1.29, MI v1.29, Pedi v1.33 y Cx v1.29.

Mismo cambio que MG v1.20 y que patch_viaje_redondo_a.py, en cuatro apps cuya ficha tiene campos propios: la ficha nueva
usa los campos de cada app (GyO: estado obstétrico emb/lact/no; Pedi: edad con unidad «a»; MI sin talla) y solo se
completan los campos que la app tiene:
  - #atender: lee sessionStorage["ra_v1_receta_atender"] (ra-atender 1.0.0, destino = la app, 10 min, se borra al leer),
    crea o elige la ficha (misma persona por pacienteId o nombre), completa lo que falte sin borrar y guarda rxPacienteId.
  - La nota y la receta al Recetario llevan paciente.pacienteId si la ficha vino del Expediente; la ficha conserva
    rxPacienteId al editarla.
  - «Guardar consulta completa en Expediente» en Notas: nota y, si el médico la marca, la receta (la sugerida por el
    protocolo sin tocar va desmarcada).
Sin claves nuevas en localStorage; sin cambios clínicos. +1 prueba por app, tarjeta del Hub, caché, e2e y CLAUDE.md.
El Recetario v1.50 las agrega a «Atender en…».

Uso:  python herramientas/parches/patch_viaje_redondo_b.py            (las cuatro)
      RA_ONLY_APP=gyo python herramientas/parches/patch_viaje_redondo_b.py
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

MG_FICHA = '{ id: "px_" + now, nombre: p.nombre, fnac: "", edad: "", sexo: "", folio: "", peso: "", talla: "", dx: "", cr: "", embarazo: "no", alergias: "", alergiaBL: false, hepato: false, gastritis: false }'
# id: (nombre en textos, corto, versión, pruebas, items de receta, ctx, protocolo, ficha nueva, comprobación propia de la ficha nueva)
APPS = {
    "gyo": ("GyO", "GyO", "1.28", 91, '[{ key: "amoxicilina", cant: 1, freq: 12, dias: 10, nota: "" }]', '{ estado: "emb", tfg: 90, peso: 60, alergiaBL: false, hepato: false }', "puerperio",
            '{ id: "px_" + now, nombre: p.nombre, edad: "", folio: "", estado: p.embarazo ? "emb" : (p.lactancia ? "lact" : "no"), rh: "", fum: "", sdg: "", g: 0, p: 0, c: 0, a: 0, peso: "", talla: "", cr: "", dx: "", alergias: "", alergiaBL: false, hepato: false, gastritis: false }',
            'nueva.edad === 40 && nueva.peso === 60 && nueva.talla === 160 && nueva.estado === "no" && nueva.alergiaBL === true && nueva.alergias === "Penicilinas" && nueva.hepato === true && nueva.dx === "Hipertensión arterial"'),
    "mi": ("MI", "MI", "1.28", 92, '[{ key: "azitromicina", cant: 1, freq: 24, dias: 5, nota: "" }]', '{ tfg: 60, edad: 40, peso: 60, alergiaBL: false, embarazo: false, hepato: false }', "epoc",
           '{ id: "px_" + now, nombre: p.nombre, edad: "", sexo: "", peso: "", folio: "", cr: "", dx: "", alergias: "", alergiaBL: false, hiperK: false, hepato: false }',
           'nueva.edad === 40 && nueva.sexo === "F" && nueva.peso === 60 && !("talla" in nueva) && nueva.alergiaBL === true && nueva.alergias === "Penicilinas" && nueva.hepato === true && nueva.dx === "Hipertensión arterial"'),
    "pedi": ("Pedi", "Pedi", "1.32", 94, '[{ key: "amoxiclav_oma", dias: 7, nota: "" }]', '{ peso: 14, edadVal: 3, euni: "a", ageMonths: 36, alergiaBL: false, penRec: false }', "oma",
             '{ id: "px_" + now, nombre: p.nombre, edad: "", euni: "a", sexo: "", peso: "", talla: "", folio: "", dx: "", alergias: "", alergiaBL: false }',
             'nueva.edad === 40 && nueva.euni === "a" && nueva.sexo === "F" && nueva.peso === 60 && nueva.talla === 160 && nueva.alergiaBL === true && nueva.alergias === "Penicilinas" && nueva.dx === "Hipertensión arterial"'),
    "cx": ("Cx", "Cx", "1.28", 85, '[{ key: "amoxiclav", cant: 1, freq: 12, dias: 7, nota: "" }]', '{ tfg: 90, edad: 40, peso: 60, alergiaBL: false, embarazo: false, hepato: false }', "alta",
           MG_FICHA,
           'nueva.edad === 40 && nueva.sexo === "F" && nueva.peso === 60 && nueva.talla === 160 && nueva.alergiaBL === true && nueva.alergias === "Penicilinas" && nueva.hepato === true && nueva.dx === "Hipertensión arterial"'),
}
SOLO = os.environ.get("RA_ONLY_APP")


def siguiente(v):
    p = v.split(".")
    p[-1] = str(int(p[-1]) + 1)
    return ".".join(p)


RECEPTOR = r'''
      /* v%(new)s · Bloque 5: viaje redondo con el Expediente del Recetario (docs/PLAN-VIAJE-REDONDO.md). «Atender en %(corto)s» deja
         los datos mínimos del paciente en sessionStorage (ra-atender 1.0.0, 10 min) y abre #atender: aquí se leen una sola vez,
         se borran y se crea o elige su ficha. La nota y la receta regresan con el mismo pacienteId. */
      const RA_ATENDER_KEY = "ra_v1_receta_atender";
      const RA_ALERGIA_TXT = { betalactamico_penicilina: "Penicilinas", betalactamico_cefalosporina: "Cefalosporinas", sulfonamida: "Sulfonamidas", aine: "AINE",
        salicilato: "Salicilatos", pirazolona: "Metamizol (pirazolonas)", opioide: "Opioides", macrolido: "Macrólidos", fluoroquinolona: "Fluoroquinolonas", tetraciclina: "Tetraciclinas" };
      function raLeerAtender(raw, nowMs) {
        const now = Number.isFinite(nowMs) ? nowMs : Date.now();
        const fail = (motivo) => ({ ok: false, motivo });
        let o = null;
        try { o = typeof raw === "string" ? (raw.length > 8192 ? null : JSON.parse(raw)) : raw; } catch (_) { o = null; }
        if (!o || typeof o !== "object" || Array.isArray(o) || o.formato !== "ra-atender") return fail("Los datos del Expediente no se reconocen.");
        if (typeof o.version !== "string" || !/^1\.\d{1,3}\.\d{1,3}$/.test(o.version)) return fail("Versión de datos del Expediente no compatible.");
        if (o.destino !== "%(app)s") return fail("Estos datos eran para otra especialidad.");
        const creado = Date.parse(o.creado), expira = Date.parse(o.expira);
        if (!Number.isFinite(creado) || !Number.isFinite(expira) || expira <= now || expira - now > RA_INBOX_TTL + 60000) return fail("Los datos del Expediente caducaron (duran 10 minutos). Vuelve a tocar «Atender en %(corto)s».");
        const P = o.paciente && typeof o.paciente === "object" ? o.paciente : {};
        const txt = (s, max) => (typeof s === "string" ? s.replace(/[\u0000-\u001F\u007F-\u009F]/g, " ").trim().slice(0, max) : "");
        const pos = (v, max) => (typeof v === "number" && Number.isFinite(v) && v > 0 && v <= max ? v : null);
        const pid = typeof P.pacienteId === "string" && /^[A-Za-z0-9_-]{2,64}$/.test(P.pacienteId) ? P.pacienteId : "";
        const nombre = txt(P.nombre, 120);
        if (!pid || !nombre) return fail("Faltan datos del paciente.");
        const A = P.alergias && typeof P.alergias === "object" ? P.alergias : {};
        const clases = Array.isArray(A.clases) ? A.clases.filter((c) => typeof c === "string" && /^[a-z_]{2,40}$/.test(c)).slice(0, 12) : [];
        const C = o.contexto && typeof o.contexto === "object" ? o.contexto : {};
        const dx = Array.isArray(C.diagnosticos) ? C.diagnosticos.map((x) => txt(x, 120)).filter(Boolean) : [];
        return { ok: true, p: {
          pacienteId: pid, nombre, edad: pos(P.edad, 120), sexo: P.sexo === "F" || P.sexo === "M" ? P.sexo : "", pesoKg: pos(P.pesoKg, 500), tallaCm: pos(P.tallaCm, 300),
          alergiasTexto: txt(A.texto, 300), clases, alergiaBL: clases.some((c) => /^betalactamico/.test(c)),
          embarazo: P.embarazo === true, lactancia: P.lactancia === true, hepatopatia: P.hepatopatia === true, dx: dx[0] || ""
        } };
      }
      /* Pura: la ficha que se usará (la misma persona por pacienteId o nombre; si no, una nueva). Lo del Expediente completa lo
         que falte y no borra lo que la ficha ya tenía. */
      function raFichaDesdeAtender(p, lista, ahoraMs) {
        const now = Number.isFinite(ahoraMs) ? ahoraMs : Date.now();
        const norm = (s) => String(s || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/\s+/g, " ").trim();
        const L = Array.isArray(lista) ? lista : [];
        const prev = L.find((f) => f && f.rxPacienteId === p.pacienteId) || L.find((f) => f && norm(f.nombre) === norm(p.nombre)) || null;
        const f = prev ? Object.assign({}, prev) : %(ficha)s;
        const alergias = p.alergiasTexto || p.clases.map((c) => RA_ALERGIA_TXT[c] || c).join(", ");
        const tiene = (k) => Object.prototype.hasOwnProperty.call(f, k);
        if (tiene("edad") && (f.edad === "" || f.edad == null) && p.edad) { f.edad = p.edad; if (tiene("euni")) f.euni = "a"; }
        if (tiene("sexo") && !f.sexo && p.sexo) f.sexo = p.sexo;
        if (tiene("peso") && !f.peso && p.pesoKg) f.peso = p.pesoKg;
        if (tiene("talla") && !f.talla && p.tallaCm) f.talla = p.tallaCm;
        if (tiene("dx") && !f.dx && p.dx) f.dx = p.dx;
        if (tiene("alergias") && !f.alergias && alergias) f.alergias = alergias;
        if (tiene("alergiaBL") && p.alergiaBL) f.alergiaBL = true;
        if (tiene("hepato") && p.hepatopatia) f.hepato = true;
        if (tiene("embarazo") && (!f.embarazo || f.embarazo === "no") && (p.embarazo || p.lactancia)) f.embarazo = p.embarazo ? "embarazo" : "lactancia";
        if (tiene("estado") && (!f.estado || f.estado === "no") && (p.embarazo || p.lactancia)) f.estado = p.embarazo ? "emb" : "lact";
        f.rxPacienteId = p.pacienteId;
        f.expiresAt = now + 24 * 3600000;
        return { ficha: f, nueva: !prev };
      }
      function raAtenderDesdeExpediente() {
        let raw = null;
        try { raw = sessionStorage.getItem(RA_ATENDER_KEY); sessionStorage.removeItem(RA_ATENDER_KEY); } catch (_) {}
        if (!raw) { showToast("No llegaron datos del Expediente (duran 10 minutos). Vuelve a tocar «Atender en %(corto)s»."); return false; }
        const v = raLeerAtender(raw, Date.now());
        if (!v.ok) { showToast(v.motivo); return false; }
        const r = raFichaDesdeAtender(v.p, fichas, Date.now());
        if (activeFichaId && activeFichaId !== r.ficha.id) { raScribePurge(); raNotaReset(); }
        const idx = fichas.findIndex((x) => x.id === r.ficha.id);
        if (idx >= 0) fichas[idx] = r.ficha; else fichas.unshift(r.ficha);
        activeFichaId = r.ficha.id;
        saveFichas(); syncFichaToApp(r.ficha);
        showToast((r.nueva ? "Ficha creada desde tu Expediente: " : "Atendiendo desde tu Expediente: ") + r.ficha.nombre + ".");
        return true;
      }
      function raAtenderHash() {
        if (location.hash !== "#atender") return;
        try { history.replaceState(null, "", location.pathname + location.search); } catch (_) {}
        raAtenderDesdeExpediente();
      }
      /* v%(new)s · Consulta completa: nota y, si el médico la marca, receta en un solo viaje; el Recetario guarda la nota y en
         seguida abre la receta para el mismo paciente. La receta que sugiere el protocolo sin tocar va desmarcada. */
      function raGuardarConsultaCompleta() {
        const nota = raBuildNotaInboxPayload();
        if (!nota) { showToast("Escribe la nota (evolución, diagnóstico o plan) antes de guardar la consulta."); return; }
        const receta = raBuildBorrador();
        const sugerida = !!receta && !rxState.edited;
        const P = nota.paciente, li = (k, w) => "<li><strong>" + escapeHtml(k) + ":</strong> " + escapeHtml(w) + "</li>";
        let h = '<p class="cfg-help">Se envía solo a tu Recetario, en este mismo teléfono, y caduca en 10 minutos. Sin IA. Primero revisas la nota; al guardarla se abre la receta para el mismo paciente.</p>';
        h += '<ul class="ai-prev-list">' + li("Paciente", P.nombre || "(lo eliges en el Recetario)") + (P.pacienteId ? li("Expediente", "el mismo paciente que abriste desde el Recetario") : "") +
          li("Nota", nota.nota.tipo + " · " + (nota.nota.diagnostico || "sin diagnóstico")) + (receta ? "" : li("Receta", "sin receta")) + "</ul>";
        if (receta) h += '<label style="display:flex;gap:8px;align-items:flex-start;margin-top:8px"><input type="checkbox" id="cc-incluir-rx"' + (sugerida ? "" : " checked") + ' /> <span>Incluir la receta: ' +
          escapeHtml(receta.items.map((i) => i.gen).join(", ")) + (sugerida ? " <em>(sugerida por el protocolo; márcala solo si es la que quieres)</em>" : "") + "</span></label>";
        $("receta-envio-body").innerHTML = h;
        const m = $("modal-receta-envio"), send = $("btn-receta-envio-send"), cancel = $("btn-receta-envio-cancel"), x = $("btn-close-receta-envio");
        const done = () => { m.classList.remove("open"); send.onclick = null; cancel.onclick = null; x.onclick = null; };
        send.onclick = () => {
          try {
            sessionStorage.setItem(RA_NOTA_INBOX_KEY, JSON.stringify(nota));
            if (receta && $("cc-incluir-rx") && $("cc-incluir-rx").checked) sessionStorage.setItem(RA_INBOX_KEY, JSON.stringify(receta));
          } catch (_) { done(); showToast("Este navegador no permite preparar el envío al Recetario."); return; }
          done();
          location.href = "../receta/#importar-nota";
        };
        cancel.onclick = done; x.onclick = done;
        m.classList.add("open");
      }
      $("btn-consulta-expediente").addEventListener("click", raGuardarConsultaCompleta);
'''

PRUEBA = r'''}],
          ["v%(new)s Viaje redondo: «Atender en %(corto)s» desde el Expediente crea o elige la ficha con su pacienteId, y la nota y la receta regresan con él", () => {
            const now = Date.now();
            const base = { formato: "ra-atender", version: "1.0.0", id: "at_prueba0001", creado: new Date(now).toISOString(), expira: new Date(now + 5 * 60000).toISOString(), destino: "%(app)s",
              paciente: { pacienteId: "px_vr9", nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", pesoKg: 60, tallaCm: 160, alergias: { clases: ["betalactamico_penicilina"], texto: "" }, embarazo: false, lactancia: false, hepatopatia: true },
              contexto: { diagnosticos: ["Hipertensión arterial"] } };
            const ok = raLeerAtender(JSON.stringify(base), now);
            const otra = raLeerAtender(JSON.stringify(Object.assign({}, base, { destino: "mg" })), now);
            const vieja = raLeerAtender(JSON.stringify(Object.assign({}, base, { expira: new Date(now - 1000).toISOString() })), now);
            const sinId = raLeerAtender(JSON.stringify(Object.assign({}, base, { paciente: Object.assign({}, base.paciente, { pacienteId: "" }) })), now);
            if (!ok.ok || otra.ok || vieja.ok || sinId.ok) return false;
            const nueva = raFichaDesdeAtender(ok.p, [], now).ficha;
            const misma = raFichaDesdeAtender(ok.p, [{ id: "px_1", nombre: "ana  ruiz prueba", edad: 41, alergias: "Penicilina (urticaria)", embarazo: "no" }], now);
            const b = raBuildBorrador({ ficha: nueva, items: %(items)s, diag: "Prueba", indic: "", ctx: %(ctx)s, proto: "%(proto)s", blocked: false });
            const svF = fichas, svA = activeFichaId, dxEl = $("nota-dx"), svDx = dxEl.value;
            let nota = null;
            try { fichas = [nueva]; activeFichaId = nueva.id; dxEl.value = "Diagnóstico de prueba"; nota = raBuildNotaInboxPayload(); }
            finally { fichas = svF; activeFichaId = svA; dxEl.value = svDx; }
            return nueva.rxPacienteId === "px_vr9" && nueva.nombre === "Ana Ruiz Prueba" && %(check)s &&
              !misma.nueva && misma.ficha.id === "px_1" && misma.ficha.edad === 41 && misma.ficha.alergias === "Penicilina (urticaria)" && misma.ficha.rxPacienteId === "px_vr9" &&
              !!b && b.paciente.pacienteId === "px_vr9" && !!nota && nota.paciente.pacienteId === "px_vr9" && !!document.getElementById("btn-consulta-expediente");
          }]
'''


def parchar(app):
    nombre, corto, old, n_old, items, ctx, proto, ficha, check = APPS[app]
    new = siguiente(old)
    n_new = n_old + 1
    sub = {"app": app, "corto": corto, "new": new, "items": items, "ctx": ctx, "proto": proto, "ficha": ficha, "check": check}

    d = Doc("apps/%s/index.html" % app)
    d.rep("%s Assist v%s" % (nombre, old), "%s Assist v%s" % (nombre, new), 3)
    t, k = re.subn(r'(<span class="spec-pill">(?:<span class="pill-pre">[^<]*</span>)?(?:[A-Za-z]+ · )?)v%s</span>' % re.escape(old), r"\g<1>v%s</span>" % new, d.txt)
    assert k == 1, (app, "pastilla", k)
    d.txt = t
    d.rep('version: "%s", prefix:' % old, 'version: "%s", prefix:' % new, 1)
    d.rep("(%d pruebas)" % n_old, "(%d pruebas)" % n_new, 1)
    t, k = re.subn(r"pruebas \(%d\)" % n_old, "pruebas (%d)" % n_new, d.txt)
    if k == 0:
        t, k = re.subn(r"Ejecutar %d pruebas" % n_old, "Ejecutar %d pruebas" % n_new, d.txt)
    assert k >= 1, (app, "botón de pruebas")
    d.txt = t

    d.rep('''            <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-file"/></svg>Enviar al Expediente (Recetario)</button>''',
          '''            <button type="button" class="btn btn-primary btn-sm" id="btn-consulta-expediente"><svg class="ic"><use href="#i-file"/></svg>Guardar consulta completa en Expediente</button>
            <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-file"/></svg>Enviar al Expediente (Recetario)</button>''', 1)
    t, k = re.subn(r"(\n        if \(idx >= 0 && Array\.isArray\(fichas\[idx\]\.pendientes\)\) obj\.pendientes = fichas\[idx\]\.pendientes; /\* v[0-9.]+: pendientes del Escriba \*/)",
                   lambda mm: mm.group(1) + "\n        if (idx >= 0 && fichas[idx].rxPacienteId) obj.rxPacienteId = fichas[idx].rxPacienteId; /* v%s: viaje redondo con el Expediente */" % new, d.txt)
    assert k == 1, (app, "pendientes", k)
    d.txt = t
    d.rep('        return {\n          formato: "ra-receta-borrador", version: "1.0.0", id: "b_" + rnd,',
          '        const borr = {\n          formato: "ra-receta-borrador", version: "1.0.0", id: "b_" + rnd,', 1)
    d.rep("        };\n      }\n      function raSendToRecetario() {",
          "        };\n        if (px && px.rxPacienteId) borr.paciente.pacienteId = String(px.rxPacienteId); /* v%s: el mismo paciente del Expediente */\n        return borr;\n      }\n      function raSendToRecetario() {" % new, 1)
    d.rep('        return {\n          formato: "ra-nota-borrador",', '        const nb = {\n          formato: "ra-nota-borrador",', 1)
    i0 = d.txt.index("      function raBuildNotaInboxPayload() {")
    i1 = d.txt.index("\n        };\n      }\n", i0)
    d.txt = d.txt[:i1] + "\n        };\n        if (f && f.rxPacienteId) nb.paciente.pacienteId = String(f.rxPacienteId); /* v%s: el mismo paciente del Expediente */\n        return nb;\n      }\n" % new + d.txt[i1 + len("\n        };\n      }\n"):]
    d.rep('      $("btn-nota-expediente").addEventListener("click", raSendNotaToExpediente);\n',
          '      $("btn-nota-expediente").addEventListener("click", raSendNotaToExpediente);\n' + RECEPTOR % sub, 1)
    d.rep("      if (fInit) syncFichaToApp(fInit);\n",
          "      if (fInit) syncFichaToApp(fInit);\n      raAtenderHash(); /* v%s · «Atender en %s» desde el Expediente del Recetario */\n      window.addEventListener(\"hashchange\", raAtenderHash);\n" % (new, corto), 1)
    d.rep('          get "raBuildNotaInboxPayload"() { return raBuildNotaInboxPayload; },',
          '          get "raBuildNotaInboxPayload"() { return raBuildNotaInboxPayload; },\n          get "raLeerAtender"() { return raLeerAtender; },\n          get "raFichaDesdeAtender"() { return raFichaDesdeAtender; },', 1)
    d.save()

    s = Doc("apps/%s/selftest.js" % app)
    if app == "oftalmo":
        s.rep('["Versión %s y contador' % old, '["Versión %s y contador' % new, 1)
        s.rep('APP_META.version === "%s"' % old, 'APP_META.version === "%s"' % new, 1)
        s.txt = s.txt.replace('indexOf("v%s")' % old, 'indexOf("v%s")' % new)
    m = re.search(r"\}\]\n(\s*)\];\n(\s*)return tests;\n", s.txt)
    assert m, app + ": no encontré el final del arreglo de pruebas"
    s.txt = s.txt[:m.start()] + PRUEBA % sub + m.group(1) + "];\n" + m.group(2) + "return tests;\n" + s.txt[m.end():]
    s.save()

    w = Doc("apps/%s/sw.js" % app)
    w.rep('const CACHE_NAME = "%s-assist-v%s";' % (app, old), 'const CACHE_NAME = "%s-assist-v%s";' % (app, new), 1)
    w.txt = w.txt.replace("%s Assist v%s" % (nombre, old), "%s Assist v%s" % (nombre, new))
    w.save()

    h = Doc("index.html")
    i = h.txt.index('          id: "%s",' % app)
    j = h.txt.index('\n        {\n          id:', i)
    blk = h.txt[i:j]
    nb = blk.replace('version: "v%s"' % old, 'version: "v%s"' % new, 1).replace('"%d pruebas"' % n_old, '"%d pruebas"' % n_new, 1)
    assert nb != blk and ("v" + new) in nb and ("%d pruebas" % n_new) in nb, app
    h.txt = h.txt[:i] + nb + h.txt[j:]
    h.save()

    e = Doc("pruebas/e2e_ra.cjs")
    a, b = "'%s-assist-v%s'" % (app, old), "'%s-assist-v%s'" % (app, new)
    assert e.txt.count(a) >= 1, a
    e.txt = e.txt.replace(a, b)
    e.save()

    c = Doc("CLAUDE.md")
    fila = re.search(r"^\| %s \| %s Assist \| v%s \| %d \|.*\) \|$" % (re.escape(app), re.escape(nombre), re.escape(old), n_old), c.txt, re.M)
    assert fila, app + ": fila de CLAUDE.md"
    linea = fila.group(0)
    nueva = linea.replace("| v%s | %d |" % (old, n_old), "| v%s | %d |" % (new, n_new), 1)
    nueva = nueva[:-len(") |")] + " + viaje redondo con el Recetario [`#atender` + «Guardar consulta completa en Expediente»]) |"
    c.txt = c.txt.replace(linea, nueva, 1)
    c.save()
    print("   ", app, old, "->", new, "·", n_old, "->", n_new)


for app in APPS:
    if not SOLO or SOLO == app:
        parchar(app)
