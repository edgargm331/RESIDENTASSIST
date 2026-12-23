const { test } = require('node:test');
const { strict: assert } = require('node:assert');
const { buscar, coincide, miniatura } = require('../apps/study/biblioteca.js');
const temasR1 = [1,2,3,4,5,6,7].flatMap(n => require('../apps/study/galeria/tyo-r1-b' + n + '.json'));
const temasR2 = [1,2,3,4,5,6,7].flatMap(n => require('../apps/study/galeria/tyo-r2-b' + n + '.json'));
const temasR3 = [1,2,3,4,5,6,7].flatMap(n => require('../apps/study/galeria/tyo-r3-b' + n + '.json'));
const temasR4 = [1,2,3,4,5,6,7].flatMap(n => require('../apps/study/galeria/tyo-r4-b' + n + '.json'));
const temasMiR1 = [1,2,3,4,5,6,7].flatMap(n => require('../apps/study/galeria/mi-r1-b' + n + '.json'));
const temasMiR2 = [1,2,3,4,5,6,7].flatMap(n => require('../apps/study/galeria/mi-r2-b' + n + '.json'));
const temasMiR3 = [1,2,3,4,5,6,7].flatMap(n => require('../apps/study/galeria/mi-r3-b' + n + '.json'));
const temasMiR4 = [1,2,3,4,5,6,7].flatMap(n => require('../apps/study/galeria/mi-r4-b' + n + '.json'));
const temasCxR1 = [1,2,3,4,5,6,7].flatMap(n => require('../apps/study/galeria/cx-r1-b' + n + '.json'));
const temasCxR2 = [1,2,3,4,5,6,7].flatMap(n => require('../apps/study/galeria/cx-r2-b' + n + '.json'));
const temasCxR3 = [1,2,3,4,5,6,7].flatMap(n => require('../apps/study/galeria/cx-r3-b' + n + '.json'));
const temasCxR4 = [1,2,3,4,5,6,7].flatMap(n => require('../apps/study/galeria/cx-r4-b' + n + '.json'));
const temasGyoR1 = [1,2,3,4,5,6,7].flatMap(n => require('../apps/study/galeria/gyo-r1-b' + n + '.json'));
const temasGyoR2 = [1,2,3,4,5,6,7].flatMap(n => require('../apps/study/galeria/gyo-r2-b' + n + '.json'));
const temasGyoR3 = [1,2,3,4,5,6,7].flatMap(n => require('../apps/study/galeria/gyo-r3-b' + n + '.json'));
const temas = [...temasR1, ...temasR2, ...temasR3, ...temasR4, ...temasMiR1, ...temasMiR2, ...temasMiR3, ...temasMiR4, ...temasCxR1, ...temasCxR2, ...temasCxR3, ...temasCxR4, ...temasGyoR1, ...temasGyoR2, ...temasGyoR3];

