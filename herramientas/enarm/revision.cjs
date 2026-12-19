// Genera la hoja de revisión del médico para todo el banco de ENARM Assist.
// Uso: node herramientas/enarm/revision.cjs
// Salida: docs/revision-enarm/LEEME.md (índice, resumen, POR PRECISAR y cómo aprobar) y un .md por banco.
// Solo lee el contenido; nunca lo modifica. Se vuelve a generar cada vez que cambien los JSON.
const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "..", "..");
const SRC = path.join(ROOT, "apps", "enarm", "data");
const OUT = path.join(ROOT, "docs", "revision-enarm");
const LETRAS = ["A", "B", "C", "D"];
const PP = /POR PRECISAR/;

const leerJson = (filePath) => JSON.parse(fs.readFileSync(filePath, "utf8"));
const fmtEstado = (j) => {
  if (j.estado === "aprobado") return "Aprobado" + (j.aprobado ? " " + j.aprobado : "");
  if (j.estado === "en_revision") return "En revisión";
  return "Borrador";
};

const ix = leerJson(path.join(SRC, "manifest-index.json"));
fs.mkdirSync(OUT, { recursive: true });

const pend = []; // { slug, titulo, donde, texto }
const filas = [];
const titulos = {};
let totCasos = 0;
let totReactivos = 0;
let totIngles = 0;
let totFacil = 0;
let totMedia = 0;
let totDificil = 0;
let totPerlas = 0;

