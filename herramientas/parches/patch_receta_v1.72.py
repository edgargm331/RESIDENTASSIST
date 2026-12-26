# -*- coding: utf-8 -*-
"""Recetario v1.72: acceso obligatorio con Google, Apple, Microsoft o PIN; cero bypass sin cuenta."""
import hashlib
import io
import os
import re

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def patch_file(rel, edits):
    p = os.path.join(RAIZ, rel)
    t = io.open(p, encoding="utf-8").read()
    for a, b, n in edits:
        c = t.count(a)
        if c != n:
            raise AssertionError(f"{rel}: esperado {n}, encontrado {c} para {a[:80]!r}")
        t = t.replace(a, b)
    io.open(p, "w", encoding="utf-8", newline="").write(t)
    print("ok", rel)


# 1. apps/receta/principal.js
PR_JS_EDITS = [
    (
        '  const S = { base: null, abierta: false, pausa: false, armada: false, capas: [], escalones: 0, ignoraPop: 0, turno: Promise.resolve(), reg: { paso: 0, pintado: -1 }, borradores: {}, consulta: null, marcos: {}, orden: [], panel: null, firma: "", invitado: false, retomar: null, vuelve: null, auto: false, tGuarda: 0 };',
        '  const S = { base: null, abierta: false, pausa: false, armada: false, capas: [], escalones: 0, ignoraPop: 0, turno: Promise.resolve(), reg: { paso: 0, pintado: -1 }, oauth: null, abrirRespaldo: false, borradores: {}, consulta: null, marcos: {}, orden: [], panel: null, firma: "", invitado: false, retomar: null, vuelve: null, auto: false, tGuarda: 0 };\n  const PROVS = { google: "Google", apple: "Apple", microsoft: "Microsoft" };',
        1,
    ),
    (
        '    document.body.prepend(crea(\'<svg class="hidden" aria-hidden="true"><symbol id="pr-i-lupa" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></symbol><symbol id="pr-i-libro" viewBox="0 0 24 24"><path d="M12 6c-2-1.6-5-2-8-2v14c3 0 6 .4 8 2 2-1.6 5-2 8-2V4c-3 0-6 .4-8 2zM12 6v14"/></symbol><symbol id="pr-i-mas" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol><symbol id="pr-i-chev" viewBox="0 0 24 24"><path d="M9 6l6 6-6 6"/></symbol><symbol id="pr-i-down" viewBox="0 0 24 24"><path d="M6 9l6 6 6-6"/></symbol></svg>\'));',
        '    document.body.prepend(crea(\'<svg class="hidden" aria-hidden="true"><symbol id="pr-i-lupa" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></symbol><symbol id="pr-i-libro" viewBox="0 0 24 24"><path d="M12 6c-2-1.6-5-2-8-2v14c3 0 6 .4 8 2 2-1.6 5-2 8-2V4c-3 0-6 .4-8 2zM12 6v14"/></symbol><symbol id="pr-i-mas" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol><symbol id="pr-i-chev" viewBox="0 0 24 24"><path d="M9 6l6 6-6 6"/></symbol><symbol id="pr-i-down" viewBox="0 0 24 24"><path d="M6 9l6 6 6-6"/></symbol><symbol id="pr-i-google" viewBox="0 0 24 24"><path fill="#4285F4" d="M23.49 12.27c0-.79-.07-1.54-.19-2.27H12v4.51h6.47a5.53 5.53 0 0 1-2.4 3.63v3.02h3.88c2.27-2.09 3.54-5.17 3.54-8.89Z"/><path fill="#34A853" d="M12 24c3.24 0 5.95-1.07 7.94-2.91l-3.88-3.02c-1.08.72-2.45 1.15-4.06 1.15-3.12 0-5.77-2.11-6.72-4.95H1.27v3.12A12 12 0 0 0 12 24Z"/><path fill="#FBBC05" d="M5.28 14.27A7.2 7.2 0 0 1 4.9 12c0-.79.14-1.56.38-2.27V6.61H1.27A12 12 0 0 0 0 12c0 1.94.46 3.77 1.27 5.39l4.01-3.12Z"/><path fill="#EA4335" d="M12 4.78c1.76 0 3.34.61 4.58 1.79l3.44-3.44C17.95 1.19 15.24 0 12 0 7.31 0 3.25 2.69 1.27 6.61l4.01 3.12C6.23 6.89 8.88 4.78 12 4.78Z"/></symbol><symbol id="pr-i-apple" viewBox="0 0 24 24"><path fill="currentColor" d="M16.37 12.64c-.02-2.28 1.86-3.38 1.94-3.43-1.06-1.55-2.71-1.76-3.29-1.78-1.4-.14-2.74.83-3.45.83-.72 0-1.82-.81-3-.79-1.54.02-2.96.9-3.75 2.28-1.6 2.78-.41 6.9 1.15 9.15.76 1.1 1.67 2.34 2.86 2.3 1.15-.05 1.59-.74 2.98-.74 1.39 0 1.79.74 3 .71 1.24-.02 2.02-1.12 2.77-2.22.88-1.28 1.24-2.52 1.26-2.58-.03-.01-2.44-.94-2.47-3.73ZM14.12 5.95c.63-.77 1.06-1.84.94-2.91-.91.04-2.02.61-2.67 1.37-.58.67-1.1 1.76-.96 2.81 1.02.08 2.06-.51 2.69-1.27Z"/></symbol><symbol id="pr-i-microsoft" viewBox="0 0 24 24"><rect x="1.5" y="1.5" width="9.8" height="9.8" fill="#F25022"/><rect x="12.7" y="1.5" width="9.8" height="9.8" fill="#7FBA00"/><rect x="1.5" y="12.7" width="9.8" height="9.8" fill="#00A4EF"/><rect x="12.7" y="12.7" width="9.8" height="9.8" fill="#FFB900"/></symbol></svg>\'));',
        1,
    ),
    (
        '    inicio.prepend(crea(\'<div class="pr-registro" id="pr-registro"></div>\'));\n    inicio.append(crea(\'<div class="pr-ligas pr-afuera"><a class="pr-liga" href="\' + ESTUDIO.apps[2] + \'">Usar las apps sin entrar</a></div>\'));',
        '    inicio.prepend(crea(\'<div class="pr-registro" id="pr-registro"></div>\'));',
        1,
    ),
    (
        '  function pintaMas() {\n    const r = rol(), claro = !document.body.classList.contains("dark"), f = r + claro, h = $("pr-mas");\n    if (h.dataset.f === f) return;\n    h.dataset.f = f;\n    $("pr-mas-todo").firstChild.textContent = r === "estudiante" ? "Historia clínica, respaldo y seguridad" : "Todo el Recetario: documentos, respaldo y seguridad";\n    const fila = (a, icn, t, s) => \'<button type="button" class="pr-fila" \' + a + \'><span class="pr-ini-px">\' + ic(icn) + "</span><div><b>" + t + "</b>" + (s ? \'<span class="pr-l2">\' + s + "</span>" : "") + \'</div><span class="pr-chev" aria-hidden="true">\' + ic("pr-i-chev") + "</span></button>";\n    h.innerHTML = \'<h2 class="pr-h2">Más</h2><div class="pr-mas-grid"><div class="pr-lista">\' +\n      (r === "estudiante" ? "" : fila(\'data-pr="tab" data-tab="receta"\', "i-rx", "Nueva receta", "Catálogo, plantillas y PDF") + fila(\'data-pr="tab" data-tab="historial"\', "i-hist", "Recetas y documentos", "Todo lo que has emitido") + fila(\'data-pr="agenda"\', "i-cal", "Agenda", "") + fila(\'data-pr="caja"\', "i-pdf", "Caja del consultorio", "")) +\n      fila(\'data-pr="pag" data-k="apps"\', "i-home", "Todas las apps", "Las 21, por especialidad") + \'</div><div class="pr-lista">\' +\n      fila(\'data-pr="perfil"\', "i-user", "Mi perfil", r === "estudiante" ? "Nombre y cédula" : "Datos, firma, papel y pruebas") + fila(\'data-pr="quien-soy"\', "i-users", "Quién soy", ROLES[r][0]) +\n      fila(\'data-pr="guia"\', "pr-i-libro", "Cómo funciona esta página", "Guía rápida en 3 pasos") +\n      fila(\'data-pr="tema"\', "i-sun", claro ? "Usar tema oscuro" : "Usar tema claro", "") + fila(\'data-pr="cerrar"\', "i-lock", "Cerrar sesión", "") + "</div></div>";\n  }',
        '  function pintaMas() {\n    const r = rol(), claro = !document.body.classList.contains("dark"), cn = S.base.cuentaNube ? S.base.cuentaNube() : null, f = r + claro + (cn ? cn.email : ""), h = $("pr-mas");\n    if (h.dataset.f === f) return;\n    h.dataset.f = f;\n    $("pr-mas-todo").firstChild.textContent = r === "estudiante" ? "Historia clínica, respaldo y seguridad" : "Todo el Recetario: documentos, respaldo y seguridad";\n    const fila = (a, icn, t, s) => \'<button type="button" class="pr-fila" \' + a + \'><span class="pr-ini-px">\' + ic(icn) + "</span><div><b>" + t + "</b>" + (s ? \'<span class="pr-l2">\' + s + "</span>" : "") + \'</div><span class="pr-chev" aria-hidden="true">\' + ic("pr-i-chev") + "</span></button>";\n    const nubeSub = cn ? ((PROVS[cn.provider] || "Correo") + " · " + esc(cn.email)) : "";\n    h.innerHTML = \'<h2 class="pr-h2">Más</h2><div class="pr-mas-grid"><div class="pr-lista">\' +\n      (r === "estudiante" ? "" : fila(\'data-pr="tab" data-tab="receta"\', "i-rx", "Nueva receta", "Catálogo, plantillas y PDF") + fila(\'data-pr="tab" data-tab="historial"\', "i-hist", "Recetas y documentos", "Todo lo que has emitido") + fila(\'data-pr="agenda"\', "i-cal", "Agenda", "") + fila(\'data-pr="caja"\', "i-pdf", "Caja del consultorio", "")) +\n      fila(\'data-pr="pag" data-k="apps"\', "i-home", "Todas las apps", "Las 21, por especialidad") + \'</div><div class="pr-lista">\' +\n      fila(\'data-pr="perfil"\', "i-user", "Mi perfil", nubeSub || (r === "estudiante" ? "Nombre y cédula" : "Datos, firma, papel y pruebas")) + fila(\'data-pr="quien-soy"\', "i-users", "Quién soy", ROLES[r][0]) +\n      fila(\'data-pr="guia"\', "pr-i-libro", "Cómo funciona esta página", "Guía rápida en 3 pasos") +\n      fila(\'data-pr="tema"\', "i-sun", claro ? "Usar tema oscuro" : "Usar tema claro", "") + fila(\'data-pr="cerrar"\', "i-lock", "Cerrar sesión", "") + "</div></div>";\n  }',
        1,
    ),
    (
        '''  function pintaRegistro() {
    const p = S.reg.paso, h = $("pr-registro");
    if (S.reg.pintado === p) return;
    S.reg.pintado = p;
    const pasos = '<div class="pr-pasos" role="img" aria-label="Paso ' + (p + 1) + ' de 3">' + [0, 1, 2].map((i) => '<i class="' + (i <= p ? "ya" : "") + '"></i>').join("") + "</div>";
    const atras = p ? '<button type="button" class="btn btn-secondary btn-sm pr-atras" data-pr="reg-atras">' + ic("i-back") + " Atrás</button>" : "";
    if (p === 0) h.innerHTML = "<div>" + pasos + '<h2 class="pr-h2">¿Quién eres?</h2><p class="pr-mut" style="margin-top:8px">Con esto armamos tu página principal. La puedes cambiar después.</p>' + avisoLugar() + rolesHtml("") + '<div class="pr-ligas"><button type="button" class="pr-liga" data-pr="respaldo">Ya tengo cuenta: recuperarla con mi respaldo</button><a class="pr-liga" href="' + ESTUDIO.apps[2] + '">Ver las apps sin registrarme</a></div></div>';
    else if (p === 1) h.innerHTML = "<div>" + pasos + atras + '<h2 class="pr-h2" style="margin-top:16px">' + (rol() === "estudiante" ? "¿Qué estás rotando?" : rol() === "residente" ? "¿Cuál es tu especialidad?" : "¿Con qué especialidad empiezas?") + '</h2><p class="pr-mut" style="margin-top:8px">Es la app que abrirás desde tu inicio. Puedes cambiar cuando quieras.</p>' + rejilla("reg-esp", lee(K.esp)) + "</div>";
    else {
      const m = S.base.medico();
      h.innerHTML = "<div>" + pasos + atras + '<h2 class="pr-h2" style="margin-top:16px">Tu nombre y tu PIN</h2><p class="pr-mut" style="margin-top:8px">Tu expediente queda cifrado solo en este teléfono. No pedimos correo.</p><form id="pr-alta" autocomplete="off">' +
        '<label class="pr-campo"><span>Tu nombre</span><input type="text" id="pr-r-nombre" autocomplete="name" placeholder="' + (rol() === "estudiante" ? "Sofía Márquez" : "Dra. Sofía Márquez") + '" value="' + esc(m.nombre || "") + '"></label>' +
        (rol() === "estudiante" ? '<p class="pr-mut pr-chico" style="margin-top:14px">Tendrás un expediente de práctica. Las recetas se activan cuando registres tu cédula.</p>' : '<label class="pr-campo"><span>Cédula profesional (opcional)</span><input type="text" id="pr-r-cedula" inputmode="numeric" maxlength="12" placeholder="Puedes ponerla después en Perfil" value="' + esc(m.cedula || "") + '"></label>') +
        '<label class="pr-campo"><span>PIN de 6 dígitos</span><input type="password" id="pr-r-pin" inputmode="numeric" maxlength="6" pattern="[0-9]*" autocomplete="new-password"></label><label class="pr-campo"><span>Repite tu PIN</span><input type="password" id="pr-r-pin2" inputmode="numeric" maxlength="6" pattern="[0-9]*" autocomplete="new-password"></label>' +
        '<p class="pr-error" id="pr-r-error" role="alert" hidden></p><button type="submit" class="btn btn-primary pr-cta" id="pr-r-ok" style="margin-top:20px">Entrar a mi página</button></form><p class="pr-mut pr-chico" style="margin-top:14px">Al entrar te daremos un código de respaldo por si algún día olvidas tu PIN.</p></div>';
      $("pr-alta").addEventListener("submit", (e) => { e.preventDefault(); alta(); });
    }
    window.scrollTo(0, 0);
  }''',
        '''  function oauthHtml() {
    const cn = S.base.cuentaNube ? S.base.cuentaNube() : null;
    const av = S.oauth && S.oauth.msg ? '<div class="pr-oauth-msg ' + esc(S.oauth.kind || "") + '" role="status">' + esc(S.oauth.msg) + "</div>" : "";
    if (cn && cn.email) {
      return av + '<div class="pr-oauth-msg ok" role="status">Conectado con ' + esc(PROVS[cn.provider] || "tu cuenta") + " · " + esc(cn.email) + ". Elige tu perfil para terminar.</div>";
    }
    const b = (prov, ico, txt) => '<button type="button" class="pr-oauth-btn" data-pr="oauth" data-prov="' + prov + '"><svg aria-hidden="true"><use href="#' + ico + '"/></svg><span>' + txt + "</span></button>";
    return av + '<div class="pr-oauth" aria-label="Entrar con Google, Apple o Microsoft">' +
      b("google", "pr-i-google", "Continuar con Google") +
      b("apple", "pr-i-apple", "Continuar con Apple") +
      b("microsoft", "pr-i-microsoft", "Continuar con Microsoft") +
      '</div><div class="pr-sep">o crea tu cuenta con PIN en este equipo</div>';
  }
  function pintaRegistro() {
    const p = S.reg.paso, h = $("pr-registro"), cn = S.base.cuentaNube ? S.base.cuentaNube() : null;
    const claveP = String(p) + "|" + (S.oauth ? S.oauth.msg : "") + "|" + (cn ? cn.email : "");
    if (S.reg.pintado === claveP) return;
    S.reg.pintado = claveP;
    const pasos = '<div class="pr-pasos" role="img" aria-label="Paso ' + (p + 1) + ' de 3">' + [0, 1, 2].map((i) => '<i class="' + (i <= p ? "ya" : "") + '"></i>').join("") + "</div>";
    const atras = p ? '<button type="button" class="btn btn-secondary btn-sm pr-atras" data-pr="reg-atras">' + ic("i-back") + " Atrás</button>" : "";
    if (p === 0) h.innerHTML = "<div>" + pasos + '<h2 class="pr-h2">¿Quién eres?</h2><p class="pr-mut" style="margin-top:8px">Crea tu cuenta o inicia sesión para abrir tu especialidad y tu expediente.</p>' + avisoLugar() + oauthHtml() + rolesHtml("") + '<div class="pr-ligas"><a class="pr-liga" href="../../acceso/?modo=login">Ya tengo cuenta: iniciar sesión con correo</a><button type="button" class="pr-liga" data-pr="respaldo">Recuperar cuenta con mi respaldo</button></div></div>';
    else if (p === 1) h.innerHTML = "<div>" + pasos + atras + '<h2 class="pr-h2" style="margin-top:16px">' + (rol() === "estudiante" ? "¿Qué estás rotando?" : rol() === "residente" ? "¿Cuál es tu especialidad?" : "¿Con qué especialidad empiezas?") + '</h2><p class="pr-mut" style="margin-top:8px">Es la app que abrirás desde tu inicio. Puedes cambiar cuando quieras.</p>' + rejilla("reg-esp", lee(K.esp)) + "</div>";
    else {
      const m = S.base.medico(), nomIni = m.nombre || (cn && cn.name) || "";
      const subPin = cn && cn.email ? ("Conectado con " + (PROVS[cn.provider] || "tu cuenta") + " (" + cn.email + "). Crea un PIN de 6 dígitos para cifrar tu expediente en este equipo.") : "Tu expediente queda cifrado solo en este equipo con tu PIN de 6 dígitos.";
      h.innerHTML = "<div>" + pasos + atras + '<h2 class="pr-h2" style="margin-top:16px">Tu nombre y tu PIN</h2><p class="pr-mut" style="margin-top:8px">' + esc(subPin) + '</p><form id="pr-alta" autocomplete="off">' +
        '<label class="pr-campo"><span>Tu nombre</span><input type="text" id="pr-r-nombre" autocomplete="name" placeholder="' + (rol() === "estudiante" ? "Sofía Márquez" : "Dra. Sofía Márquez") + '" value="' + esc(nomIni) + '"></label>' +
        (rol() === "estudiante" ? '<p class="pr-mut pr-chico" style="margin-top:14px">Tendrás un expediente de práctica. Las recetas se activan cuando registres tu cédula.</p>' : '<label class="pr-campo"><span>Cédula profesional (opcional)</span><input type="text" id="pr-r-cedula" inputmode="numeric" maxlength="12" placeholder="Puedes ponerla después en Perfil" value="' + esc(m.cedula || "") + '"></label>') +
        '<label class="pr-campo"><span>PIN de 6 dígitos</span><input type="password" id="pr-r-pin" inputmode="numeric" maxlength="6" pattern="[0-9]*" autocomplete="new-password"></label><label class="pr-campo"><span>Repite tu PIN</span><input type="password" id="pr-r-pin2" inputmode="numeric" maxlength="6" pattern="[0-9]*" autocomplete="new-password"></label>' +
        '<p class="pr-error" id="pr-r-error" role="alert" hidden></p><button type="submit" class="btn btn-primary pr-cta" id="pr-r-ok" style="margin-top:20px">Entrar a mi página</button></form><p class="pr-mut pr-chico" style="margin-top:14px">Al entrar te daremos un código de respaldo por si algún día olvidas tu PIN.</p></div>';
      $("pr-alta").addEventListener("submit", (e) => { e.preventDefault(); alta(); });
    }
    window.scrollTo(0, 0);
  }''',
        1,
    ),
    (
        '    else if (a === "respaldo") recuperar();',
        '    else if (a === "oauth") {\n      const u = S.base.oauthUrl ? S.base.oauthUrl(b.dataset.prov, { rol: lee(K.rol) || "", esp: lee(K.esp) || "", modo: "registro" }) : "";\n      if (u) window.location.href = u;\n      else B.toast("No se pudo iniciar el acceso con " + (PROVS[b.dataset.prov] || "ese proveedor") + ".");\n    }\n    else if (a === "respaldo") recuperar();',
        1,
    ),
    (
        '''    /* #registro o #registro=residente: el Hub y la portada mandan aquí con el perfil ya elegido */
    registro(h) {
      const m = /^#registro(?:=(general|residente|estudiante))?$/.exec(String(h || ""));
      if (!m) return false;
      if (lee(K.activa) === "0") { try { localStorage.removeItem(K.activa); } catch (_) {} }
      if (m[1] && !lee("ra_v1_receta_boveda")) { pon(K.rol, m[1]); S.reg.paso = aqui() ? 0 : Math.max(S.reg.paso, 1); }
      try { window.history.replaceState(window.history.state, "", window.location.pathname + window.location.search); } catch (_) {}
      return true;
    },
    invitar() { S.invitado = true; if (lee(K.activa) === "0") { try { localStorage.removeItem(K.activa); } catch (_) {} } invita(); },
    iniciar(base) { S.base = base; arma(); pinta(); },''',
        '''    /* #registro, #registro=residente, #respaldo o retorno #oauth=... desde Google/Apple/Microsoft */
    registro(h) {
      const s = String(h || "");
      if (s === "#respaldo") {
        if (lee(K.activa) === "0") { try { localStorage.removeItem(K.activa); } catch (_) {} }
        S.abrirRespaldo = true;
        try { window.history.replaceState(window.history.state, "", window.location.pathname + window.location.search); } catch (_) {}
        return true;
      }
      if (/^#oauth(?:_error)?=/.test(s)) {
        const q = new URLSearchParams(s.slice(1)), prov = q.get("provider") || "", err = q.get("oauth_error") || "", ok = q.get("oauth") === "ok", r = q.get("rol") || "", e = q.get("esp") || "";
        if (lee(K.activa) === "0") { try { localStorage.removeItem(K.activa); } catch (_) {} }
        if (r && ROLES[r] && !lee("ra_v1_receta_boveda")) pon(K.rol, r);
        if (e && ES[e] && !lee("ra_v1_receta_boveda")) pon(K.esp, e);
        if (err) {
          const nom = PROVS[prov] || "ese proveedor";
          S.oauth = {
            kind: err === "email_unverified" ? "danger" : "warn",
            msg: err === "provider_disabled" || err === "server_not_ready"
              ? "El acceso con " + nom + " estará activo en cuanto se configuren sus llaves en Cloudflare. Mientras tanto, crea tu cuenta aquí abajo en 30 segundos."
              : err === "cancelled"
              ? "Cancelaste el acceso con " + nom + ". Puedes intentarlo otra vez o crear tu cuenta aquí abajo."
              : "No se pudo completar el acceso con " + nom + ". Intenta de nuevo o crea tu cuenta aquí abajo."
          };
        } else if (ok) {
          S.oauth = { pending: true, prov, msg: "Confirmando tu sesión con " + (PROVS[prov] || "tu cuenta") + "…" };
        }
        try { window.history.replaceState(window.history.state, "", window.location.pathname + window.location.search); } catch (_) {}
        return true;
      }
      const m = /^#registro(?:=(general|residente|estudiante))?$/.exec(s);
      if (!m) return false;
      if (lee(K.activa) === "0") { try { localStorage.removeItem(K.activa); } catch (_) {} }
      if (m[1] && !lee("ra_v1_receta_boveda")) { pon(K.rol, m[1]); S.reg.paso = aqui() ? 0 : Math.max(S.reg.paso, 1); }
      try { window.history.replaceState(window.history.state, "", window.location.pathname + window.location.search); } catch (_) {}
      return true;
    },
    invitar() { S.invitado = true; if (lee(K.activa) === "0") { try { localStorage.removeItem(K.activa); } catch (_) {} } invita(); },
    iniciar(base) {
      S.base = base; arma(); pinta();
      if (S.abrirRespaldo && !base.hayCuenta()) { S.abrirRespaldo = false; setTimeout(recuperar, 60); }
      if (S.oauth && S.oauth.pending && base.completarOauth) {
        const prov = S.oauth.prov;
        base.completarOauth(prov).then((u) => {
          S.oauth = { kind: "ok", msg: "" };
          S.reg.pintado = -1;
          pinta();
          if (u && u.email) base.toast("Conectado con " + (PROVS[prov] || "tu cuenta") + " (" + u.email + ").");
        }).catch(() => {
          S.oauth = { kind: "danger", msg: "No pudimos confirmar tu sesión con " + (PROVS[prov] || "tu cuenta") + ". Revisa que las cookies estén permitidas e intenta de nuevo." };
          S.reg.pintado = -1;
          pinta();
        });
      }
    },''',
        1,
    ),
]
patch_file("apps/receta/principal.js", PR_JS_EDITS)

