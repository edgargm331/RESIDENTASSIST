#!/usr/bin/env node
/**
 * Resident Study — Validador de Esquema v1 / v1.1 y Service Worker
 * Uso:
 *   node apps/study/scripts/validate-study.mjs <ruta-modulos-o-contenido> [--strict] [--check-sw]
 *
 * Compatible con Node 18+, cero dependencias externas.
 */

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const VALID_YEARS = new Set(["R1", "R2", "R3", "R4"]);
const VALID_STATES = new Set(["borrador", "en_revision", "aprobado"]);
const SAFE_ASSIST_HREF = /^(?:\.\.\/|\.\/)[a-z0-9_/?=&-]+$/i;
const FORBIDDEN_DOMAINS = [
  { name: "cenetec-difusion.com", regex: /cenetec-difusion\.com/i }
];
const PII_PATTERNS = [
  { name: "CURP", regex: /\b[A-Z]{4}\d{6}[HM][A-Z]{5}[A-Z0-9]\d\b/ },
  { name: "NSS_IMSS", regex: /\b\d{2}-\d{2}-\d{2}-\d{4}-\d\b/ },
  { name: "EMAIL", regex: /\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b/ },
  { name: "IDENTIFICADOR", regex: /\b(CURP|NSS|RFC|expediente n[uú]m)\b/ }
];

function isNonEmptyStr(v) {
  return typeof v === "string" && v.trim().length > 0;
}

function isValidGuideYear(a) {
  return (Number.isInteger(a) && a >= 1900 && a <= 2100) || a === "POR PRECISAR";
}

function addErr(errors, ctx, msg) {
  errors.push(`[${ctx}] ${msg}`);
}

function addWarn(warnings, ctx, msg) {
  warnings.push(`[${ctx}] ${msg}`);
}

function readJson(filePath, errors, ctx) {
  let raw;
  try {
    raw = fs.readFileSync(filePath, "utf8");
  } catch (err) {
    addErr(errors, ctx, `No se pudo leer el archivo: ${err.message}`);
    return { raw: "", data: null };
  }
  try {
    return { raw, data: JSON.parse(raw) };
  } catch (err) {
    addErr(errors, ctx, `JSON inválido: ${err.message}`);
    return { raw, data: null };
  }
}

function checkTextSafety(raw, errors, ctx) {
  for (const p of PII_PATTERNS) {
    if (p.regex.test(raw)) {
      addErr(errors, ctx, `Posible dato identificable detectado (${p.name}).`);
    }
  }
  for (const d of FORBIDDEN_DOMAINS) {
    if (d.regex.test(raw)) {
      addErr(errors, ctx, `Dominio prohibido detectado (${d.name}).`);
    }
  }
}

function validateModulos(data, ctx, errors, warnings, strict) {
  if (!data || typeof data !== "object" || Array.isArray(data)) {
    addErr(errors, ctx, "modulos.json debe ser un objeto.");
    return;
  }
  if (data.esquema !== 1) addErr(errors, ctx, "esquema debe ser 1.");
  if (!Array.isArray(data.modulos) || data.modulos.length === 0) {
    addErr(errors, ctx, "modulos debe ser un arreglo no vacío.");
    return;
  }

  const seenIds = new Set();
  let liveCount = 0;
  let prontoCount = 0;

  for (let i = 0; i < data.modulos.length; i++) {
    const m = data.modulos[i];
    const mCtx = `${ctx}.modulos[${i}]`;
    if (!m || typeof m !== "object") {
      addErr(errors, mCtx, "Módulo inválido.");
      continue;
    }
    if (!isNonEmptyStr(m.id) || !/^[a-z0-9-]+$/.test(m.id)) {
      addErr(errors, mCtx, `id inválido: ${m.id}`);
    } else if (seenIds.has(m.id)) {
      addErr(errors, mCtx, `id duplicado: ${m.id}`);
    } else {
      seenIds.add(m.id);
    }
    if (!isNonEmptyStr(m.nombre)) addErr(errors, mCtx, "Falta nombre.");
    if (!isNonEmptyStr(m.corto)) addErr(errors, mCtx, "Falta corto.");
    if (m.estado !== "live" && m.estado !== "pronto") {
      addErr(errors, mCtx, `estado inválido: ${m.estado} (esperado live|pronto).`);
    } else if (m.estado === "live") {
      liveCount++;
    } else {
      prontoCount++;
    }
    if (m.nivel !== undefined && m.nivel !== 1 && m.nivel !== 2) {
      addErr(errors, mCtx, `nivel inválido: ${m.nivel} (esperado 1|2).`);
    } else if (strict && m.nivel === undefined) {
      addWarn(warnings, mCtx, "Falta campo 'nivel' (1 o 2).");
    }
    if (m.app !== undefined) {
      if (!isNonEmptyStr(m.app) || !SAFE_ASSIST_HREF.test(m.app)) {
        addErr(errors, mCtx, `app debe ser ruta relativa segura (ej. ../${m.id}/).`);
      }
    } else if (strict) {
      addWarn(warnings, mCtx, "Falta campo 'app'.");
    }
  }

  if (strict) {
    if (data.modulos.length !== 15) {
      addErr(errors, ctx, `Se esperaban 15 especialidades en modulos.json (tiene ${data.modulos.length}).`);
    }
    if (liveCount !== 15) {
      addErr(errors, ctx, `Se esperaban 15 especialidades live (tiene ${liveCount}).`);
    }
    if (prontoCount !== 0) {
      addErr(errors, ctx, `Se esperaban 0 especialidades pronto (tiene ${prontoCount}).`);
    }
  }
}

