"""Parche determinístico para Resident Study v1.20:
- Barra de chips rápidos en Biblioteca (#chips-rapidos)
- Controles didácticos de videoclase (velocidad ra_v1_study_video_rate + capítulos de 1 toque)
- Jerarquía visual mejorada en lectura (tablas rápidas, banderas rojas, perlas, cabecera móvil)
- Optimización de ao-yesos-material.png (< 160 KB) y prueba 66 en selftest.js
"""
import os
import pathlib
import subprocess
import sys

root = pathlib.Path(__file__).resolve().parents[2]
study = root / 'apps' / 'study'


def rep(text, old, new, expected_count=1):
    actual = text.count(old)
    assert actual == expected_count, f'Se esperaban {expected_count} ocurrencias, halladas {actual} para: {old[:90]!r}'
    return text.replace(old, new)


def patch_index():
    f = study / 'index.html'
    s = f.read_text(encoding='utf-8')

    s = rep(s, '<span class="spec-pill" id="ver-pill">v1.19</span>', '<span class="spec-pill" id="ver-pill">v1.20</span>')
    s = rep(s, '<h4>Autodiagnóstico (65 pruebas)</h4>', '<h4>Autodiagnóstico (66 pruebas)</h4>')
    s = rep(s, '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (65)</button>', '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (66)</button>')
    s = rep(s, 'Resident Study <span id="about-ver">v1.19</span>', 'Resident Study <span id="about-ver">v1.20</span>')
    s = rep(s, '<div class="app-foot">Resident Study v1.19 · Offline · 120 temas aprobados · Compendio ilustrado</div>', '<div class="app-foot">Resident Study v1.20 · Offline · 120 temas aprobados · Compendio ilustrado</div>')
    s = rep(
        s,
        'const STUDY_CFG = { id: "study", version: "1.19", cacheName: "study-v1.19", ragCorpusSha256: "60ab3499b06a9307df06d6232b47c62909487947cd2209e412563fffe90d942a", prefix: "ra_v1_study_", tests: 65, esquema: 1, nuevasPorDia: 10, metaDiaria: 20 };',
        'const STUDY_CFG = { id: "study", version: "1.20", cacheName: "study-v1.20", ragCorpusSha256: "60ab3499b06a9307df06d6232b47c62909487947cd2209e412563fffe90d942a", prefix: "ra_v1_study_", tests: 66, esquema: 1, nuevasPorDia: 10, metaDiaria: 20 };',
    )
    s = rep(s, 'pruebas vean las 65 variables internas que usan', 'pruebas vean las 66 variables internas que usan')

    # 1) Chips rápidos en Biblioteca (#chips-rapidos)
    s = rep(
        s,
        """        <div id="panel-filtros" hidden>""",
        """        <div class="library-chips" id="chips-rapidos" role="navigation" aria-label="Accesos rápidos de biblioteca" hidden></div>
        <div id="panel-filtros" hidden>""",
    )

    # 2) bloqueCorto + chipsRapidos + llamada en renderTemario
    s = rep(
        s,
        """    function bloqueCorto(b) {
      const nombres = ["Anatomía y biomecánica", "Exploración e imagen", "Principios AO e inmovilización",
        "Urgencias y politrauma", "Trauma de miembro superior", "Trauma de miembro inferior", "Infecciones y procedimientos"];
      return S.mod.id === "tyo" && b.anio === "R1" ? nombres[b.bloque - 1] || b.titulo : b.titulo;
    }""",
        """    function bloqueCorto(b) {
      const nombres = ["Anatomía y biomecánica", "Exploración e imagen", "Principios AO e inmovilización",
        "Urgencias y politrauma", "Miembro superior", "Miembro inferior", "Infecciones y procedimientos"];
      return S.mod.id === "tyo" && b.anio === "R1" ? nombres[b.bloque - 1] || b.titulo : b.titulo;
    }
    function chipsRapidos(compendio, q) {
      const bar = $("chips-rapidos");
      if (!bar) return;
      bar.hidden = !!q || !atlas.bloques.length;
      if (bar.hidden) { bar.replaceChildren(); return; }
      const chip = (attrs, texto, activo) => '<button type="button" class="chip-rapida' + (activo ? ' on' : '') + '" ' + attrs + ' aria-pressed="' + (!!activo) + '">' + esc(texto) + '</button>';
      const grupos = atlas.bloques.filter((b) => (S.anioFiltro === "todos" || S.anioFiltro === b.anio) &&
        atlas.lecciones.some((t) => t.anio === b.anio && t.bloque === b.bloque));
      const corto = (b) => ({ 1: "1 · Bases", 2: "2 · Evaluación", 3: "3 · AO", 4: "4 · Urgencias", 5: "5 · M. Sup.", 6: "6 · M. Inf.", 7: "7 · Infecc." }[b.bloque] || (b.bloque + " · " + bloqueCorto(b)));
      bar.innerHTML = [
        chip('data-chip-filtro=""', "Todo", !compendio && !filtroGaleria),
        atlas.lecciones.length ? chip('data-chip-filtro="clases"', "Videoclases", !compendio && filtroGaleria === "clases") : "",
        ...grupos.map((b) => chip('data-chip-filtro="' + esc(b.anio + "-" + b.bloque) + '"', corto(b), !compendio && filtroGaleria === b.anio + "-" + b.bloque)),
        chip('data-chip-filtro="banco"', "Banco aprobado", !compendio && filtroGaleria === "banco"),
        chip('data-chip-vista="compendio"', "Temario R1–R4", compendio)
      ].join("");
    }""",
    )

    s = rep(
        s,
        """      bloquesDisponibles(compendio);
      indiceBiblioteca(compendio, q);""",
        """      bloquesDisponibles(compendio);
      chipsRapidos(compendio, q);
      indiceBiblioteca(compendio, q);""",
    )

    # 3) Eventos de #chips-rapidos
    s = rep(
        s,
        """      $("indice-biblioteca").addEventListener("click", e => {""",
        """      $("chips-rapidos").addEventListener("click", (e) => {
        const cf = e.target.closest("[data-chip-filtro]");
        if (cf) {
          atlas.vista = "resumenes";
          filtroGaleria = cf.dataset.chipFiltro;
          renderTemario();
          return;
        }
        const cv = e.target.closest("[data-chip-vista]");
        if (cv) {
          atlas.vista = cv.dataset.chipVista;
          renderTemario();
        }
      });
      $("indice-biblioteca").addEventListener("click", e => {""",
    )

    # 4) Velocidad y capítulos táctiles en videoclase (materialVisual + activarClase)
    s = rep(
        s,
        """    function materialVisual(t) {
      if (!t.ilustracion || !safeSlugToken(t.slug)) return "";
      const ruta = "./galeria/" + t.slug;
      const duracion = t.video?.segundos || 0;
      const capitulos = t.video?.capitulos || [];
      const tiempo = Number(lsGet(KS("video_" + t.slug + "_" + (t.video?.version || 1)), 0));
      const retomar = tiempo > 4 && tiempo < duracion - 5;
      return '<div class="atlas-lesson"><details class="video-main no-print"><summary>' + iconoClase + 'Ver videoclase<span>' + (duracion ? relojClase(duracion) : "") + '</span></summary>' +
        '<video id="atlas-video" controls playsinline preload="none" poster="' + ruta + '.svg" aria-label="Videoclase de ' + esc(t.titulo) + '" src="' + ruta + '.mp4">' +
        '<track default kind="captions" label="Español" srclang="es" src="' + ruta + '.vtt"></video>' +
        (retomar ? '<button type="button" class="btn btn-secondary btn-sm" id="video-seguir">Continuar desde ' + relojClase(tiempo) + '</button>' : '') +
        (capitulos.length ? '<select class="reader-select" id="video-capitulo" aria-label="Ir a un capítulo de la videoclase"><option value="">Capítulos de la clase</option>' +
          capitulos.map((c) => '<option value="' + Number(c.inicio) + '">' + relojClase(c.inicio) + ' · ' + esc(c.titulo) + '</option>').join("") + '</select>' : '') +
        '<small class="reader-note">Narración con voz sintética en español · Subtítulos disponibles</small></details>' +
        '<div class="reader-text"><div><h3 class="lead-question">' + esc(t.preguntaInicial) + '</h3><p class="intro">' + rich(t.resumen.intro) +
        '</p></div>' + figuraEstudio(t.slug, t.ilustracion) + '</div>' +
        '<small class="reader-note">Material educativo sin revisión clínica independiente.</small></div>';
    }
    function activarClase(t, video) {
      if (!video) return;
      const key = KS("video_" + t.slug + "_" + (t.video?.version || 1));
      let guardado = Number(lsGet(key, 0));
      function guardar() {
        if (video.currentTime < 1 || !Number.isFinite(video.duration)) return;
        guardado = video.ended || video.duration - video.currentTime < 5 ? 0 : Math.floor(video.currentTime);
        lsSet(key, guardado);
      }
      function comenzar(s) {
        if (!Number.isFinite(s) || s < 0) return;
        video.currentTime = s;
        video.play().catch((error) => {
          // Cerrar la clase o cambiar de tema puede interrumpir una reproducción pendiente.
          if (error?.name === "AbortError" || !video.isConnected || !video.parentElement?.open || !video.getClientRects().length) return;
          toast(error?.name === "NotAllowedError"
            ? "Pulsa reproducir en el video para continuar."
            : "No se pudo reproducir la clase. Comprueba la descarga o la conexión.");
        });
        video.scrollIntoView({ block: "nearest" });
      }
      video.addEventListener("play", () => detenerAudio());
      video.addEventListener("pause", guardar);
      video.addEventListener("ended", guardar);
      video.addEventListener("timeupdate", () => {
        if (Math.abs(video.currentTime - guardado) > 10 && video.duration - video.currentTime > 5) guardar();
      });
      video.parentElement.addEventListener("toggle", () => { if (!video.parentElement.open) video.pause(); });
      $("video-seguir")?.addEventListener("click", (event) => { comenzar(guardado); event.currentTarget.hidden = true; });
      $("video-capitulo")?.addEventListener("change", (event) => {
        if (event.target.value !== "") comenzar(Number(event.target.value));
        event.target.value = "";
      });
    }""",
        """    function leerVideoRate() {
      const n = Number(lsGet(KS("video_rate"), 1));
      return n === 1 || n === 1.25 || n === 1.5 || n === 1.75 ? n : 1;
    }
    function setVideoRate(v) {
      const n = Number(v);
      const r = n === 1 || n === 1.25 || n === 1.5 || n === 1.75 ? n : 1;
      lsSet(KS("video_rate"), r);
      const video = $("atlas-video");
      if (video) video.playbackRate = r;
      const sel = $("video-rate");
      if (sel) sel.value = String(r);
      return r;
    }
    function materialVisual(t) {
      if (!t.ilustracion || !safeSlugToken(t.slug)) return "";
      const ruta = "./galeria/" + t.slug;
      const duracion = t.video?.segundos || 0;
      const capitulos = t.video?.capitulos || [];
      const tiempo = Number(lsGet(KS("video_" + t.slug + "_" + (t.video?.version || 1)), 0));
      const retomar = tiempo > 4 && tiempo < duracion - 5;
      const rate = leerVideoRate();
      const notaVoz = t.video?.narracion === "neuronal"
        ? "Narración neuronal en español de México · Subtítulos disponibles"
        : "Narración en español · Subtítulos disponibles";
      return '<div class="atlas-lesson"><details class="video-main no-print"><summary>' + iconoClase + 'Ver videoclase<span>' + (duracion ? relojClase(duracion) : "") + '</span></summary>' +
        '<video id="atlas-video" controls playsinline preload="none" poster="' + ruta + '.svg" aria-label="Videoclase de ' + esc(t.titulo) + '" src="' + ruta + '.mp4">' +
        '<track default kind="captions" label="Español" srclang="es" src="' + ruta + '.vtt"></video>' +
        '<div class="video-controls">' +
          (retomar ? '<button type="button" class="btn btn-secondary btn-sm" id="video-seguir">Continuar desde ' + relojClase(tiempo) + '</button>' : '') +
          '<select class="study-audio-rate" id="video-rate" aria-label="Velocidad de la videoclase">' +
            [1, 1.25, 1.5, 1.75].map((x) => '<option value="' + x + '"' + (rate === x ? ' selected' : '') + '>' + x + '×</option>').join("") +
          '</select>' +
          (capitulos.length ? '<select class="reader-select" id="video-capitulo" aria-label="Ir a un capítulo de la videoclase"><option value="">Capítulos de la clase</option>' +
            capitulos.map((c) => '<option value="' + Number(c.inicio) + '">' + relojClase(c.inicio) + ' · ' + esc(c.titulo) + '</option>').join("") + '</select>' : '') +
        '</div>' +
        (capitulos.length ? '<div class="video-chapters" aria-label="Saltar a capítulo">' +
          capitulos.map((c) => '<button type="button" class="video-cap-chip" data-cap-t="' + Number(c.inicio) + '"><span>' + relojClase(c.inicio) + '</span> ' + esc(c.titulo) + '</button>').join("") + '</div>' : '') +
        '<small class="reader-note">' + notaVoz + '</small></details>' +
        '<div class="reader-text"><div><h3 class="lead-question">' + esc(t.preguntaInicial) + '</h3><p class="intro">' + rich(t.resumen.intro) +
        '</p></div>' + figuraEstudio(t.slug, t.ilustracion) + '</div>' +
        '<small class="reader-note">Material educativo sin revisión clínica independiente.</small></div>';
    }
    function activarClase(t, video) {
      if (!video) return;
      video.playbackRate = leerVideoRate();
      const key = KS("video_" + t.slug + "_" + (t.video?.version || 1));
      let guardado = Number(lsGet(key, 0));
      function guardar() {
        if (video.currentTime < 1 || !Number.isFinite(video.duration)) return;
        guardado = video.ended || video.duration - video.currentTime < 5 ? 0 : Math.floor(video.currentTime);
        lsSet(key, guardado);
      }
      function comenzar(s) {
        if (!Number.isFinite(s) || s < 0) return;
        video.currentTime = s;
        video.playbackRate = leerVideoRate();
        video.play().catch((error) => {
          // Cerrar la clase o cambiar de tema puede interrumpir una reproducción pendiente.
          if (error?.name === "AbortError" || !video.isConnected || !video.parentElement?.open || !video.getClientRects().length) return;
          toast(error?.name === "NotAllowedError"
            ? "Pulsa reproducir en el video para continuar."
            : "No se pudo reproducir la clase. Comprueba la descarga o la conexión.");
        });
        video.scrollIntoView({ block: "nearest" });
      }
      video.addEventListener("play", () => { detenerAudio(); video.playbackRate = leerVideoRate(); });
      video.addEventListener("pause", guardar);
      video.addEventListener("ended", guardar);
      video.addEventListener("timeupdate", () => {
        if (Math.abs(video.currentTime - guardado) > 10 && video.duration - video.currentTime > 5) guardar();
      });
      video.parentElement.addEventListener("toggle", () => { if (!video.parentElement.open) video.pause(); });
      $("video-seguir")?.addEventListener("click", (event) => { comenzar(guardado); event.currentTarget.hidden = true; });
      $("video-rate")?.addEventListener("change", (event) => setVideoRate(event.target.value));
      $("video-capitulo")?.addEventListener("change", (event) => {
        if (event.target.value !== "") comenzar(Number(event.target.value));
        event.target.value = "";
      });
      video.parentElement.querySelectorAll("[data-cap-t]").forEach((btn) => {
        btn.addEventListener("click", () => comenzar(Number(btn.dataset.capT)));
      });
    }""",
    )

    # 5) Exponer leerVideoRate y setVideoRate en raPruebasAmbito
    s = rep(
        s,
        """          get "leerSesion"() { return leerSesion; },""",
        """          get "leerSesion"() { return leerSesion; },
          get "leerVideoRate"() { return leerVideoRate; },""",
    )
    s = rep(
        s,
        """          get "setProg"() { return setProg; },""",
        """          get "setProg"() { return setProg; },
          get "setVideoRate"() { return setVideoRate; },""",
    )

    s = rep(
        s,
        """        const [bloques, ...lotes] = await Promise.all([id, ...catalogo[id]].map((key) => getJSON("./galeria/" + key + ".json")));
        if (S.mod.id !== id) return;
        atlas.bloques = bloques;""",
        """        const bloques = await getJSON("./galeria/" + id + ".json");
        if (S.mod.id !== id) return;
        const claves = [...new Set([...(catalogo[id] || []), ...bloques.map((b) => b.lote).filter(Boolean)])];
        const lotes = await Promise.all(claves.map((key) => getJSON("./galeria/" + key + ".json")));
        if (S.mod.id !== id) return;
        atlas.bloques = bloques;""",
    )
    f.write_text(s, encoding='utf-8')


