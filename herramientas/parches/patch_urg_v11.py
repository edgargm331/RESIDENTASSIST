#!/usr/bin/env python3
"""Urg Assist v1.1: lista para residentassist.app/apps/urg/ (un solo origen con las demás apps).
- Lo clínico con prefijo propio: ra_v1_urg_patients, _active_patient, _purge_hours, _backup_meta, _doctor, _ai.
- Compartido: médico (ra_v1_med_*), puente (ra_v1_proxy_url / ra_v1_proxy_token), tema y rol (ra_v1_rol).
- Fuera de /apps/ (p. ej. urg-assist.*.workers.dev) copia una vez los datos v1.0 a las claves nuevas.
Uso: patch_urg_v11.py <repo URG-ASSIST> <salida>
"""
import pathlib, shutil, sys

src, dst = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
dst.mkdir(parents=True, exist_ok=True)
for name in ("index.html", "sw.js", "manifest.json", "icon.svg"):
    shutil.copy2(src / name, dst / name)
h = (dst / "index.html").read_text(encoding="utf-8")

def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"urg: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)

rep('''  var APP_VERSION = "1.0.0";
  var KEYS = {
    theme: "ra_v1_theme",
    doctor: "ra_v1_doctor_profile",
    ai: "ra_v1_ai_bridge",
    patients: "ra_v1_patients",
    activePx: "ra_v1_active_patient",
    history: "ra_v1_urg_history",
    rol: "ra_v1_rol_guardias",
    backupMeta: "ra_v1_backup_meta",
    labs: "ra_v1_urg_labs",
    draft: "ra_v1_urg_draft",
    purgeHours: "ra_v1_purge_hours"
  };''', '''  var APP_VERSION = "1.1.0";
  /* v1.1 · En residentassist.app todas las apps comparten origen: lo clínico de Urg va con prefijo propio
     (ra_v1_urg_…); médico, puente, tema y rol se comparten con las demás apps. */
  var KEYS = {
    theme: "ra_v1_theme",
    doctor: "ra_v1_urg_doctor",
    ai: "ra_v1_urg_ai",
    patients: "ra_v1_urg_patients",
    activePx: "ra_v1_urg_active_patient",
    history: "ra_v1_urg_history",
    rol: "ra_v1_rol",
    backupMeta: "ra_v1_urg_backup_meta",
    labs: "ra_v1_urg_labs",
    draft: "ra_v1_urg_draft",
    purgeHours: "ra_v1_urg_purge_hours"
  };
  var RA_LEGACY = [
    ["ra_v1_patients", "ra_v1_urg_patients"], ["ra_v1_active_patient", "ra_v1_urg_active_patient"],
    ["ra_v1_purge_hours", "ra_v1_urg_purge_hours"], ["ra_v1_backup_meta", "ra_v1_urg_backup_meta"],
    ["ra_v1_doctor_profile", "ra_v1_urg_doctor"], ["ra_v1_ai_bridge", "ra_v1_urg_ai"], ["ra_v1_rol_guardias", "ra_v1_rol"]
  ];
  var RA_MED_MAP = [["name", "ra_v1_med_nombre"], ["ced", "ra_v1_med_cedula"], ["inst", "ra_v1_med_unidad"], ["addr", "ra_v1_med_domicilio"]];''')