function validateTemario(data, ctx, errors) {
  if (!data || typeof data !== "object" || Array.isArray(data)) {
    addErr(errors, ctx, "temario.json debe ser un objeto.");
    return [];
  }
  if (data.esquema !== 1) addErr(errors, ctx, "esquema debe ser 1.");
  if (!isNonEmptyStr(data.id)) addErr(errors, ctx, "Falta id de especialidad.");
  if (!isNonEmptyStr(data.nombre)) addErr(errors, ctx, "Falta nombre de especialidad.");
  if (!isNonEmptyStr(data.version)) addErr(errors, ctx, "Falta version.");
  if (!Array.isArray(data.unidades) || data.unidades.length === 0) {
    addErr(errors, ctx, "unidades debe ser un arreglo no vacío.");
    return [];
  }

  const seenSlugs = new Set();
  const slugs = [];
  for (let i = 0; i < data.unidades.length; i++) {
    const u = data.unidades[i];
    const uCtx = `${ctx}.unidades[${i}]`;
    if (!u || typeof u !== "object") {
      addErr(errors, uCtx, "Unidad inválida.");
      continue;
    }
    if (!isNonEmptyStr(u.id)) addErr(errors, uCtx, "Unidad sin id.");
    if (!isNonEmptyStr(u.titulo)) addErr(errors, uCtx, "Unidad sin titulo.");
    if (!Array.isArray(u.temas) || u.temas.length === 0) {
      addErr(errors, uCtx, "Unidad sin lista de temas.");
      continue;
    }
    for (const s of u.temas) {
      if (!isNonEmptyStr(s) || !/^[a-z0-9-]+$/.test(s)) {
        addErr(errors, uCtx, `Slug inválido en unidad: ${s}`);
      } else if (seenSlugs.has(s)) {
        addErr(errors, uCtx, `Tema repetido en temario: ${s}`);
      } else {
        seenSlugs.add(s);
        slugs.push(s);
      }
    }
  }
  return slugs;
}

function rescatesConAcierto(caso) {
  const porOk = new Set();
  const porMal = new Set();
  const nodos = caso?.nodos || {};
  for (const k of Object.keys(nodos)) {
    for (const o of nodos[k]?.opciones || []) {
      if (o && o.ir !== k) {
        (o.ok ? porOk : porMal).add(o.ir);
      }
    }
  }
  const malos = [];
  for (const k of Object.keys(nodos)) {
    const n = nodos[k];
    if (n && !n.fin && porMal.has(k) && !porOk.has(k) && k !== caso.inicio) {
      if ((n.opciones || []).some((o) => o && o.ok === true)) {
        malos.push(k);
      }
    }
  }
  return malos;
}

