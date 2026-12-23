// TyO v84 · Las láminas de Garden I (trazo incompleto) y Garden II (trazo completo) estaban intercambiadas.
// Se fija la huella de las tres láminas corregidas: si alguien vuelve a generar el atlas con la fuente vieja, esto falla.
const { test } = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const R = path.join(__dirname, '..');
const huella = (f) => crypto.createHash('sha256').update(fs.readFileSync(path.join(R, 'apps/tyo/atlas', f))).digest('hex');
const CORREGIDAS = { 'garden-1.webp': '151b31ca5a6e246b1d20ec0d362531acc6ad5bd37f09368c5b80aefa73bebfaa', 'garden-2.webp': 'f6054bafac4473ba8c50e159fbf504de43e0957befa7603ca4d6d679a3fdada6', 'garden-full.webp': '71866b0850dd824f8f0b7f51f1e8211b09b25c38702d3ae8e62dd4a9d1f3550d' };

test('1. las tres láminas de Garden son las corregidas y son WebP', () => {
  for (const [f, h] of Object.entries(CORREGIDAS)) {
    const b = fs.readFileSync(path.join(R, 'apps/tyo/atlas', f));
    assert.equal(b.toString('latin1', 0, 4) + b.toString('latin1', 8, 12), 'RIFFWEBP', f);
    assert.equal(huella(f), h, f + ' no es la lámina corregida en v84');
  }
});

test('2. en la app, I = garden-1 (incompleta) y II = garden-2 (completa), con el mismo rótulo en «Comparar»', () => {
  const html = fs.readFileSync(path.join(R, 'apps/tyo/index.html'), 'utf8');
  assert.match(html, /code: "Garden I", label: "I · Incompleta[^\n]*svgKey: "garden-1"/);
  assert.match(html, /code: "Garden II", label: "II · Completa no desplazada"[^\n]*svgKey: "garden-2"/);
  assert.match(html, /"garden":\{"grid":"2x2","rows":2,"cols":2,"panels":\["garden-1","garden-2","garden-3","garden-4"\],"captions":\["Garden I · Incompleta \/ valgo","Garden II · Completa no desplazada"/);
});

test('3. la caché de la app las guarda para usarlas sin internet', () => {
  const sw = fs.readFileSync(path.join(R, 'apps/tyo/sw.js'), 'utf8');
  for (const f of Object.keys(CORREGIDAS)) assert.ok(sw.includes('"./atlas/' + f + '"'), f);
});