# 2. apps/receta/principal.css
PR_CSS_EDITS = [
    (
        '''/* Con la sesión cerrada, las calculadoras se usan sin PIN */
.pr-afuera { display: none; align-items: center; }
body.pr-on:not(.pr-abierta) .pr-afuera { display: flex; }''',
        '''/* Acceso con Google, Apple y Microsoft en el registro */
.pr-oauth { display: flex; flex-direction: column; gap: 9px; margin-top: 16px; }
.pr-oauth-btn {
  display: flex; align-items: center; justify-content: center; gap: 10px; width: 100%; min-height: 48px;
  padding: 10px 16px; border: 1px solid var(--line-2); border-radius: 15px; background: var(--card);
  color: var(--text); font-size: 14.5px; font-weight: 650; box-shadow: var(--pr-elev);
  transition: border-color 0.16s ease, background-color 0.15s ease, transform 0.12s ease;
}
.pr-oauth-btn:hover { border-color: var(--gold-line); background: var(--tint-1); }
.pr-oauth-btn:active { background: var(--tint-2); transform: scale(0.99); }
.pr-oauth-btn svg { width: 19px; height: 19px; flex: none; display: block; }
.pr-sep { display: flex; align-items: center; gap: 12px; margin: 16px 0 4px; color: var(--muted); font-size: 12.5px; font-weight: 550; }
.pr-sep::before, .pr-sep::after { content: ""; flex: 1; height: 1px; background: var(--line); }
.pr-oauth-msg { margin-top: 14px; padding: 11px 14px; border-radius: 14px; border: 1px solid var(--line-2); background: var(--card); font-size: 13.5px; line-height: 1.45; color: var(--text-2); }
.pr-oauth-msg.ok { background: var(--ok-bg); border-color: var(--ok-line); color: var(--ok-ink); }
.pr-oauth-msg.warn { background: var(--warn-bg); border-color: var(--warn-line); color: var(--warn-ink); }
.pr-oauth-msg.danger { background: var(--danger-bg); border-color: var(--danger-line); color: var(--danger-ink); }''',
        1,
    ),
    (
        '  body.pr-on:not(.pr-abierta) .pr-afuera { justify-content: center; }\n',
        '',
        1,
    ),
]
patch_file("apps/receta/principal.css", PR_CSS_EDITS)

