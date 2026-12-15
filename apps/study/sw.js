/* Resident Study · Service Worker
   Precaché atómico del motor y de todo el contenido publicado (funciona sin internet desde la primera visita).
   Su limpieza solo borra cachés de su propio prefijo ("study-"): el origen se comparte con el Hub y las demás apps. */
const CACHE_NAME = "study-v1.19";
const CORE_ASSETS = [
  "./",
  "./index.html",
  "./selftest.js",
  "./lectura.css",
  "./biblioteca.js",
  "./laboratorios.js",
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
  "./galeria/ao-externa-armado.svg",
  "./galeria/ao-externa-control.svg",
  "./galeria/ao-externa-distancia.svg",
  "./galeria/ao-externa-mapa.svg",
  "./galeria/ao-externa-material.svg",
  "./galeria/ao-externa-plan.svg",
  "./galeria/ao-externa-visitas.svg",
  "./galeria/ao-fijacion-externa.mp4",
  "./galeria/ao-fijacion-externa.svg",
  "./galeria/ao-fijacion-externa.vtt",
  "./galeria/ao-implantes-barrera.svg",
  "./galeria/ao-implantes-bloqueo.svg",
  "./galeria/ao-implantes-clavo.svg",
  "./galeria/ao-implantes-compresion.svg",
  "./galeria/ao-implantes-funcion.svg",
  "./galeria/ao-implantes-mesa.svg",
  "./galeria/ao-implantes-ruta.svg",
  "./galeria/ao-implantes.mp4",
  "./galeria/ao-implantes.svg",
  "./galeria/ao-implantes.vtt",
  "./galeria/ao-principios-deformacion.svg",
  "./galeria/ao-principios-mapa.svg",
  "./galeria/ao-principios-movimiento.svg",
  "./galeria/ao-principios-planos.svg",
  "./galeria/ao-principios-puente.svg",
  "./galeria/ao-principios-reduccion.svg",
  "./galeria/ao-principios-seguimiento.svg",
  "./galeria/ao-principios.mp4",
  "./galeria/ao-principios.svg",
  "./galeria/ao-principios.vtt",
  "./galeria/ao-traccion-alerta.svg",
  "./galeria/ao-traccion-cutanea.svg",
  "./galeria/ao-traccion-equipo.svg",
  "./galeria/ao-traccion-indica.svg",
  "./galeria/ao-traccion-ronda.svg",
  "./galeria/ao-traccion-sitios.svg",
  "./galeria/ao-traccion-vector.svg",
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
  "./galeria/bases-bio-barras.svg",
  "./galeria/bases-bio-calculo.svg",
  "./galeria/bases-bio-ciclos.svg",
  "./galeria/bases-bio-curva.svg",
  "./galeria/bases-bio-protesis.svg",
  "./galeria/bases-biomecanica.mp4",
  "./galeria/bases-biomecanica.svg",
  "./galeria/bases-biomecanica.vtt",
  "./galeria/bases-consolidacion.mp4",
  "./galeria/bases-consolidacion.svg",
  "./galeria/bases-consolidacion.vtt",
  "./galeria/bases-inferior-anillo.svg",
  "./galeria/bases-inferior-cuello.svg",
  "./galeria/bases-inferior-maleolo.svg",
  "./galeria/bases-inferior-mortaja.svg",
  "./galeria/bases-inferior-piecaido.svg",
  "./galeria/bases-inferior-rodilla.svg",
  "./galeria/bases-miembro-inferior.mp4",
  "./galeria/bases-miembro-inferior.svg",
  "./galeria/bases-miembro-inferior.vtt",
  "./galeria/bases-miembro-superior.mp4",
  "./galeria/bases-miembro-superior.svg",
  "./galeria/bases-miembro-superior.vtt",
  "./galeria/bases-superior-delto.svg",
  "./galeria/bases-superior-escapula.svg",
  "./galeria/bases-superior-grupos.svg",
  "./galeria/bases-superior-henry.svg",
  "./galeria/bases-superior-mano.svg",
  "./galeria/bases-superior-plexo.svg",
  "./galeria/bases-tejido-artroscopia.svg",
  "./galeria/bases-tejido-capas.svg",
  "./galeria/bases-tejido-ciclo.svg",
  "./galeria/bases-tejido-defecto.svg",
  "./galeria/bases-tejido-fibras.svg",
  "./galeria/bases-tejido-tiempo.svg",
  "./galeria/bases-tejidos.mp4",
  "./galeria/bases-tejidos.svg",
  "./galeria/bases-tejidos.vtt",
  "./galeria/bases-union-brecha.svg",
  "./galeria/bases-union-celulas.svg",
  "./galeria/bases-union-control.svg",
  "./galeria/bases-union-duda.svg",
  "./galeria/bases-union-placa.svg",
  "./galeria/bases-union-secuencia.svg",
  "./galeria/cx.json",
  "./galeria/evaluacion-exploracion-regional.mp4",
  "./galeria/evaluacion-exploracion-regional.svg",
  "./galeria/evaluacion-exploracion-regional.vtt",
  "./galeria/evaluacion-historia-crono.svg",
  "./galeria/evaluacion-historia-distal.svg",
  "./galeria/evaluacion-historia-flujo.svg",
  "./galeria/evaluacion-historia-fuerza.svg",
  "./galeria/evaluacion-historia-gonio.svg",
  "./galeria/evaluacion-historia-norma.svg",
  "./galeria/evaluacion-historia-ortopedica.mp4",
  "./galeria/evaluacion-historia-ortopedica.svg",
  "./galeria/evaluacion-historia-ortopedica.vtt",
  "./galeria/evaluacion-imagen-musculoesqueletica.mp4",
  "./galeria/evaluacion-imagen-musculoesqueletica.svg",
  "./galeria/evaluacion-imagen-musculoesqueletica.vtt",
  "./galeria/evaluacion-img-dinamica.svg",
  "./galeria/evaluacion-img-dp.jpg",
  "./galeria/evaluacion-img-eco-corto.jpg",
  "./galeria/evaluacion-img-eco-largo.jpg",
  "./galeria/evaluacion-img-lateral.jpg",
  "./galeria/evaluacion-img-t1.jpg",
  "./galeria/evaluacion-img-tc.jpg",
  "./galeria/evaluacion-pre-anemia.svg",
  "./galeria/evaluacion-pre-flujo.svg",
  "./galeria/evaluacion-pre-funcion.svg",
  "./galeria/evaluacion-pre-lista.svg",
  "./galeria/evaluacion-pre-sangre.svg",
  "./galeria/evaluacion-pre-tiempo.svg",
  "./galeria/evaluacion-radiologia-fracturas.mp4",
  "./galeria/evaluacion-radiologia-fracturas.svg",
  "./galeria/evaluacion-radiologia-fracturas.vtt",
  "./galeria/evaluacion-region-cadera.svg",
  "./galeria/evaluacion-region-codo.svg",
  "./galeria/evaluacion-region-hombro.svg",
  "./galeria/evaluacion-region-lachman.svg",
  "./galeria/evaluacion-region-phalen.svg",
  "./galeria/evaluacion-region-tobillo.svg",
  "./galeria/evaluacion-rx-articular.svg",
  "./galeria/evaluacion-rx-diafisis.svg",
  "./galeria/evaluacion-rx-medidas.svg",
  "./galeria/evaluacion-rx-ortogonal.svg",
  "./galeria/evaluacion-rx-tibia.png",
  "./galeria/evaluacion-rx-trazos.svg",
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
  "./galeria/trauma-abierta-antibiotico.svg",
  "./galeria/trauma-abierta-desbridar.svg",
  "./galeria/trauma-abierta-primera.svg",
  "./galeria/trauma-abierta-reloj.svg",
  "./galeria/trauma-abierta-tetanos.svg",
  "./galeria/trauma-comp-cirugia.svg",
  "./galeria/trauma-comp-corte.svg",
  "./galeria/trauma-comp-equipo.svg",
  "./galeria/trauma-comp-presion.svg",
  "./galeria/trauma-comp-vigila.svg",
  "./galeria/trauma-compartimental.mp4",
  "./galeria/trauma-compartimental.svg",
  "./galeria/trauma-compartimental.vtt",
  "./galeria/trauma-embolia-vascular.mp4",
  "./galeria/trauma-embolia-vascular.svg",
  "./galeria/trauma-embolia-vascular.vtt",
  "./galeria/trauma-ev-arteria.svg",
  "./galeria/trauma-ev-gurd.svg",
  "./galeria/trauma-ev-indice.svg",
  "./galeria/trauma-ev-patron.svg",
  "./galeria/trauma-ev-soporte.svg",
  "./galeria/trauma-expuestas.mp4",
  "./galeria/trauma-expuestas.svg",
  "./galeria/trauma-expuestas.vtt",
  "./galeria/trauma-lux-cadera.svg",
  "./galeria/trauma-lux-codo.svg",
  "./galeria/trauma-lux-equipo.svg",
  "./galeria/trauma-lux-escapula.svg",
  "./galeria/trauma-lux-rodilla.svg",
  "./galeria/trauma-lux-tobillo.svg",
  "./galeria/trauma-luxaciones.mp4",
  "./galeria/trauma-luxaciones.svg",
  "./galeria/trauma-luxaciones.vtt",
  "./galeria/trauma-poli-imagen.svg",
  "./galeria/trauma-poli-pase.svg",
  "./galeria/trauma-poli-pelvis.svg",
  "./galeria/trauma-poli-primaria.svg",
  "./galeria/trauma-poli-ronda.svg",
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

// Las clases largas se reutilizan al actualizar si coinciden byte a byte.
const HUELLAS_MULTIMEDIA = {
  "./galeria/ao-fijacion-externa.mp4": "fa78e1ba467830c578032f0e993aed704b20b5fbab1d8103da24bf951c4e5b14",
  "./galeria/ao-implantes.mp4": "bf0dac72ee8cfdacdedb23a3b4528caf59b7b8b5f69ad18c417419b63d5a7f7f",
  "./galeria/ao-principios.mp4": "16da8c3bce715d2c64bf513622a0571f1e901a465ac935ca7da6c70d8b49d552",
  "./galeria/ao-traccion.mp4": "7291697b006959bb5160d15ecfb416484507b9fc2fe2298b26cc9a7a6baae692",
  "./galeria/ao-yesos-ferulas.mp4": "909ca90d6186f953adca110775e34305cc309805c7ff722101d1e9f26059bc8d",
  "./galeria/ao-yesos-material.png": "eee7ca3d662019b04b5527b393ad504afedc7fb0fe960eaf2b60714c98d40662",
  "./galeria/bases-biomecanica.mp4": "3a54fc1df7127fcdea9e35105166430bc91329128c9be6c3c0bbc71f73312f27",
  "./galeria/bases-consolidacion.mp4": "d4c6d191e670fe49036096e0f4ddb91bfc9ec42a7b701068c60dcd06971b420a",
  "./galeria/bases-miembro-inferior.mp4": "4c9b3226bbe4e6f689f0719d346a9a5b6faed208e0c481286da4c9be0e03f53d",
  "./galeria/bases-miembro-superior.mp4": "ec9e5ccd5040b7e16de2ba6d9e1031c97f24c8a483ac7efd3961b90a69487b0c",
  "./galeria/bases-tejidos.mp4": "17b2f22a81217eaa53d1aaeaf39d28a22b74e5737d3852a831785953e21241c0",
  "./galeria/evaluacion-exploracion-regional.mp4": "99493e4f84d9416d30c30c89084c563de2f6ba07021ae74a9e3df8757fcc66ae",
  "./galeria/evaluacion-historia-ortopedica.mp4": "430ee44989ebb8c6ea36e7b4735fffe5fde3537534d8fda9d24b8103627fb878",
  "./galeria/evaluacion-imagen-musculoesqueletica.mp4": "725bd6ce4e648463ce1e211c3964210ae5537be7179736463b6c5a2a8d9461a8",
  "./galeria/evaluacion-img-dp.jpg": "8bf3776f60414d2b91c3e4a8d504ce7fa7ac29dc04e1a9e69754ca1e5cf81e44",
  "./galeria/evaluacion-img-eco-corto.jpg": "c2dded6c88a28db983e376f37d1b0265e1bf7b02e02a434864068847d226d53d",
  "./galeria/evaluacion-img-eco-largo.jpg": "6109841d06cdee7918c8213e189189b1ff6213fcd6516af110004d96a574cca2",
  "./galeria/evaluacion-img-lateral.jpg": "42e010c9dbc211dbfd08079adc69d2f1dea962b816f537fc089a81bcfd3e1f0e",
  "./galeria/evaluacion-img-t1.jpg": "9e8e9edeb8ae6937f55ad09d2e6afe1d7a5ce92f9c06a8a3d4260f5d1d8da1eb",
  "./galeria/evaluacion-img-tc.jpg": "94d6e9ca475df3e497ececce4d914281d4d173c6e8f23f61a8cb413eed3a0e10",
  "./galeria/evaluacion-radiologia-fracturas.mp4": "2589a3ac445b9580eda71a1749f9f48d0da6c913d616ae6674c5241eb8c189ed",
  "./galeria/evaluacion-rx-tibia.png": "348663201aec20e90e115301b7e1654f9836931fc5f21800c80d45ecf7579c16",
  "./galeria/evaluacion-valoracion-preoperatoria.mp4": "481acd00e3c217fec2047f4d9fd5e2d4fdf0e74bc746d92f9a22624881b40677",
  "./galeria/trauma-compartimental.mp4": "9cbb69e3d0d4b11215f8be248341b74baec0b19787e59d6527850a9116673ecd",
  "./galeria/trauma-embolia-vascular.mp4": "28189da5a83d16a28eb653d9d5a5916b58dd6197a50c59dfa4030622cae841f9",
  "./galeria/trauma-expuestas.mp4": "9cc94f4f7b01c0e6b1aca0b96712ffc215193974ad53202a726d56d292b7c7a7",
  "./galeria/trauma-luxaciones.mp4": "cf45349f3f0ef402a057cc77137229fdc783b8d4fdc459656d1b17c90e91b60f",
  "./galeria/trauma-politrauma.mp4": "d4b25b684a55d2b886abb39cc72966b281e0616bfe82dda1903fa9a952bd0aa0"
};
async function coincideArchivo(res, esperado) {
  if (!res || res.status !== 200 || res.redirected) return false;
  const digest = await crypto.subtle.digest("SHA-256", await res.clone().arrayBuffer());
  return Array.from(new Uint8Array(digest), n => n.toString(16).padStart(2, "0")).join("") === esperado;
}

async function instalarContenido(cache) {
  const anteriores = (await caches.keys()).filter(k => k.startsWith("study-v") && k !== CACHE_NAME);
  await cache.addAll(CORE_ASSETS.filter(ruta => !HUELLAS_MULTIMEDIA[ruta]));
  const tareas = Object.entries(HUELLAS_MULTIMEDIA);
  // Limitar las copias simultáneas reduce la memoria transitoria en teléfonos.
  async function siguiente() {
    while (tareas.length) {
      const [ruta, huella] = tareas.shift();
      let copia;
      for (const id of anteriores) {
        try {
          const previa = await caches.match(ruta, { cacheName: id });
          if (await coincideArchivo(previa, huella)) { copia = previa; break; }
        } catch (_) { /* Una caché antigua ilegible se recupera desde el origen. */ }
      }
      if (!copia) {
        copia = await fetch(ruta, { cache: "reload" });
        if (!await coincideArchivo(copia, huella)) throw new Error("Multimedia incompleta " + ruta);
      }
      await cache.put(ruta, copia);
    }
  }
  await Promise.all([siguiente(), siguiente(), siguiente()]);
}

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE_NAME).then(instalarContenido).catch(async (err) => {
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
