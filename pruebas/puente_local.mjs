// Puente real (index.js de tyoassist-v29) en :8788 con IA simulada, para el Hub servido en http://localhost:8111.
// Uso: PUENTE_JS=/ruta/a/tyoassist-v29/index.js node pruebas/puente_local.mjs
import http from "node:http";
import { fileURLToPath, pathToFileURL } from "node:url";
const PUENTE_JS = process.env.PUENTE_JS || fileURLToPath(new URL("../../tyoassist-v29/index.js", import.meta.url));
const { default: worker } = await import(pathToFileURL(PUENTE_JS).href);
const calls = [];
const AI = { async run(model, input) {
  const sys = (input.messages || []).filter((m) => m.role === "system").map((m) => String(m.content)).join(" ");
  const img = JSON.stringify(input).includes("image_url");
  calls.push({ model: model.split("/").pop(), img, esp: (sys.match(/Especialidad: ([^(.]+)/) || [])[1] || "" });
  if (model.includes("whisper")) return { text: "dictado" };
  return { response: img ? JSON.stringify({ hallazgos: "sin datos", tejidos_blandos: "normal" }) : "Nota pulida por IA (" + ((sys.match(/Especialidad: ([^(.]+)/) || [])[1] || "sin especialidad").trim() + ")." };
} };
const env = { APP_ACCESS_TOKEN: "token-ra-prueba-0123456789", ALLOWED_ORIGINS: "http://localhost:8111", AI };
http.createServer(async (req, res) => {
  if (req.url === "/__calls") { res.end(JSON.stringify(calls)); return; }
  const chunks = []; for await (const c of req) chunks.push(c);
  const body = Buffer.concat(chunks);
  const r = await worker.fetch(new Request("http://localhost:8788" + req.url, { method: req.method, headers: req.headers, body: ["GET", "HEAD"].includes(req.method) ? undefined : body }), env);
  res.writeHead(r.status, Object.fromEntries(r.headers)); res.end(Buffer.from(await r.arrayBuffer()));
}).listen(8788, () => console.log("puente local en :8788"));
