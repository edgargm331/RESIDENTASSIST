/* RAQR 1.0 · Resident Assist — codificador de códigos QR sin conexión y sin librerías (ISO/IEC 18004).
 *
 * Para qué: el Recetario arma el cartel con el código QR del enlace de citas en línea (/citas/?doc=…) para la sala de
 * espera o redes. Solo modo byte (UTF-8), corrección de errores nivel M (15 %), versiones 1 a 10 (hasta 213 bytes).
 * No guarda nada, no usa la red y no recibe datos de pacientes: solo el texto que se le pasa (un enlace público).
 *
 * Basado en el algoritmo de referencia de Project Nayuki «QR Code generator library» (MIT): Reed-Solomon sobre
 * GF(256) con 0x11D, intercalado de bloques, patrones de función, máscara con la menor penalización (N1–N4),
 * información de formato BCH(15,5) y de versión BCH(18,6).
 *
 * API:
 *   RAQR.encode(texto, { mask })      -> { version, size, mask, modules }   (modules[y][x] === true es módulo oscuro)
 *   RAQR.toSvg(qr, { margin, dark, light, titulo }) -> cadena SVG
 *   RAQR.selfTest()                    -> [{ name, ok }]
 * ES5 a propósito (mismo estilo que los demás núcleos que también cargan apps ES5).
 */
