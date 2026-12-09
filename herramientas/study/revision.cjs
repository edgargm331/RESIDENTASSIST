// Genera la hoja de revisión del médico para un módulo de Resident Study.
// Uso: node herramientas/study/revision.cjs [modulo=tyo]
// Salida: docs/revision-study-<modulo>/LEEME.md (índice, POR PRECISAR y cómo aprobar) y un .md por tema.
// Solo lee el contenido; nunca lo modifica. Se vuelve a correr cada vez que cambie el contenido.
const fs = require("fs");
const path = require("path");

const mod = process.argv[2] || "tyo";
const ROOT = path.resolve(__dirname, "..", "..");
const SRC = path.join(ROOT, "apps", "study", "contenido", mod);
const OUT = path.join(ROOT, "docs", "revision-study-" + mod);
const LETRAS = ["A", "B", "C", "D"];
const PP = /POR PRECISAR/;

const temario = JSON.parse(fs.readFileSync(path.join(SRC, "temario.json"), "utf8"));
fs.mkdirSync(OUT, { recursive: true });

const pend = []; // {slug, titulo, donde, texto}
const filas = [];
let n = 0;

for (const u of temario.unidades) {
  for (const slug of u.temas) {
    n++;
    const t = JSON.parse(fs.readFileSync(path.join(SRC, slug + ".json"), "utf8"));
    const anota = (donde, texto) => { if (PP.test(String(texto))) pend.push({ slug, titulo: t.titulo, donde, texto: String(texto) }); };
    const L = [];
    L.push("# " + n + ". " + t.titulo);
    L.push("");
    L.push("**Año:** " + t.anio + " · **Tiempo:** " + (t.minutos || "—") + " min · **Estado:** " + (t.estado === "aprobado" ? "aprobado " + t.aprobado : (t.estado === "en_revision" ? "en revisión" : "borrador")) + " · **Archivo:** `apps/study/contenido/" + mod + "/" + slug + ".json`");
    L.push("");
    L.push("[← Volver al índice](LEEME.md)");
    L.push("");
    L.push("## Guías citadas");
    t.guias.forEach((g, i) => { var ref = g.nombre + " (" + g.anio + ")" + (g.url ? " — " + g.url : ""); L.push("- " + ref); anota("guías " + (i + 1), ref); });
    L.push("");
    L.push("## Resumen");
    L.push("");
    L.push(t.resumen.intro); anota("introducción", t.resumen.intro);
    t.resumen.secciones.forEach((s) => {
      L.push(""); L.push("### " + s.titulo);
      s.puntos.forEach((p, i) => { L.push("- " + p); anota("resumen · " + s.titulo + " · punto " + (i + 1), p); });
    });
    if (t.resumen.perlas && t.resumen.perlas.length) {
      L.push(""); L.push("### Perlas");
      t.resumen.perlas.forEach((p, i) => { L.push("- " + p); anota("perla " + (i + 1), p); });
    }
    if (t.novedades && t.novedades.length) {
      L.push(""); L.push("### Qué cambió");
      t.novedades.forEach((x) => { L.push("- **" + x.anio + ":** " + x.texto); anota("novedades", x.texto); });
    }
    L.push(""); L.push("## Tarjetas (" + t.tarjetas.length + ")"); L.push("");
    t.tarjetas.forEach((c) => { L.push("- **" + c.id + ".** " + c.f + " → " + c.r); anota("tarjeta " + c.id, c.f + " → " + c.r); });
    L.push(""); L.push("## Preguntas (" + t.preguntas.length + ")");
    t.preguntas.forEach((p) => {
      L.push(""); L.push("### " + p.id);
      if (p.caso) { L.push(p.caso); L.push(""); anota("pregunta " + p.id + " · viñeta", p.caso); }
      L.push("**" + p.pregunta + "**"); L.push("");
      p.opciones.forEach((o, j) => {
        L.push("- " + (o.ok ? "✅ " : "") + "**" + LETRAS[j] + ")** " + o.t);
        L.push("  - _" + o.e + "_");
        anota("pregunta " + p.id + " · opción " + LETRAS[j], o.t + " — " + o.e);
      });
    });
    L.push(""); L.push("## Caso interactivo: " + t.caso.titulo);
    const nodos = t.caso.nodos;
    const orden = [t.caso.inicio].concat(Object.keys(nodos).filter((k) => k !== t.caso.inicio));
    orden.forEach((k) => {
      const nd = nodos[k];
      L.push(""); L.push("### Nodo `" + k + "`" + (k === t.caso.inicio ? " (inicio)" : "") + (nd.fin ? " (final)" : ""));
      L.push(nd.texto); anota("caso · nodo " + k, nd.texto);
      (nd.opciones || []).forEach((o) => {
        L.push("- " + (o.ok ? "✅ " : "❌ ") + o.t + " → `" + o.ir + "`");
        L.push("  - _" + o.fb + "_");
        anota("caso · nodo " + k + " · opción", o.t + " — " + o.fb);
      });
    });
    L.push(""); L.push("[← Volver al índice](LEEME.md)"); L.push("");
    fs.writeFileSync(path.join(OUT, slug + ".md"), L.join("\n") + (mod === "tyo" ? "" : "\n"));
    const cuenta = pend.filter((x) => x.slug === slug).length;
    filas.push("| " + n + " | [" + t.titulo + "](" + slug + ".md) | " + t.anio + " | " + (t.estado === "aprobado" ? "Aprobado " + t.aprobado : (t.estado === "en_revision" ? "En revisión" : "Borrador")) + " | " + cuenta + " |");
  }
}

const I = [];
I.push("# Revisión de Resident Study · " + temario.nombre);
I.push("");
I.push("Hoja generada desde el contenido publicado con `node herramientas/study/revision.cjs " + mod + "`. No se edita a mano: si cambia el contenido, se vuelve a generar.");
I.push("");
I.push("## Cómo aprobar");
I.push("1. Abra cada tema (tabla de abajo) y léalo de arriba abajo. Las respuestas correctas llevan ✅.");
I.push("2. Responda en el chat, por ejemplo: «Apruebo fractura-cadera» o «Apruebo fractura-cadera con estos cambios: …».");
I.push("3. Con su aprobación escrita, el tema pasa de «Borrador» / «En revisión» a «Aprobado» con la fecha, y la app lo muestra así.");
I.push("");
I.push("## Temas");
I.push("");
I.push("| # | Tema | Año | Estado | POR PRECISAR |");
I.push("|---|---|---|---|---|");
filas.forEach((f) => I.push(f));
if (mod === "tyo") {
  I.push("");
  I.push("## Decisiones del autor (resueltas el 5 dic 2026)");
  I.push("1. **Síndrome compartimental:** se enseña la extremidad **a la altura del corazón** (el texto de BOAST 2025 dice «limb elevated»; el autor eligió la enseñanza clásica).");
  I.push("2. **Casos interactivos:** si el residente se equivoca y después corrige, la corrección **no cuenta como acierto** (Resident Study v0.1.1).");
}
I.push("");
I.push("## Todo lo marcado «POR PRECISAR» (" + pend.length + ")");
let ult = "";
pend.forEach((p) => {
  if (p.slug !== ult) { I.push(""); I.push("### [" + p.titulo + "](" + p.slug + ".md)"); ult = p.slug; }
  I.push("- **" + p.donde + ":** " + p.texto);
});
I.push("");
fs.writeFileSync(path.join(OUT, "LEEME.md"), I.join("\n") + (mod === "tyo" ? "" : "\n"));
console.log("Generado: docs/revision-study-" + mod + "/ · " + n + " temas · " + pend.length + " POR PRECISAR");
