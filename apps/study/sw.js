/* Resident Study · Service Worker
   Precaché atómico del motor y de todo el contenido publicado (funciona sin internet desde la primera visita).
   Su limpieza solo borra cachés de su propio prefijo ("study-"): el origen se comparte con el Hub y las demás apps. */
const CACHE_NAME = "study-v1.14";
const CORE_ASSETS = [
  "./",
  "./index.html",
  "./selftest.js",
  "./lectura.css",
  "./manifest.json",
  "./icon.svg",
  "../../core/ra-core-1.1.js",
  "../../core/ra-ritmo-1.0.js",
  "../../core/ra-rag-search-1.0.js",
  "../../core/ra-ds-1.0.css",
  "../../fonts/crimson-pro.woff2",
  "../../fonts/commissioner.woff2",
  "../../herramientas/rag/corpus-study-approved-v1.json",
  "./galeria/anest.json",
  "./galeria/ao-fijacion-externa.mp4",
  "./galeria/ao-fijacion-externa.svg",
  "./galeria/ao-fijacion-externa.vtt",
  "./galeria/ao-implantes.mp4",
  "./galeria/ao-implantes.svg",
  "./galeria/ao-implantes.vtt",
  "./galeria/ao-principios.mp4",
  "./galeria/ao-principios.svg",
  "./galeria/ao-principios.vtt",
  "./galeria/ao-traccion.mp4",
  "./galeria/ao-traccion.svg",
  "./galeria/ao-traccion.vtt",
  "./galeria/ao-yesos-algoritmo.svg",
  "./galeria/ao-yesos-brazo.svg",
  "./galeria/ao-yesos-capas.svg",
  "./galeria/ao-yesos-circular.svg",
  "./galeria/ao-yesos-control.svg",
  "./galeria/ao-yesos-cubital.svg",
  "./galeria/ao-yesos-espica.svg",
  "./galeria/ao-yesos-estribo.svg",
  "./galeria/ao-yesos-ferulas.mp4",
  "./galeria/ao-yesos-ferulas.svg",
  "./galeria/ao-yesos-ferulas.vtt",
  "./galeria/ao-yesos-material.png",
  "./galeria/ao-yesos-pinza.svg",
  "./galeria/ao-yesos-tobillo.svg",
  "./galeria/ao-yesos-volar.svg",
  "./galeria/bases-biomecanica.mp4",
  "./galeria/bases-biomecanica.svg",
  "./galeria/bases-biomecanica.vtt",
  "./galeria/bases-consolidacion.mp4",
  "./galeria/bases-consolidacion.svg",
  "./galeria/bases-consolidacion.vtt",
  "./galeria/bases-miembro-inferior.mp4",
  "./galeria/bases-miembro-inferior.svg",
  "./galeria/bases-miembro-inferior.vtt",
  "./galeria/bases-miembro-superior.mp4",
  "./galeria/bases-miembro-superior.svg",
  "./galeria/bases-miembro-superior.vtt",
  "./galeria/bases-tejidos.mp4",
  "./galeria/bases-tejidos.svg",
  "./galeria/bases-tejidos.vtt",
  "./galeria/cx.json",
  "./galeria/evaluacion-exploracion-regional.mp4",
  "./galeria/evaluacion-exploracion-regional.svg",
  "./galeria/evaluacion-exploracion-regional.vtt",
  "./galeria/evaluacion-historia-ortopedica.mp4",
  "./galeria/evaluacion-historia-ortopedica.svg",
  "./galeria/evaluacion-historia-ortopedica.vtt",
  "./galeria/evaluacion-imagen-musculoesqueletica.mp4",
  "./galeria/evaluacion-imagen-musculoesqueletica.svg",
  "./galeria/evaluacion-imagen-musculoesqueletica.vtt",
  "./galeria/evaluacion-radiologia-fracturas.mp4",
  "./galeria/evaluacion-radiologia-fracturas.svg",
  "./galeria/evaluacion-radiologia-fracturas.vtt",
  "./galeria/evaluacion-valoracion-preoperatoria.mp4",
  "./galeria/evaluacion-valoracion-preoperatoria.svg",
  "./galeria/evaluacion-valoracion-preoperatoria.vtt",
  "./galeria/geri.json",
  "./galeria/gyo.json",
  "./galeria/mi.json",
  "./galeria/oftalmo.json",
  "./galeria/orl.json",
  "./galeria/pedi.json",
  "./galeria/psiq.json",
  "./galeria/radio.json",
  "./galeria/trauma-compartimental.mp4",
  "./galeria/trauma-compartimental.svg",
  "./galeria/trauma-compartimental.vtt",
  "./galeria/trauma-embolia-vascular.mp4",
  "./galeria/trauma-embolia-vascular.svg",
  "./galeria/trauma-embolia-vascular.vtt",
  "./galeria/trauma-expuestas.mp4",
  "./galeria/trauma-expuestas.svg",
  "./galeria/trauma-expuestas.vtt",
  "./galeria/trauma-luxaciones.mp4",
  "./galeria/trauma-luxaciones.svg",
  "./galeria/trauma-luxaciones.vtt",
  "./galeria/trauma-politrauma.mp4",
  "./galeria/trauma-politrauma.svg",
  "./galeria/trauma-politrauma.vtt",
  "./galeria/tyo-r1-b1.json",
  "./galeria/tyo-r1-b2.json",
  "./galeria/tyo-r1-b3.json",
  "./galeria/tyo-r1-b4.json",
  "./galeria/tyo.json",
  "./galeria/uci.json",
  "./galeria/urg.json",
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
  "./contenido/mi/insuficiencia-cardiaca-aguda.json",
  "./contenido/mi/epoc-exacerbado-asma-grave.json",
  "./contenido/mi/cirrosis-descompensada-encefalopatia.json",
  "./contenido/mi/trastornos-sodio-potasio-guardia.json",
  "./contenido/cx/temario.json",
  "./contenido/cx/apendicitis-aguda.json",
  "./contenido/cx/colecistitis-aguda-litiasica.json",
  "./contenido/cx/oclusion-intestinal.json",
  "./contenido/cx/pancreatitis-aguda.json",
  "./contenido/cx/hernia-inguinal-estrangulada.json",
  "./contenido/cx/hemorragia-digestiva-alta-baja.json",
  "./contenido/cx/trauma-abdominal-cerrado-penetrante.json",
  "./contenido/cx/infeccion-sitio-quirurgico-sepsis-abdominal.json",
  "./contenido/gyo/temario.json",
  "./contenido/gyo/preeclampsia-eclampsia.json",
  "./contenido/gyo/hemorragia-obstetrica-posparto.json",
  "./contenido/gyo/embarazo-ectopico.json",
  "./contenido/gyo/trabajo-parto-normal-partograma.json",
  "./contenido/gyo/amenaza-parto-pretermino-rpm.json",
  "./contenido/gyo/sepsis-puerperal-corioamnionitis.json",
  "./contenido/gyo/hemorragia-uterina-anormal-aguda.json",
  "./contenido/gyo/torsion-ovarica-epi-absceso-tuboovarico.json",
  "./contenido/pedi/temario.json",
  "./contenido/pedi/deshidratacion-plan-abc.json",
  "./contenido/pedi/bronquiolitis-aguda.json",
  "./contenido/pedi/crisis-convulsiva-febril-estatus.json",
  "./contenido/pedi/fiebre-sin-foco-lactante.json",
  "./contenido/pedi/crisis-asmatica-pediatrica.json",
  "./contenido/pedi/cetoacidosis-diabetica-pediatrica.json",
  "./contenido/pedi/choque-septico-pediatrico-pals.json",
  "./contenido/pedi/ictericia-neonatal-hiperbilirrubinemia.json",
  "./contenido/urg/temario.json",
  "./contenido/urg/manejo-via-aerea-urgencias.json",
  "./contenido/urg/choque-hemorragico-atls.json",
  "./contenido/urg/evento-vascular-cerebral-isquemico.json",
  "./contenido/urg/anafilaxia-urgencias.json",
  "./contenido/urg/intoxicaciones-agudas-toxindromes.json",
  "./contenido/urg/bradiarritmias-taquiarritmias-acls.json",
  "./contenido/urg/trauma-toracico-urgencias.json",
  "./contenido/urg/quemaduras-reanimacion-parkland.json",
  "./contenido/anest/temario.json",
  "./contenido/anest/valoracion-preanestesica-asa-ayuno.json",
  "./contenido/anest/via-aerea-dificil-anestesia.json",
  "./contenido/anest/bloqueo-neuroaxial-espinal-epidural.json",
  "./contenido/anest/toxicidad-anestesicos-locales-last.json",
  "./contenido/anest/secuencia-rapida-induccion-anestesia.json",
  "./contenido/anest/hipertermia-maligna-crisis-quirofano.json",
  "./contenido/anest/manejo-liquidos-transfusion-perioperatoria.json",
  "./contenido/anest/analgesia-multimodal-dolor-posoperatorio.json",
  "./contenido/mg/temario.json",
  "./contenido/mg/hipertension-arterial-primer-contacto.json",
  "./contenido/mg/diabetes-mellitus-tipo-2-control.json",
  "./contenido/mg/infeccion-vias-urinarias-adulto.json",
  "./contenido/mg/neumonia-adquirida-comunidad.json",
  "./contenido/mg/dislipidemia-riesgo-cardiovascular-primer-contacto.json",
  "./contenido/mg/lumbalgia-mecanica-banderas-rojas-primer-contacto.json",
  "./contenido/mg/depresion-ansiedad-primer-contacto.json",
  "./contenido/mg/enfermedad-renal-cronica-tamizaje-primer-contacto.json",
  "./contenido/psiq/temario.json",
  "./contenido/psiq/riesgo-suicida-urgencias.json",
  "./contenido/psiq/agitacion-psicomotriz-psicosis.json",
  "./contenido/psiq/delirium-urgencias-psiquiatria.json",
  "./contenido/psiq/sindrome-abstinencia-alcohol.json",
  "./contenido/geri/temario.json",
  "./contenido/geri/valoracion-geriatrica-integral.json",
  "./contenido/geri/fragilidad-sarcopenia-adulto-mayor.json",
  "./contenido/geri/caidas-fractura-prevencion-geriatria.json",
  "./contenido/geri/polifarmacia-criterios-beers-stopp.json",
  "./contenido/uci/temario.json",
  "./contenido/uci/ventilacion-mecanica-protectora-sdra.json",
  "./contenido/uci/vasopresores-inotropicos-choque.json",
  "./contenido/uci/sedoanalgesia-delirium-uci.json",
  "./contenido/uci/trastornos-acido-base-gasometria.json",
  "./contenido/oftalmo/temario.json",
  "./contenido/oftalmo/ojo-rojo-diagnostico-diferencial.json",
  "./contenido/oftalmo/glaucoma-agudo-angulo-cerrado.json",
  "./contenido/oftalmo/trauma-ocular-quemadura-quimica.json",
  "./contenido/oftalmo/perdida-subita-agudeza-visual.json",
  "./contenido/orl/temario.json",
  "./contenido/orl/epistaxis-anterior-posterior.json",
  "./contenido/orl/vertigo-periferico-central-hints.json",
  "./contenido/orl/otitis-media-externa-complicaciones.json",
  "./contenido/orl/absceso-periamigdalino-infecciones-cuello.json",
  "./contenido/derma/temario.json",
  "./contenido/derma/reacciones-adversas-cutaneas-graves-ssj-net.json",
  "./contenido/derma/infecciones-piel-tejidos-blandos-celulitis-fascitis.json",
  "./contenido/derma/urticaria-angioedema-dermatologia.json",
  "./contenido/derma/dermatitis-atopica-contacto-esteroides.json",
  "./contenido/radio/temario.json",
  "./contenido/radio/radiografia-torax-lectura-sistematica.json",
  "./contenido/radio/tomografia-craneo-trauma-evc.json",
  "./contenido/radio/ultrasonido-fast-efast-urgencias.json",
  "./contenido/radio/medios-contraste-seguridad-nefroproteccion.json",
  "./contenido/mi/tromboembolia-pulmonar-aguda.json",
  "./contenido/mi/meningitis-bacteriana-encefalitis.json",
  "./contenido/mi/estado-hiperosmolar-hiperglucemico.json",
  "./contenido/mi/crisis-tiroidea-coma-mixedematoso.json",
  "./contenido/cx/diverticulitis-aguda-complicada.json",
  "./contenido/cx/colangitis-aguda-coledocolitiasis.json",
  "./contenido/cx/isquemia-mesenterica-aguda.json",
  "./contenido/cx/ulcera-peptica-perforada-peritonitis.json",
  "./contenido/gyo/placenta-previa-desprendimiento-placenta.json",
  "./contenido/gyo/diabetes-gestacional-control-obstetrico.json",
  "./contenido/gyo/aborto-espontaneo-enfermedad-trofoblastica.json",
  "./contenido/gyo/distocia-hombros-parto-instrumentado.json",
  "./contenido/pedi/enfermedad-kawasaki-pediatrica.json",
  "./contenido/pedi/meningitis-bacteriana-pediatrica.json",
  "./contenido/pedi/invaginacion-intestinal-estenosis-pilorica.json",
  "./contenido/pedi/neumonia-adquirida-comunidad-pediatrica.json"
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

// Los reproductores solicitan intervalos incluso al reproducir desde la caché local.
async function videoParcial(hit, range) {
  const match = /^bytes=(\d*)-(\d*)$/.exec(range);
  if (!match || (!match[1] && !match[2])) return hit;
  const blob = await hit.blob();
  const size = blob.size;
  const start = match[1] ? Number(match[1]) : Math.max(0, size - Number(match[2]));
  const end = match[1] && match[2] ? Math.min(size - 1, Number(match[2])) : size - 1;
  if (start > end) return new Response(null, { status: 416, headers: { "Content-Range": "bytes */" + size } });
  return new Response(blob.slice(start, end + 1), { status: 206, headers: {
    "Content-Type": "video/mp4", "Accept-Ranges": "bytes", "Content-Length": String(end - start + 1),
    "Content-Range": "bytes " + start + "-" + end + "/" + size
  } });
}

self.addEventListener("fetch", (e) => {
  if (e.request.method !== "GET") return;
  const url = new URL(e.request.url);
  if (url.origin !== location.origin) return;
  e.respondWith(
    caches.open(CACHE_NAME).then(async (cache) => {
      const hit = await cache.match(e.request, { ignoreSearch: true });
      if (hit && url.pathname.endsWith(".mp4") && e.request.headers.has("Range")) {
        return videoParcial(hit, e.request.headers.get("Range"));
      }
      if (hit) return hit;
      try {
        const res = await fetch(e.request);
        if (res && res.status === 200 && !res.redirected && url.pathname.indexOf("/apps/study/") !== -1) cache.put(e.request, res.clone());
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
