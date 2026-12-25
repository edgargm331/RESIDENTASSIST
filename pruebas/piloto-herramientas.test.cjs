// Pruebas unitarias e integridad para herramientas de piloto cerrado (Fase 1-E)
// y revisión/aprobación clínica determinística (Fase 1-B).
// Correr: node --test pruebas/piloto-herramientas.test.cjs
const test = require("node:test");
const assert = require("node:assert");
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");
const { execFileSync } = require("node:child_process");
const { pathToFileURL } = require("node:url");

const ROOT = path.resolve(__dirname, "..");
const CONSOLIDAR_PATH = path.join(ROOT, "herramientas", "piloto", "consolidar_piloto.mjs");
const APROBAR_PATH = path.join(ROOT, "herramientas", "aprobar_contenido.mjs");
const AUDITAR_PATH = path.join(ROOT, "herramientas", "auditar_por_precisar.mjs");

function importMjs(filePath) {
  return import(pathToFileURL(filePath).href);
}

function makeTempDir(prefix) {
  return fs.mkdtempSync(path.join(os.tmpdir(), prefix));
}

function runCliExpectFail(scriptPath, args) {
  try {
    execFileSync(process.execPath, [scriptPath, ...args], { cwd: ROOT, stdio: "pipe" });
    assert.fail(`Se esperaba fallo al ejecutar ${path.basename(scriptPath)} ${args.join(" ")}`);
  } catch (err) {
    assert.notStrictEqual(err.status, 0);
    return (err.stderr ? err.stderr.toString("utf8") : "") + (err.stdout ? err.stdout.toString("utf8") : "");
  }
}

test("consolidar_piloto.mjs: cálculo de semanas ISO (incluye cruce 2026-W53 → 2027-W01) y validación anti-PII", async () => {
  const mod = await importMjs(CONSOLIDAR_PATH);

  assert.strictEqual(mod.mondayOfIsoWeek("2025-W53"), null);
  assert.strictEqual(mod.mondayOfIsoWeek("2026-W53").toISOString().slice(0, 10), "2026-12-28");
  assert.strictEqual(mod.mondayOfIsoWeek("2027-W01").toISOString().slice(0, 10), "2027-01-04");

  assert.strictEqual(
    mod.maxConsecutiveIsoWeeks(["2027-W01", "2026-W52", "2026-W51", "2026-W53", "2026-W52"]),
    4
  );
  assert.strictEqual(mod.maxConsecutiveIsoWeeks(["2026-W01", "2026-W02", "2026-W04"]), 2);

  const curpBad = mod.validatePilotReport({
    formato: "ra-piloto-resumen",
    semanas: { "2026-W49": { dias_distintos: 3, acciones: 5, activo: true } },
    nota_extra: "ABCD900101HDFRRL09"
  });
  assert.strictEqual(curpBad.ok, false);

  const keyBad = mod.validatePilotReport({
    formato: "ra-piloto-resumen",
    semanas: { "2026-W49": { dias_distintos: 2, acciones: 2, activo: true } },
    proxy_token: "secreto"
  });
  assert.strictEqual(keyBad.ok, false);

  const fmtBad = mod.validatePilotReport({ formato: "otro", semanas: {} });
  assert.strictEqual(fmtBad.ok, false);

  const ok = mod.validatePilotReport({
    formato: "ra-piloto-resumen",
    semanas: {
      "2026-W49": { dias_distintos: 1, acciones: 2, activo: true }, // debe recalcularse a false
      "2026-W50": { dias_distintos: 1, acciones: 3, activo: false } // debe recalcularse a true
    }
  });
  assert.strictEqual(ok.ok, true);
  assert.deepStrictEqual(ok.normalized.activeWeeks, ["2026-W50"]);
});

