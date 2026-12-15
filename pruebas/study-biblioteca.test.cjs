const { test } = require('node:test');
const { strict: assert } = require('node:assert');
const { buscar, coincide, miniatura } = require('../apps/study/biblioteca.js');
const temas = [1,2,3,4,5,6,7].flatMap(n => require('../apps/study/galeria/tyo-r1-b' + n + '.json'));

test('Biblioteca ordena por relevancia y busca cada término de forma independiente', () => {
  assert.equal(buscar(temas, 'ORTOPEDICA  historia')[0].tema.slug, 'evaluacion-historia-ortopedica');
  assert.equal(buscar(temas, 'ferulas')[0].tema.slug, 'ao-yesos-ferulas');
  assert.equal(buscar(temas, 'ferlua')[0].aproximada, true);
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
  ]) {
    const { tema, apartado, aproximada } = buscar(temas, q)[0];
    assert.match(tema.resumen.secciones[apartado].titulo, esperado);
    assert.equal(aproximada, false);
  }
});

test('Cada tema educativo de R1 tiene una miniatura sin texto reducido', () => {
  const dibujos = new Set();
  for (let bloque = 1; bloque <= 7; bloque++) {
    for (let numero = 1; numero <= 5; numero++) {
      const dibujo = miniatura({ bloque, numero, anio: 'R1', estado: 'educativo' });
      assert.match(dibujo, /^<svg /);
      assert.doesNotMatch(dibujo, /<text|<script|href=/);
      dibujos.add(dibujo);
    }
  }
  assert.equal(dibujos.size, 35);
});
