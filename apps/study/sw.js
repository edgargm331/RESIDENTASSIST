/* Resident Study · Service Worker
   Precaché atómico del motor y de todo el contenido publicado (funciona sin internet desde la primera visita).
   Su limpieza solo borra cachés de su propio prefijo ("study-"): el origen se comparte con el Hub y las demás apps. */
const CACHE_NAME = "study-v0.2";
const CORE_ASSETS = [
  "./",
  "./index.html",
  "./manifest.json",
  "./icon.svg",
  "../../core/ra-core-1.1.js",
  "../../core/ra-ds-1.0.css",
  "../../fonts/crimson-pro.woff2",
  "../../fonts/commissioner.woff2",
  "./contenido/modulos.json",
  "./contenido/tyo/temario.json",
  "./contenido/tyo/fractura-cadera.json",
  "./contenido/tyo/fractura-radio-distal.json",
  "./contenido/tyo/fracturas-expuestas.json",
  "./contenido/tyo/sindrome-compartimental.json",
  "./contenido/tyo/politrauma-control-danos.json",
  "./contenido/tyo/luxacion-glenohumeral.json",
  "./contenido/tyo/fracturas-pelvis.json",
  "./contenido/tyo/fractura-diafisaria-femur.json",
  "./contenido/tyo/fractura-meseta-tibial.json",
  "./contenido/tyo/fractura-tobillo.json",
  "./contenido/tyo/lesion-lca.json",
  "./contenido/tyo/lumbalgia-hernia-discal.json",
  "./contenido/tyo/trauma-raquimedular-cervical.json",
  "./contenido/tyo/osteoartrosis-rodilla.json",
  "./contenido/tyo/artritis-septica-osteomielitis.json",
  "./contenido/tyo/displasia-cadera.json",
  "./contenido/tyo/tumor-oseo.json",
  "./contenido/tyo/fractura-supracondilea.json",
  "./contenido/tyo/epifisiolisis-femoral.json",
  "./contenido/tyo/pie-equino-varo.json",
  "./contenido/mi/temario.json",
  "./contenido/mi/cetoacidosis-diabetica.json",
  "./contenido/mi/sindrome-coronario-agudo.json",
  "./contenido/mi/sepsis-choque-septico.json",
  "./contenido/mi/lesion-renal-aguda.json",
  "./contenido/cx/temario.json",
  "./contenido/cx/apendicitis-aguda.json",
  "./contenido/cx/colecistitis-aguda-litiasica.json",
  "./contenido/cx/oclusion-intestinal.json",
  "./contenido/cx/pancreatitis-aguda.json",
  "./contenido/gyo/temario.json",
  "./contenido/gyo/preeclampsia-eclampsia.json",
  "./contenido/gyo/hemorragia-obstetrica-posparto.json",
  "./contenido/gyo/embarazo-ectopico.json",
  "./contenido/gyo/trabajo-parto-normal-partograma.json",
  "./contenido/pedi/temario.json",
  "./contenido/pedi/deshidratacion-plan-abc.json",
  "./contenido/pedi/bronquiolitis-aguda.json",
  "./contenido/pedi/crisis-convulsiva-febril-estatus.json",
  "./contenido/pedi/fiebre-sin-foco-lactante.json",
  "./contenido/urg/temario.json",
  "./contenido/urg/manejo-via-aerea-urgencias.json",
  "./contenido/urg/choque-hemorragico-atls.json",
  "./contenido/urg/evento-vascular-cerebral-isquemico.json",
  "./contenido/urg/anafilaxia-urgencias.json",
  "./contenido/anest/temario.json",
  "./contenido/anest/valoracion-preanestesica-asa-ayuno.json",
  "./contenido/anest/via-aerea-dificil-anestesia.json",
  "./contenido/anest/bloqueo-neuroaxial-espinal-epidural.json",
  "./contenido/anest/toxicidad-anestesicos-locales-last.json",
  "./contenido/mg/temario.json",
  "./contenido/mg/hipertension-arterial-primer-contacto.json",
  "./contenido/mg/diabetes-mellitus-tipo-2-control.json",
  "./contenido/mg/infeccion-vias-urinarias-adulto.json",
  "./contenido/mg/neumonia-adquirida-comunidad.json"
];

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE_NAME).then((c) => c.addAll(CORE_ASSETS)).catch(async (err) => {
    await caches.delete(CACHE_NAME);
    throw err;
  }));
});

self.addEventListener("activate", (e) => {
  e.waitUntil(
    caches.keys()
      .then((ks) => Promise.all(ks.filter((k) => k.startsWith("study-") && k !== CACHE_NAME).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("message", (e) => {
  if (e.data === "SKIP_WAITING") self.skipWaiting();
});

self.addEventListener("fetch", (e) => {
  if (e.request.method !== "GET") return;
  const url = new URL(e.request.url);
  if (url.origin !== location.origin) return;
  e.respondWith(
    caches.open(CACHE_NAME).then(async (cache) => {
      const hit = await cache.match(e.request, { ignoreSearch: true });
      if (hit) return hit;
      try {
        const res = await fetch(e.request);
        if (res && res.ok && !res.redirected && url.pathname.indexOf("/apps/study/") !== -1) cache.put(e.request, res.clone());
        return res;
      } catch (err) {
        if (e.request.mode === "navigate") {
          const shell = await cache.match("./index.html");
          if (shell) return shell;
        }
        throw err;
      }
    })
  );
});