def patch_css():
    f = study / 'lectura.css'
    s = f.read_text(encoding='utf-8')
    addon = """

/* v1.20: chips rápidos de Biblioteca, controles didácticos de videoclase y jerarquía editorial */
.library-chips { display:flex; align-items:center; gap:8px; overflow-x:auto; padding:4px 0 10px; scrollbar-width:none; -webkit-overflow-scrolling:touch; max-width:100%; }
.library-chips::-webkit-scrollbar { display:none; }
.chip-rapida { flex:none; min-height:44px; padding:0 14px; border-radius:999px; border:1px solid var(--line-2); background:var(--card); color:var(--text-2); font:inherit; font-size:.92rem; font-weight:620; white-space:nowrap; transition:background .15s,border-color .15s,color .15s; }
.chip-rapida:hover { border-color:var(--borde-lectura); color:var(--text); }
.chip-rapida.on { background:var(--papel-lectura); border-color:var(--borde-lectura); color:var(--tinta-lectura); font-weight:720; }
.video-controls { display:flex; flex-wrap:wrap; align-items:center; gap:8px; margin-top:10px; }
.video-controls .reader-select { margin-top:0; flex:1 1 180px; }
.video-controls .study-audio-rate { min-height:48px; }
.video-chapters { display:flex; gap:7px; overflow-x:auto; padding:9px 0 3px; scrollbar-width:none; -webkit-overflow-scrolling:touch; max-width:100%; }
.video-chapters::-webkit-scrollbar { display:none; }
.video-cap-chip { flex:none; min-height:44px; padding:6px 12px; border-radius:12px; border:1px solid var(--line-2); background:var(--card); color:var(--text); font:inherit; font-size:.88rem; font-weight:600; white-space:nowrap; }
.video-cap-chip span { color:var(--tinta-lectura); font-weight:750; font-variant-numeric:tabular-nums; margin-right:4px; }
.video-cap-chip:hover { background:var(--papel-lectura); border-color:var(--borde-lectura); }
#tema-body .tabla-wrap { border:1px solid var(--line-2); border-radius:14px; background:var(--card); padding:2px 0; }
#tema-body .tabla-rapida th { background:var(--papel-lectura); color:var(--tinta-lectura); padding:10px 12px; font-size:.82rem; }
#tema-body .tabla-rapida td { padding:10px 12px; }
#tema-body .tabla-rapida tbody tr:nth-child(even) { background:var(--tint-1); }
#tema-body .alert.danger, #tema-body .alert.info { border-width:1px 1px 1px 4px; border-radius:14px; padding:14px 16px; margin-top:18px; }
#tema-body .alert.danger ul, #tema-body .alert.info ul { margin:6px 0 0; padding-left:1.25em; }
@media(max-width:430px) {
  #tab-tema #tema-title { font-size:clamp(1.55rem,6.4vw,2.1rem); margin:4px 0 10px; }
  #tab-tema .atlas-lesson .lead-question { font-size:1.14em; margin:12px 0 6px; }
  #tema-body .sum-sec h4 { font-size:1.3em; }
}
"""
    assert '/* v1.20:' not in s
    f.write_text(s.rstrip() + addon, encoding='utf-8')