test("consolidar_piloto.mjs: consolida cohorte de 10 activos >=4 sem + 1 corto + 1 inválido sin filtrar nombres de archivo", async () => {
  const mod = await importMjs(CONSOLIDAR_PATH);
  const tmp = makeTempDir("ra-piloto-dir-");
  try {
    for (let i = 1; i <= 10; i++) {
      const payload = {
        formato: "ra-piloto-resumen",
        version: "1.0.0",
        modo: "manual-offline-sin-red",
        semanas: {
          "2026-W50": { dias_distintos: 2, acciones: 2, activo: true },
          "2026-W51": { dias_distintos: 3, acciones: 4, activo: true },
          "2026-W52": { dias_distintos: 1, acciones: 3, activo: true },
          "2026-W53": { dias_distintos: 2, acciones: 5, activo: true }
        },
        apps: { mg: 2, tyo: 1 },
        scribe: { texto: 3, audio_whisper: 2, insertado: 4 },
        receta: { emitidas: 1, notas_importadas: 2 },
        estudio: { temas_vistos: 1, reactivos: 10, simulacros: 1 },
        feedback: [{ semana: "2026-W53", tiempo_min: 30, notas_sin_error: 4, bugs: 0 }]
      };
      fs.writeFileSync(path.join(tmp, `colega_${String(i).padStart(2, "0")}_secreto.json`), JSON.stringify(payload), "utf8");
    }

    fs.writeFileSync(
      path.join(tmp, "colega_11_corto.json"),
      JSON.stringify({
        formato: "ra-piloto-resumen",
        semanas: {
          "2026-W50": { dias_distintos: 2, acciones: 2 },
          "2026-W51": { dias_distintos: 2, acciones: 2 }
        },
        apps: { mi: 5 },
        scribe: { texto: 1, audio_whisper: 0, insertado: 1 },
        receta: { emitidas: 2, notas_importadas: 0 },
        estudio: { temas_vistos: 0, reactivos: 5, simulacros: 0 },
        feedback: [{ semana: "2026-W51", tiempo_min: 15, notas_sin_error: 1, bugs: 1 }]
      }),
      "utf8"
    );

    fs.writeFileSync(
      path.join(tmp, "dr_juan_perez_correo.json"),
      JSON.stringify({ formato: "ra-piloto-resumen", semanas: {}, nota: "juan@ejemplo.com" }),
      "utf8"
    );

    const summary = mod.consolidatePilotDir(tmp, { minUsuarios: 10, minSemanasConsecutivas: 4 });
    assert.strictEqual(summary.participantes_validos, 11);
    assert.strictEqual(summary.participantes_rechazados, 1);
    assert.strictEqual(summary.usuarios_meta_4_semanas, 10);
    assert.strictEqual(summary.cumple_retencion, true);
    assert.deepStrictEqual(summary.scribe, { texto: 31, audio_whisper: 20, insertado: 41 });
    assert.deepStrictEqual(summary.receta, { emitidas: 12, notas_importadas: 20 });
    assert.deepStrictEqual(summary.estudio, { temas_vistos: 10, reactivos: 105, simulacros: 10 });
    assert.deepStrictEqual(summary.feedback, {
      tiempo_min_total: 315,
      notas_sin_error_total: 41,
      incidentes_reportados_total: 1,
      semanas_con_feedback: 11
    });

    const md = mod.formatMarkdownReport(summary);
    assert.match(md, /\| P01 \|/);
    assert.match(md, /\| P11 \|/);
    assert.doesNotMatch(md, /colega_01_secreto|dr_juan_perez|juan@ejemplo\.com/);

    const cliJson = JSON.parse(execFileSync(process.execPath, [CONSOLIDAR_PATH, tmp, "--json"], { cwd: ROOT, encoding: "utf8" }));
    assert.strictEqual(cliJson.cumple_retencion, true);

    runCliExpectFail(CONSOLIDAR_PATH, [path.join(tmp, "no-existe")]);
  } finally {
    fs.rmSync(tmp, { recursive: true, force: true });
  }
});

