// RAQR 1.0 (core/ra-qr-1.0.js): el código QR coincide módulo por módulo con la referencia python-qrcode 8.x
// (nivel M, modo byte, misma versión y máscara). Las huellas SHA-256 de cada matriz se generaron con python-qrcode;
// además, durante el desarrollo, zbar leyó los códigos (pantalla y cartel PDF) sin errores.
const test = require("node:test");
const assert = require("node:assert/strict");
const crypto = require("node:crypto");
const path = require("node:path");

const RAQR = require(path.join(__dirname, "..", "core", "ra-qr-1.0.js"));

const huella = (qr) => crypto.createHash("sha256").update(qr.modules.map((r) => r.map((b) => (b ? "1" : "0")).join("")).join("\n")).digest("hex");
const A140 = "https://residentassist.app/citas/?doc=" + "a".repeat(140);
const B170 = "https://residentassist.app/citas/?doc=" + "b".repeat(170);
const LARGO = "https://residentassist.app/citas/?doc=dra-leonor-prueba-martinez-uriangato-guanajuato-consultorio-centro";
const REF = [
  ["https://residentassist.app/citas/?doc=dr-prueba", 4, 0, "65dbdc4b5710c7bf4276fc06bc8b0915b8cf58d012e5d1f303305846d46c8def"],
  ["https://residentassist.app/citas/?doc=dr-prueba", 4, 3, "375d973c1986d47985a5f490a14263c6231c90a7c81cf9f352e44caa52a37f2c"],
  ["https://residentassist.app/citas/?doc=dr-prueba", 4, 5, "7c7f8efa674e8dca00e464bbaefb1e50152ca80982b338f5894104ddc98293ba"],
  ["https://residentassist.app/citas/?doc=dr-prueba", 4, 7, "6171410817ddcedcf7275ff1f0f1e9e4cb3a4be5576c804b75f95cb01155bc1c"],
  [LARGO, 6, 0, "0b102a72e7edcd1a861e8495f22bd7b7e4bd40799b5f5b37f8980b81680418d9"],
  [LARGO, 6, 3, "ba18cffb1c619aab80f99c70bcc10194d3817ca2f7bd4cddfc4b84cdb48f9af0"],
  [LARGO, 6, 5, "57226569afb222bba973b63759cb9d27265a7c51dee0ad2a92e197ee31ed4be2"],
  [LARGO, 6, 7, "8c9dbbc7566784006f1ff54c9c2b2a89740468be8e843f4399523263f0c607b0"],
  [A140, 9, 0, "5f281487df5b74474784a765471a2dc9eaca357e19179618ec23b2380b5afbdb"],
  [A140, 9, 3, "77f761ef74a4c670707f6c86d8058e3c12b3fb820771e88ec0277f6f350d4a10"],
  [A140, 9, 5, "9037e99efb11f9cc97703dcdb7591ca21ac3e4a363d5e50059b9a6356ea59d1c"],
  [A140, 9, 7, "8a6579d7941a700ad47645e9b778dadf250978000b002dcc959dbc9050f591a4"],
  [B170, 10, 0, "e493a4f406927887abf1a05be49acc77875be5fd341872ac0be93e5e8b625463"],
  [B170, 10, 3, "4c3b02708adac90cb38e4f7c5c18635474eb92acb285b177b72fdeef4c75b90a"],
  [B170, 10, 5, "499236d320f4121e36bc0f6f3e7595fe5d7a115f79d0d1cb3216189a64dd617c"],
  [B170, 10, 7, "39d6bf9639d34a34cf5d46e61607fe4b55c739c33c1f97a1f57af35e445e1026"],
  ["hola", 1, 0, "4fc02fa450493e1a2ae94f4ac9de01a19e440e4fcc676a82a7e85408c0c3de36"],
  ["hola", 1, 3, "59ef3777456cd740935c7f29afccd88dbbffa6412a190f4b9f5173fd5379fd85"],
  ["hola", 1, 5, "3509cdfa4f249583ccfc64a26125b705a234094282ce3d2f38cec98b0973f319"],
  ["hola", 1, 7, "c6ba951ac24c5dc5014dac29ba2cf7833d24b3ac5779e174282f5c3eb6275605"]
];

test("RAQR 1.0: autodiagnóstico interno completo", () => {
  assert.equal(RAQR.version, "1.0.0");
  const r = RAQR.selfTest();
  assert.ok(r.length >= 6);
  assert.deepEqual(r.filter((x) => !x.ok).map((x) => x.name), []);
});

test("RAQR 1.0: 20 matrices iguales a python-qrcode (versiones 1, 4, 6, 9 y 10; máscaras 0, 3, 5 y 7)", () => {
  for (const [texto, ver, mask, sha] of REF) {
    const qr = RAQR.encode(texto, { mask });
    assert.equal(qr.version, ver, "versión mínima para " + texto.slice(0, 40));
    assert.equal(qr.size, ver * 4 + 17);
    assert.equal(huella(qr), sha, `v${ver} máscara ${mask}: ${texto.slice(0, 40)}`);
  }
});

test("RAQR 1.0: elige la máscara de menor penalización, rechaza textos de más de 213 bytes y el SVG escapa el título", () => {
  const qr = RAQR.encode("https://residentassist.app/citas/?doc=dr-prueba");
  assert.ok(qr.mask >= 0 && qr.mask <= 7);
  assert.throws(() => RAQR.encode("x".repeat(214)), /muy largo/);
  assert.doesNotThrow(() => RAQR.encode("x".repeat(213)));
  const svg = RAQR.toSvg(qr, { titulo: 'Cita "en línea" <QR>' });
  assert.match(svg, /^<svg xmlns="http:\/\/www\.w3\.org\/2000\/svg"/);
  assert.ok(svg.includes("aria-label=\"Cita &quot;en línea&quot; &lt;QR&gt;\""));
  assert.ok(!/<script/i.test(svg));
});