test('Biblioteca ordena por relevancia y busca cada término de forma independiente', () => {
  assert.equal(buscar(temas, 'ORTOPEDICA  historia')[0].tema.slug, 'evaluacion-historia-ortopedica');
  assert.equal(buscar(temas, 'ferulas')[0].tema.slug, 'ao-yesos-ferulas');
  assert.equal(buscar(temas, 'ferlua')[0].aproximada, true);
  assert.equal(buscar(temas, 'Cierny-Mader')[0].tema.slug, 'r2-comp-osteomielitis-cierny');
  assert.equal(buscar(temas, 'Judet-Letournel')[0].tema.slug, 'r3-pel-acetabulo-clasificacion');
  assert.equal(buscar(temas, 'Mirels')[0].tema.slug, 'r3-onc-partes-blandas-metastasis');
  assert.equal(buscar(temas, 'Kaplan-Meier bioestadistica nivel R3')[0].tema.slug, 'r3-ges-investigacion-bioestadistica');
  assert.equal(buscar(temas, 'Paprosky')[0].tema.slug, 'r4-rev-cadera-defectos');
  assert.equal(buscar(temas, 'hexapodos')[0].tema.slug, 'r4-rec-ilizarov-hexapodos');
  assert.equal(buscar(temas, 'tecnovigilancia regulacion sanitaria COFEPRIS')[0].tema.slug, 'r4-ges-regulacion-cofepris');
  assert.equal(buscar(temas, 'CMOT')[0].tema.slug, 'r4-lid-certificacion-bienestar');
  assert.equal(buscar(temas, 'Padua Braden')[0].tema.slug, 'mi-r1-b1-seguridad-hospitalizado');
  assert.equal(buscar(temas, 'CURB-65')[0].tema.slug, 'mi-r1-b3-neumonia-nac-nosocomial');
  assert.equal(buscar(temas, 'Burch-Wartofsky')[0].tema.slug, 'mi-r1-b4-patologia-tiroidea');
  assert.equal(buscar(temas, 'WATERFALL pancreatitis moderada')[0].tema.slug, 'mi-r1-b5-pancreatitis-aguda');
  assert.equal(buscar(temas, 'tenecteplasa NIHSS')[0].tema.slug, 'mi-r1-b7-evc-isquemico-hemorragico');
  assert.equal(buscar(temas, 'Duke endocarditis')[0].tema.slug, 'mi-r2-b1-endocarditis-infecciosa');
  assert.equal(buscar(temas, 'Fleischner nodulo')[0].tema.slug, 'mi-r2-b2-cancer-pulmon-nodulo');
  assert.equal(buscar(temas, 'MASLD FIB-4')[0].tema.slug, 'mi-r2-b3-masld-hepatopatia-alcoholica');
  assert.equal(buscar(temas, 'SLiM-CRAB mieloma')[0].tema.slug, 'mi-r2-b6-linfomas-mieloma-amiloidosis');
  assert.equal(buscar(temas, 'Beers STOPP-START')[0].tema.slug, 'mi-r2-b7-geriatria-sindromes');
  assert.equal(buscar(temas, 'PROSEVA prono SDRA')[0].tema.slug, 'mi-r3-b1-ventilacion-mecanica-sdra');
  assert.equal(buscar(temas, 'carbapenemasas BLEE MDR')[0].tema.slug, 'mi-r3-b2-bacterias-mdr-xdr');
  assert.equal(buscar(temas, 'hemofagocitica HLH Still')[0].tema.slug, 'mi-r3-b3-autoinflamatorias-hlh-igg4');
  assert.equal(buscar(temas, 'SCORTEN DRESS Stevens-Johnson')[0].tema.slug, 'mi-r3-b4-dermatologia-medicina-interna');
  assert.equal(buscar(temas, 'Choosing Wisely reingresos')[0].tema.slug, 'mi-r3-b7-calidad-medicina-valor');
  assert.equal(buscar(temas, 'cardiorrenal hepatopulmonar')[0].tema.slug, 'mi-r4-b1-complicaciones-multisistemicas-cronicas');
  assert.equal(buscar(temas, 'farmacogenomica BRCA')[0].tema.slug, 'mi-r4-b2-genetica-farmacogenomica');
  assert.equal(buscar(temas, 'HL7 FHIR interoperabilidad')[0].tema.slug, 'mi-r4-b3-informatica-medica-ece');
  assert.equal(buscar(temas, 'AMFE ACR gestion riesgos')[0].tema.slug, 'mi-r4-b4-seguridad-gestion-riesgos');
  assert.equal(buscar(temas, 'CONAMED arbitraje peritaje')[0].tema.slug, 'mi-r4-b5-marco-medico-legal-conamed');
  assert.equal(buscar(temas, 'Mini-CEX mentoria')[0].tema.slug, 'mi-r4-b7-docencia-medica-estructurada');
  assert.equal(buscar(temas, 'ebb flow trauma')[0].tema.slug, 'cx-r1-b1-respuesta-metabolica-trauma');
  assert.equal(buscar(temas, 'Strasberg vision critica')[0].tema.slug, 'cx-r1-b3-patologia-biliar-benigna');
  assert.equal(buscar(temas, 'Lichtenstein hernia')[0].tema.slug, 'cx-r1-b4-hernia-inguinal-femoral');
  assert.equal(buscar(temas, 'Parkland escarotomia')[0].tema.slug, 'cx-r1-b5-quemaduras-parkland-r1');
  assert.equal(buscar(temas, 'ERGE hiatal')[0].tema.slug, 'cx-r2-b1-erge-hernia-hiatal');
  assert.equal(buscar(temas, 'colecistectomia dificil')[0].tema.slug, 'cx-r2-b2-colecistectomia-dificil-lvb');
  assert.equal(buscar(temas, 'enfermedad inflamatoria intestinal')[0].tema.slug, 'cx-r2-b3-eii-quirurgica');
  assert.equal(buscar(temas, 'SOWATS fistulas')[0].tema.slug, 'cx-r2-b4-fistulas-enterocutaneas');
  assert.equal(buscar(temas, 'Sestamibi hiperparatiroidismo primario')[0].tema.slug, 'cx-r2-b5-hiperparatiroidismo');
  assert.equal(buscar(temas, 'CCD control danos')[0].tema.slug, 'cx-r2-b6-cirugia-control-danos');
  assert.equal(buscar(temas, 'infeccion intraabdominal')[0].tema.slug, 'cx-r2-b7-infeccion-intraabdominal-complicada');
  assert.equal(buscar(temas, 'Ivor Lewis McKeown')[0].tema.slug, 'cx-r3-b1-cancer-esofago-ueg');
  assert.equal(buscar(temas, 'Couinaud Pringle hepatectomia')[0].tema.slug, 'cx-r3-b2-anatomia-resecciones-hepaticas');
  assert.equal(buscar(temas, 'Watch-and-Wait mesorrecto')[0].tema.slug, 'cx-r3-b3-cancer-recto-tnt-tme');
  assert.equal(buscar(temas, 'Tanaka Goñi Moreno')[0].tema.slug, 'cx-r3-b4-hernias-gigantes-perdida-dominio');
  assert.equal(buscar(temas, 'Breslow MSLT-II')[0].tema.slug, 'cx-r3-b5-melanoma-epidermoide-avanzado');
  assert.equal(buscar(temas, 'Cattell-Braasch Mattox')[0].tema.slug, 'cx-r3-b6-trauma-vascular-retroperitoneal');
  assert.equal(buscar(temas, 'ISGLS poshepatectomia ECMO')[0].tema.slug, 'cx-r3-b7-soporte-critico-ecmo-phlf');
  assert.equal(buscar(temas, 'HIPEC pseudomixoma Sugarbaker')[0].tema.slug, 'cx-r4-b1-hipec-citorreduccion');
  assert.equal(buscar(temas, 'TAMIS TaTME indocianina')[0].tema.slug, 'cx-r4-b2-endoscopica-transanal-tamis-lecs');
  assert.equal(buscar(temas, 'piggyback trasplante hepatico')[0].tema.slug, 'cx-r4-b3-trasplante-hepatico');
  assert.equal(buscar(temas, 'segunda victima Scott RISE')[0].tema.slug, 'cx-r4-b4-sindrome-segunda-victima');
  assert.equal(buscar(temas, 'NSQIP Clavien-Dindo CCI')[0].tema.slug, 'cx-r4-b5-indicadores-calidad-nsqip');
  assert.equal(buscar(temas, 'CONSORT-NPT STROCSS SCARE')[0].tema.slug, 'cx-r4-b6-redaccion-publicacion-consort-strocss');
  assert.equal(buscar(temas, 'CMCG certificacion recertificacion')[0].tema.slug, 'cx-r4-b7-certificacion-cmcg-proyeccion');
  assert.equal(buscar(temas, 'DeLancey Okabayashi Latzko')[0].tema.slug, 'gyo-r1-b1-anatomia-pelvis-perine');
  assert.equal(buscar(temas, 'Leopold Zhang partograma')[0].tema.slug, 'gyo-r1-b2-mecanica-trabajo-parto');
  assert.equal(buscar(temas, 'Bakri TANN Codigo Mater')[0].tema.slug, 'gyo-r1-b3-hpp-codigo-mater-r1');
  assert.equal(buscar(temas, 'PALM-COEIN FIGO sangrado uterino')[0].tema.slug, 'gyo-r1-b4-sangrado-uterino-palm-coein');
  assert.equal(buscar(temas, 'Hadlock DBP biometria fetal')[0].tema.slug, 'gyo-r1-b5-biometria-fetal-basica');
  assert.equal(buscar(temas, 'Misgav-Ladach Robson cesarea')[0].tema.slug, 'gyo-r1-b6-operacion-cesarea-primaria');
  assert.equal(buscar(temas, 'NOM-046 violencia sexual profilaxis')[0].tema.slug, 'gyo-r1-b7-atencion-violencia-sexual-nom046');
  assert.equal(buscar(temas, 'HELLP preeclampsia severa eclampsia')[0].tema.slug, 'gyo-r2-b1-preeclampsia-severa-hellp');
  assert.equal(buscar(temas, 'RCIU Doppler arteria umbilical ACM')[0].tema.slug, 'gyo-r2-b2-rciu-doppler-fetoplacentario');
  assert.equal(buscar(temas, 'endometriosis adenomiosis rASRM')[0].tema.slug, 'gyo-r2-b3-endometriosis-adenomiosis');
  assert.equal(buscar(temas, 'Rotterdam SOP ovario poliquistico')[0].tema.slug, 'gyo-r2-b4-sindrome-ovario-poliquistico');
  assert.equal(buscar(temas, 'IFCPC colposcopia zona transformacion')[0].tema.slug, 'gyo-r2-b5-colposcopia-ifcpc');
  assert.equal(buscar(temas, 'POP-Q prolapso organos pelvicos')[0].tema.slug, 'gyo-r2-b6-prolapso-organos-pelvicos-popq');
  assert.equal(buscar(temas, 'ILE interrupcion legal objecion conciencia')[0].tema.slug, 'gyo-r2-b7-bioetica-reproduccion-ile');
  assert.equal(buscar(temas, 'NIPT translucencia nucal ADN fetal')[0].tema.slug, 'gyo-r3-b1-tamizaje-1t-nipt');
  assert.equal(buscar(temas, 'Querleu-Morrow traquelectomia')[0].tema.slug, 'gyo-r3-b2-cancer-cervicouterino');
  assert.equal(buscar(temas, 'Lasmar Asherman resectoscopia')[0].tema.slug, 'gyo-r3-b3-histeroscopia-operatoria-avanzada');
  assert.equal(buscar(temas, 'Latzko fistula vesicovaginal Martius')[0].tema.slug, 'gyo-r3-b4-fistulas-genitourinarias-rectovaginales');
  assert.equal(buscar(temas, 'SHO hiperestimulacion heterotopico')[0].tema.slug, 'gyo-r3-b5-complicaciones-reproduccion-sho');
  assert.equal(buscar(temas, 'B-Lynch Hayman Cho hemorragia refractaria')[0].tema.slug, 'gyo-r3-b6-hemorragia-masiva-refractaria');
  assert.equal(buscar(temas, 'WPATH diversidad genero afirmacion testosterona')[0].tema.slug, 'gyo-r3-b7-salud-sexual-diversidad-inclusiva');
  assert.deepEqual(buscar(temas, '¿?()'), []);
  assert.deepEqual(buscar(temas, 'Sinsentidoxzy'), []);
  assert(coincide('Trauma básico de extremidad superior', 'superior trauma'));
});

