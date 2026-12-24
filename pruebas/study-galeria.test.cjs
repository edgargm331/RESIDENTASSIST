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

test('Lecciones educativas publicadas (TyO R1–R4 y especialidades), separadas del banco clínico y disponibles offline', () => {
  const sw = read('sw.js');
  for (const file of fs.readdirSync(path.join(root, 'galeria'))) {
    // las portadas de videoclase no se bajan al instalar: se guardan al verlas, como el video
    assert.equal(sw.includes('"./galeria/' + file + '"'), !file.endsWith('-portada.jpg'), file);
  }
  const allLessons = [];
  for (const [esp, yrCount] of Object.entries(years)) {
    const blocks = json('galeria/' + esp + '.json');
    const published = [];
    for (let yr = 1; yr <= yrCount; yr++) {
      for (let b = 1; b <= 7; b++) {
        const f = 'galeria/' + esp + '-r' + yr + '-b' + b + '.json';
        if (fs.existsSync(path.join(root, f))) published.push({ esp, yr, b, f });
      }
    }
    if (!published.length) continue;
    const lessons = published.flatMap(({ f }) => json(f));
    const approved = json('contenido/' + esp + '/temario.json').unidades.flatMap(u => u.temas);
    assert.equal(lessons.length, published.length * 5);
    lessons.forEach((t, i) => {
      const meta = published[Math.floor(i / 5)];
      assert.equal(t.bloque, meta.b);
      assert.equal(t.anio, 'R' + meta.yr);
      assert(t.guias.length >= 2 && t.guias.every(g => new URL(g.url).protocol === 'https:'));
      for (const node of Object.values(t.caso.nodos).filter(n => !n.fin)) {
        assert.equal(node.opciones.filter(o => o.ok).length, 1);
        assert(node.opciones.every(o => o.fb && t.caso.nodos[o.ir]));
      }
      assert.equal(t.titulo, blocks[(meta.yr - 1) * 7 + (meta.b - 1)].temas[i % 5].split(':')[0]);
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
      const vtt = read(media + '.vtt');
      const spoken = vtt.split(/\r?\n/).filter(l => l && !l.includes('-->') && l !== 'WEBVTT')
        .join(' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&#x27;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, '&');
      const v3 = t.video.version === 3;
      // v4: videoclase con guion propio (skill «videoclases»). Sus subtítulos son los de ese guion, no los de la lectura.
      const v4 = t.video.version === 4;
      const guion = v3 && t.guion ? t.guion : null;
      const expected = [t.preguntaInicial, guion ? guion.entrada : t.resumen.intro];
      const movie = fs.readFileSync(path.join(root, media + '.mp4'));
      const hdr = movie.indexOf(Buffer.from('mvhd'));
      assert(hdr > 0 && movie[hdr + 4] === 0);
      const duration = movie.readUInt32BE(hdr + 20) / movie.readUInt32BE(hdr + 16);
      assert.equal(t.video.segundos, Math.round(duration));
      t.resumen.secciones.forEach((s, sIdx) => {
        expected.push(guion ? guion.puentes[sIdx] : s.titulo, ...s.puntos);
        if (s.ejercicio) expected.push(s.ejercicio.pregunta, s.ejercicio.respuesta);
        if (s.figura) {
          const img = s.figura.archivo + '.' + (s.figura.formato || 'svg');
          assert.match(img, /^[a-z0-9-]+\.(svg|png|jpg)$/);
          assert(fs.existsSync(path.join(root, 'galeria', img)), img);
          assert(s.figura.descripcion.length > 12);
          const f = s.figura;
          if (f.grupo) {
            const views = t.resumen.secciones.map(row => row.figura).filter(a => a?.grupo === f.grupo);
            assert(views.length >= 2 && views.every(a => a.vista), img);
            assert.equal(new Set(views.map(a => a.vista)).size, views.length);
          }
          if (f.formato === 'jpg' || f.credito) {
            const c = f.credito;
            assert(c && c.autor && c.titulo && c.licencia, img);
            assert.match(c.fuente, /^https:\/\/commons\.wikimedia\.org\/wiki\/File(?::|%3A)/);
            assert.match(c.url, /^https:\/\/creativecommons\.org\/(?:publicdomain|licenses)\//);
          }
        }
      });
      assert(t.video.version === 2 || v3 || v4, t.slug);
      assert(duration >= 600, t.slug);
      assert(spoken.split(/\s+/).length >= (v4 ? 1100 : 1250), t.slug);
      const caps = t.video.capitulos;
      assert.equal(caps[0].inicio, 0);
      assert(caps.every((c, i) => c.titulo && c.inicio < duration && (!i || c.inicio > caps[i - 1].inicio)));
      if (v4) {
        assert(caps.length >= 6 && caps[0].titulo === 'Introducción', t.slug);
        const portada = fs.readFileSync(path.join(root, media + '-portada.jpg'));
        assert(portada[0] === 0xff && portada[1] === 0xd8 && portada.length > 8000 && portada.length < 120000, t.slug);
        assert(movie.includes(Buffer.from('soun')) && movie.length < 25 * 1024 * 1024, t.slug);
        assert(/\bla [ABC]\./.test(spoken), t.slug + ': las decisiones del caso dicen su respuesta');
        assert(!/\*\*|::|\[\[|undefined|NaN/.test(spoken), t.slug);
      } else assert(t.resumen.secciones.every(s => caps.some(c => c.titulo === s.titulo)));
      assert(t.resumen.secciones.filter(s => s.figura).length >= 3, t.slug);
      expected.push(guion ? 'Vamos a ponerlo a prueba en un caso. ' + t.caso.titulo + '.' : 'Caso de aplicación. ' + t.caso.titulo);
      const seen = new Set();
      let node = t.caso.nodos[t.caso.inicio];
      while (!node.fin) {
        assert(!seen.has(node));
        seen.add(node);
        expected.push(node.texto, ...node.opciones.map((op, j) => (v3 ? (j === 0 ? 'Primera opción. ' : j === 1 ? 'Segunda opción. ' : 'Opción ' + (j + 1) + '. ') : 'Opción ' + (j + 1) + '. ') + op.t));
        const pos = node.opciones.findIndex(op => op.ok);
        const ok = node.opciones[pos];
        const ansLead = v3
          ? (pos === 0 ? 'Me quedo con la primera opción. ' : pos === 1 ? 'La segunda opción es la más adecuada. ' : 'La respuesta correcta es la opción ' + (pos + 1) + '. ')
          : 'La respuesta correcta es la opción ' + (pos + 1) + '. ';
        expected.push(ansLead + ok.fb, ...node.opciones.filter(o => !o.ok).map(o => o.fb));
        node = t.caso.nodos[ok.ir];
      }
      expected.push(node.texto);
      for (const n of t.repasoClase || []) {
        const q = t.preguntas[n - 1];
        const answer = q.opciones.find(opt => opt.ok);
        expected.push(q.pregunta, answer.t + '. ' + answer.e);
      }
      let last = 0, voice = 0;
      function sec(ts) {
        return ts.split(':').reduce((sum, n) => sum * 60 + Number(n), 0);
      }
      for (const [, a, b] of vtt.matchAll(/^([\d:.]+) --> ([\d:.]+)$/gm)) {
        const start = sec(a), end = sec(b);
        assert(start >= last && end > start && end <= duration + .05);
        voice += end - start;
        last = end;
      }
      assert(voice >= (v4 ? 480 : 600) && duration - last < (v4 ? 8 : 2), t.slug);
      expected.push(guion ? 'Antes de cerrar, trata de explicarlo con tus propias palabras.' : 'Para recordar', ...(guion ? [guion.cierre] : t.resumen.perlas));
      if (!v4) assert.equal(spoken, expected.join(' ').replace(/\s+/g, ' '), t.slug);
      assert(movie.length > 100000);
    });
    allLessons.push(...lessons);
  }
  assert.equal(new Set(allLessons.map(t => t.slug)).size, allLessons.length);
  assert.equal(new Set(allLessons.flatMap(t => t.tarjetas.map(c => c.f))).size, allLessons.length * 12);
});
