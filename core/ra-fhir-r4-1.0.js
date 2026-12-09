/* core/ra-fhir-r4-1.0.js — exportación local de nota NOM-004 a documento FHIR R4.
 * ES5 puro. No usa red, almacenamiento ni DOM; no declara conformidad con perfiles mexicanos.
 */
(function (root) {
  "use strict";

  var VERSION = "1.0.1";
  var ICD10 = "http://hl7.org/fhir/sid/icd-10";

  function text(v, max) {
    return typeof v === "string" ? v.replace(/[\u0000-\u001F\u007F-\u009F]/g, " ").trim().slice(0, max || 4000) : "";
  }

  function uuid() {
    var s = "", i, n;
    for (i = 0; i < 32; i++) {
      n = Math.floor(Math.random() * 16);
      if (i === 12) n = 4;
      else if (i === 16) n = (n % 4) + 8;
      s += n.toString(16);
    }
    return s.slice(0, 8) + "-" + s.slice(8, 12) + "-" + s.slice(12, 16) + "-" + s.slice(16, 20) + "-" + s.slice(20);
  }

  function escapeHtml(s) {
    return s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/\"/g, "&quot;").replace(/'/g, "&#39;");
  }

  function dateTime(note) {
    var d = text(note.creada, 40);
    if (!/^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?(?:Z|[+-]\d\d:\d\d)$/.test(d)) throw new Error("La fecha de emisión no es válida.");
    return d;
  }

  function buildDocument(note) {
    if (!note || typeof note !== "object" || note.formato !== "ra-nota" || note.estado !== "emitida") throw new Error("Se requiere una nota NOM-004 emitida.");
    var patient = note.paciente || {}, practitioner = note.medico || {}, signs = note.signos || {};
    var at = dateTime(note), pid = uuid(), rid = uuid(), cid = uuid(), eid = uuid();
    var pname = text([patient.nombres, patient.apellidos].filter(Boolean).join(" "), 200);
    var doctor = text(practitioner.nombre, 200);
    if (!pname || !doctor) throw new Error("Faltan paciente o profesional en la nota.");

    var patientResource = { resourceType: "Patient", id: pid, name: [{ text: pname }] };
    if (patient.sexo === "F") patientResource.gender = "female";
    else if (patient.sexo === "M") patientResource.gender = "male";
    if (/^\d{4}-\d\d-\d\d$/.test(patient.fechaNacimiento || "")) patientResource.birthDate = patient.fechaNacimiento;
    var practitionerResource = { resourceType: "Practitioner", id: rid, name: [{ text: doctor }] };

    var encounter = {
      resourceType: "Encounter", id: eid, status: "finished",
      class: { system: "http://terminology.hl7.org/CodeSystem/v3-ActCode", code: "AMB", display: "ambulatory" },
      subject: { reference: "urn:uuid:" + pid },
      period: { start: at },
      participant: [{ individual: { reference: "urn:uuid:" + rid } }]
    };
    var sections = [];
    function section(title, value) {
      var v = text(value, 4000);
      if (v) sections.push({ title: title, text: { status: "generated", div: "<div xmlns=\"http://www.w3.org/1999/xhtml\"><p>" + escapeHtml(v).replace(/\n/g, "<br/>") + "</p></div>" } });
    }
    section("Motivo de consulta", note.motivo);
    section("Subjetivo", note.subjetivo);
    section("Exploración física", note.exploracion);
    section("Plan", note.plan);
    section("Pronóstico", note.pronostico);
    var condition;
    var code = text(note.cie10, 20), diagnosis = text(note.diagnostico, 300);
    if (code && diagnosis) {
      condition = { resourceType: "Condition", id: uuid(), code: { coding: [{ system: ICD10, code: code }], text: diagnosis }, subject: { reference: "urn:uuid:" + pid }, encounter: { reference: "urn:uuid:" + eid } };
      sections.push({ title: "Diagnóstico", entry: [{ reference: "urn:uuid:" + condition.id }] });
    } else section("Diagnóstico", diagnosis);

    var observations = [];
    var vitals = [
      ["fc", "8867-4", "Heart rate", "beats/min", "/min"],
      ["fr", "9279-1", "Respiratory rate", "breaths/min", "/min"],
      ["temp", "8310-5", "Body temperature", "Cel", "Cel"],
      ["sat", "2708-6", "Oxygen saturation in Arterial blood", "%", "%"],
      ["peso", "29463-7", "Body weight", "kg", "kg"],
      ["talla", "8302-2", "Body height", "cm", "cm"],
      ["glu", "2339-0", "Glucose [Mass/volume] in Blood", "mg/dL", "mg/dL"]
    ];
    vitals.forEach(function (v) {
      var raw = text(signs[v[0]], 24), val = Number(raw.replace(",", "."));
      if (!raw || !isFinite(val) || val <= 0) return;
      var obs = { resourceType: "Observation", id: uuid(), status: "final", category: [{ coding: [{ system: "http://terminology.hl7.org/CodeSystem/observation-category", code: "vital-signs" }] }], code: { coding: [{ system: "http://loinc.org", code: v[1], display: v[2] }] }, subject: { reference: "urn:uuid:" + pid }, encounter: { reference: "urn:uuid:" + eid }, performer: [{ reference: "urn:uuid:" + rid }], effectiveDateTime: at, valueQuantity: { value: val, unit: v[3], system: "http://unitsofmeasure.org", code: v[4] } };
      observations.push(obs);
      sections.push({ title: v[2], entry: [{ reference: "urn:uuid:" + obs.id }] });
    });
    var ta = text(signs.ta, 20).match(/^\s*(\d{2,3})\s*\/\s*(\d{2,3})\s*$/);
    if (ta) {
      var pressure = { resourceType: "Observation", id: uuid(), status: "final", category: [{ coding: [{ system: "http://terminology.hl7.org/CodeSystem/observation-category", code: "vital-signs" }] }], code: { coding: [{ system: "http://loinc.org", code: "85354-9", display: "Blood pressure panel with all children optional" }] }, subject: { reference: "urn:uuid:" + pid }, encounter: { reference: "urn:uuid:" + eid }, performer: [{ reference: "urn:uuid:" + rid }], effectiveDateTime: at, component: [
        { code: { coding: [{ system: "http://loinc.org", code: "8480-6", display: "Systolic blood pressure" }] }, valueQuantity: { value: Number(ta[1]), unit: "mmHg", system: "http://unitsofmeasure.org", code: "mm[Hg]" } },
        { code: { coding: [{ system: "http://loinc.org", code: "8462-4", display: "Diastolic blood pressure" }] }, valueQuantity: { value: Number(ta[2]), unit: "mmHg", system: "http://unitsofmeasure.org", code: "mm[Hg]" } }
      ] };
      observations.push(pressure);
      sections.push({ title: "Blood pressure", entry: [{ reference: "urn:uuid:" + pressure.id }] });
    }
    var comp = { resourceType: "Composition", id: cid, status: "final", type: { coding: [{ system: "http://loinc.org", code: "34117-2", display: "History and physical note" }] }, subject: { reference: "urn:uuid:" + pid }, encounter: { reference: "urn:uuid:" + eid }, date: at, author: [{ reference: "urn:uuid:" + rid }], title: "Nota clínica " + text(note.tipo, 60), section: sections };
    var resources = [comp, patientResource, practitionerResource, encounter];
    if (condition) resources.push(condition);
    observations.forEach(function (o) { resources.push(o); });
    var bundle = { resourceType: "Bundle", type: "document", timestamp: at, identifier: { system: "urn:ietf:rfc:3986", value: "urn:uuid:" + uuid() }, entry: resources.map(function (r) { return { fullUrl: "urn:uuid:" + r.id, resource: r }; }) };
    var check = validateDocument(bundle);
    if (!check.ok) throw new Error("Documento FHIR incompleto: " + check.errors.join(" "));
    return bundle;
  }

  function validateDocument(bundle) {
    var errors = [], entries = bundle && bundle.entry || [], ids = {}, i, r, refs = [];
    if (!bundle || bundle.resourceType !== "Bundle" || bundle.type !== "document") errors.push("Se requiere Bundle/document.");
    if (!entries.length || !entries[0].resource || entries[0].resource.resourceType !== "Composition") errors.push("Composition debe ser el primer recurso.");
    for (i = 0; i < entries.length; i++) {
      r = entries[i] && entries[i].resource;
      if (!r || !entries[i].fullUrl) { errors.push("Cada entry requiere fullUrl y resource."); continue; }
      if (ids[entries[i].fullUrl]) errors.push("fullUrl duplicado.");
      ids[entries[i].fullUrl] = true;
    }
    if (entries[0] && entries[0].resource) {
      r = entries[0].resource;
      [r.subject, r.encounter].concat(r.author || []).forEach(function (x) { if (x && x.reference) refs.push(x.reference); });
      (r.section || []).forEach(function (s) { (s.entry || []).forEach(function (x) { if (x.reference) refs.push(x.reference); }); });
    }
    entries.forEach(function (e) { var x = e && e.resource || {}; [x.subject, x.encounter].forEach(function (y) { if (y && y.reference) refs.push(y.reference); }); });
    refs.forEach(function (ref) { if (/^urn:uuid:/.test(ref) && !ids[ref]) errors.push("Referencia interna sin recurso incluido."); });
    return { ok: errors.length === 0, errors: errors };
  }

  root.RAFhirR4 = { VERSION: VERSION, buildDocument: buildDocument, validateDocument: validateDocument };
})(typeof window !== "undefined" ? window : this);