function validateTopic(t, filePath, errors, warnings, strict) {
  const baseName = path.basename(filePath, ".json");
  const ctx = baseName;

  if (!t || typeof t !== "object" || Array.isArray(t)) {
    addErr(errors, ctx, "El tema debe ser un objeto JSON.");
    return;
  }

  if (t.esquema !== 1) addErr(errors, ctx, "esquema debe ser 1.");
  if (!isNonEmptyStr(t.slug) || t.slug !== baseName || !/^[a-z0-9-]+$/.test(t.slug)) {
    addErr(errors, ctx, `slug ('${t.slug}') no coincide con el archivo ('${baseName}.json').`);
  }
  if (!isNonEmptyStr(t.titulo)) addErr(errors, ctx, "Falta titulo.");
  if (!VALID_YEARS.has(t.anio)) addErr(errors, ctx, `anio inválido: '${t.anio}' (esperado R1–R4).`);
  if (typeof t.minutos !== "number" || t.minutos <= 0) {
    if (strict) addErr(errors, ctx, "minutos debe ser un número positivo.");
    else addWarn(warnings, ctx, "minutos faltante o no numérico.");
  }

  if (!VALID_STATES.has(t.estado)) {
    addErr(errors, ctx, `estado inválido: '${t.estado}' (esperado borrador|en_revision|aprobado).`);
  } else if (t.estado === "borrador" || t.estado === "en_revision") {
    if (t.aprobado !== null) addErr(errors, ctx, `Tema en ${t.estado} debe tener aprobado: null.`);
  } else if (!isNonEmptyStr(t.aprobado) || !/^\d{4}-\d{2}-\d{2}$/.test(t.aprobado)) {
    addErr(errors, ctx, "Tema aprobado debe tener fecha AAAA-MM-DD.");
  }

  if (!Array.isArray(t.guias) || t.guias.length === 0) {
    addErr(errors, ctx, "guias requiere al menos 1 guía.");
  } else {
    for (let i = 0; i < t.guias.length; i++) {
      const g = t.guias[i];
      if (!g || !isNonEmptyStr(g.nombre) || !isValidGuideYear(g.anio)) {
        addErr(errors, ctx, `guias[${i}] inválida: requiere nombre y anio (entero 1900–2100 o 'POR PRECISAR').`);
      }
    }
    if (strict && t.guias.length < 2) {
      addWarn(warnings, ctx, "Se recomiendan >= 2 guías vigentes citadas.");
    }
  }

  // Resumen (v1 + v1.1 opcional)
  const r = t.resumen;
  if (!r || typeof r !== "object" || Array.isArray(r)) {
    addErr(errors, ctx, "Falta objeto resumen.");
  } else {
    if (!isNonEmptyStr(r.intro)) addErr(errors, ctx, "resumen.intro obligatorio.");
    if (!Array.isArray(r.secciones) || r.secciones.length === 0) {
      addErr(errors, ctx, "resumen.secciones requiere al menos 1 sección.");
    } else {
      for (let i = 0; i < r.secciones.length; i++) {
        const s = r.secciones[i];
        if (!s || !isNonEmptyStr(s.titulo) || !Array.isArray(s.puntos) || s.puntos.length === 0 || s.puntos.some((p) => !isNonEmptyStr(p))) {
          addErr(errors, ctx, `resumen.secciones[${i}] incompleta o con puntos vacíos.`);
        }
      }
    }
    if (!Array.isArray(r.perlas)) {
      addErr(errors, ctx, "resumen.perlas debe ser un arreglo.");
    } else if (r.perlas.some((p) => !isNonEmptyStr(p))) {
      addErr(errors, ctx, "resumen.perlas contiene elementos vacíos.");
    }

    if (r.tabla_rapida !== undefined) {
      const tr = r.tabla_rapida;
      if (!tr || typeof tr !== "object" || Array.isArray(tr)) {
        addErr(errors, ctx, "resumen.tabla_rapida debe ser un objeto.");
      } else {
        if (!isNonEmptyStr(tr.titulo)) addErr(errors, ctx, "resumen.tabla_rapida.titulo obligatorio.");
        if (!Array.isArray(tr.columnas) || tr.columnas.length < 2 || tr.columnas.some((c) => !isNonEmptyStr(c))) {
          addErr(errors, ctx, "resumen.tabla_rapida.columnas requiere >= 2 encabezados no vacíos.");
        }
        if (!Array.isArray(tr.filas) || tr.filas.length < 1) {
          addErr(errors, ctx, "resumen.tabla_rapida.filas requiere >= 1 fila.");
        } else if (Array.isArray(tr.columnas)) {
          for (let fi = 0; fi < tr.filas.length; fi++) {
            const row = tr.filas[fi];
            if (!Array.isArray(row) || row.length !== tr.columnas.length || row.some((c) => typeof c !== "string")) {
              addErr(errors, ctx, `resumen.tabla_rapida.filas[${fi}] debe coincidir con las ${tr.columnas.length} columnas.`);
            }
          }
        }
      }
    } else if (strict) {
      addWarn(warnings, ctx, "Sin resumen.tabla_rapida (opcional v1.1).");
    }

    if (r.banderas_rojas !== undefined) {
      if (!Array.isArray(r.banderas_rojas) || r.banderas_rojas.length < 1 || r.banderas_rojas.some((b) => !isNonEmptyStr(b))) {
        addErr(errors, ctx, "resumen.banderas_rojas debe ser un arreglo de cadenas no vacías.");
      } else if (strict && r.banderas_rojas.length < 2) {
        addWarn(warnings, ctx, "Se recomiendan >= 2 banderas_rojas.");
      }
    } else if (strict) {
      addWarn(warnings, ctx, "Sin resumen.banderas_rojas (opcional v1.1).");
    }
  }

  // Novedades
  if (t.novedades !== undefined) {
    if (!Array.isArray(t.novedades)) {
      addErr(errors, ctx, "novedades debe ser un arreglo.");
    } else {
      for (let i = 0; i < t.novedades.length; i++) {
        const n = t.novedades[i];
        if (!n || !isValidGuideYear(n.anio) || !isNonEmptyStr(n.texto)) {
          addErr(errors, ctx, `novedades[${i}] inválida (requiere anio y texto).`);
        }
      }
    }
  }

  // Enlaces Assist (opcional v1.1, ruta relativa segura obligatoria)
  if (t.enlaces_assist !== undefined) {
    if (!Array.isArray(t.enlaces_assist)) {
      addErr(errors, ctx, "enlaces_assist debe ser un arreglo.");
    } else {
      for (let i = 0; i < t.enlaces_assist.length; i++) {
        const el = t.enlaces_assist[i];
        if (!el || !isNonEmptyStr(el.etiqueta) || !isNonEmptyStr(el.href) || !SAFE_ASSIST_HREF.test(el.href)) {
          addErr(errors, ctx, `enlaces_assist[${i}] inválido o inseguro: solo rutas relativas ../ o ./ (sin http:, https:, javascript:, //).`);
        }
      }
    }
  } else if (strict) {
    addWarn(warnings, ctx, "Sin enlaces_assist (opcional v1.1).");
  }

  // Tarjetas & Preguntas
  const seenIds = new Set();
  if (!Array.isArray(t.tarjetas) || t.tarjetas.length < 12 || t.tarjetas.length > 18) {
    addErr(errors, ctx, `tarjetas: ${Array.isArray(t.tarjetas) ? t.tarjetas.length : 0} (requerido 12–18).`);
  }
  if (Array.isArray(t.tarjetas)) {
    for (const c of t.tarjetas) {
      if (!c || !isNonEmptyStr(c.id) || !/^t\d+$/.test(c.id)) {
        addErr(errors, ctx, `Tarjeta con id inválido: '${c?.id}'.`);
      } else if (seenIds.has(c.id)) {
        addErr(errors, ctx, `Id repetido: '${c.id}'.`);
      } else {
        seenIds.add(c.id);
      }
      if (!isNonEmptyStr(c?.f) || !isNonEmptyStr(c?.r)) {
        addErr(errors, ctx, `Tarjeta incompleta: '${c?.id}'.`);
      }
    }
  }

  if (!Array.isArray(t.preguntas) || t.preguntas.length < 8 || t.preguntas.length > 12) {
    addErr(errors, ctx, `preguntas: ${Array.isArray(t.preguntas) ? t.preguntas.length : 0} (requerido 8–12).`);
  }
  if (Array.isArray(t.preguntas)) {
    for (const q of t.preguntas) {
      if (!q || !isNonEmptyStr(q.id) || !/^p\d+$/.test(q.id)) {
        addErr(errors, ctx, `Pregunta con id inválido: '${q?.id}'.`);
      } else if (seenIds.has(q.id)) {
        addErr(errors, ctx, `Id repetido: '${q.id}'.`);
      } else {
        seenIds.add(q.id);
      }
      if (!isNonEmptyStr(q?.pregunta)) {
        addErr(errors, ctx, `Pregunta sin enunciado: '${q?.id}'.`);
      }
      const ops = q?.opciones;
      if (!Array.isArray(ops) || ops.length !== 4) {
        addErr(errors, ctx, `${q?.id || "pregunta"}: debe tener exactamente 4 opciones.`);
      } else {
        const okCount = ops.filter((o) => o && o.ok === true).length;
        if (okCount !== 1) {
          addErr(errors, ctx, `${q.id}: debe tener exactamente 1 opción con ok: true (tiene ${okCount}).`);
        }
        if (ops.some((o) => !o || !isNonEmptyStr(o.t) || !isNonEmptyStr(o.e) || typeof o.ok !== "boolean")) {
          addErr(errors, ctx, `${q.id}: opción sin t, e o ok booleano.`);
        }
      }
    }
  }

  // Caso clínico interactivo
  const c = t.caso;
  const nodos = c?.nodos;
  if (!c || typeof c !== "object" || !isNonEmptyStr(c.titulo) || !nodos || typeof nodos !== "object" || Array.isArray(nodos) || !nodos[c.inicio]) {
    addErr(errors, ctx, "caso sin titulo, nodos o nodo inicio válido.");
  } else {
    const keys = Object.keys(nodos);
    if (keys.length < 4 || keys.length > 8) {
      addErr(errors, ctx, `caso: ${keys.length} nodos (requerido 4–8).`);
    }
    let fines = 0;
    let criticalCount = 0;
    for (const k of keys) {
      const nd = nodos[k];
      if (!nd || !isNonEmptyStr(nd.texto)) {
        addErr(errors, ctx, `caso.nodos.${k} sin texto.`);
        continue;
      }
      if (nd.fin === true) {
        fines++;
        continue;
      }
      const ops = nd.opciones;
      if (!Array.isArray(ops) || ops.length < 2 || ops.length > 3) {
        addErr(errors, ctx, `caso.nodos.${k}: ${Array.isArray(ops) ? ops.length : 0} opciones (requerido 2–3).`);
        continue;
      }
      for (let oi = 0; oi < ops.length; oi++) {
        const o = ops[oi];
        if (!o || !nodos[o.ir]) {
          addErr(errors, ctx, `caso.nodos.${k}.opciones[${oi}] apunta a nodo inexistente '${o?.ir}'.`);
        }
        if (!isNonEmptyStr(o?.t) || !isNonEmptyStr(o?.fb) || typeof o?.ok !== "boolean") {
          addErr(errors, ctx, `caso.nodos.${k}.opciones[${oi}] mal formada (t, fb, ok boolean).`);
        }
        if (o && o.error_critico !== undefined && typeof o.error_critico !== "boolean") {
          addErr(errors, ctx, `caso.nodos.${k}.opciones[${oi}].error_critico debe ser booleano.`);
        }
        if (o && o.error_critico === true) criticalCount++;
      }
    }
    if (fines < 1) addErr(errors, ctx, "caso sin nodo final (fin: true).");

    // Alcanzabilidad BFS desde inicio
    const visited = new Set([c.inicio]);
    const queue = [c.inicio];
    while (queue.length > 0) {
      const currKey = queue.shift();
      const curr = nodos[currKey];
      if (curr && curr.fin !== true && Array.isArray(curr.opciones)) {
        for (const o of curr.opciones) {
          if (o && nodos[o.ir] && !visited.has(o.ir)) {
            visited.add(o.ir);
            queue.push(o.ir);
          }
        }
      }
    }
    for (const k of keys) {
      if (!visited.has(k)) {
        addErr(errors, ctx, `caso.nodos.${k} es inalcanzable desde '${c.inicio}' (BFS).`);
      }
    }

    // Regla del autor: rescatesConAcierto == 0
    const rescates = rescatesConAcierto(c);
    if (rescates.length > 0) {
      addErr(errors, ctx, `Nodo(s) de error con opción ok:true (${rescates.join(", ")}). rescatesConAcierto debe ser 0.`);
    }

    if (strict && criticalCount === 0) {
      addWarn(warnings, ctx, "Sin opciones con error_critico: true en caso (opcional v1.1).");
    }
  }
}

