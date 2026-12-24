# -*- coding: utf-8 -*-
"""Study v1.38: los videos se entregan por tramos.
Cloudflare (Workers Static Assets) ignora la cabecera Range y siempre manda el video completo con 200; Safari en iPhone necesita 206
para reproducir y todos los navegadores para saltar de capítulo. El service worker baja el video una sola vez y, mientras llega,
contesta cada tramo; al terminar revisa su huella y lo guarda, como antes. En la primera visita (app aún sin instalar) el reproductor
vuelve a pedir el video una vez, ya con la app lista."""
import pathlib
R = pathlib.Path(__file__).resolve().parents[2]
def parche(archivo, cambios):
    p = R / archivo; s = p.read_bytes().decode("utf-8")
    for viejo, nuevo, veces in cambios:
        n = s.count(viejo); assert n == veces, (archivo, n, veces, viejo[:110]); s = s.replace(viejo, nuevo)
    p.write_bytes(s.encode("utf-8")); print("ok", archivo, len(cambios))

parche("apps/study/sw.js", [
    ('const CACHE_NAME = "study-v1.37";', 'const CACHE_NAME = "study-v1.38";', 1),
    ('const VIDEOS_EN_CURSO = new Map();\n', '', 1),
    ('''async function cachearVideoVerificado(rel, urlHref) {
  const esperado = HUELLAS_VIDEO[rel];
  if (!esperado) return fetch(urlHref);
  if (VIDEOS_EN_CURSO.has(rel)) return VIDEOS_EN_CURSO.get(rel).then((r) => r.clone());
  const prom = (async () => {
    const res = await fetch(urlHref, { cache: "reload" });
    if (!await coincideArchivo(res, esperado)) throw new Error("Video incompleto " + rel);
    try {
      const vcache = await caches.open(VIDEO_CACHE);
      await vcache.put(urlHref, res.clone());
    } catch (_) { /* Si el dispositivo no tiene cuota suficiente, reproduce sin romper. */ }
    return res;
  })().finally(() => { VIDEOS_EN_CURSO.delete(rel); });
  VIDEOS_EN_CURSO.set(rel, prom);
  return prom.then((r) => r.clone());
}
''', '''/* El sitio publicado (Cloudflare) manda siempre el video completo, aunque se le pida un tramo; el iPhone necesita tramos para
   reproducir, y todos para saltar de capítulo. El video se baja una sola vez y aquí se reparte: lo recibido se entrega al momento
   y lo que falta se espera. Al terminar se revisa su huella y se guarda. */
const DESCARGAS = new Map();
function descargarVideo(rel, urlHref) {
  if (DESCARGAS.has(rel)) return DESCARGAS.get(rel);
  for (const [k, otra] of DESCARGAS) if (otra.fin) DESCARGAS.delete(k); // en memoria solo queda lo que está en uso
  const d = { partes: [], total: 0, fin: false, error: null, guardado: false, espera: [] };
  const avisar = () => { for (const f of d.espera.splice(0)) f(); };
  d.novedad = () => new Promise((f) => { d.espera.push(f); });
  d.completo = (async () => {
    const res = await fetch(urlHref, { cache: "no-cache" });
    if (!res.ok || !res.body) throw new Error("Video no disponible " + rel);
    d.total = res.headers.get("Content-Encoding") ? 0 : Number(res.headers.get("Content-Length")) || 0;
    avisar();
    const lector = res.body.getReader();
    for (let r = await lector.read(); !r.done; r = await lector.read()) { d.partes.push(r.value); avisar(); }
    d.total = d.partes.reduce((n, p) => n + p.length, 0); d.fin = true; avisar();
    const video = new Response(new Blob(d.partes, { type: "video/mp4" }), { headers: { "Content-Type": "video/mp4" } });
    if (!await coincideArchivo(video, HUELLAS_VIDEO[rel])) throw new Error("Video incompleto " + rel);
    try {
      await (await caches.open(VIDEO_CACHE)).put(urlHref, video.clone());
      d.guardado = true;
    } catch (_) { /* Sin espacio en el dispositivo: se sigue viendo desde la memoria. */ }
    return video;
  })().catch((err) => { d.error = err; avisar(); throw err; }).finally(() => { if (d.error || d.guardado) DESCARGAS.delete(rel); });
  d.completo.catch(() => {});
  DESCARGAS.set(rel, d);
  return d;
}

async function videoPorPartes(d, range) {
  while (!d.total && !d.fin && !d.error) await d.novedad();
  if (d.error && !d.fin) throw d.error;
  const m = /^bytes=(\\d*)-(\\d*)$/.exec(range), size = d.total;
  const desde = m && m[1] ? Number(m[1]) : m && m[2] ? Math.max(0, size - Number(m[2])) : 0;
  const hasta = m && m[1] && m[2] ? Math.min(size - 1, Number(m[2])) : size - 1;
  if (desde > hasta) return new Response(null, { status: 416, headers: { "Content-Range": "bytes */" + size } });
  let pos = desde, i = 0, base = 0; // base = primer byte de d.partes[i]
  const cuerpo = new ReadableStream({
    async pull(control) {
      for (;;) {
        while (i < d.partes.length && base + d.partes[i].length <= pos) base += d.partes[i++].length;
        if (i < d.partes.length) {
          const tramo = d.partes[i].slice(pos - base, hasta - base + 1);
          control.enqueue(tramo); pos += tramo.length;
          if (pos > hasta) control.close();
          return;
        }
        if (d.fin || d.error) { control.error(d.error || new Error("Video incompleto")); return; }
        await d.novedad();
      }
    }
  });
  return new Response(cuerpo, { status: 206, headers: {
    "Content-Type": "video/mp4", "Accept-Ranges": "bytes", "Content-Length": String(hasta - desde + 1),
    "Content-Range": "bytes " + desde + "-" + hasta + "/" + size
  } });
}
''', 1),
    ('''      if (e.request.headers.has("Range")) {
        e.waitUntil(cachearVideoVerificado(rel, url.href).catch(() => {}));
        return fetch(e.request);
      }
      return cachearVideoVerificado(rel, url.href);
''', '''      if (!HUELLAS_VIDEO[rel]) return fetch(e.request);
      const descarga = descargarVideo(rel, url.href);
      e.waitUntil(descarga.completo.catch(() => {})); // no se apaga a media descarga
      if (e.request.headers.has("Range")) return videoPorPartes(descarga, e.request.headers.get("Range"));
      return (await descarga.completo).clone();
''', 1),
])
parche("apps/study/index.html", [
    ('id="ver-pill">v1.37<', 'id="ver-pill">v1.38<', 1), ('id="about-ver">v1.37<', 'id="about-ver">v1.38<', 1), ('Resident Study v1.37 · Offline', 'Resident Study v1.38 · Offline', 1),
    ('version: "1.37", cacheName: "study-v1.37"', 'version: "1.38", cacheName: "study-v1.38"', 1), ("tests: 79", "tests: 80", 1),
    ("Autodiagnóstico (79 pruebas)", "Autodiagnóstico (80 pruebas)", 1), ("Ejecutar pruebas (79)", "Ejecutar pruebas (80)", 1),
    ('''      function comenzar(s) {
        if (!Number.isFinite(s) || s < 0) return;
        video.currentTime = s;
''', '''      // En la primera visita el video puede pedirse antes de que la app quede instalada, y el sitio no entrega tramos: en iPhone
      // no arranca y en los demás no deja saltar. Se vuelve a pedir una sola vez, ya con la app lista.
      let repetido = false;
      async function volverAPedir(s) {
        if (repetido || !("serviceWorker" in navigator)) return false;
        repetido = true;
        if (!navigator.serviceWorker.controller) await Promise.race([
          new Promise((f) => navigator.serviceWorker.addEventListener("controllerchange", f, { once: true })),
          new Promise((f) => setTimeout(f, 15000))]);
        if (!navigator.serviceWorker.controller || !video.isConnected) return false;
        video.addEventListener("loadedmetadata", () => { if (s > 0) video.currentTime = s; }, { once: true });
        video.load();
        return true;
      }
      const admite = (s) => !video.readyState || !video.seekable.length || video.seekable.end(video.seekable.length - 1) >= s;
      video.addEventListener("error", async () => {
        if (repetido || navigator.onLine === false || !("caches" in window)) return;
        const s = video.currentTime || 0;
        if (navigator.serviceWorker?.controller) { // el navegador no aceptó los tramos: se espera a que la app guarde la clase completa
          toast("Preparando la videoclase. Empieza sola en unos segundos.");
          for (let i = 0; i < 90 && video.isConnected && !await caches.match(video.src); i++) await new Promise((f) => setTimeout(f, 1000));
        }
        if (await volverAPedir(s)) video.play().catch(() => {});
      });
      async function comenzar(s) {
        if (!Number.isFinite(s) || s < 0) return;
        if (admite(s) || !await volverAPedir(s)) video.currentTime = s;
''', 1),
    # En iPhone la primera visita anunciaba «Nueva versión disponible»: Safari avisa «installed» cuando la app recién guardada ya controla la página.
    ('const nw = reg.installing; if (!nw) return;', 'const nw = reg.installing, habia = !!reg.active; if (!nw) return;', 1),
    ('if (nw.state === "installed" && navigator.serviceWorker.controller) {', 'if (nw.state === "installed" && habia) {', 1),
])
parche("apps/study/selftest.js", [('        await t("38. Contador de pruebas igual en botón, título y configuración"', '''        await t("80. v1.38 Los videos se entregan por tramos: arrancan en iPhone y dejan saltar de capítulo mientras bajan", async () => {
          const sw = await fetch("./sw.js", { cache: "no-store" }).then((r) => r.text());
          return /async function videoPorPartes\\(/.test(sw) && /return videoPorPartes\\(descarga, /.test(sw) && sw.includes('"Content-Range": "bytes " + desde') &&
            !/waitUntil\\(cachearVideoVerificado/.test(sw);
        });
        await t("38. Contador de pruebas igual en botón, título y configuración"''', 1)])
parche("pruebas/e2e_ra.cjs", [("ok('Study v1.37 abre", "ok('Study v1.38 abre", 1), ("ok('Study v1.37: cambia a MI", "ok('Study v1.38: cambia a MI", 1), ("caches.open('study-v1.37')", "caches.open('study-v1.38')", 1),
    ("ok('Study: caché study-v1.37 contiene", "ok('Study: caché study-v1.38 contiene", 1), ("ok('Study v1.37: deep-link", "ok('Study v1.38: deep-link", 1), ("autodiagnóstico 79/79'", "autodiagnóstico 80/80'", 1), ("stV10.res === '80/80'", "stV10.res === '81/81'", 1)])
parche("index.html", [('version: "v1.37",', 'version: "v1.38",', 1), ('"525 videoclases", "79 pruebas"]', '"525 videoclases", "80 pruebas"]', 1)])
parche("CLAUDE.md", [("| study | Resident Study | v1.37 | 79 | Propia offline (", "| study | Resident Study | v1.38 | 80 | Propia offline (los videos se entregan por tramos desde `sw.js` [`videoPorPartes`, v1.38], porque Cloudflare siempre manda el archivo completo y el iPhone necesita tramos para reproducir + ", 1)])