(function (root) {
  "use strict";

  var VERSION = "1.0.0";
  var MAX_VER = 10;
  // Nivel M: codewords de corrección por bloque y número de bloques (índice = versión).
  var ECC_M = [-1, 10, 16, 26, 18, 24, 16, 18, 22, 22, 26];
  var BLK_M = [-1, 1, 1, 1, 2, 2, 4, 4, 4, 5, 5];
  var FORMAT_M = 0; // bits de formato del nivel M

  // ---------------------------------------------------------------- GF(256) y Reed-Solomon
  var EXP = new Array(512), LOG = new Array(256);
  (function () {
    var x = 1;
    for (var i = 0; i < 255; i++) {
      EXP[i] = x; LOG[x] = i;
      x <<= 1;
      if (x & 0x100) x ^= 0x11D;
    }
    for (var j = 255; j < 512; j++) EXP[j] = EXP[j - 255];
  })();
  function gfMul(a, b) { return a === 0 || b === 0 ? 0 : EXP[LOG[a] + LOG[b]]; }
  function rsDivisor(deg) {
    var g = [1];
    for (var i = 0; i < deg; i++) {
      var ng = [];
      for (var k = 0; k <= g.length; k++) ng.push(0);
      for (var j = 0; j < g.length; j++) {
        ng[j] ^= g[j];
        ng[j + 1] ^= gfMul(g[j], EXP[i]);
      }
      g = ng;
    }
    return g.slice(1);
  }
  function rsRemainder(data, deg) {
    var div = rsDivisor(deg), res = [];
    for (var i = 0; i < deg; i++) res.push(0);
    for (var d = 0; d < data.length; d++) {
      var factor = data[d] ^ res.shift();
      res.push(0);
      for (var k = 0; k < deg; k++) res[k] ^= gfMul(div[k], factor);
    }
    return res;
  }

  // ---------------------------------------------------------------- capacidad
  function rawDataModules(ver) {
    var result = (16 * ver + 128) * ver + 64;
    if (ver >= 2) {
      var numAlign = Math.floor(ver / 7) + 2;
      result -= (25 * numAlign - 10) * numAlign - 55;
      if (ver >= 7) result -= 36;
    }
    return result;
  }
  function dataCodewords(ver) { return Math.floor(rawDataModules(ver) / 8) - ECC_M[ver] * BLK_M[ver]; }
  function utf8Bytes(s) {
    var bin = unescape(encodeURIComponent(String(s == null ? "" : s))), out = [];
    for (var i = 0; i < bin.length; i++) out.push(bin.charCodeAt(i));
    return out;
  }
  function getBit(x, i) { return ((x >>> i) & 1) !== 0; }

  // ---------------------------------------------------------------- codificación de datos y bloques
  function dataBits(bytes, ver) {
    var bits = [];
    var push = function (val, len) { for (var i = len - 1; i >= 0; i--) bits.push((val >>> i) & 1); };
    push(4, 4); // modo byte 0100
    push(bytes.length, ver <= 9 ? 8 : 16);
    for (var i = 0; i < bytes.length; i++) push(bytes[i], 8);
    var cap = dataCodewords(ver) * 8;
    push(0, Math.min(4, cap - bits.length));
    push(0, (8 - bits.length % 8) % 8);
    for (var pad = 0xEC; bits.length < cap; pad ^= 0xEC ^ 0x11) push(pad, 8);
    var cw = [];
    for (var k = 0; k < bits.length; k += 8) {
      var v = 0;
      for (var b = 0; b < 8; b++) v = (v << 1) | bits[k + b];
      cw.push(v);
    }
    return cw;
  }
  function addEccAndInterleave(data, ver) {
    var numBlocks = BLK_M[ver], eccLen = ECC_M[ver];
    var raw = Math.floor(rawDataModules(ver) / 8);
    var numShort = numBlocks - raw % numBlocks;
    var shortLen = Math.floor(raw / numBlocks);
    var blocks = [], k = 0, i, j;
    for (i = 0; i < numBlocks; i++) {
      var dat = data.slice(k, k + shortLen - eccLen + (i < numShort ? 0 : 1));
      k += dat.length;
      var ecc = rsRemainder(dat, eccLen);
      if (i < numShort) dat.push(0);
      blocks.push(dat.concat(ecc));
    }
    var out = [];
    for (i = 0; i < blocks[0].length; i++) {
      for (j = 0; j < blocks.length; j++) {
        if (i !== shortLen - eccLen || j >= numShort) out.push(blocks[j][i]);
      }
    }
    return out;
  }

  // ---------------------------------------------------------------- matriz
  function alignPositions(ver) {
    if (ver === 1) return [];
    var numAlign = Math.floor(ver / 7) + 2;
    var step = Math.ceil((ver * 4 + 4) / (numAlign * 2 - 2)) * 2;
    var result = [6];
    for (var pos = ver * 4 + 17 - 7; result.length < numAlign; pos -= step) result.splice(1, 0, pos);
    return result;
  }
  function Matriz(ver) {
    this.ver = ver;
    this.size = ver * 4 + 17;
    this.m = []; this.fn = [];
    for (var y = 0; y < this.size; y++) {
      var a = [], b = [];
      for (var x = 0; x < this.size; x++) { a.push(false); b.push(false); }
      this.m.push(a); this.fn.push(b);
    }
  }
  Matriz.prototype.setFn = function (x, y, dark) { this.m[y][x] = !!dark; this.fn[y][x] = true; };
  Matriz.prototype.funciones = function () {
    var s = this.size, i, j;
    for (i = 0; i < s; i++) { this.setFn(6, i, i % 2 === 0); this.setFn(i, 6, i % 2 === 0); }
    this.finder(3, 3); this.finder(s - 4, 3); this.finder(3, s - 4);
    var pos = alignPositions(this.ver), n = pos.length;
    for (i = 0; i < n; i++) {
      for (j = 0; j < n; j++) {
        if (!((i === 0 && j === 0) || (i === 0 && j === n - 1) || (i === n - 1 && j === 0))) this.align(pos[i], pos[j]);
      }
    }
    this.formato(0);
    this.version();
  };
  Matriz.prototype.finder = function (x, y) {
    for (var dy = -4; dy <= 4; dy++) {
      for (var dx = -4; dx <= 4; dx++) {
        var dist = Math.max(Math.abs(dx), Math.abs(dy)), xx = x + dx, yy = y + dy;
        if (xx >= 0 && xx < this.size && yy >= 0 && yy < this.size) this.setFn(xx, yy, dist !== 2 && dist !== 4);
      }
    }
  };
  Matriz.prototype.align = function (x, y) {
    for (var dy = -2; dy <= 2; dy++) {
      for (var dx = -2; dx <= 2; dx++) this.setFn(x + dx, y + dy, Math.max(Math.abs(dx), Math.abs(dy)) !== 1);
    }
  };
  Matriz.prototype.formato = function (mask) {
    var data = FORMAT_M << 3 | mask, rem = data, i;
    for (i = 0; i < 10; i++) rem = (rem << 1) ^ ((rem >>> 9) * 0x537);
    var bits = (data << 10 | rem) ^ 0x5412, s = this.size;
    for (i = 0; i <= 5; i++) this.setFn(8, i, getBit(bits, i));
    this.setFn(8, 7, getBit(bits, 6));
    this.setFn(8, 8, getBit(bits, 7));
    this.setFn(7, 8, getBit(bits, 8));
    for (i = 9; i < 15; i++) this.setFn(14 - i, 8, getBit(bits, i));
    for (i = 0; i < 8; i++) this.setFn(s - 1 - i, 8, getBit(bits, i));
    for (i = 8; i < 15; i++) this.setFn(8, s - 15 + i, getBit(bits, i));
    this.setFn(8, s - 8, true);
  };
  Matriz.prototype.version = function () {
    if (this.ver < 7) return;
    var rem = this.ver, i;
    for (i = 0; i < 12; i++) rem = (rem << 1) ^ ((rem >>> 11) * 0x1F25);
    var bits = this.ver << 12 | rem;
    for (i = 0; i < 18; i++) {
      var bit = getBit(bits, i), a = this.size - 11 + i % 3, b = Math.floor(i / 3);
      this.setFn(a, b, bit);
      this.setFn(b, a, bit);
    }
  };
  Matriz.prototype.datos = function (cw) {
    var s = this.size, i = 0;
    for (var right = s - 1; right >= 1; right -= 2) {
      if (right === 6) right = 5;
      for (var vert = 0; vert < s; vert++) {
        for (var j = 0; j < 2; j++) {
          var x = right - j, upward = ((right + 1) & 2) === 0, y = upward ? s - 1 - vert : vert;
          if (!this.fn[y][x] && i < cw.length * 8) {
            this.m[y][x] = getBit(cw[i >>> 3], 7 - (i & 7));
            i++;
          }
        }
      }
    }
  };
  Matriz.prototype.mascara = function (mask) {
    for (var y = 0; y < this.size; y++) {
      for (var x = 0; x < this.size; x++) {
        var inv;
        switch (mask) {
          case 0: inv = (x + y) % 2 === 0; break;
          case 1: inv = y % 2 === 0; break;
          case 2: inv = x % 3 === 0; break;
          case 3: inv = (x + y) % 3 === 0; break;
          case 4: inv = (Math.floor(x / 3) + Math.floor(y / 2)) % 2 === 0; break;
          case 5: inv = x * y % 2 + x * y % 3 === 0; break;
          case 6: inv = (x * y % 2 + x * y % 3) % 2 === 0; break;
          default: inv = ((x + y) % 2 + x * y % 3) % 2 === 0;
        }
        if (!this.fn[y][x] && inv) this.m[y][x] = !this.m[y][x];
      }
    }
  };
  Matriz.prototype.penalizacion = function () {
    var s = this.size, m = this.m, result = 0, x, y;
    var addHist = function (len, hist) { if (hist[0] === 0) len += s; hist.pop(); hist.unshift(len); };
    var countPat = function (h) {
      var n = h[1], core = n > 0 && h[2] === n && h[3] === n * 3 && h[4] === n && h[5] === n;
      return (core && h[0] >= n * 4 && h[6] >= n ? 1 : 0) + (core && h[6] >= n * 4 && h[0] >= n ? 1 : 0);
    };
    var termCount = function (color, len, hist) {
      if (color) { addHist(len, hist); len = 0; }
      len += s;
      addHist(len, hist);
      return countPat(hist);
    };
    var linea = function (get) {
      var color = false, run = 0, hist = [0, 0, 0, 0, 0, 0, 0], r = 0;
      for (var i = 0; i < s; i++) {
        if (get(i) === color) {
          run++;
          if (run === 5) r += 3; else if (run > 5) r++;
        } else {
          addHist(run, hist);
          if (!color) r += countPat(hist) * 40;
          color = get(i);
          run = 1;
        }
      }
      return r + termCount(color, run, hist) * 40;
    };
    for (y = 0; y < s; y++) result += linea(function (i) { return m[y][i]; });
    for (x = 0; x < s; x++) result += linea(function (i) { return m[i][x]; });
    for (y = 0; y < s - 1; y++) {
      for (x = 0; x < s - 1; x++) {
        var c = m[y][x];
        if (c === m[y][x + 1] && c === m[y + 1][x] && c === m[y + 1][x + 1]) result += 3;
      }
    }
    var dark = 0;
    for (y = 0; y < s; y++) for (x = 0; x < s; x++) if (m[y][x]) dark++;
    var total = s * s;
    var k = Math.ceil(Math.abs(dark * 20 - total * 10) / total) - 1;
    return result + k * 10;
  };

  // ---------------------------------------------------------------- API
  function encode(texto, opts) {
    var o = opts || {};
    var bytes = utf8Bytes(texto), ver;
    for (ver = 1; ver <= MAX_VER; ver++) {
      if (4 + (ver <= 9 ? 8 : 16) + bytes.length * 8 <= dataCodewords(ver) * 8) break;
    }
    if (ver > MAX_VER) throw new Error("El texto es muy largo para el código QR (máximo 213 bytes).");
    var cw = addEccAndInterleave(dataBits(bytes, ver), ver);
    var mz = new Matriz(ver);
    mz.funciones();
    mz.datos(cw);
    var mask = typeof o.mask === "number" && o.mask >= 0 && o.mask <= 7 ? o.mask : -1;
    if (mask < 0) {
      var mejor = Infinity;
      for (var i = 0; i < 8; i++) {
        mz.mascara(i);
        mz.formato(i);
        var p = mz.penalizacion();
        if (p < mejor) { mejor = p; mask = i; }
        mz.mascara(i);
      }
    }
    mz.mascara(mask);
    mz.formato(mask);
    return { version: ver, size: mz.size, mask: mask, modules: mz.m };
  }

  function escAttr(s) {
    return String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }
  function toSvg(qr, opts) {
    var o = opts || {}, mg = typeof o.margin === "number" ? o.margin : 4, n = qr.size + mg * 2, d = [];
    for (var y = 0; y < qr.size; y++) {
      for (var x = 0; x < qr.size; x++) if (qr.modules[y][x]) d.push("M" + (x + mg) + "," + (y + mg) + "h1v1h-1z");
    }
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + n + " " + n + '" shape-rendering="crispEdges" role="img" aria-label="' +
      escAttr(o.titulo || "Código QR") + '"><rect width="' + n + '" height="' + n + '" fill="' + escAttr(o.light || "#ffffff") + '"/><path d="' +
      d.join("") + '" fill="' + escAttr(o.dark || "#000000") + '"/></svg>';
  }

  function selfTest() {
    var out = [];
    var t = function (name, fn) { var ok = false; try { ok = !!fn(); } catch (e) { ok = false; } out.push({ name: name, ok: ok }); };
    t("GF(256): α^255 = 1 y α^8 = 0x1D", function () { return EXP[255] === 1 && EXP[8] === 0x1D && gfMul(0x53, 0xCA) === gfMul(0xCA, 0x53); });
    t("Capacidad nivel M: v1 = 16, v7 = 124 y v10 = 216 codewords de datos", function () { return dataCodewords(1) === 16 && dataCodewords(7) === 124 && dataCodewords(10) === 216; });
    t("Alineación v7 en 6, 22 y 38", function () { return alignPositions(7).join(",") === "6,22,38" && alignPositions(1).length === 0; });
    t("Enlace corto: versión mínima, 21 + 4v módulos y patrón buscador en la esquina", function () {
      var q = encode("https://residentassist.app/citas/?doc=dr-prueba");
      return q.version === 4 && q.size === 33 && q.modules[0][0] === true && q.modules[1][1] === false && q.modules[2][2] === true && q.modules[q.size - 8][8] === true;
    });
    t("Texto de más de 213 bytes se rechaza con aviso", function () {
      try { encode(new Array(215).join("a")); return false; } catch (e) { return /muy largo/.test(e.message); }
    });
    t("SVG con marco blanco y rectángulos oscuros", function () {
      var svg = toSvg(encode("RA"), { titulo: "Prueba <QR>" });
      return /^<svg /.test(svg) && svg.indexOf('aria-label="Prueba &lt;QR&gt;"') > 0 && /h1v1h-1z/.test(svg);
    });
    return out;
  }

  var api = { version: VERSION, encode: encode, toSvg: toSvg, selfTest: selfTest };
  if (typeof module === "object" && module.exports) module.exports = api;
  root.RAQR = api;
})(typeof window !== "undefined" ? window : this);