for (const b of ix.bancos || []) {
  const j = leerJson(path.join(SRC, b.archivo));
  const slug = b.archivo.replace(/\.json$/, "");
  const titulo = j.titulo || b.archivo;
  titulos[slug] = titulo;

  const anota = (donde, texto) => {
    const val = String(texto || "");
    if (PP.test(val)) pend.push({ slug, titulo, donde, texto: val });
  };

  const antesPend = pend.length;
  const L = [];
  L.push("# " + titulo);
  L.push("");

  if (b.tipo === "casos") {
    const casos = j.casos_seriados || [];
    let nReact = 0;
    let nIng = 0;
    let dF = 0;
    let dM = 0;
    let dD = 0;
    for (const c of casos) {
      const rs = c.reactivos || [];
      nReact += rs.length;
      if (c.idioma === "en") nIng += rs.length;
      for (const r of rs) {
        if (r.dificultad === "facil") dF++;
        else if (r.dificultad === "media") dM++;
        else if (r.dificultad === "dificil") dD++;
      }
    }
    totCasos += casos.length;
    totReactivos += nReact;
    totIngles += nIng;
    totFacil += dF;
    totMedia += dM;
    totDificil += dD;

    L.push(
      "**Módulo:** " + (j.modulo || b.modulo || "—") +
      " · **Estado:** " + fmtEstado(j) +
      " · **Archivo:** `apps/enarm/data/" + b.archivo + "`" +
      " · **Casos:** " + casos.length +
      " · **Reactivos:** " + nReact +
      " · **F/M/D:** " + dF + "/" + dM + "/" + dD +
      " · **Inglés:** " + nIng
    );
    L.push("");
    L.push("[← Volver al índice](LEEME.md)");

    casos.forEach((c, idx) => {
      L.push("");
      L.push("## " + (idx + 1) + ". " + c.id + " — " + (c.subtema || ""));
      L.push("");
      L.push(
        "**Troncal:** " + (c.troncal || "—") +
        " · **Idioma:** " + (c.idioma || "es") +
        " · **GPC:** " + (c.gpc_ref || "—") +
        " · **NOM:** " + (c.nom_ref || "—") +
        " · **Enlace Assist:** " + (c.enlace_assist || "—") +
        " · **Etiquetas:** " + ((c.etiquetas && c.etiquetas.length) ? c.etiquetas.join(", ") : "—")
      );
      if (c.origen) {
        L.push("", "Viñeta y primer reactivo adaptados de [Resident Study · " + c.origen.pregunta + "](../../" + c.origen.ruta + ").");
      }
      if (c.fuentes?.length) {
        L.push("", c.fuentes.map((url) => "[" + new URL(url).hostname + "](" + url + ")").join(" · "));
      }
      anota(c.id + " · gpc_ref", c.gpc_ref);
      anota(c.id + " · nom_ref", c.nom_ref);
      anota(c.id + " · viñeta", c.vineta);
      L.push("");
      L.push("> " + String(c.vineta || "").replace(/\r?\n/g, "\n> "));

      (c.reactivos || []).forEach((r) => {
        L.push("");
        L.push("### " + r.id + " (" + (r.enfoque || "—") + " · " + (r.dificultad || "—") + ")");
        L.push("");
        L.push("**" + r.pregunta + "**");
        anota(r.id + " · pregunta", r.pregunta);
        L.push("");

        const opciones = r.opciones || [];
        const distractoresIdx = [];
        opciones.forEach((op, oIdx) => {
          const esOk = oIdx === r.correcta;
          if (!esOk) distractoresIdx.push(oIdx);
          L.push("- " + (esOk ? "✅ " : "") + "**" + LETRAS[oIdx] + ")** " + op);
          anota(r.id + " · opción " + LETRAS[oIdx], op);
        });

        L.push("");
        L.push("**Explicación:** " + (r.explicacion || ""));
        anota(r.id + " · explicación", r.explicacion);

        const desc = r.descarte_distractores || [];
        if (distractoresIdx.length) {
          L.push("");
          L.push("**Descarte de distractores:**");
          distractoresIdx.forEach((oIdx, k) => {
            const txt = desc[k] || "";
            L.push("- **" + LETRAS[oIdx] + "):** " + txt);
            anota(r.id + " · descarte " + LETRAS[oIdx], txt);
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
      nReact + " | " +
      "F/M/D " + dF + "/" + dM + "/" + dD + (nIng ? " (" + nIng + " inglés)" : "") + " | " +
      nPendBanco + " |"
    );
  } else {
    const perlas = j.perlas || [];
    const mazos = j.mazos || [];
    totPerlas += perlas.length;

    L.push(
      "**Módulo:** " + (j.modulo || b.modulo || "—") +
      " · **Estado:** " + fmtEstado(j) +
      " · **Archivo:** `apps/enarm/data/" + b.archivo + "`" +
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
I.push("# Revisión de ENARM Assist · Banco completo");
I.push("");
I.push("Hoja generada desde el contenido publicado con `node herramientas/enarm/revision.cjs`. No se edita a mano: si cambian los JSON, se vuelve a generar.");
I.push("");
I.push("## Cómo aprobar");
I.push("1. Abra cada banco en la tabla inferior y revise viñetas, opciones (la correcta lleva ✅), explicaciones, descarte de distractores y referencias.");
I.push("2. Siga los criterios de `docs/GUIA-REVISORES.md` y `docs/PLAN-MAESTRO.md` (sección b). No apruebe ni oculte marcas `POR PRECISAR` sin fuente primaria verificable.");
I.push("3. Responda en el chat indicando aprobación o cambios requeridos (por ejemplo: «Apruebo mi-alto-rendimiento» o «Cambiar reactivo X: …»). Solo el Dr. Garduño pasa un banco de «Borrador» / «En revisión» a «Aprobado» con fila en `docs/DECISIONES-MEDICO.md`.");
I.push("");
I.push("## Resumen de bancos");
I.push("");
I.push("| Archivo | Estado | Casos | Reactivos | Detalle (F/M/D o Perlas) | POR PRECISAR |");
I.push("|---|---|---|---|---|---|");
filas.forEach((f) => I.push(f));
I.push(
  "| **Total** | — | **" + totCasos + "** | **" + totReactivos + "** | " +
  "**F/M/D " + totFacil + "/" + totMedia + "/" + totDificil + " · " + totIngles + " inglés · " + totPerlas + " perlas** | " +
  "**" + pend.length + "** |"
);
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
  "Generado: docs/revision-enarm/ · " +
  (ix.bancos || []).length + " bancos · " +
  totCasos + " casos · " +
  totReactivos + " reactivos (" + totIngles + " inglés) · " +
  totPerlas + " perlas · " +
  pend.length + " POR PRECISAR"
);