function checkServiceWorker(swPath, contentRoot, errors) {
  const ctx = "sw.js";
  if (!fs.existsSync(swPath)) {
    addErr(errors, ctx, `No se encontró Service Worker en ${swPath}`);
    return;
  }
  const swText = fs.readFileSync(swPath, "utf8");
  const cacheMatch = /const\s+CACHE_NAME\s*=\s*["']([^"']+)["']/.exec(swText);
  if (!cacheMatch || !cacheMatch[1].startsWith("study-v")) {
    addErr(errors, ctx, `CACHE_NAME inválido o no inicia con 'study-v': ${cacheMatch ? cacheMatch[1] : "no encontrado"}`);
  }

  const assetsMatch = /const\s+CORE_ASSETS\s*=\s*\[([\s\S]*?)\]/.exec(swText);
  if (!assetsMatch) {
    addErr(errors, ctx, "No se encontró arreglo CORE_ASSETS en sw.js.");
    return;
  }
  const coreAssets = new Set();
  const strRe = /["']([^"']+)["']/g;
  let m;
  while ((m = strRe.exec(assetsMatch[1])) !== null) {
    coreAssets.add(m[1]);
  }

  if (!coreAssets.has("./contenido/modulos.json")) {
    addErr(errors, ctx, "CORE_ASSETS no incluye './contenido/modulos.json'.");
  }

  const modPath = path.join(contentRoot, "modulos.json");
  if (!fs.existsSync(modPath)) {
    addErr(errors, ctx, `No se encontró ${modPath} para verificar CORE_ASSETS.`);
    return;
  }

  let mods;
  try {
    mods = JSON.parse(fs.readFileSync(modPath, "utf8"));
  } catch (err) {
    addErr(errors, ctx, `Error leyendo modulos.json para --check-sw: ${err.message}`);
    return;
  }

  for (const mod of mods?.modulos || []) {
    if (mod.estado !== "live") continue;
    const relTemario = `./contenido/${mod.id}/temario.json`;
    if (!coreAssets.has(relTemario)) {
      addErr(errors, ctx, `CORE_ASSETS no incluye '${relTemario}'.`);
    }
    const absTemario = path.join(contentRoot, mod.id, "temario.json");
    if (!fs.existsSync(absTemario)) {
      addErr(errors, ctx, `Falta '${absTemario}' referenciado por módulo live '${mod.id}'.`);
      continue;
    }
    try {
      const tm = JSON.parse(fs.readFileSync(absTemario, "utf8"));
      for (const u of tm.unidades || []) {
        for (const slug of u.temas || []) {
          const relTopic = `./contenido/${mod.id}/${slug}.json`;
          if (!coreAssets.has(relTopic)) {
            addErr(errors, ctx, `CORE_ASSETS no incluye '${relTopic}'.`);
          }
        }
      }
    } catch (err) {
      addErr(errors, ctx, `Error leyendo ${relTemario}: ${err.message}`);
    }
  }
}