# 3. apps/receta/index.html
PR_HTML_OAUTH = '''      const OFFICIAL_CLOUD_URL = "https://residentassist-cloud.edgargm331.workers.dev";
      const prCloudUrl = () => {
        const isLocal = location.hostname === "localhost" || location.hostname === "127.0.0.1";
        const qApi = isLocal ? (new URLSearchParams(location.search).get("api") || "").trim() : "";
        let saved = "";
        try { saved = String(localStorage.getItem("ra_v1_cloud_url") || "").trim(); } catch (_) {}
        return qApi || (isLocal ? saved : "") || OFFICIAL_CLOUD_URL;
      };
      const prCuentaNube = () => {
        try {
          const d = JSON.parse(localStorage.getItem("ra_v1_cuenta_activa") || "null");
          return d && d.email ? d : null;
        } catch (_) { return null; }
      };
      const prBase = {
        esc, toast: showToast, confirmar: appConfirm, setTab, renderAll, actividad: touchActivity, atenderKey: ATENDER_KEY,
        cuentaNube: prCuentaNube,
        oauthUrl: (prov, extra) => {
          if (!window.RACloud || typeof window.RACloud.createClient !== "function") return "";
          const base = prCloudUrl();
          if ((location.hostname === "localhost" || location.hostname === "127.0.0.1") && base !== OFFICIAL_CLOUD_URL) safeSet("ra_v1_cloud_url", base);
          return window.RACloud.createClient({ baseUrl: base }).buildOauthStartUrl(prov, Object.assign({ returnPath: "/apps/receta/" }, extra || {}));
        },
        completarOauth: async (prov) => {
          if (!window.RACloud || typeof window.RACloud.createClient !== "function") throw new Error("RACloud no disponible");
          const cli = window.RACloud.createClient({ baseUrl: prCloudUrl() });
          const res = await cli.refreshSession();
          if (!res || !res.user || !res.user.email) throw new Error("Sesión no confirmada");
          const u = { email: res.user.email, name: res.user.displayName || "", provider: prov || ((res.user.providers && res.user.providers[0]) || "email"), ts: Date.now() };
          safeSet("ra_v1_cuenta_activa", JSON.stringify(u));
          if (u.name && !localStorage.getItem(MK("med_nombre"))) { safeSet(MK("med_nombre"), u.name); loadMedicoUi(); }
          try { sessionStorage.setItem("ra_v1_auth_hint", "1"); } catch (_) {}
          return u;
        },'''

