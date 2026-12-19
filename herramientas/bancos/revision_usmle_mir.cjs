// Genera la hoja de revisión clínica del médico para USMLE Assist o MIR Assist.
// Uso: node herramientas/bancos/revision_usmle_mir.cjs <usmle|mir>
// Salida: docs/revision-<app>/LEEME.md y un .md por banco en modo solo lectura sobre apps/<app>/data/.
const fs = require("fs");
const path = require("path");

const app = (process.argv[2] || "").toLowerCase();
if (!["usmle", "mir"].includes(app)) {
  console.error("Uso: node herramientas/bancos/revision_usmle_mir.cjs <usmle|mir>");
  process.exit(1);
}

const ROOT = path.resolve(__dirname, "..", "..");
const SRC = path.join(ROOT, "apps", app, "data");
const OUT = path.join(ROOT, "docs", "revision-" + app);
const APP_LABEL = app === "usmle" ? "USMLE Assist" : "MIR Assist";
const LETRAS = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"];
const PP = /POR PRECISAR/;

const leerJson = (filePath) => JSON.parse(fs.readFileSync(filePath, "utf8"));
const fmtEstado = (j) => {
  if (j.estado === "aprobado") return "Aprobado" + (j.aprobado ? " " + j.aprobado : "");
  if (j.estado === "en_revision") return "En revisión";
  return "Borrador";
};

const ix = leerJson(path.join(SRC, "manifest-index.json"));
fs.mkdirSync(OUT, { recursive: true });

const pend = [];
const filas = [];
let totCasos = 0;
let totPreguntas = 0;
let totPerlas = 0;

for (const b of ix.bancos || []) {
  const j = leerJson(path.join(SRC, b.archivo));
  const slug = b.archivo.replace(/\.json$/, "");
  const titulo = j.titulo || b.archivo;
  const anota = (donde, texto) => {
    const val = String(texto || "");
    if (PP.test(val)) pend.push({ slug, titulo, donde, texto: val });
  };

  const antesPend = pend.length;
  const L = [];
  L.push("# " + titulo);
  L.push("");

  if (b.tipo === "casos") {
    const casos = j.casos || j.casos_seriados || [];
    let nPreg = 0;
    for (const c of casos) nPreg += (c.reactivos || c.preguntas || []).length;
    totCasos += casos.length;
    totPreguntas += nPreg;

    L.push(
      "**Módulo:** " + (j.modulo || b.modulo || "—") +
      " · **Estado:** " + fmtEstado(j) +
      " · **Archivo:** `apps/" + app + "/data/" + b.archivo + "`" +
      " · **Casos:** " + casos.length +
      " · **Preguntas:** " + nPreg
    );
    L.push("");
    L.push("[← Volver al índice](LEEME.md)");

    casos.forEach((c, idx) => {
      const taxo = app === "usmle"
        ? "**Disciplina:** " + (c.disciplina || "—") + " · **Sistema:** " + (c.sistema || "—") + " · **Step:** " + (c.step || "—")
        : "**Área:** " + (c.area || "—") + " · **Asignatura:** " + (c.asignatura || "—");
      L.push("");
      L.push("## " + (idx + 1) + ". " + c.id + " — " + (c.subtema || ""));
      L.push("");
      L.push(
        taxo +
        " · **Guía:** " + (c.guia_ref || "—") +
        " · **Etiquetas:** " + ((c.etiquetas && c.etiquetas.length) ? c.etiquetas.join(", ") : "—")
      );
      if (app === "usmle" && c.fuentes?.length) {
        L.push("", c.fuentes.map((url) => "[" + new URL(url).hostname + "](" + url + ")").join(" · "));
      }
      anota(c.id + " · guia_ref", c.guia_ref);
      anota(c.id + " · viñeta", c.vineta);
      L.push("");
      L.push("> " + String(c.vineta || "").replace(/\r?\n/g, "\n> "));

      (c.reactivos || c.preguntas || []).forEach((r) => {
        L.push("");
        L.push("### " + r.id + (r.enfoque ? " (" + r.enfoque + ")" : ""));
        L.push("");
        L.push("**" + r.pregunta + "**");
        anota(r.id + " · pregunta", r.pregunta);
        L.push("");

        const opciones = r.opciones || [];
        const distractoresIdx = [];
        opciones.forEach((op, oIdx) => {
          const esOk = oIdx === r.correcta;
          if (!esOk) distractoresIdx.push(oIdx);
          L.push("- " + (esOk ? "✅ " : "") + "**" + (LETRAS[oIdx] || String(oIdx + 1)) + ")** " + op);
          anota(r.id + " · opción " + (LETRAS[oIdx] || String(oIdx + 1)), op);
        });

        L.push("");
        L.push("**Explicación:** " + (r.explicacion || ""));
        anota(r.id + " · explicación", r.explicacion);

        const desc = r.descarte_distractores || [];
        if (distractoresIdx.length && desc.length) {
          L.push("");
          L.push("**Descarte de distractores:**");
          distractoresIdx.forEach((oIdx, k) => {
            const txt = desc[k] || "";
            if (!txt) return;
            const letra = LETRAS[oIdx] || String(oIdx + 1);
            L.push("- **" + letra + "):** " + txt);
            anota(r.id + " · descarte " + letra, txt);
          });
        }
      });
    });

    L.push("");
    L.push("[← Volver al índice](LEEME.md)");
    fs.writeFileSync(path.join(OUT, slug + ".md"), L.join("\n") + "\n", "utf8");

    const nPendBanco = pend.length - antesPend;
    filas.push(
      "| `" + b.archivo + "` [" + titulo + "](" + slug + ".md) | " +
      fmtEstado(j) + " | " +
      casos.length + " | " +
      nPreg + " | " +
      "— | " +
      nPendBanco + " |"
    );
  } else {
    const perlas = j.perlas || [];
    const mazos = j.mazos || [];
    totPerlas += perlas.length;

    L.push(
      "**Módulo:** " + (j.modulo || b.modulo || "—") +
      " · **Estado:** " + fmtEstado(j) +
      " · **Archivo:** `apps/" + app + "/data/" + b.archivo + "`" +
      " · **Perlas:** " + perlas.length +
      " · **Mazos:** " + mazos.length
    );
    L.push("");
    L.push("[← Volver al índice](LEEME.md)");

    const porMazo = new Map();
    for (const m of mazos) porMazo.set(m.id, []);
    for (const p of perlas) {
      if (!porMazo.has(p.mazo)) porMazo.set(p.mazo, []);
      porMazo.get(p.mazo).push(p);
    }

    for (const m of mazos) {
      const lista = porMazo.get(m.id) || [];
      L.push("");
      L.push("## " + m.nombre + " (" + lista.length + ")");
      if (m.descripcion) {
        L.push("");
        L.push("_" + m.descripcion + "_");
      }
      L.push("");
      lista.forEach((p) => {
        L.push("- **" + p.id + ".** " + p.f + " → " + p.r + " _(Ref.: " + (p.ref || "—") + ")_");
        anota(p.id + " · frente", p.f);
        anota(p.id + " · reverso", p.r);
        anota(p.id + " · ref", p.ref);
      });
    }

    L.push("");
    L.push("[← Volver al índice](LEEME.md)");
    fs.writeFileSync(path.join(OUT, slug + ".md"), L.join("\n") + "\n", "utf8");

    const nPendBanco = pend.length - antesPend;
    filas.push(
      "| `" + b.archivo + "` [" + titulo + "](" + slug + ".md) | " +
      fmtEstado(j) + " | " +
      "0 | " +
      "0 | " +
      perlas.length + " perlas (" + mazos.length + " mazos) | " +
      nPendBanco + " |"
    );
  }
}