test("aprobar_contenido.mjs: dry-run por defecto, candados POR PRECISAR/fecha/fila/autor y preservación de formato en directorio temporal", async () => {
  const mod = await importMjs(APROBAR_PATH);
  const tmp = makeTempDir("ra-aprobar-");
  try {
    const studyDir = path.join(tmp, "apps", "study", "contenido", "tyo");
    const enarmDir = path.join(tmp, "apps", "enarm", "data");
    const mirDir = path.join(tmp, "apps", "mir", "data");
    fs.mkdirSync(studyDir, { recursive: true });
    fs.mkdirSync(enarmDir, { recursive: true });
    fs.mkdirSync(mirDir, { recursive: true });

    const temaConPpPath = path.join(studyDir, "tema-pp.json");
    const temaLimpioPath = path.join(studyDir, "tema-limpio.json");
    const enarmPath = path.join(enarmDir, "banco-test.json");
    const mirPath = path.join(mirDir, "cx.json");

    const temaConPpOrig = JSON.stringify({
      esquema: 1,
      slug: "tema-pp",
      titulo: "Tema con pendiente",
      estado: "en_revision",
      aprobado: null,
      resumen: { intro: "Cita POR PRECISAR" }
    }, null, 2) + "\n";

    const temaLimpioOrig = JSON.stringify({
      esquema: 1,
      slug: "tema-limpio",
      titulo: "Tema limpio",
      estado: "en_revision",
      aprobado: null,
      resumen: { intro: "Todo citado." }
    }, null, 2) + "\n";

    const enarmOrig = JSON.stringify({
      schema_version: "1.1",
      modulo: "cx",
      estado: "borrador",
      aprobado: null
    }, null, 2) + "\n";

    const mirOrig = JSON.stringify({
      schema_version: "1.0",
      modulo: "cx",
      estado: "borrador",
      aprobado: null
    }, null, 1) + "\n";

    fs.writeFileSync(temaConPpPath, temaConPpOrig, "utf8");
    fs.writeFileSync(temaLimpioPath, temaLimpioOrig, "utf8");
    fs.writeFileSync(path.join(enarmDir, "manifest-index.json"), JSON.stringify({ bancos: [{ archivo: "banco-test.json" }] }), "utf8");
    fs.writeFileSync(enarmPath, enarmOrig, "utf8");
    fs.writeFileSync(path.join(mirDir, "manifest-index.json"), JSON.stringify({ bancos: [{ archivo: "cx.json" }] }), "utf8");
    fs.writeFileSync(mirPath, mirOrig, "utf8");

    // 1. Dry-run no modifica archivo en disco
    const dryPlan = mod.planTransitions({
      root: tmp,
      estado: "aprobado",
      autor: "Dr. Edgar Leonardo Garduño Martínez",
      fecha: "2026-12-08",
      fila: "106",
      targets: [{ kind: "study", value: "tyo/tema-limpio" }]
    });
    assert.strictEqual(dryPlan.dryRun, true);
    const dryRes = mod.applyTransitions(dryPlan);
    assert.deepStrictEqual(dryRes.written, []);
    assert.strictEqual(fs.readFileSync(temaLimpioPath, "utf8"), temaLimpioOrig);

    // 2. Validaciones obligatorias
    assert.throws(() => mod.planTransitions({
      root: tmp,
      estado: "aprobado",
      fecha: "2026-12-08",
      fila: "106",
      targets: [{ kind: "study", value: "tyo/tema-limpio" }]
    }), /autor/i);

    assert.throws(() => mod.planTransitions({
      root: tmp,
      estado: "aprobado",
      autor: "Dr. Garduño",
      fecha: "2026-02-30",
      fila: "106",
      targets: [{ kind: "study", value: "tyo/tema-limpio" }]
    }), /fecha/i);

    assert.throws(() => mod.planTransitions({
      root: tmp,
      estado: "aprobado",
      autor: "Dr. Garduño",
      fecha: "2026-12-08",
      targets: [{ kind: "study", value: "tyo/tema-limpio" }]
    }), /fila/i);

    assert.throws(() => mod.planTransitions({
      root: tmp,
      estado: "en_revision",
      fila: "106",
      targets: [{ kind: "enarm", value: "banco-test.json" }]
    }), /en_revision/i);

    // 3. Bloqueo por POR PRECISAR y desbloqueo con bandera explícita
    assert.throws(() => mod.planTransitions({
      root: tmp,
      estado: "aprobado",
      autor: "Dr. Garduño",
      fecha: "2026-12-08",
      fila: "106",
      targets: [{ kind: "study", value: "tyo/tema-pp" }]
    }), /POR PRECISAR/);

    const applyPpPlan = mod.planTransitions({
      root: tmp,
      apply: true,
      permitirPorPrecisar: true,
      estado: "aprobado",
      autor: "Dr. Garduño",
      fecha: "2026-12-08",
      fila: "106",
      targets: [
        { kind: "study", value: "tyo/tema-pp" },
        { kind: "mir", value: "cx.json" }
      ]
    });
    mod.applyTransitions(applyPpPlan);

    const ppAfter = JSON.parse(fs.readFileSync(temaConPpPath, "utf8"));
    assert.strictEqual(ppAfter.estado, "aprobado");
    assert.strictEqual(ppAfter.aprobado, "2026-12-08");
    assert.strictEqual(ppAfter.resumen.intro, "Cita POR PRECISAR");
    assert.strictEqual("autor_responsable" in ppAfter, false);

    const mirRawAfter = fs.readFileSync(mirPath, "utf8");
    assert.match(mirRawAfter, /\n "schema_version": "1\.0",/);
    assert.strictEqual(JSON.parse(mirRawAfter).estado, "aprobado");

    // 4. Reversión a en_revision / borrador restablece aprobado: null
    const revertPlan = mod.planTransitions({
      root: tmp,
      apply: true,
      estado: "en_revision",
      fila: "106",
      targets: [{ kind: "study", value: "tyo/tema-pp" }]
    });
    mod.applyTransitions(revertPlan);
    const reverted = JSON.parse(fs.readFileSync(temaConPpPath, "utf8"));
    assert.strictEqual(reverted.estado, "en_revision");
    assert.strictEqual(reverted.aprobado, null);

    // 5. CLI dry-run exitoso (0) y CLI errores (!= 0)
    const cliDry = execFileSync(
      process.execPath,
      [APROBAR_PATH, "--root", tmp, "--estado", "aprobado", "--autor", "Dr. Garduño", "--fecha", "2026-12-08", "--fila", "106", "--study", "tyo/tema-limpio"],
      { cwd: ROOT, encoding: "utf8" }
    );
    assert.match(cliDry, /DRY-RUN/);
    assert.strictEqual(fs.readFileSync(temaLimpioPath, "utf8"), temaLimpioOrig);

    runCliExpectFail(APROBAR_PATH, ["--root", tmp, "--estado", "aprobado", "--autor", "Dr. Garduño", "--fecha", "2026-12-08", "--study", "tyo/tema-limpio"]);
    runCliExpectFail(APROBAR_PATH, ["--root", tmp, "--estado", "aprobado", "--autor", "Dr. Garduño", "--fecha", "2026-12-08", "--fila", "106", "--study", "tyo/tema-pp"]);
  } finally {
    fs.rmSync(tmp, { recursive: true, force: true });
  }
});

