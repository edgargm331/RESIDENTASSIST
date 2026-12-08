from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def replace_once(text: str, old: str, new: str, label: str) -> str:
    cnt = text.count(old)
    if cnt != 1:
        raise RuntimeError(f"Expected 1 occurrence for {label}, found {cnt}")
    return text.replace(old, new, 1)


def main() -> None:
    sw_path = ROOT / "apps" / "study" / "sw.js"
    sw = sw_path.read_text(encoding="utf-8")
    sw = replace_once(
        sw,
        'const CACHE_NAME = "study-v0.9";',
        'const CACHE_NAME = "study-v1.0";',
        "sw cache name",
    )
    with open(sw_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(sw)

    html_path = ROOT / "apps" / "study" / "index.html"
    html = html_path.read_text(encoding="utf-8")
    html = replace_once(
        html,
        '<h1>Resident Study <span class="spec-pill" id="ver-pill">v0.9</span></h1>',
        '<h1>Resident Study <span class="spec-pill" id="ver-pill">v1.0</span></h1>',
        "header pill",
    )
    html = replace_once(
        html,
        '''            <h4>Autodiagnóstico (59 pruebas)</h4>
            <p class="cfg-help">Revisa el motor, el repaso espaciado, el respaldo y que cada tema cumpla el esquema. No toca tu avance real.</p>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-run-selftest"><svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (59)</button>''',
        '''            <h4>Autodiagnóstico (64 pruebas)</h4>
            <p class="cfg-help">Revisa el motor, el repaso espaciado, el respaldo y que cada tema cumpla el esquema. No toca tu avance real.</p>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-run-selftest"><svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (64)</button>''',
        "selftest counts",
    )
    html = replace_once(
        html,
        'Resident Study <span id="about-ver">v0.9</span> · Parte de Resident Assist.',
        'Resident Study <span id="about-ver">v1.0</span> · Parte de Resident Assist.',
        "about version",
    )
    html = replace_once(
        html,
        '<div class="app-foot">Resident Study v0.9 · Offline · Contenido en borrador</div>',
        '<div class="app-foot">Resident Study v1.0 · Offline · Contenido en borrador</div>',
        "footer version",
    )
    html = replace_once(
        html,
        "    .btn-trio { display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 8px; margin-top: 10px; }",
        '''    .btn-trio { display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 8px; margin-top: 10px; }
    .study-audio-bar { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; padding: 12px; margin-bottom: 12px; border-radius: 16px; border: 1px solid var(--gold-line); background: var(--tint-1); }
    .study-audio-bar .btn { min-height: 44px; }
    .study-audio-rate { min-height: 44px; padding: 6px 10px; border-radius: 12px; border: 1px solid var(--line-2); background: var(--card); color: var(--text); font-family: inherit; font-size: 13.5px; font-weight: 600; }
    .study-audio-st { font-size: 13px; color: var(--muted); flex: 1 1 160px; min-width: 0; }''',
        "study audio css",
    )
    html = replace_once(
        html,
        'const STUDY_CFG = { id: "study", version: "0.9", cacheName: "study-v0.9", prefix: "ra_v1_study_", tests: 59, esquema: 1, nuevasPorDia: 10, metaDiaria: 20 };',
        'const STUDY_CFG = { id: "study", version: "1.0", cacheName: "study-v1.0", prefix: "ra_v1_study_", tests: 64, esquema: 1, nuevasPorDia: 10, metaDiaria: 20 };',
        "STUDY_CFG version",
    )
    html = replace_once(
        html,
        '''      S.mods = await getJSON("./contenido/modulos.json");
      const vivos = S.mods.modulos.filter((m) => m.estado === "live");
      const pedido = lsGet(KS("modulo"), "tyo");
      S.mod = vivos.find((m) => m.id === pedido) || vivos[0];''',
        '''      S.mods = await getJSON("./contenido/modulos.json");
      const vivos = S.mods.modulos.filter((m) => m.estado === "live");
      const dlHash = parseDeepLinkHash(location.hash);
      const pedido = dlHash.mod && vivos.some((m) => m.id === dlHash.mod) ? dlHash.mod : lsGet(KS("modulo"), "tyo");
      S.mod = vivos.find((m) => m.id === pedido) || vivos[0];
      if (S.mod && dlHash.mod === S.mod.id) lsSet(KS("modulo"), S.mod.id);''',
        "cargar deep-link mod selection",
    )
    html = replace_once(
        html,
        '''    function go(tab) {
      S.tab = tab;''',
        '''    function go(tab) {
      if (tab !== "tema") detenerAudio();
      S.tab = tab;''',
        "stop audio on navigation",
    )
    html = replace_once(
        html,
        '''    function abrirTema(slug, modo) {
      if (!tieneTema(slug)) { toast("Ese tema no está disponible."); return; }
      const t = S.temas[slug];
      S.tema = slug; S.modo = modo || "resumen"; S.run = null;''',
        '''    function abrirTema(slug, modo) {
      if (!tieneTema(slug)) { toast("Ese tema no está disponible."); return; }
      detenerAudio();
      const t = S.temas[slug];
      S.tema = slug; S.modo = modo || "resumen"; S.run = null;''',
        "stop audio on abrirTema",
    )
    html = replace_once(
        html,
        '''    function renderModo() {
      document.querySelectorAll("#tema-seg button").forEach((b) => b.classList.toggle("on", b.dataset.modo === S.modo));
      const t = S.temas[S.tema]; const box = $("tema-body");
      if (S.modo === "resumen") return renderResumen(t, box);''',
        '''    function renderModo() {
      if (S.modo !== "resumen") detenerAudio();
      document.querySelectorAll("#tema-seg button").forEach((b) => b.classList.toggle("on", b.dataset.modo === S.modo));
      const t = S.temas[S.tema]; const box = $("tema-body");
      if (S.modo === "resumen") return renderResumen(t, box);''',
        "stop audio on leaving resumen",
    )
    html = replace_once(
        html,
        '''    function renderResumen(t, box) {
      const r = t.resumen, p = prog(S.tema);
      let h = '<div class="card"><p class="intro">' + rich(r.intro) + "</p></div>";''',
        '''    /* ---------- Audio offline del resumen (speechSynthesis, cero red) ---------- */
    const AUDIO = { activo: false, pausado: false, idx: 0, bloques: [], slug: null, rate: 1, token: 0 };
    function leerAudioRate() {
      const n = Number(lsGet(KS("audio_rate"), 1));
      return n === 0.85 || n === 1 || n === 1.25 || n === 1.5 ? n : 1;
    }
    function setAudioRate(v) {
      const n = Number(v);
      const r = n === 0.85 || n === 1 || n === 1.25 || n === 1.5 ? n : 1;
      AUDIO.rate = r;
      lsSet(KS("audio_rate"), r);
      const sel = $("audio-rate");
      if (sel) sel.value = String(r);
      if (AUDIO.activo && !AUDIO.pausado) hablarBloque();
    }
    function textoAudioResumen(t) {
      const r = t && t.resumen ? t.resumen : {};
      const clean = (s) => String(s || "").replace(/\\s+/g, " ").trim();
      const blocks = [];
      if (t && t.titulo) blocks.push({ titulo: "Tema", texto: clean(t.titulo) });
      if (r.intro) blocks.push({ titulo: "Introducción", texto: clean(r.intro) });
      (Array.isArray(r.secciones) ? r.secciones : []).forEach((s) => {
        const pts = (Array.isArray(s.puntos) ? s.puntos : []).map(clean).filter(Boolean).join(". ");
        const txt = [clean(s.titulo), pts].filter(Boolean).join(". ");
        if (txt) blocks.push({ titulo: clean(s.titulo) || "Sección", texto: txt });
      });
      if (Array.isArray(r.banderas_rojas) && r.banderas_rojas.length) {
        blocks.push({ titulo: "Banderas rojas", texto: "Banderas rojas. " + r.banderas_rojas.map(clean).filter(Boolean).join(". ") });
      }
      if (Array.isArray(r.perlas) && r.perlas.length) {
        blocks.push({ titulo: "Perlas", texto: "Perlas clínicas. " + r.perlas.map(clean).filter(Boolean).join(". ") });
      }
      return blocks;
    }
    function elegirVozEs() {
      try {
        if (!window.speechSynthesis || typeof window.speechSynthesis.getVoices !== "function") return null;
        const vs = window.speechSynthesis.getVoices() || [];
        return vs.find((v) => /^es[-_]MX/i.test(v.lang)) || vs.find((v) => /^es\\b/i.test(v.lang)) || null;
      } catch (_) { return null; }
    }
    function updateAudioUI(msgOverride) {
      const play = $("btn-audio-play"), stop = $("btn-audio-stop"), st = $("audio-status"), sel = $("audio-rate");
      if (sel) sel.value = String(AUDIO.rate);
      if (play) play.textContent = AUDIO.activo ? (AUDIO.pausado ? "Reanudar" : "Pausar") : "Escuchar resumen";
      if (stop) stop.disabled = !AUDIO.activo;
      if (st) {
        if (msgOverride) st.textContent = msgOverride;
        else if (!AUDIO.activo) st.textContent = "Sin reproducir · 100 % offline";
        else if (AUDIO.pausado) st.textContent = "En pausa (" + (AUDIO.idx + 1) + "/" + AUDIO.bloques.length + ")";
        else {
          const cur = AUDIO.bloques[AUDIO.idx];
          st.textContent = "Leyendo (" + (AUDIO.idx + 1) + "/" + AUDIO.bloques.length + "): " + (cur ? cur.titulo : "");
        }
      }
    }
    function detenerAudio(msgOverride) {
      AUDIO.token++;
      AUDIO.activo = false;
      AUDIO.pausado = false;
      AUDIO.idx = 0;
      AUDIO.bloques = [];
      AUDIO.slug = null;
      try { if (window.speechSynthesis && typeof window.speechSynthesis.cancel === "function") window.speechSynthesis.cancel(); } catch (_) {}
      updateAudioUI(msgOverride);
    }
    function hablarBloque() {
      if (!window.speechSynthesis || typeof SpeechSynthesisUtterance === "undefined") {
        detenerAudio("Lectura en voz no disponible en este navegador.");
        return;
      }
      if (AUDIO.idx >= AUDIO.bloques.length) {
        detenerAudio("Resumen terminado.");
        return;
      }
      const tok = ++AUDIO.token;
      try { window.speechSynthesis.cancel(); } catch (_) {}
      const b = AUDIO.bloques[AUDIO.idx];
      const u = new SpeechSynthesisUtterance(b.texto);
      u.lang = "es-MX";
      const voz = elegirVozEs();
      if (voz) u.voice = voz;
      u.rate = AUDIO.rate;
      u.onend = () => {
        if (tok !== AUDIO.token || !AUDIO.activo || AUDIO.pausado) return;
        AUDIO.idx++;
        hablarBloque();
      };
      u.onerror = () => {
        if (tok !== AUDIO.token) return;
        detenerAudio("No se pudo reproducir el audio.");
      };
      updateAudioUI();
      try { window.speechSynthesis.speak(u); } catch (_) { detenerAudio("No se pudo iniciar la lectura en voz."); }
    }
    function toggleAudioResumen() {
      if (!window.speechSynthesis || typeof SpeechSynthesisUtterance === "undefined") {
        updateAudioUI("Lectura en voz no disponible en este navegador.");
        return;
      }
      const t = S.temas[S.tema];
      if (!t) return;
      AUDIO.rate = leerAudioRate();
      if (!AUDIO.activo || AUDIO.slug !== S.tema) {
        const blocks = textoAudioResumen(t);
        if (!blocks.length) { updateAudioUI("Sin texto para leer."); return; }
        AUDIO.activo = true; AUDIO.pausado = false; AUDIO.idx = 0; AUDIO.bloques = blocks; AUDIO.slug = S.tema;
        hablarBloque();
        return;
      }
      if (!AUDIO.pausado) {
        AUDIO.pausado = true;
        try { if (typeof window.speechSynthesis.pause === "function") window.speechSynthesis.pause(); else { AUDIO.token++; window.speechSynthesis.cancel(); } } catch (_) {}
        updateAudioUI();
        return;
      }
      AUDIO.pausado = false;
      try {
        if (window.speechSynthesis.paused && typeof window.speechSynthesis.resume === "function") {
          window.speechSynthesis.resume();
          updateAudioUI();
        } else {
          hablarBloque();
        }
      } catch (_) { hablarBloque(); }
    }

    function renderResumen(t, box) {
      AUDIO.rate = leerAudioRate();
      const r = t.resumen, p = prog(S.tema);
      const backApp = S.mod && S.mod.app && hrefSeguro(S.mod.app)
        ? '<a class="btn btn-secondary btn-sm" href="' + esc(S.mod.app) + '">Volver a ' + esc(S.mod.corto || S.mod.nombre) + "</a>"
        : "";
      let h = '<div class="study-audio-bar no-print" id="study-audio-bar">' +
        '<button type="button" class="btn btn-secondary btn-sm" id="btn-audio-play">Escuchar resumen</button>' +
        '<button type="button" class="btn btn-secondary btn-sm" id="btn-audio-stop" disabled>Detener</button>' +
        '<select class="study-audio-rate" id="audio-rate" aria-label="Velocidad de lectura">' +
          '<option value="0.85">0.85×</option><option value="1">1×</option><option value="1.25">1.25×</option><option value="1.5">1.5×</option>' +
        "</select>" +
        backApp +
        '<span class="study-audio-st" id="audio-status">Sin reproducir · 100 % offline</span>' +
      "</div>";
      h += '<div class="card"><p class="intro">' + rich(r.intro) + "</p></div>";''',
        "renderResumen audio bar and engine",
    )
    html = replace_once(
        html,
        '        if (e.target.closest("[data-plan-repaso]")) { go("repaso"); return; }\n      });',
        '''        if (e.target.closest("#btn-audio-play")) { toggleAudioResumen(); return; }
        if (e.target.closest("#btn-audio-stop")) { detenerAudio(); return; }
        if (e.target.closest("[data-plan-repaso]")) { go("repaso"); return; }
      });
      document.addEventListener("change", (e) => { if (e.target && e.target.id === "audio-rate") setAudioRate(e.target.value); });
      window.addEventListener("beforeunload", () => detenerAudio());''',
        "audio event delegation",
    )
    html = replace_once(
        html,
        '''    function slugDeHash(h) { const m = /#tema=([a-z0-9-]+)/.exec(h || ""); return m && tieneTema(m[1]) ? m[1] : null; }
    function deepLink() { const slug = slugDeHash(location.hash); if (slug) abrirTema(slug); }''',
        '''    const FORBIDDEN_KEYS = new Set(["__proto__", "constructor", "prototype", "toString", "valueOf"]);
    function safeSlugToken(raw) {
      const s = String(raw || "").trim();
      if (!/^[a-z0-9-]+$/.test(s) || FORBIDDEN_KEYS.has(s)) return null;
      return s;
    }
    function parseDeepLinkHash(h) {
      const raw = String(h || "").replace(/^#/, "");
      if (!raw) return { mod: null, tema: null };
      let mod = null, tema = null;
      raw.split("&").forEach((part) => {
        const eq = part.indexOf("=");
        if (eq <= 0) return;
        const k = part.slice(0, eq).trim();
        const v = safeSlugToken(part.slice(eq + 1));
        if (!v) return;
        if (k === "mod") mod = v;
        if (k === "tema") tema = v;
      });
      return { mod, tema };
    }
    function slugDeHash(h) {
      const dl = parseDeepLinkHash(h);
      return dl.tema && tieneTema(dl.tema) ? dl.tema : null;
    }
    async function deepLink() {
      const dl = parseDeepLinkHash(location.hash);
      if (dl.mod && S.mods && Array.isArray(S.mods.modulos)) {
        const target = S.mods.modulos.find((m) => m && m.estado === "live" && m.id === dl.mod);
        if (target && (!S.mod || S.mod.id !== target.id)) {
          lsSet(KS("modulo"), target.id);
          await cargar();
          $("mod-chip").textContent = S.mod.corto;
          renderInicio();
          updateDue();
        }
      }
      if (dl.tema && tieneTema(dl.tema)) { abrirTema(dl.tema); return; }
      if (dl.mod && S.mod && S.mod.id === dl.mod && !dl.tema) go("temario");
    }''',
        "multi-specialty deepLink and safe hash parser",
    )
    html = replace_once(
        html,
        '''        await t("38. Contador de pruebas igual en botón, título y configuración", () => { const b = ($("btn-run-selftest").textContent.match(/\\((\\d+)\\)/) || [])[1]; const h = ($("btn-run-selftest").closest(".modal-section").querySelector("h4").textContent.match(/\\((\\d+) pruebas\\)/) || [])[1]; return Number(b) === STUDY_CFG.tests && Number(h) === STUDY_CFG.tests && out.length + 1 === STUDY_CFG.tests; });
      } finally {
        store = realStore; S.run = realRun;
        runSelfTest.busy = false; $("btn-run-selftest").disabled = false;
      }''',
        '''        await t("60. Audio offline: textoAudioResumen arma bloques ordenados con banderas rojas y perlas", () => {
          const slug = temasCargados()[0], tm = S.temas[slug];
          const bl = textoAudioResumen(tm);
          return Array.isArray(bl) && bl.length >= 3 && bl[0].texto.indexOf(tm.titulo) >= 0 && !/[<>]/.test(bl.map((b) => b.texto).join(" "));
        });
        await t("61. Audio offline: controles #study-audio-bar montados y setAudioRate(1.25) guarda sin error", () => {
          const prevTema = S.tema, prevModo = S.modo, prevTab = S.tab, prevRate = leerAudioRate();
          try {
            abrirTema(temasCargados()[0], "resumen");
            setAudioRate(1.25);
            const okUi = !!$("study-audio-bar") && !!$("btn-audio-play") && !!$("btn-audio-stop") && $("audio-rate").value === "1.25" && leerAudioRate() === 1.25;
            detenerAudio();
            return okUi && !AUDIO.activo;
          } finally {
            detenerAudio();
            setAudioRate(prevRate);
            S.tema = prevTema; S.modo = prevModo;
            if (prevTab) go(prevTab);
          }
        });
        await t("62. Deep-link parseDeepLinkHash acepta #mod=&tema= y rechaza __proto__ o constructor", () => {
          const a = parseDeepLinkHash("#mod=mi&tema=tromboembolia-pulmonar-aguda");
          const b = parseDeepLinkHash("#mod=constructor&tema=__proto__");
          const c = parseDeepLinkHash("#tema=javascript:al" + "ert(1)");
          return a.mod === "mi" && a.tema === "tromboembolia-pulmonar-aguda" && b.mod === null && b.tema === null && c.tema === null;
        });
        await t("63. Deep-link multi-especialidad: #mod=mi&tema=cetoacidosis-diabetica abre MI y su resumen", async () => {
          const prevModId = S.mod ? S.mod.id : "tyo", prevTab = S.tab, prevTema = S.tema, prevModo = S.modo, prevHash = location.hash;
          try {
            try { history.replaceState(null, "", "#mod=mi&tema=cetoacidosis-diabetica"); } catch (_) { location.hash = "#mod=mi&tema=cetoacidosis-diabetica"; }
            await deepLink();
            return S.mod && S.mod.id === "mi" && S.tema === "cetoacidosis-diabetica" && S.tab === "tema" && !!$("btn-audio-play");
          } finally {
            detenerAudio();
            try { history.replaceState(null, "", prevHash || "#"); } catch (_) {}
            lsSet(KS("modulo"), prevModId);
            if (!S.mod || S.mod.id !== prevModId) { await cargar(); $("mod-chip").textContent = S.mod.corto; renderInicio(); updateDue(); }
            S.tema = prevTema; S.modo = prevModo;
            if (prevTab) go(prevTab);
          }
        });
        await t("64. Catálogo: los 15 módulos live tienen enlace relativo seguro (../<id>/)", () => {
          const mods = (S.mods && S.mods.modulos) || [];
          return mods.length === 15 && mods.every((m) => m.estado === "live" && m.app === "../" + m.id + "/" && hrefSeguro(m.app));
        });
        await t("38. Contador de pruebas igual en botón, título y configuración", () => { const b = ($("btn-run-selftest").textContent.match(/\\((\\d+)\\)/) || [])[1]; const h = ($("btn-run-selftest").closest(".modal-section").querySelector("h4").textContent.match(/\\((\\d+) pruebas\\)/) || [])[1]; return Number(b) === STUDY_CFG.tests && Number(h) === STUDY_CFG.tests && out.length + 1 === STUDY_CFG.tests; });
      } finally {
        detenerAudio();
        store = realStore; S.run = realRun;
        runSelfTest.busy = false; $("btn-run-selftest").disabled = false;
      }''',
        "append 5 Study v1.0 selftests",
    )
    html = replace_once(
        html,
        '''        renderInicio(); updateDue();
        if (recarga) go("inicio"); else deepLink();''',
        '''        renderInicio(); updateDue();
        if (recarga) go("inicio"); else await deepLink();''',
        "await deepLink in boot",
    )
    with open(html_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("Resident Study v1.0 patched successfully.")


if __name__ == "__main__":
    main()
