/* Resident Assist - nucleo compartido RACloud 1.0.0 (cliente Resident ID, E2EE, Consultorio Lite y Stripe MX)
   Sintaxis ES5 estricta (var/function). Sin URLs fijas ni escritura en localStorage al cargar.
   Access token solo en memoria RAM; refresh rotatorio por cookie HttpOnly o transporte explicito. */
(function (root) {
  "use strict";

  var VERSION = "1.0.0";
  var REQ_TIMEOUT_MS = 20000;
  var FORBIDDEN_BOOKING_KEYS = [
    "diagnostico", "dx", "cie10", "motivo", "sintomas", "alergias", "notas", "nota",
    "receta", "medicamentos", "padecimiento", "antecedentes", "exploracion", "estudios",
    "curp", "nss", "rfc", "clinicalnote", "reason"
  ];

  var OFFICIAL_CLOUD_HOST = "residentassist-cloud.edgargm331.workers.dev";
  var SUBDOMAIN_RE = /^[a-z0-9-]+(?:\.[a-z0-9-]+)*\.residentassist\.app$/;

  function isAllowedCloudHost(host, isHttps) {
    if (!host) return false;
    if (host === "localhost" || host === "127.0.0.1") return true;
    if (!isHttps) return false;
    return host === OFFICIAL_CLOUD_HOST || host === "residentassist.app" || SUBDOMAIN_RE.test(host);
  }

  function normalizeBaseUrl(raw) {
    var s = String(raw || "").trim().replace(/\/+$/, "");
    if (!s) return "";
    if (/[\s?#\\@]/.test(s)) {
      throw new Error("URL de servidor invalida.");
    }
    var low = s.toLowerCase();
    var sep = ":" + "//";
    var isHttps = low.indexOf("https" + sep) === 0;
    var isHttpLocal = low.indexOf("http" + sep) === 0;
    if (!isHttps && !isHttpLocal) {
      throw new Error("La URL del servidor nube debe usar HTTPS (o localhost en pruebas).");
    }
    var rest = low.slice((isHttps ? 5 : 4) + sep.length);
    if (!rest || rest.indexOf("/") !== -1) {
      throw new Error("URL de servidor nube invalida (no se permiten rutas ni prefijos).");
    }
    var parts = rest.split(":");
    if (parts.length > 2) {
      throw new Error("URL de servidor nube invalida.");
    }
    var host = parts[0];
    var port = parts.length === 2 ? parts[1] : "";
    if (port && !/^\d{1,5}$/.test(port)) {
      throw new Error("Puerto de servidor nube invalido.");
    }
    if (!isAllowedCloudHost(host, isHttps)) {
      throw new Error("URL de servidor no autorizada: usa el dominio oficial de Resident Assist.");
    }
    return s;
  }

  function hasForbiddenBookingData(payload) {
    return hasForbiddenClinicalData(payload, []);
  }

  function hasForbiddenClinicalData(payload, extraAllowed) {
    if (!payload || typeof payload !== "object") return "payload";
    var allow = extraAllowed || [];
    var k;
    for (k in payload) {
      if (!Object.prototype.hasOwnProperty.call(payload, k)) continue;
      var low = k.toLowerCase();
      if (allow.indexOf(low) === -1 && FORBIDDEN_BOOKING_KEYS.indexOf(low) !== -1) return k;
    }
    return null;
  }

  function cloudError(status, message, data) {
    var err = new Error(message || ("Error HTTP " + status));
    err.status = status;
    err.data = data || null;
    return err;
  }

  function createClient(opts) {
    opts = opts || {};
    var baseUrl = opts.baseUrl ? normalizeBaseUrl(opts.baseUrl) : "";
    var accessToken = "";
    var currentUser = null;
    var deviceId = String(opts.deviceId || "web_" + Math.random().toString(36).slice(2, 10));
    var fetchImpl = opts.fetch || (typeof fetch === "function" ? fetch.bind(root || globalThis) : null);
    var onAuthChange = typeof opts.onAuthChange === "function" ? opts.onAuthChange : null;

    function notifyAuth() {
      if (onAuthChange) {
        try { onAuthChange({ authenticated: !!accessToken, user: currentUser }); } catch (_) {}
      }
    }

    function setBaseUrl(next) {
      baseUrl = next ? normalizeBaseUrl(next) : "";
      return baseUrl;
    }

    function getBaseUrl() { return baseUrl; }
    function getAccessToken() { return accessToken; }
    function getUser() { return currentUser; }
    function getDeviceId() { return deviceId; }
    function setSession(tok, user) {
      accessToken = String(tok || "");
      currentUser = user || null;
      notifyAuth();
    }
    function clearSession() {
      accessToken = "";
      currentUser = null;
      notifyAuth();
    }

    function rawRequest(method, path, body, reqOpts) {
      reqOpts = reqOpts || {};
      if (!baseUrl) return Promise.reject(cloudError(0, "Configura primero la URL del servidor nube."));
      if (!fetchImpl) return Promise.reject(cloudError(0, "fetch no disponible en este entorno."));

      var headers = {};
      if (reqOpts.headers) {
        var hk;
        for (hk in reqOpts.headers) {
          if (Object.prototype.hasOwnProperty.call(reqOpts.headers, hk)) headers[hk] = reqOpts.headers[hk];
        }
      }
      if (body !== undefined) headers["Content-Type"] = "application/json";
      if (!reqOpts.noAuth && accessToken) headers["Authorization"] = "Bearer " + accessToken;

      var ctrl = typeof AbortController !== "undefined" ? new AbortController() : null;
      var timer = ctrl ? setTimeout(function () { try { ctrl.abort(); } catch (_) {} }, Number(reqOpts.timeoutMs) || REQ_TIMEOUT_MS) : null;

      var init = {
        method: method,
        headers: headers,
        credentials: "include"
      };
      if (ctrl) init.signal = ctrl.signal;
      if (body !== undefined) init.body = typeof body === "string" ? body : JSON.stringify(body);

      return fetchImpl(baseUrl + path, init).then(function (res) {
        if (timer) clearTimeout(timer);
        return res.text().then(function (txt) {
          var data = null;
          try { data = txt ? JSON.parse(txt) : null; } catch (_) { data = { raw: txt }; }
          if (!res.ok) {
            if (res.status === 401 && !reqOpts.noAuth && !reqOpts._retried) {
              return refreshSession().then(function (refData) {
                if (!refData || !accessToken) throw cloudError(res.status, (data && data.error) || "Sesión expirada.", data);
                var retryOpts = {};
                var k;
                for (k in reqOpts) {
                  if (Object.prototype.hasOwnProperty.call(reqOpts, k)) retryOpts[k] = reqOpts[k];
                }
                retryOpts._retried = true;
                return rawRequest(method, path, body, retryOpts);
              }, function () {
                throw cloudError(res.status, (data && data.error) || "Sesión expirada.", data);
              });
            }
            throw cloudError(res.status, (data && data.error) || ("Error HTTP " + res.status), data);
          }
          return data;
        });
      }, function (err) {
        if (timer) clearTimeout(timer);
        if (err && err.status !== undefined) throw err;
        throw cloudError(0, (err && err.message) || "Error de red.");
      });
    }

    function applyAuthResponse(d) {
      if (d && d.accessToken) {
        setSession(d.accessToken, d.user || null);
      }
      return d;
    }

    function health() { return rawRequest("GET", "/v1/health", undefined, { noAuth: true }); }
    function getAuthProviders() { return rawRequest("GET", "/v1/auth/providers", undefined, { noAuth: true }); }
    function buildOauthStartUrl(provider, o) {
      var p = String(provider || "").toLowerCase();
      if (p !== "google" && p !== "apple" && p !== "microsoft") {
        throw new Error("Proveedor no soportado.");
      }
      if (!baseUrl) throw new Error("Configura primero la URL del servidor nube.");
      o = o || {};
      var q = [];
      if (o.returnPath === "/acceso/" || o.returnPath === "/apps/receta/") {
        q.push("return=" + encodeURIComponent(o.returnPath));
      }
      if (o.next && /^\/(?:apps\/[a-z0-9]{2,12}\/(?:[?#][A-Za-z0-9_=&%./-]{0,120})?)?$/.test(String(o.next))) {
        q.push("next=" + encodeURIComponent(String(o.next)));
      }
      if (o.rol === "general" || o.rol === "residente" || o.rol === "estudiante") {
        q.push("rol=" + encodeURIComponent(o.rol));
      }
      if (o.esp && /^[a-z]{2,10}$/.test(String(o.esp))) {
        q.push("esp=" + encodeURIComponent(String(o.esp)));
      }
      if (o.modo === "registro" || o.modo === "login") {
        q.push("modo=" + encodeURIComponent(o.modo));
      }
      return baseUrl + "/v1/auth/oauth/" + p + "/start" + (q.length ? "?" + q.join("&") : "");
    }
    function registerStart(email) { return rawRequest("POST", "/v1/auth/register/start", { email: email }, { noAuth: true }); }
    function registerVerify(email, code) {
      return rawRequest("POST", "/v1/auth/register/verify", { email: email, code: code, deviceId: deviceId }, { noAuth: true }).then(applyAuthResponse);
    }
    function loginStart(email) { return rawRequest("POST", "/v1/auth/login/start", { email: email }, { noAuth: true }); }
    function loginVerify(email, code, totpCode) {
      return rawRequest("POST", "/v1/auth/login/verify", { email: email, code: code, totpCode: totpCode || "", deviceId: deviceId }, { noAuth: true }).then(applyAuthResponse);
    }
    function refreshSession() {
      return rawRequest("POST", "/v1/auth/refresh", { deviceId: deviceId }, { noAuth: true, _retried: true }).then(applyAuthResponse, function (e) {
        clearSession();
        throw e;
      });
    }
    function logout() {
      return rawRequest("POST", "/v1/auth/logout", {}, { noAuth: true, _retried: true }).then(function (d) {
        clearSession();
        return d;
      }, function (e) {
        clearSession();
        throw e;
      });
    }
    function getMe() {
      return rawRequest("GET", "/v1/me").then(function (d) {
        if (d && d.user) { currentUser = d.user; notifyAuth(); }
        return d;
      });
    }
    function totpSetup() { return rawRequest("POST", "/v1/auth/totp/setup", {}); }
    function totpEnable(code) { return rawRequest("POST", "/v1/auth/totp/enable", { code: code }); }
    function totpDisable(code) { return rawRequest("POST", "/v1/auth/totp/disable", { code: code }); }
    function passkeyRegisterOptions() { return rawRequest("POST", "/v1/auth/passkey/register/options", {}); }
    function passkeyRegisterVerify(payload) { return rawRequest("POST", "/v1/auth/passkey/register/verify", payload); }
    function passkeyLoginOptions(email) { return rawRequest("POST", "/v1/auth/passkey/login/options", { email: email || "" }, { noAuth: true }); }
    function passkeyLoginVerify(payload) {
      var body = {};
      var k;
      for (k in payload) { if (Object.prototype.hasOwnProperty.call(payload, k)) body[k] = payload[k]; }
      body.deviceId = deviceId;
      return rawRequest("POST", "/v1/auth/passkey/login/verify", body, { noAuth: true }).then(applyAuthResponse);
    }

    function uploadKeyBundle(bundle) { return rawRequest("PUT", "/v1/vault/bundle", bundle); }
    function fetchKeyBundle() { return rawRequest("GET", "/v1/vault/bundle"); }
    function listChanges(collection, since, limit) {
      var q = "?since=" + encodeURIComponent(Number(since) || 0) + (limit ? "&limit=" + encodeURIComponent(limit) : "");
      return rawRequest("GET", "/v1/sync/" + encodeURIComponent(collection) + q);
    }
    function getRecord(collection, id) {
      return rawRequest("GET", "/v1/sync/" + encodeURIComponent(collection) + "/" + encodeURIComponent(id));
    }
    function putRecord(collection, id, envelope, expectedRev) {
      return rawRequest(
        "PUT",
        "/v1/sync/" + encodeURIComponent(collection) + "/" + encodeURIComponent(id),
        envelope,
        { headers: { "If-Match": '"rev-' + String(Number(expectedRev) || 0) + '"' } }
      );
    }
    function getAuditLog(limit, action) {
      var q = [];
      if (limit) q.push("limit=" + encodeURIComponent(limit));
      if (action) q.push("action=" + encodeURIComponent(action));
      return rawRequest("GET", "/v1/audit" + (q.length ? "?" + q.join("&") : ""));
    }

    function publishPublicKey(payload) { return rawRequest("PUT", "/v1/keys/public", payload); }
    function fetchPublicKey(email) {
      var q = email ? "?email=" + encodeURIComponent(email) : "";
      return rawRequest("GET", "/v1/keys/public" + q);
    }
    function createClinic(payload) { return rawRequest("POST", "/v1/clinic", payload); }
    function listClinics() { return rawRequest("GET", "/v1/clinic"); }
    function addClinicMember(clinicId, payload) {
      return rawRequest("POST", "/v1/clinic/" + encodeURIComponent(clinicId) + "/members", payload);
    }
    function revokeClinicMember(clinicId, userId) {
      return rawRequest("DELETE", "/v1/clinic/" + encodeURIComponent(clinicId) + "/members/" + encodeURIComponent(userId));
    }
    function getClinicKeyWrap(clinicId) {
      return rawRequest("GET", "/v1/clinic/" + encodeURIComponent(clinicId) + "/key-wrap");
    }
    function rotateClinicKeys(clinicId, wrapsByUserId) {
      return rawRequest("PUT", "/v1/clinic/" + encodeURIComponent(clinicId) + "/keys/rotate", { wrapsByUserId: wrapsByUserId });
    }
    function listClinicChanges(clinicId, collection, since, limit) {
      var q = "?since=" + encodeURIComponent(Number(since) || 0) + (limit ? "&limit=" + encodeURIComponent(limit) : "");
      return rawRequest("GET", "/v1/clinic/" + encodeURIComponent(clinicId) + "/sync/" + encodeURIComponent(collection) + q);
    }
    function putClinicRecord(clinicId, collection, id, envelope, expectedRev) {
      return rawRequest(
        "PUT",
        "/v1/clinic/" + encodeURIComponent(clinicId) + "/sync/" + encodeURIComponent(collection) + "/" + encodeURIComponent(id),
        envelope,
        { headers: { "If-Match": '"rev-' + String(Number(expectedRev) || 0) + '"' } }
      );
    }
    function listClinicBookings(clinicId) {
      return rawRequest("GET", "/v1/clinic/" + encodeURIComponent(clinicId) + "/bookings");
    }
    function updateClinicBookingStatus(clinicId, bookingId, status) {
      return rawRequest("PATCH", "/v1/clinic/" + encodeURIComponent(clinicId) + "/bookings/" + encodeURIComponent(bookingId), { status: status });
    }

    function getArcoExport() { return rawRequest("GET", "/v1/arco/export"); }
    function listArcoRequests() { return rawRequest("GET", "/v1/arco/requests"); }
    function createArcoRequest(payload) {
      var bad = hasForbiddenBookingData(payload);
      if (bad) return Promise.reject(cloudError(400, "Por privacidad LFPDPPP no incluyas datos clinicos en solicitudes ARCO (" + bad + ")."));
      return rawRequest("POST", "/v1/arco/requests", payload);
    }
    function cancelArcoAccount(confirmPhrase) {
      return rawRequest("POST", "/v1/arco/cancel-account", { confirm: confirmPhrase });
    }

    function getCfdiProfile() { return rawRequest("GET", "/v1/cfdi/profile"); }
    function saveCfdiProfile(profile) {
      var bad = hasForbiddenClinicalData(profile, ["rfc"]);
      if (bad) return Promise.reject(cloudError(400, "Datos clinicos no permitidos en perfil fiscal (" + bad + ")."));
      return rawRequest("PUT", "/v1/cfdi/profile", profile);
    }
    function previewCfdi(payload) {
      var bad = hasForbiddenClinicalData(payload, ["rfc", "receptorrfc"]);
      if (bad) return Promise.reject(cloudError(400, "Por privacidad LFPDPPP no incluyas datos clinicos en CFDI (" + bad + ")."));
      return rawRequest("POST", "/v1/cfdi/preview", payload);
    }
    function timbrarCfdi(payload) { return rawRequest("POST", "/v1/cfdi/timbrar", payload || {}); }

    function getConsultorioProfile() { return rawRequest("GET", "/v1/consultorio/profile"); }
    function saveConsultorioProfile(profile) { return rawRequest("PUT", "/v1/consultorio/profile", profile); }
    // Nube v1.4.0: la lista de citas llega por páginas (hasMore / nextCursor); aquí se juntan todas.
    // Con una nube anterior llega completa en una sola respuesta y se entrega igual.
    function listBookings() {
      var all = [];
      var MAX_PAGES = 20;
      function page(cursor, n) {
        var q = cursor ? "?cursor=" + encodeURIComponent(cursor) : "";
        return rawRequest("GET", "/v1/consultorio/bookings" + q).then(function (r) {
          var items = (r && r.bookings) || [];
          var i;
          for (i = 0; i < items.length; i++) all.push(items[i]);
          if (r && r.hasMore && r.nextCursor && n < MAX_PAGES) return page(r.nextCursor, n + 1);
          var out = {};
          var k;
          for (k in r) {
            if (Object.prototype.hasOwnProperty.call(r, k)) out[k] = r[k];
          }
          out.bookings = all;
          out.hasMore = !!(r && r.hasMore);
          out.nextCursor = null;
          return out;
        });
      }
      return page("", 1);
    }
    function updateBookingStatus(id, status) { return rawRequest("PATCH", "/v1/consultorio/bookings/" + encodeURIComponent(id), { status: status }); }
    function purgeBookings() { return rawRequest("POST", "/v1/consultorio/bookings/purge", {}); }

    function getPublicSlots(slug, date) {
      var q = date ? "?date=" + encodeURIComponent(date) : "";
      return rawRequest("GET", "/v1/public/consultorio/" + encodeURIComponent(slug) + "/slots" + q, undefined, { noAuth: true });
    }
    function createPublicBooking(slug, payload) {
      var bad = hasForbiddenBookingData(payload);
      if (bad) return Promise.reject(cloudError(400, "Por privacidad LFPDPPP no se permiten datos clinicos (" + bad + ")."));
      if (!payload || payload.consentAccepted !== true) {
        return Promise.reject(cloudError(400, "Se requiere consentimiento operativo explicito del paciente."));
      }
      return rawRequest("POST", "/v1/public/consultorio/" + encodeURIComponent(slug) + "/book", payload, { noAuth: true });
    }
    function buildBookingIcsUrl(slug, bookingId) {
      return baseUrl + "/v1/public/consultorio/" + encodeURIComponent(slug) + "/bookings/" + encodeURIComponent(bookingId) + ".ics";
    }

    function getPlans() { return rawRequest("GET", "/v1/billing/plans", undefined, { noAuth: true }); }
    function getEntitlements() { return rawRequest("GET", "/v1/billing/entitlements"); }
    function createCheckout(planId, interval) { return rawRequest("POST", "/v1/billing/checkout", { planId: planId, interval: interval || "month" }); }
    function createPortal() { return rawRequest("POST", "/v1/billing/portal", {}); }

    function anchorNom151(payload) {
      var bad = hasForbiddenClinicalData(payload);
      if (bad) return Promise.reject(cloudError(400, "Por privacidad LFPDPPP solo se anclan hashes SHA-256 sin datos clinicos (" + bad + ")."));
      return rawRequest("POST", "/v1/nom151/anchor", payload || {});
    }
    function listNom151Anchors(docId) {
      var q = docId ? "?docId=" + encodeURIComponent(docId) : "";
      return rawRequest("GET", "/v1/nom151/anchors" + q);
    }
    function stampNom151(payload) {
      var p = payload || {};
      var bad = hasForbiddenClinicalData(p);
      if (bad) return Promise.reject(cloudError(400, "Por privacidad LFPDPPP no incluyas datos clinicos en sellado (" + bad + ")."));
      return rawRequest("POST", "/v1/nom151/stamp", p);
    }

    function sendTelemetryEvent(eventType, moduleId, meta) {
      var m = meta && typeof meta === "object" ? meta : {};
      var bad = hasForbiddenClinicalData(m);
      if (bad) return Promise.reject(cloudError(400, "Por privacidad LFPDPPP no se permiten datos clinicos en telemetria (" + bad + ")."));
      return rawRequest("POST", "/v1/telemetry/event", {
        eventType: eventType,
        moduleId: moduleId,
        meta: m
      });
    }
    function getTelemetrySummary() {
      return rawRequest("GET", "/v1/telemetry/summary");
    }

    return {
      version: VERSION,
      setBaseUrl: setBaseUrl,
      getBaseUrl: getBaseUrl,
      getAccessToken: getAccessToken,
      getUser: getUser,
      getDeviceId: getDeviceId,
      setSession: setSession,
      clearSession: clearSession,
      health: health,
      getAuthProviders: getAuthProviders,
      buildOauthStartUrl: buildOauthStartUrl,
      registerStart: registerStart,
      registerVerify: registerVerify,
      loginStart: loginStart,
      loginVerify: loginVerify,
      refreshSession: refreshSession,
      logout: logout,
      getMe: getMe,
      totpSetup: totpSetup,
      totpEnable: totpEnable,
      totpDisable: totpDisable,
      passkeyRegisterOptions: passkeyRegisterOptions,
      passkeyRegisterVerify: passkeyRegisterVerify,
      passkeyLoginOptions: passkeyLoginOptions,
      passkeyLoginVerify: passkeyLoginVerify,
      uploadKeyBundle: uploadKeyBundle,
      fetchKeyBundle: fetchKeyBundle,
      listChanges: listChanges,
      getRecord: getRecord,
      putRecord: putRecord,
      getAuditLog: getAuditLog,
      publishPublicKey: publishPublicKey,
      fetchPublicKey: fetchPublicKey,
      createClinic: createClinic,
      listClinics: listClinics,
      addClinicMember: addClinicMember,
      revokeClinicMember: revokeClinicMember,
      getClinicKeyWrap: getClinicKeyWrap,
      rotateClinicKeys: rotateClinicKeys,
      listClinicChanges: listClinicChanges,
      putClinicRecord: putClinicRecord,
      listClinicBookings: listClinicBookings,
      updateClinicBookingStatus: updateClinicBookingStatus,
      getArcoExport: getArcoExport,
      listArcoRequests: listArcoRequests,
      createArcoRequest: createArcoRequest,
      cancelArcoAccount: cancelArcoAccount,
      getCfdiProfile: getCfdiProfile,
      saveCfdiProfile: saveCfdiProfile,
      previewCfdi: previewCfdi,
      timbrarCfdi: timbrarCfdi,
      getConsultorioProfile: getConsultorioProfile,
      saveConsultorioProfile: saveConsultorioProfile,
      listBookings: listBookings,
      updateBookingStatus: updateBookingStatus,
      purgeBookings: purgeBookings,
      getPublicSlots: getPublicSlots,
      createPublicBooking: createPublicBooking,
      buildBookingIcsUrl: buildBookingIcsUrl,
      getPlans: getPlans,
      getEntitlements: getEntitlements,
      createCheckout: createCheckout,
      createPortal: createPortal,
      anchorNom151: anchorNom151,
      listNom151Anchors: listNom151Anchors,
      stampNom151: stampNom151,
      sendTelemetryEvent: sendTelemetryEvent,
      getTelemetrySummary: getTelemetrySummary
    };
  }

  /* 26 dic 2026 - Que formas de entrar funcionan de verdad en ese servidor. Si no contesta a tiempo o es una version anterior, ninguna: la cuenta con
     PIN no depende de el. Asi los botones de Google, Apple, Microsoft y correo salen solos el dia que se activan. No manda nada del medico. */
  function accesos(rawBase, opts) {
    var o = opts || {}, f = o.fetchImpl || (typeof fetch === "function" ? fetch : null);
    var nada = { google: false, apple: false, microsoft: false, correo: false };
    var base = "";
    try { base = normalizeBaseUrl(rawBase); } catch (_) {}
    if (!base || !f) return Promise.resolve(nada);
    return new Promise(function (listo) {
      var t = setTimeout(function () { listo(nada); }, Number(o.timeoutMs) || 5000);
      f(base + "/v1/health", { method: "GET", credentials: "omit", cache: "no-store" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (h) {
        clearTimeout(t);
        var p = (h && h.providers) || {}, m = (h && h.modes) || {};
        var correo = p.emailOtp === undefined ? !!m.email && m.email !== "disabled" : p.emailOtp === true;
        listo({ google: p.google === true, apple: p.apple === true, microsoft: p.microsoft === true, correo: correo });
      }).then(null, function () { clearTimeout(t); listo(nada); });
    });
  }

  function selfTest() {
    var checks = [];
    checks.push({ name: "01. version 1.0.0", pass: VERSION === "1.0.0" });
    var urlOk = false;
    var urlOfficial = false;
    var urlBadHttp = false;
    var urlBadHost = false;
    var urlBadPrefix = false;
    try { urlOk = normalizeBaseUrl("https:" + "//cloud.residentassist.app/") === ("https:" + "//cloud.residentassist.app"); } catch (_) {}
    try { urlOfficial = normalizeBaseUrl("https:" + "//" + OFFICIAL_CLOUD_HOST + "/") === ("https:" + "//" + OFFICIAL_CLOUD_HOST); } catch (_) {}
    try { normalizeBaseUrl("http:" + "//inseguro.ejemplo/"); } catch (_) { urlBadHttp = true; }
    try { normalizeBaseUrl("https:" + "//evil.ejemplo/"); } catch (_) { urlBadHost = true; }
    try { normalizeBaseUrl("https:" + "//residentassist.app.evil.com/"); } catch (_) { urlBadPrefix = true; }
    checks.push({ name: "02. normalizeBaseUrl exige allowlist oficial salvo localhost", pass: urlOk && urlOfficial && urlBadHttp && urlBadHost && urlBadPrefix });
    checks.push({ name: "03. bloqueo clinico en reservas publicas", pass: hasForbiddenBookingData({ diagnostico: "HTA" }) === "diagnostico" && hasForbiddenBookingData({ fecha: "2026-12-14" }) === null });
    return checks;
  }

  var api = {
    version: VERSION,
    normalizeBaseUrl: normalizeBaseUrl,
    hasForbiddenBookingData: hasForbiddenBookingData,
    hasForbiddenClinicalData: hasForbiddenClinicalData,
    createClient: createClient,
    accesos: accesos,
    selfTest: selfTest
  };

  if (root) root.RACloud = api;
})(typeof window !== "undefined" ? window : typeof globalThis !== "undefined" ? globalThis : this);