def patch_selftest():
    f = study / 'selftest.js'
    s = f.read_text(encoding='utf-8')
    s = rep(
        s,
        'await t("65. v1.8 Autodiagnóstico en archivo aparte: selftest.js se carga solo al pulsar «Ejecutar pruebas» y las pruebas ya no viven en index.html", () =>\n          !!window.RA_SELFTEST && typeof window.RA_SELFTEST["study"] === "function" &&\n          !Array.from(document.scripts).some((s) => !s.src && s.textContent.indexOf(\'await t("01. Configuración: prefijo ra_v1_study_\') >= 0));',
        'await t("65. v1.8 Autodiagnóstico en archivo aparte: selftest.js se carga solo al pulsar «Ejecutar pruebas» y las pruebas ya no viven en index.html", () =>\n          !!window.RA_SELFTEST && typeof window.RA_SELFTEST["study"] === "function" &&\n          !Array.from(document.scripts).some((s) => !s.src && s.textContent.indexOf(\'await t("01. Configuración: prefijo ra_v1_study_\') >= 0));\n        await t("66. v1.20 Chips rápidos en Biblioteca y persistencia de velocidad ra_v1_study_video_rate", () => {\n          const prev = leerVideoRate();\n          try {\n            setVideoRate(1.5);\n            const bar = $("chips-rapidos");\n            return !!bar && bar.querySelectorAll("[data-chip-filtro]").length >= 4 && leerVideoRate() === 1.5 && Number(lsGet(KS("video_rate"), 0)) === 1.5;\n          } finally { setVideoRate(prev); }\n        });',
    )
    f.write_text(s, encoding='utf-8')