HELPERS = '''  function lsSet(k, v) {'''
NEW_HELPERS = '''  /* v1.1 · Puras: perfil, puente y rol compartidos con las demás apps de Resident Assist */
  function raDoctorMerge(own, shared) {
    var out = Object.assign({}, own && typeof own === "object" ? own : {});
    RA_MED_MAP.forEach(function (m) { var v = shared && typeof shared[m[1]] === "string" ? shared[m[1]].trim() : ""; if (v) out[m[0]] = v; });
    return out;
  }
  function raRolUrg(r, todayStr) {
    r = r && typeof r === "object" ? r : {};
    return { pattern: Number(r.cada || r.pattern || r.freq) || 4, anchor: r.inicio || r.anchor || r.start || todayStr || "", notes: r.notes || "" };
  }
  function raRolMergeUrg(prev, cur) {
    var base = prev && typeof prev === "object" ? prev : {};
    return Object.assign({}, base, cur, { cada: cur.pattern, inicio: cur.anchor });
  }
  function raShared() {
    var s = {};
    RA_MED_MAP.forEach(function (m) { try { s[m[1]] = localStorage.getItem(m[1]) || ""; } catch (e) { s[m[1]] = ""; } });
    return s;
  }
  function raDoctorGet() { return raDoctorMerge(lsGet(KEYS.doctor, {}), raShared()); }
  function raDoctorSet(doc) {
    lsSet(KEYS.doctor, doc);
    RA_MED_MAP.forEach(function (m) { if (typeof doc[m[0]] === "string") { try { localStorage.setItem(m[1], doc[m[0]]); } catch (e) {} } });
  }
  /* Solo fuera de /apps/ (urg-assist.*.workers.dev, donde Urg vive sola): pasa una vez los datos v1.0 a las claves nuevas. */
  function raMigrateLegacy() {
    try {
      if (location.pathname.indexOf("/apps/") !== -1) return;
      RA_LEGACY.forEach(function (p) {
        var v = localStorage.getItem(p[0]);
        if (v === null || localStorage.getItem(p[1]) !== null) return;
        if (p[1] === "ra_v1_rol") { try { var r = JSON.parse(v); v = JSON.stringify(raRolMergeUrg(r, raRolUrg(r))); } catch (e) {} }
        localStorage.setItem(p[1], v);
        if (localStorage.getItem(p[1]) === v) localStorage.removeItem(p[0]);
      });
    } catch (e) {}
  }

  function lsSet(k, v) {'''
rep(HELPERS, NEW_HELPERS)

# Médico compartido
rep('var doc = lsGet(KEYS.doctor, {});', 'var doc = raDoctorGet();', 3)
rep('      doctor: lsGet(KEYS.doctor, {}),', '      doctor: raDoctorGet(),')
rep('''      lsSet(KEYS.doctor, {
        name: $("doc-name").value.trim(),''', '''      raDoctorSet({
        name: $("doc-name").value.trim(),''')
rep('if (data.doctor) lsSet(KEYS.doctor, data.doctor);', 'if (data.doctor) raDoctorSet(data.doctor);')

# Puente compartido
rep('''  function getAiConfig() {
    return lsGet(KEYS.ai, { url: "", token: "", model: "gemini-2.5-flash" });
  }''', '''  function getAiConfig() {
    var own = lsGet(KEYS.ai, { url: "", token: "", model: "gemini-2.5-flash" }) || {};
    var url = "", tok = "";
    try { url = localStorage.getItem("ra_v1_proxy_url") || ""; tok = localStorage.getItem("ra_v1_proxy_token") || ""; } catch (e) {}
    return { url: url || own.url || "", token: tok || own.token || "", model: own.model || "gemini-2.5-flash" };
  }''')
rep('''      lsSet(KEYS.ai, {
        url: $("ai-url").value.trim(),
        token: $("ai-token").value.trim(),
        model: $("ai-model").value
      });''', '''      lsSet(KEYS.ai, {
        url: $("ai-url").value.trim(),
        token: $("ai-token").value.trim(),
        model: $("ai-model").value
      });
      try {
        localStorage.setItem("ra_v1_proxy_url", $("ai-url").value.trim());
        localStorage.setItem("ra_v1_proxy_token", $("ai-token").value.trim());
        localStorage.setItem("ra_v1_conn_mode", "proxy");
      } catch (e) {}''')

# Rol compartido
rep('    var r = lsGet(KEYS.rol, { pattern: 4, anchor: todayStr, notes: "" });',
    '    var r = raRolUrg(lsGet(KEYS.rol, null), todayStr);')
rep('''      lsSet(KEYS.rol, {
        pattern: parseInt($("rol-pattern").value || "4", 10),
        anchor: $("rol-anchor").value,
        notes: $("rol-notes").value
      });''', '''      lsSet(KEYS.rol, raRolMergeUrg(lsGet(KEYS.rol, null), {
        pattern: parseInt($("rol-pattern").value || "4", 10),
        anchor: $("rol-anchor").value,
        notes: $("rol-notes").value
      }));''')
rep('if (data.rol) lsSet(KEYS.rol, data.rol);', 'if (data.rol) lsSet(KEYS.rol, raRolMergeUrg(lsGet(KEYS.rol, null), raRolUrg(data.rol)));')
rep('  /* Rol de Guardias (ra_v1_rol_guardias) */', '  /* Rol de Guardias (ra_v1_rol, compartido con las demás apps) */')