test("auditar_por_precisar.mjs, docs/INDICE-POR-PRECISAR.md, docs/GUIA-PILOTO.md y aprobaciones solo con fila del médico", async () => {
  const mod = await importMjs(AUDITAR_PATH);
  const report = mod.auditPorPrecisar(ROOT);

  assert.strictEqual(report.apps.length, 16);
  assert.strictEqual(report.study.modulos.length, 15);
  assert.strictEqual(report.study.totalTemas, 120);
  assert.strictEqual(report.study.temasEnRevision.length, 0);
  assert.strictEqual(report.bancos.apps.length, 3);
  assert.ok(report.totalGlobal > 0);

  for (const rel of ["docs/INDICE-POR-PRECISAR.md", "docs/GUIA-PILOTO.md"]) {
    const abs = path.join(ROOT, rel);
    assert.ok(fs.existsSync(abs), `falta ${rel}`);
    const txt = fs.readFileSync(abs, "utf8");
    assert.doesNotMatch(txt, /cenetec-difusion\.com/i);
    assert.doesNotMatch(txt, /\b(alert|confirm|prompt)\s*\(/);
  }

  const indice = fs.readFileSync(path.join(ROOT, "docs", "INDICE-POR-PRECISAR.md"), "utf8");
  assert.match(indice, /TABLERO-CONTENIDO\.md/);
  assert.match(indice, /revision-study-tyo\/LEEME\.md/);
  assert.match(indice, /revision-enarm\/LEEME\.md/);

  const guia = fs.readFileSync(path.join(ROOT, "docs", "GUIA-PILOTO.md"), "utf8");
  assert.match(guia, /Ver vista previa del resumen/);
  assert.match(guia, /consolidar_piloto\.mjs/);

  // Solo los módulos con fila explícita del médico pueden estar "aprobado";
  // cualquier otro aprobado sin fila en docs/DECISIONES-MEDICO.md hace fallar la prueba.
  const fechasPorModulo = {
    tyo: "2026-12-08",
    mi: "2026-12-09",
    cx: "2026-12-09",
    gyo: "2026-12-09",
    pedi: "2026-12-09",
    anest: "2026-12-09",
    mg: "2026-12-09",
    urg: "2026-12-09",
    derma: "2026-12-09",
    geri: "2026-12-09",
    oftalmo: "2026-12-09",
    orl: "2026-12-09",
    psiq: "2026-12-09",
    radio: "2026-12-09",
    uci: "2026-12-09"
  };
  const decisiones = fs.readFileSync(path.join(ROOT, "docs", "DECISIONES-MEDICO.md"), "utf8");
  assert.match(decisiones, /^\| 107 \|/m, "falta la fila 107 que respalda las aprobaciones");
  assert.match(decisiones, /^\| 111 \|/m, "falta la fila 111 que respalda las aprobaciones de troncales");
  assert.match(decisiones, /^\| 112 \|/m, "falta la fila 112 que respalda el cierre de Resident Study v1.6");
  const aprobadosReales = {};
  for (const modName of fs.readdirSync(path.join(ROOT, "apps", "study", "contenido"))) {
    const dir = path.join(ROOT, "apps", "study", "contenido", modName);
    if (!fs.statSync(dir).isDirectory()) continue;
    for (const f of fs.readdirSync(dir)) {
      if (!f.endsWith(".json") || f === "temario.json") continue;
      const j = JSON.parse(fs.readFileSync(path.join(dir, f), "utf8"));
      if (j.estado === "aprobado") {
        aprobadosReales[`${modName}/${f}`] = j.aprobado;
        assert.strictEqual(j.aprobado, fechasPorModulo[modName], `${modName}/${f} aprobado sin respaldo en bitácora`);
        assert.doesNotMatch(JSON.stringify(j), /POR PRECISAR/, `${modName}/${f} aprobado no debe conservar POR PRECISAR`);
      } else {
        assert.strictEqual(modName in fechasPorModulo, false, `${modName}/${f} debía estar aprobado`);
        assert.strictEqual(j.aprobado, null, `${modName}/${f} sin aprobar debe tener aprobado: null`);
      }
    }
  }
  assert.strictEqual(Object.keys(aprobadosReales).length, 120);
  assert.match(decisiones, /^\| 113 \|/m, "falta la fila 113 que respalda el banco base ENARM");
  assert.match(decisiones, /^\| 118 \|/m, "falta la fila 118 que respalda USMLE y MIR");
  assert.match(decisiones, /^\| 122 \|/m, "falta la fila 122 que respalda el cierre técnico de ENARM");
  assert.match(decisiones, /^\| 124 \|/m, "falta la fila 124 que respalda la aprobación oficial de ENARM Vol. 1–5");
  assert.match(decisiones, /^\| 126 \|.*MIR Assist v1\.6/m, "falta la aprobación por conjunto de MIR v1.6");
  // Fila 124 (14 dic 2026): los 12 archivos de ENARM (banco base fila 113 + Vol. 1–5 fila 124)
  // están aprobados sin POR PRECISAR; MIR v1.6 se aprueba en la fila 126. USMLE conserva su estado.
  const bancosVolEnarm = new Set(["vol1-enarm.json", "vol2-enarm.json", "vol3-enarm.json", "vol4-enarm.json", "vol5-enarm.json", "srs-perlas-vol1-5.json"]);
  for (const bankApp of ["enarm", "usmle", "mir"]) {
    const dataDir = path.join(ROOT, "apps", bankApp, "data");
    const ix = JSON.parse(fs.readFileSync(path.join(dataDir, "manifest-index.json"), "utf8"));
    for (const b of ix.bancos) {
      const j = JSON.parse(fs.readFileSync(path.join(dataDir, b.archivo), "utf8"));
      if (bankApp === "enarm" && /^vol(?:[6-9]|10|11)-enarm\.json$/.test(b.archivo)) {
        assert.strictEqual(j.estado, "borrador");
        assert.strictEqual(j.aprobado, null);
      } else if (bankApp === "enarm") {
        const fechaEsperada = bancosVolEnarm.has(b.archivo) ? "2026-12-14" : "2026-12-09";
        assert.strictEqual(j.estado, "aprobado", `enarm/${b.archivo} debe estar aprobado`);
        assert.strictEqual(j.aprobado, fechaEsperada, `enarm/${b.archivo} aprobado: ${fechaEsperada}`);
        assert.doesNotMatch(JSON.stringify(j), /POR PRECISAR/, `enarm/${b.archivo} aprobado no debe conservar POR PRECISAR`);
      } else if (bankApp === "mir") {
        assert.strictEqual(j.estado, "aprobado", b.archivo);
        assert.strictEqual(j.aprobado, "2026-12-22", b.archivo);
        assert.doesNotMatch(JSON.stringify(j), /POR PRECISAR/, b.archivo);
      } else {
        assert.strictEqual(j.estado, "borrador", `${bankApp}/${b.archivo} debe estar en borrador (pausa fila 123)`);
        assert.strictEqual(j.aprobado, null, `${bankApp}/${b.archivo} aprobado: null (pausa fila 123)`);
      }
    }
  }
});