const I = [];
I.push("# Revisión de " + APP_LABEL + " · Banco completo");
I.push("");
I.push("Hoja generada desde el contenido publicado con `node herramientas/bancos/revision_usmle_mir.cjs " + app + "`. No se edita a mano: si cambian los JSON, se vuelve a generar.");
I.push("");
I.push("## Cómo aprobar");
I.push("1. Abra cada banco en la tabla inferior y revise viñetas, opciones (la correcta lleva ✅), explicaciones, descarte de distractores y referencias.");
I.push("2. Siga los criterios de `docs/GUIA-REVISORES.md` y `docs/PLAN-MAESTRO.md` (sección b). No apruebe ni oculte marcas `POR PRECISAR` sin fuente primaria verificable.");
I.push("3. Responda en el chat indicando aprobación o cambios requeridos. Solo el Dr. Garduño pasa un banco de «Borrador» / «En revisión» a «Aprobado» con fila en `docs/DECISIONES-MEDICO.md`.");
I.push("");
I.push("## Resumen de bancos");
I.push("");
I.push("| Archivo | Estado | Casos | Preguntas | Perlas | POR PRECISAR |");
I.push("|---|---|---|---|---|---|");
filas.forEach((f) => I.push(f));
I.push("| **Total** | — | **" + totCasos + "** | **" + totPreguntas + "** | **" + totPerlas + "** | **" + pend.length + "** |");
I.push("");
I.push("## Todo lo marcado «POR PRECISAR» (" + pend.length + ")");

let ultSlug = "";
pend.forEach((p) => {
  if (p.slug !== ultSlug) {
    I.push("");
    I.push("### [" + p.titulo + "](" + p.slug + ".md)");
    ultSlug = p.slug;
  }
  I.push("- **" + p.donde + ":** " + p.texto);
});
I.push("");

fs.writeFileSync(path.join(OUT, "LEEME.md"), I.join("\n") + "\n", "utf8");
console.log(
  "Generado: docs/revision-" + app + "/ · " +
  (ix.bancos || []).length + " bancos · " +
  totCasos + " casos · " +
  totPreguntas + " preguntas · " +
  totPerlas + " perlas · " +
  pend.length + " POR PRECISAR"
);