test('Biblioteca abre los apartados relevantes incluso mediante abreviaturas', () => {
  for (const [q, esperado] of [
    ['USG supraespinoso', /supraespinoso/],
    ['Rx tibia', /radiografía/],
    ['tobillo estribo', /Estribo/],
    ['Lafontaine', /Lafontaine/],
    ['Lisfranc', /Lisfranc/],
    ['Kanavel', /Kanavel/],
    ['Ponseti', /Ponseti/],
    ['Budapest', /Budapest/],
    ['Glenoid Track', /Glenoid Track/],
    ['TLICS', /TLICS/],
    ['Latarjet', /Latarjet/],
    ['Eichenholtz', /Charcot|Eichenholtz/],
  ]) {
    const { tema, apartado, aproximada } = buscar(temas, q)[0];
    assert.match(tema.resumen.secciones[apartado].titulo, esperado);
    assert.equal(aproximada, false);
  }
});

test('Cada tema educativo de R1, R2, R3 y R4 tiene una miniatura sin texto reducido', () => {
  for (const anio of ['R1', 'R2', 'R3', 'R4']) {
    const dibujos = new Set();
    for (let bloque = 1; bloque <= 7; bloque++) {
      for (let numero = 1; numero <= 5; numero++) {
        const dibujo = miniatura({ bloque, numero, anio, estado: 'educativo' });
        assert.match(dibujo, /^<svg /);
        assert.doesNotMatch(dibujo, /<text|<script|href=/);
        dibujos.add(dibujo);
      }
    }
    assert.equal(dibujos.size, 35);
  }
});