# Migración antes de cargar datos
rep('''  function init() {
    applyTheme(localStorage.getItem(KEYS.theme) || "dark");''', '''  function init() {
    raMigrateLegacy();
    applyTheme(localStorage.getItem(KEYS.theme) || "dark");''')

# Prueba 47
rep('''    check("46. Cifrado y descifrado real AES-GCM 256 + PBKDF2-SHA256", cryptoOk, cryptoOk ? "AES-GCM OK" : "Error WebCrypto");''',
    '''    check("46. Cifrado y descifrado real AES-GCM 256 + PBKDF2-SHA256", cryptoOk, cryptoOk ? "AES-GCM OK" : "Error WebCrypto");

    /* 47: v1.1 · claves propias y perfil/puente/rol compartidos con las demás apps */
    var dm = raDoctorMerge({ name: "Viejo", spec: "Urgencias" }, { ra_v1_med_nombre: "Dra. Nueva", ra_v1_med_cedula: "1234567", ra_v1_med_unidad: "" });
    var ru = raRolUrg({ cada: 3, inicio: "2026-12-01", nombre: "A-C" }, "2026-12-09");
    var rm = raRolMergeUrg({ nombre: "A-C", turno: "N" }, { pattern: 5, anchor: "2026-12-04", notes: "" });
    check("47. v1.1: datos propios (ra_v1_urg_*) y perfil, puente y rol compartidos",
      KEYS.patients === "ra_v1_urg_patients" && KEYS.activePx === "ra_v1_urg_active_patient" && KEYS.rol === "ra_v1_rol" &&
      dm.name === "Dra. Nueva" && dm.ced === "1234567" && dm.spec === "Urgencias" && !("inst" in dm) &&
      ru.pattern === 3 && ru.anchor === "2026-12-01" && rm.cada === 5 && rm.inicio === "2026-12-04" && rm.turno === "N" && rm.nombre === "A-C",
      "claves y mezcla OK");''')

# Privacidad: el nombre tras «Paciente:» (con mayúscula) no se detectaba ni se borraba antes de ir a la IA
rep('{ label: "Nombre explícito", re: /(?:paciente|nombre(?:\\s+completo)?)\\s*:\\s*',
    '{ label: "Nombre explícito", re: /(?:[Pp]aciente|PACIENTE|[Nn]ombre(?:\\s+completo)?|NOMBRE(?:\\s+COMPLETO)?)\\s*:\\s*')
rep('s = s.replace(/((?:paciente|nombre(?:\\s+completo)?)\\s*:\\s*)',
    's = s.replace(/((?:[Pp]aciente|PACIENTE|[Nn]ombre(?:\\s+completo)?|NOMBRE(?:\\s+COMPLETO)?)\\s*:\\s*)')

# Versión y textos
rep('    /* ---------- Urg Assist v1.0 — Extensiones Base44 ---------- */', '    /* ---------- Urg Assist v1.1 — Extensiones Base44 ---------- */')
rep('<strong>Urg Assist v1.0 · Motor determinístico offline</strong>', '<strong>Urg Assist v1.1 · Motor determinístico offline</strong>')
rep('<div><strong>Urg Assist v1.0</strong> · Resident Assist', '<div><strong>Urg Assist v1.1</strong> · Resident Assist')
rep('<span class="ver-chip">Urg v1.0</span>', '<span class="ver-chip">Urg v1.1</span>')
rep('      <!-- Suite de >= 40 pruebas determinísticas -->', '      <!-- Suite de 47 pruebas determinísticas -->')
rep('<h4>Autodiagnóstico Clínico Determinístico (&ge;40 pruebas)</h4>', '<h4>Autodiagnóstico Clínico Determinístico (47 pruebas)</h4>')
rep('   * 11. SUITE DE >= 45 PRUEBAS DETERMINÍSTICAS (AJUSTES → AUTODIAGNÓSTICO)', '   * 11. SUITE DE 47 PRUEBAS DETERMINÍSTICAS (AJUSTES → AUTODIAGNÓSTICO)')
(dst / "index.html").write_text(h, encoding="utf-8")

s = (dst / "sw.js").read_text(encoding="utf-8")
assert s.count('const CACHE_NAME = "urg-assist-v1";') == 1
s = s.replace('const CACHE_NAME = "urg-assist-v1";', 'const CACHE_NAME = "urg-assist-v1.1";')
(dst / "sw.js").write_text(s, encoding="utf-8")
print("urg: ok (46 → 47 pruebas)")