def optimize_yesos_png():
    lib = pathlib.Path(os.environ['TEMP']) / 'ra-pdf_tools' / 'voces' / 'lib'
    if str(lib) not in sys.path:
        sys.path.insert(0, str(lib))
    from PIL import Image
    png = study / 'galeria' / 'ao-yesos-material.png'
    before = png.stat().st_size
    if before > 160_000:
        im = Image.open(png).convert('RGB').resize((840, 536), Image.Resampling.LANCZOS)
        for colors in (128, 64, 48, 32):
            q = im.quantize(colors=colors, method=Image.Quantize.MEDIANCUT)
            q.save(png, format='PNG', optimize=True)
            if png.stat().st_size <= 160_000:
                break
    after = png.stat().st_size
    print(f'ao-yesos-material.png: {before} -> {after} bytes')


def patch_sw():
    f = study / 'sw.js'
    s = f.read_text(encoding='utf-8')
    s = rep(s, 'const CACHE_NAME = "study-v1.19";', 'const CACHE_NAME = "study-v1.20";')
    f.write_text(s, encoding='utf-8')
    subprocess.run(['node', str(study / 'scripts' / 'actualizar-galeria.mjs')], check=True, cwd=root)


if __name__ == '__main__':
    patch_index()
    patch_css()
    patch_selftest()
    optimize_yesos_png()
    patch_sw()
    print('patch_study_v1.20 aplicado correctamente.')
