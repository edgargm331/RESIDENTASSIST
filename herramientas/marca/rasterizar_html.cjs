// node rasterizar_html.cjs <ancho> <alto> <escala> <archivo.html=salida.png> [...]   HTML -> PNG con Chrome
"use strict";
const path = require("path"), fs = require("fs"); const { pathToFileURL } = require("url"); const { chromium } = require("playwright");
const [w, h, k, ...pares] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch(process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : {});
  const p = await b.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: +k });
  for (const par of pares) { const i = par.lastIndexOf("="), a = par.slice(0, i), s = par.slice(i + 1);
    await p.goto(pathToFileURL(path.resolve(a)).href); await p.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map((x) => x.decode().catch(() => {}))); });
    fs.mkdirSync(path.dirname(path.resolve(s)), { recursive: true }); await p.screenshot({ path: s, clip: { x: 0, y: 0, width: +w, height: +h } }); console.log(s); }
  await b.close();
})();
