/* ra-rag-search-1.0.js — búsqueda local, trazable y sin generación de respuestas. */
(function (root) {
  "use strict";

  var VERSION = "1.0.1";
  var CORPUS_VERSION = "resident-study-approved-v1";
  var STOP = Object.create(null);
  var STOP_WORDS = "a al algo como con cual cuando de del desde donde e el ella ellas ellos en era es esa ese eso esta este esto estos fue ha hacia hasta hay la las le les lo los mas me mi muy o para pero por porque que se su sus te tu un una unas uno unos y ya".split(" ");
  STOP_WORDS.forEach(function (word) { STOP[word] = true; });

  function normalize(value) {
    var s = typeof value === "string" ? value : "";
    try { s = s.normalize("NFD").replace(/[\u0300-\u036f]/g, ""); } catch (_) {}
    return s.toLowerCase().replace(/[^a-z0-9]+/g, " ").replace(/^\s+|\s+$/g, "");
  }

  function tokens(value) {
    var normalized = normalize(value);
    if (!normalized) return [];
    var seen = Object.create(null), out = [];
    normalized.split(/\s+/).forEach(function (token) {
      if (token.length < 2 || STOP[token] || seen[token]) return;
      seen[token] = true;
      out.push(token);
    });
    return out;
  }

  function validCorpus(corpus) {
    if (!corpus || corpus.schema !== 1 || corpus.corpusVersion !== CORPUS_VERSION || !Array.isArray(corpus.documents) || !Array.isArray(corpus.chunks)) return false;
    if (corpus.documentCount !== corpus.documents.length || corpus.chunkCount !== corpus.chunks.length || !corpus.chunks.length) return false;
    var documents = Object.create(null), ids = Object.create(null), valid = true;
    corpus.documents.forEach(function (doc) {
      if (!doc || !/^study:[a-z0-9-]+:[a-z0-9-]+$/.test(doc.id || "") || !validDate(doc.approvedOn) || !doc.title || !Array.isArray(doc.guides) || !doc.guides.length || !/^[a-f0-9]{64}$/.test(doc.sourceSha256 || "")) { valid = false; return; }
      if (doc.guides.some(function (guide) { return !guide || typeof guide.name !== "string" || !guide.name.trim() || !(Number.isInteger(guide.year) || guide.year === "POR PRECISAR"); })) { valid = false; return; }
      if (documents[doc.id]) valid = false;
      documents[doc.id] = true;
    });
    corpus.chunks.forEach(function (chunk) {
      if (!chunk || !chunk.id || ids[chunk.id] || !documents[chunk.documentId] || !chunk.sourcePath || !chunk.sourcePointer || !chunk.citation || !chunk.text || !/^[a-f0-9]{64}$/.test(chunk.textSha256 || "")) { valid = false; return; }
      ids[chunk.id] = true;
    });
    return valid;
  }

  function validDate(value) {
    if (typeof value !== "string" || !/^\d{4}-\d{2}-\d{2}$/.test(value)) return false;
    var date = new Date(value + "T00:00:00.000Z");
    return !isNaN(date.getTime()) && date.toISOString().slice(0, 10) === value;
  }

  function snippet(text, queryTerms, maxLength) {
    var source = String(text || "").replace(/\s+/g, " ").trim(), start = -1, wordRegex = /[A-Za-z0-9À-ÖØ-öø-ÿ]+/g, word;
    while ((word = wordRegex.exec(source))) {
      var token = normalize(word[0]);
      if (queryTerms.indexOf(token) >= 0) { start = word.index; break; }
    }
    if (source.length <= maxLength) return source;
    var offset = start > 80 ? start - 60 : 0;
    var part = source.slice(offset, offset + maxLength).trim();
    return (offset ? "…" : "") + part + (offset + maxLength < source.length ? "…" : "");
  }

  function search(corpus, query, options) {
    options = options || {};
    if (!validCorpus(corpus)) return { ok: false, abstained: true, reason: "invalid-corpus", queryTerms: [], results: [] };
    if (typeof query !== "string" || query.length > 240) return { ok: false, abstained: true, reason: "invalid-query", queryTerms: [], results: [] };
    var queryTerms = tokens(query);
    if (queryTerms.length < 2) return { ok: true, abstained: true, reason: "query-too-short", queryTerms: queryTerms, results: [] };

    var n = corpus.chunks.length, totalLength = 0, docFreq = Object.create(null), prepared = [], docById = Object.create(null);
    corpus.documents.forEach(function (doc) { docById[doc.id] = doc; });
    corpus.chunks.forEach(function (chunk) {
      var all = tokens(chunk.text), counts = Object.create(null), unique = Object.create(null);
      all.forEach(function (term) { counts[term] = (counts[term] || 0) + 1; unique[term] = true; });
      Object.keys(unique).forEach(function (term) { docFreq[term] = (docFreq[term] || 0) + 1; });
      totalLength += all.length;
      prepared.push({ chunk: chunk, terms: counts, length: all.length });
    });
    var averageLength = totalLength / n || 1, scored = [];
    var limit = Number(options.limit);
    if (!isFinite(limit) || limit < 1) limit = 5;
    limit = Math.min(10, Math.floor(limit));
    var minScore = typeof options.minScore === "number" && isFinite(options.minScore) ? options.minScore : 1.4;
    var k1 = 1.2, b = 0.75;

    prepared.forEach(function (item) {
      var score = 0, matched = [];
      queryTerms.forEach(function (term) {
        var tf = item.terms[term] || 0;
        if (!tf) return;
        matched.push(term);
        var df = docFreq[term] || 0;
        var idf = Math.log(1 + (n - df + 0.5) / (df + 0.5));
        score += idf * (tf * (k1 + 1)) / (tf + k1 * (1 - b + b * item.length / averageLength));
      });
      if (matched.length < 2) return;
      var normalizedTitle = normalize(item.chunk.citation + " " + item.chunk.section);
      matched.forEach(function (term) { if (normalizedTitle.indexOf(term) >= 0) score += 0.75; });
      if (score < minScore) return;
      var doc = docById[item.chunk.documentId];
      if (!doc) return;
      scored.push({
        id: item.chunk.id,
        documentId: item.chunk.documentId,
        module: doc.module,
        moduleName: doc.moduleName,
        slug: doc.slug,
        title: doc.title,
        approvedOn: doc.approvedOn,
        section: item.chunk.section,
        citation: item.chunk.citation,
        sourcePath: item.chunk.sourcePath,
        sourcePointer: item.chunk.sourcePointer,
        guides: doc.guides,
        text: item.chunk.text,
        snippet: snippet(item.chunk.text, matched, 420),
        matchedTerms: matched,
        score: Number(score.toFixed(6))
      });
    });
    scored.sort(function (a, b) { return b.score - a.score || (a.id < b.id ? -1 : (a.id > b.id ? 1 : 0)); });
    var results = [], seenDocuments = Object.create(null);
    scored.forEach(function (item) {
      if (seenDocuments[item.documentId] || results.length >= limit) return;
      seenDocuments[item.documentId] = true;
      results.push(item);
    });
    return {
      ok: true,
      abstained: results.length === 0,
      reason: results.length ? null : "insufficient-evidence",
      queryTerms: queryTerms,
      results: results
    };
  }

  root.RARagSearch = { VERSION: VERSION, CORPUS_VERSION: CORPUS_VERSION, search: search, validateCorpus: validCorpus };
})(typeof window !== "undefined" ? window : this);