function validateModuleDir(modDir, modId, errors, warnings, strict) {
  const temarioPath = path.join(modDir, "temario.json");
  const tCtx = `${modId || path.basename(modDir)}/temario.json`;
  if (!fs.existsSync(temarioPath)) {
    addErr(errors, tCtx, `Falta temario.json en ${modDir}`);
    return { topics: 0 };
  }

  const { raw: tRaw, data: tData } = readJson(temarioPath, errors, tCtx);
  if (tRaw) checkTextSafety(tRaw, errors, tCtx);
  const slugs = tData ? validateTemario(tData, tCtx, errors) : [];
  if (modId && tData && tData.id !== modId) {
    addErr(errors, tCtx, `temario.id ('${tData.id}') no coincide con módulo ('${modId}').`);
  }

  const listed = new Set(slugs);
  let topicCount = 0;

  for (const slug of slugs) {
    const topicPath = path.join(modDir, `${slug}.json`);
    const pCtx = `${modId || path.basename(modDir)}/${slug}.json`;
    if (!fs.existsSync(topicPath)) {
      addErr(errors, pCtx, `Falta archivo de tema '${topicPath}' referenciado en temario.json.`);
      continue;
    }
    const { raw, data } = readJson(topicPath, errors, pCtx);
    if (raw) checkTextSafety(raw, errors, pCtx);
    if (data) validateTopic(data, topicPath, errors, warnings, strict);
    topicCount++;
  }

  for (const entry of fs.readdirSync(modDir, { withFileTypes: true })) {
    if (!entry.isFile() || !entry.name.endsWith(".json") || entry.name === "temario.json") continue;
    const slug = path.basename(entry.name, ".json");
    if (!listed.has(slug)) {
      const extraPath = path.join(modDir, entry.name);
      const eCtx = `${modId || path.basename(modDir)}/${entry.name}`;
      addWarn(warnings, eCtx, "Archivo .json no listado en temario.json.");
      const { raw, data } = readJson(extraPath, errors, eCtx);
      if (raw) checkTextSafety(raw, errors, eCtx);
      if (data) validateTopic(data, extraPath, errors, warnings, strict);
    }
  }

  return { topics: topicCount };
}

