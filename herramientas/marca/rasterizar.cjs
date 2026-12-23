// node herramientas/marca/rasterizar.cjs <trabajo> <raiz>   SVG -> PNG con Chrome (necesita playwright en NODE_PATH y CHROME_PATH)
"use strict";
const fs = require("fs"), path = require("path"); const { chromium } = require("playwright");
const [trab, raiz] = process.argv.slice(2);
(async () => {
  const lista = JSON.parse(fs.readFileSync(path.join(trab, "lista.json"), "utf8"));
  const b = await chromium.launch(process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : {});
  const p = await b.newPage({ viewport: { width: 512, height: 512 }, deviceScaleFactor: 1 });
  for (const { svg, png, lado } of lista) {
    const u = "data:image/svg+xml;base64," + fs.readFileSync(path.join(trab, svg)).toString("base64");
    await p.setContent(`<style>*{margin:0}html,body{background:transparent}img{display:block;width:${lado}px;height:${lado}px}</style><img src="${u}">`);
    await p.evaluate(() => document.images[0].decode());
    const f = path.join(raiz, png); fs.mkdirSync(path.dirname(f), { recursive: true });
    await p.screenshot({ path: f, omitBackground: true, clip: { x: 0, y: 0, width: lado, height: lado } });
  }
  await b.close(); console.log(lista.length + " PNG listos");
})();