patch_file("apps/receta/index.html", [
    ('      const prBase = {\n        esc, toast: showToast, confirmar: appConfirm, setTab, renderAll, actividad: touchActivity, atenderKey: ATENDER_KEY,', PR_HTML_OAUTH, 1),
    ('?v=1.71', '?v=1.72', 8),
    ('<h1>Recetario <span class="spec-pill">v1.71</span></h1>', '<h1>Recetario <span class="spec-pill">v1.72</span></h1>', 1),
])

# 4. apps/receta/selftest.js
ST_OLD = '''        t("189. v1.71 Escritorio refinado: estilos de 2 columnas para Inicio, Consulta, Estudio y Más, y marca en la barra lateral", () => {
          const css = [...document.styleSheets].filter((sh) => /principal\\.css/.test(sh.href || "")).flatMap((sh) => { try { return [...sh.cssRules].map((r) => r.cssText); } catch (_) { return []; } }).join(" ");
          return !css || (/pr-ini-grid/.test(css) && /pr-c-grid/.test(css) && /pr-mas-grid/.test(css) && /pr-nav-brand/.test(css));
        });'''

ST_NEW = ST_OLD + '''
        t("190. v1.72 Acceso obligatorio: Google, Apple y Microsoft en RACloud y sin puerta «Usar las apps sin entrar»", () => {
          const cli = window.RACloud && window.RACloud.createClient({ baseUrl: "https://residentassist-cloud.edgargm331.workers.dev" });
          return !document.querySelector(".pr-afuera") && !!cli && typeof cli.buildOauthStartUrl === "function" &&
            ["google", "apple", "microsoft"].every((p) => cli.buildOauthStartUrl(p, { returnPath: "/apps/receta/" }).includes("/v1/auth/oauth/" + p + "/start"));
        });'''

patch_file("apps/receta/selftest.js", [(ST_OLD, ST_NEW, 1)])

# 5. apps/receta/sw.js (subir a v1.72 y recalcular huellas SHA-256)
sw_path = os.path.join(RAIZ, "apps/receta/sw.js")
sw = io.open(sw_path, encoding="utf-8").read()
assert sw.count("1.71") == 3, sw.count("1.71")
sw = sw.replace("1.71", "1.72")
hashes = []
for f in ["catalogo.js", "plantillas.js", "selftest.js", "principal.js", "principal.css"]:
    data = io.open(os.path.join(RAIZ, "apps/receta", f), encoding="utf-8").read().replace("\r\n", "\n")
    h = hashlib.sha256(data.encode("utf-8")).hexdigest()[:12]
    hashes.append(f"{f} {h}")
hash_line = "// " + " · ".join(hashes)
sw, n_sub = re.subn(r"^// catalogo\.js [0-9a-f]{12}.*$", hash_line, sw, count=1, flags=re.M)
assert n_sub == 1, "No se encontró línea de huellas en sw.js"
io.open(sw_path, "w", encoding="utf-8", newline="").write(sw)
print("ok apps/receta/sw.js ->", hash_line)