function main() {
  const args = process.argv.slice(2);
  const strict = args.includes("--strict");
  const checkSw = args.includes("--check-sw");
  const target = args.find((a) => !a.startsWith("--"));

  if (!target) {
    console.error("Uso: node apps/study/scripts/validate-study.mjs <ruta-modulos-o-contenido> [--strict] [--check-sw]");
    process.exit(2);
  }

  const absTarget = path.resolve(target);
  if (!fs.existsSync(absTarget)) {
    console.error(`Ruta no encontrada: ${target}`);
    process.exit(2);
  }

  const errors = [];
  const warnings = [];
  let filesChecked = 0;
  let topicsChecked = 0;
  let contentRoot = path.resolve(__dirname, "..", "contenido");

  const stat = fs.statSync(absTarget);
  if (stat.isFile()) {
    const base = path.basename(absTarget);
    const { raw, data } = readJson(absTarget, errors, base);
    if (raw) checkTextSafety(raw, errors, base);
    filesChecked++;
    if (data) {
      if (base === "modulos.json") {
        contentRoot = path.dirname(absTarget);
        validateModulos(data, base, errors, warnings, strict);
      } else if (base === "temario.json") {
        const dir = path.dirname(absTarget);
        contentRoot = path.dirname(dir);
        const slugs = validateTemario(data, base, errors);
        for (const s of slugs) {
          const tp = path.join(dir, `${s}.json`);
          if (!fs.existsSync(tp)) addErr(errors, base, `Falta tema '${s}.json' en ${dir}.`);
        }
      } else {
        validateTopic(data, absTarget, errors, warnings, strict);
        topicsChecked++;
      }
    }
  } else {
    const modulosPath = path.join(absTarget, "modulos.json");
    const temarioPath = path.join(absTarget, "temario.json");
    if (fs.existsSync(modulosPath)) {
      contentRoot = absTarget;
      const { raw, data } = readJson(modulosPath, errors, "modulos.json");
      if (raw) checkTextSafety(raw, errors, "modulos.json");
      filesChecked++;
      if (data) {
        validateModulos(data, "modulos.json", errors, warnings, strict);
        for (const mod of data.modulos || []) {
          if (mod && mod.estado === "live" && isNonEmptyStr(mod.id)) {
            const res = validateModuleDir(path.join(absTarget, mod.id), mod.id, errors, warnings, strict);
            topicsChecked += res.topics;
            filesChecked += 1 + res.topics;
          }
        }
      }
    } else if (fs.existsSync(temarioPath)) {
      contentRoot = path.dirname(absTarget);
      const res = validateModuleDir(absTarget, null, errors, warnings, strict);
      topicsChecked += res.topics;
      filesChecked += 1 + res.topics;
    } else {
      addErr(errors, target, "La carpeta no contiene modulos.json ni temario.json.");
    }
  }

  if (checkSw) {
    const swPath = path.resolve(contentRoot, "..", "sw.js");
    checkServiceWorker(swPath, contentRoot, errors);
  }

  console.log(`\n=== Resident Study Validator (${strict ? "STRICT" : "STANDARD"}${checkSw ? " + SW" : ""}) ===`);
  console.log(`Objetivo: ${target} · Archivos: ${filesChecked} · Temas: ${topicsChecked}`);
  for (const w of warnings) console.warn(`  WARN:  ${w}`);
  for (const e of errors) console.error(`  ERROR: ${e}`);
  console.log(`\nResumen: ${errors.length} error(es) · ${warnings.length} advertencia(s).\n`);

  process.exit(errors.length > 0 ? 1 : 0);
}

main();
