const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '../apps/study');
const read = file => fs.readFileSync(path.join(root, file), 'utf8');
const json = file => JSON.parse(read(file));
const years = { tyo: 4, mi: 4, cx: 4, gyo: 4, pedi: 3, urg: 3, anest: 3, psiq: 4, geri: 4, uci: 2, oftalmo: 3, orl: 4, radio: 4 };

test('Compendio conserva 46 años, 322 bloques y 1610 temarios con sus enlaces locales', () => {
  let n = 0, links = 0;
  for (const [id, count] of Object.entries(years)) {
    const blocks = json('galeria/' + id + '.json');
    assert.equal(blocks.length, count * 7);
    const approved = json('contenido/' + id + '/temario.json').unidades.flatMap(u => u.temas);
    const seen = new Set();
    blocks.forEach((b, i) => {
      assert.equal(b.anio, 'R' + (1 + Math.floor(i / 7)));
      assert.equal(b.bloque, i % 7 + 1);
      assert.equal(b.temas.length, 5);
      for (const t of b.temas) {
        assert.match(t, /^.+: .+/);
        assert.doesNotMatch(t, /Página \d+|Enfoque del año|Compendio Maestro|�/);
        n++;
      }
      for (const [index, slugs] of Object.entries(b.relacionados || {})) {
        assert(b.temas[index - 1]);
        for (const slug of slugs) {
          assert(approved.includes(slug));
          seen.add(slug);
        }
      }
    });
    assert.deepEqual(seen, new Set(approved));
    links += seen.size;
  }
  assert.equal(n, 1610);
  assert.equal(links, 108);
});

test('Veinte lecciones educativas, separadas del banco clínico y disponibles offline', () => {
  const blocks = json('galeria/tyo.json');
  const lessons = [1, 2, 3, 4].flatMap(n => json('galeria/tyo-r1-b' + n + '.json'));
  const approved = json('contenido/tyo/temario.json').unidades.flatMap(u => u.temas);
  const sw = read('sw.js');
  for (const file of fs.readdirSync(path.join(root, 'galeria'))) {
    assert(sw.includes('"./galeria/' + file + '"'), file);
  }
  assert.equal(lessons.length, 20);
  assert.equal(new Set(lessons.map(t => t.slug)).size, lessons.length);
  assert.equal(new Set(lessons.flatMap(t => t.tarjetas.map(c => c.f))).size, lessons.length * 12);
  lessons.forEach((t, i) => {
    assert.equal(t.bloque, Math.floor(i / 5) + 1);
    assert.equal(t.anio, 'R1');
    assert(t.guias.length >= 2 && t.guias.every(g => new URL(g.url).protocol === 'https:'));
    for (const node of Object.values(t.caso.nodos).filter(n => !n.fin)) {
      assert.equal(node.opciones.filter(o => o.ok).length, 1);
      assert(node.opciones.every(o => o.fb && t.caso.nodos[o.ir]));
    }
    assert.equal(t.titulo, blocks[Math.floor(i / 5)].temas[i % 5].split(':')[0]);
    assert.equal(t.numero, i % 5 + 1);
    assert.equal(t.estado, 'educativo');
    assert.equal(t.aprobado, null);
    assert(!approved.includes(t.slug));
    assert.equal(new Set(t.tarjetas.map(c => c.f)).size, 12);
    assert.equal(t.preguntas.length, 8);
    for (const q of t.preguntas) {
      assert.equal(q.opciones.filter(o => o.ok).length, 1);
      assert.equal(new Set(q.opciones.map(o => o.t)).size, 4);
      assert(q.opciones.every(o => o.e));
    }
    const media = 'galeria/' + t.slug;
    assert.match(read(media + '.svg'), /<title>.+<\/title>/);
    assert.match(read(media + '.vtt'), /^WEBVTT/);
    const spoken = read(media + '.vtt').split(/\r?\n/).filter(l => l && !l.includes('-->') && l !== 'WEBVTT').join(' ');
    const expected = [t.preguntaInicial, t.resumen.intro, ...t.resumen.secciones.flatMap(s => [s.titulo, ...s.puntos]), 'Para recordar', ...t.resumen.perlas];
    assert.equal(spoken, expected.join(' '), t.slug);
    assert(fs.statSync(path.join(root, media + '.mp4')).size > 100000);
  });
});