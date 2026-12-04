// Pruebas del núcleo ra-hc. Uso: node --test herramientas/hc/ra-hc.test.cjs
const test = require('node:test');
const assert = require('node:assert');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const ruta = path.join(__dirname, 'ra-hc-core.js');
const RAHC = require(ruta);

test('el núcleo es ES5 puro y sin red', () => {
  const src = fs.readFileSync(ruta, 'utf8');
  assert.ok(!/=>/.test(src.replace(/\/\*[\s\S]*?\*\//g, '')), 'sin funciones flecha');
  assert.ok(!/\b(let|const|class)\s/.test(src.replace(/\/\*[\s\S]*?\*\//g, '')), 'sin let/const/class');
  assert.ok(!/`/.test(src), 'sin template literals');
  assert.ok(!/\bfetch\b|XMLHttpRequest|localStorage|WebSocket/.test(src.replace(/\/\*[\s\S]*?\*\//g, '')), 'sin red ni almacenamiento');
});

test('carga también como script en un contexto aislado (como dentro de la app)', () => {
  const ctx = vm.createContext({});
  vm.runInContext(fs.readFileSync(ruta, 'utf8'), ctx);
  assert.strictEqual(vm.runInContext('RAHC.VERSION', ctx), '1.0.0');
});

test('nuevo: estructura completa y valores iniciales', () => {
  const ahora = Date.UTC(2026, 11, 3, 16, 0, 0);
  const d = RAHC.nuevo({ app: 'mg', appVersion: '1.5', fichaId: 'px_1', nombre: 'Juan Pérez', iniciales: 'JP', edad: 34, sexo: 'F', folio: 'C2', caducaMs: ahora + 86400000, ahoraMs: ahora });
  assert.strictEqual(d.formato, 'ra-hc');
  assert.strictEqual(d.version, '1.0.0');
  assert.strictEqual(d.origen.app, 'mg');
  assert.strictEqual(d.origen.fichaId, 'px_1');
  assert.deepStrictEqual(d.identificacion.edad, { valor: 34, unidad: 'a' });
  assert.strictEqual(d.identificacion.extendida, null);
  assert.strictEqual(d.firma.metodo, 'ninguna');
  assert.strictEqual(d.estado, 'borrador');
  assert.strictEqual(d.ago.estado, 'no interrogado');
  assert.ok(Date.parse(d.caduca) === ahora + 86400000);
  assert.strictEqual(Object.keys(d.sistemas).length, 11);
  assert.strictEqual(RAHC.nuevo({ sexo: 'M' }).ago.estado, 'no aplica');
  assert.deepStrictEqual(RAHC.validar(d), { ok: true, errores: [] });
});

test('secciones y estados en orden NOM-004', () => {
  assert.deepStrictEqual(RAHC.estados, ['positivo', 'negado', 'no interrogado', 'no aplica']);
  assert.deepStrictEqual(RAHC.secciones.map((s) => s.id), ['identificacion', 'ahf', 'apnp', 'app', 'ago', 'padecimientoActual', 'sistemas', 'exploracion', 'resultadosPrevios', 'diagnosticos', 'plan', 'pronostico', 'firma']);
  RAHC.secciones.forEach((s) => assert.ok(s.etiqueta && typeof s.etiqueta === 'string'));
});

test('normalizar: rellena faltantes, no muta la entrada y es idempotente', () => {
  const entrada = { formato: 'ra-hc', version: '1.0.0', id: 'hc_x', creada: '2026-12-03T10:00:00-06:00', actualizada: '2026-12-03T10:00:00-06:00', origen: { app: 'mg' }, ahf: { estado: 'negado' } };
  const copia = JSON.stringify(entrada);
  const d = RAHC.normalizar(entrada);
  assert.strictEqual(JSON.stringify(entrada), copia);
  assert.strictEqual(d.ahf.estado, 'negado');
  assert.ok(Array.isArray(d.ahf.items));
  assert.strictEqual(d.sistemas.cardiovascular.estado, 'no interrogado');
  assert.strictEqual(RAHC.validar(d).ok, true);
  assert.deepStrictEqual(RAHC.normalizar(d), d);
});

test('normalizar: conserva campos desconocidos en su lugar y sin pérdida', () => {
  const d = RAHC.normalizar({
    formato: 'ra-hc', version: '1.0.0', id: 'hc_y', creada: '2026-12-03T10:00:00-06:00', actualizada: '2026-12-03T10:00:00-06:00', origen: { app: 'gyo', raro: 7 },
    campoNuevo: { a: [1, 2, 3] }, ahf: { estado: 'positivo', futuro: 'x', items: [{ parentesco: 'madre', padecimiento: 'DM2', vivo: true, extraItem: 1 }] },
    extra: { previo: 'si' }, extensiones: { gyo: { v: '1.0.0', dato: 5 } }
  });
  assert.deepStrictEqual(d.campoNuevo, { a: [1, 2, 3] });
  assert.strictEqual(d.ahf.futuro, 'x');
  assert.strictEqual(d.origen.raro, 7);
  assert.strictEqual(d.ahf.items[0].extraItem, 1);
  assert.strictEqual(d.extra.previo, 'si');
  assert.strictEqual(d.extensiones.gyo.dato, 5);
});

test('normalizar: un tipo inesperado se guarda en extra.conflictos, no se pierde', () => {
  const d = RAHC.normalizar({ formato: 'ra-hc', version: '1.0.0', id: 'hc_z', creada: '2026-12-03T10:00:00-06:00', actualizada: '2026-12-03T10:00:00-06:00', origen: { app: 'mg' }, plan: 'texto suelto' });
  assert.strictEqual(typeof d.plan, 'object');
  assert.strictEqual(d.extra.conflictos.plan, 'texto suelto');
});

test('identificacion.extendida SIEMPRE null y firma.metodo ninguna', () => {
  const d = RAHC.normalizar({ formato: 'ra-hc', version: '1.0.0', id: 'hc_e', creada: '2026-12-03T10:00:00-06:00', actualizada: '2026-12-03T10:00:00-06:00', origen: { app: 'mg' },
    identificacion: { extendida: { domicilio: 'Calle 1', curp: 'XXXX' } }, firma: { metodo: 'imagen', imagen: 'data:image/png;base64,AAAA' } });
  assert.strictEqual(d.identificacion.extendida, null);
  assert.strictEqual(d.firma.metodo, 'ninguna');
  const mal = RAHC.nuevo({ app: 'mg' });
  mal.identificacion.extendida = { telefono: '123' };
  const v = RAHC.validar(mal);
  assert.strictEqual(v.ok, false);
  assert.ok(v.errores.some((e) => /extendida/.test(e)));
});

test('validar: detecta formato, estado, listas y firma incorrectos', () => {
  assert.strictEqual(RAHC.validar(null).ok, false);
  assert.strictEqual(RAHC.validar({}).ok, false);
  const d = RAHC.nuevo({ app: 'mg' });
  d.formato = 'otro'; d.ahf.estado = 'quizá'; d.app.medicamentos = 'x'; d.firma.metodo = 'imagen'; d.version = 'uno';
  const v = RAHC.validar(d);
  assert.strictEqual(v.ok, false);
  assert.ok(v.errores.length >= 5, v.errores.join('|'));
});

test('calcIMC', () => {
  assert.strictEqual(RAHC.calcIMC(70, 170), 24.2);
  assert.strictEqual(RAHC.calcIMC('80', '180'), 24.7);
  assert.strictEqual(RAHC.calcIMC(3.5, 50), 14);
  assert.strictEqual(RAHC.calcIMC(70, 1.70), null);
  assert.strictEqual(RAHC.calcIMC(70, 39), null);
  assert.strictEqual(RAHC.calcIMC(70, 251), null);
  assert.strictEqual(RAHC.calcIMC(501, 170), null);
  assert.strictEqual(RAHC.calcIMC(0, 170), null);
  assert.strictEqual(RAHC.calcIMC(70, null), null);
  assert.strictEqual(RAHC.calcIMC('', ''), null);
  assert.strictEqual(RAHC.calcIMC('abc', 170), null);
});

test('purgarVencidas: vencidas y huérfanas', () => {
  const ahora = Date.UTC(2026, 11, 3, 12, 0, 0);
  const vivo = RAHC.nuevo({ app: 'mg', fichaId: 'a', caducaMs: ahora + 3600000, ahoraMs: ahora });
  const vencido = RAHC.nuevo({ app: 'mg', fichaId: 'b', caducaMs: ahora - 1000, ahoraMs: ahora - 86400000 });
  const sinCad = RAHC.nuevo({ app: 'mg', fichaId: 'c', ahoraMs: ahora });
  const r = RAHC.purgarVencidas({ a: vivo, b: vencido, c: sinCad, d: 'basura' }, ahora);
  assert.deepStrictEqual(Object.keys(r.mapa).sort(), ['a', 'c']);
  assert.deepStrictEqual(r.purgadas.sort(), ['b', 'd']);
  const r2 = RAHC.purgarVencidas({ a: vivo, c: sinCad }, ahora, ['a']);
  assert.deepStrictEqual(Object.keys(r2.mapa), ['a']);
  assert.deepStrictEqual(r2.purgadas, ['c']);
  assert.deepStrictEqual(RAHC.purgarVencidas(null, ahora), { mapa: {}, purgadas: [] });
});

test('aTexto: incluye estados y datos del médico', () => {
  const d = RAHC.nuevo({ app: 'mg', nombre: 'Ana López', edad: 30, sexo: 'F' });
  d.ahf.estado = 'negado';
  d.apnp.estado = 'no interrogado';
  d.app.estado = 'positivo';
  d.app.cronicos.push({ texto: 'HAS', cie10: null, desde: '2020', tratamiento: '' });
  d.sistemas.digestivo = { estado: 'negado', texto: '' };
  d.exploracion.signos.peso_kg = 70; d.exploracion.signos.talla_cm = 170;
  d.diagnosticos.push({ texto: 'Lumbalgia', cie10: { sistema: 'CIE-10', codigo: 'M54.5', texto: 'Lumbago' }, tipo: 'principal', certeza: 'presuntivo' });
  d.estadoSecciones.plan = 'no aplica';
  const t = RAHC.aTexto(d, { nombre: 'Dr. X', cedula: '123', tituloProf: 'Médico Cirujano', titulo: 'UNAM' });
  assert.match(t, /HISTORIA CLÍNICA \(NOM-004-SSA3-2012\)/);
  assert.match(t, /\[Negados\]/);
  assert.match(t, /\[No interrogado\]/);
  assert.match(t, /\[Positivo\]/);
  assert.match(t, /\[No aplica\]/);
  assert.match(t, /\[Pendiente\]/);
  assert.match(t, /Digestivo: Negado/);
  assert.match(t, /IMC 24.2/);
  assert.match(t, /M54.5 Lumbago/);
  assert.match(t, /Céd. Prof. 123/);
  assert.match(t, /Borrador de apoyo \(Resident Assist\)\. El expediente oficial es el de la unidad\./);
});

test('etiquetas de secciones clínicas: Pendiente, Sin hallazgos y omisión cuando ya hay datos', () => {
  const d = RAHC.nuevo({ app: 'mg', nombre: 'Paciente', sexo: 'F' });
  d.ahf.estado = 'negado';
  d.estadoSecciones.exploracion = 'negado';
  d.estadoSecciones.plan = 'positivo';
  d.padecimientoActual.texto = 'Cefalea de 3 días';
  const t = RAHC.aTexto(d, { nombre: 'Dr. Test' });
  const h = RAHC.aHtmlImpresion(d, { nombre: 'Dr. Test' });
  assert.match(t, /ANTECEDENTES HEREDOFAMILIARES\s+\[Negados\]/);
  assert.match(t, /ANTECEDENTES PERSONALES NO PATOLÓGICOS\s+\[No interrogado\]/);
  assert.match(t, /EXPLORACIÓN FÍSICA\s+\[Sin hallazgos\]/);
  assert.match(t, /PLAN DE ESTUDIO Y TRATAMIENTO\s+\[Registrado\]/);
  assert.match(t, /PRONÓSTICO\s+\[Pendiente\]/);
  assert.match(t, /PADECIMIENTO ACTUAL\n/);
  assert.doesNotMatch(t, /PADECIMIENTO ACTUAL\s+\[(?:Pendiente|No interrogado)\]/);
  assert.match(h, /Sin hallazgos/);
  assert.match(h, /Pendiente/);
  assert.doesNotMatch(h, /Exploración física.*Negados/);
});

test('aTexto y aHtmlImpresion usan doc.firma como respaldo si medico viene vacío', () => {
  const d = RAHC.nuevo({ app: 'mg', nombre: 'Paciente', sexo: 'F', medico: { nombre: 'Dra. Origen', cedula: '998877', tituloProf: 'Médico Cirujano', titulo: 'UNAM' } });
  const t = RAHC.aTexto(d, {});
  const h = RAHC.aHtmlImpresion(d, null);
  assert.match(t, /Dra\. Origen/);
  assert.match(t, /Céd\. Prof\. 998877/);
  assert.match(h, /<h2>Dra\. Origen<\/h2>/);
  assert.match(h, /Céd\. Prof\. 998877/);
});

test('aHtmlImpresion: escapa HTML (<script>) y trae encabezado, estados, pie y firma', () => {
  const d = RAHC.nuevo({ app: 'mg', nombre: '<script>alert(1)</script>', sexo: 'F' });
  d.ahf.estado = 'negado';
  d.ahf.texto = '<img src=x onerror=alert(2)>';
  d.padecimientoActual.texto = 'Dolor "fuerte" & <b>agudo</b>';
  const h = RAHC.aHtmlImpresion(d, { nombre: '<i>Dr</i>', cedula: '1<2' });
  assert.ok(h.indexOf('<script>') === -1);
  assert.ok(h.indexOf('<img') === -1);
  assert.ok(h.indexOf('<b>agudo') === -1);
  assert.ok(h.indexOf('<i>Dr') === -1);
  assert.match(h, /&lt;script&gt;alert\(1\)&lt;\/script&gt;/);
  assert.match(h, /Negados/);
  assert.match(h, /Pendiente/);
  assert.match(h, /Borrador de apoyo \(Resident Assist\)\. El expediente oficial es el de la unidad\./);
  assert.match(h, /Firma autógrafa/);
  // con escapeFn propia
  const h2 = RAHC.aHtmlImpresion(d, {}, (x) => '«' + String(x) + '»');
  assert.match(h2, /«/);
});

// La copia del núcleo dentro de cada app debe ser idéntica a ra-hc-core.js (fuente única).
const APPS_CON_HC = ['mg'];
for (const id of APPS_CON_HC) {
  test('apps/' + id + ': el núcleo entre los marcadores es idéntico a ra-hc-core.js', () => {
    const norm = (x) => x.replace(/\r\n/g, '\n').trim();
    const html = norm(fs.readFileSync(path.join(__dirname, '..', '..', 'apps', id, 'index.html'), 'utf8'));
    const ini = '/* RA-HC-CORE 1.0.0 INICIO */', fin = '/* RA-HC-CORE 1.0.0 FIN */';
    assert.strictEqual(html.split(ini).length, 2, 'un solo marcador de inicio');
    assert.strictEqual(html.split(fin).length, 2, 'un solo marcador de fin');
    const a = html.indexOf(ini) + ini.length, b = html.indexOf(fin);
    assert.ok(b > a, 'el fin va después del inicio');
    assert.strictEqual(norm(html.slice(a, b)), norm(fs.readFileSync(ruta, 'utf8')));
  });
}
