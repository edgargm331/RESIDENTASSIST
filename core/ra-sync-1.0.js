/* Resident Assist - nucleo compartido RASync 1.0.0 (Hito 2.2: cola offline cifrada E2EE + resolucion 409)
   Sintaxis ES5 estricta (var/function). Depende de window.RAE2EE (o opts.e2ee).
   La cola local guarda unicamente sobres cifrados (nunca texto clinico en claro ni secretos). */
(function (root) {
  "use strict";

  var VERSION = "1.0.0";
  var DB_NAME = "ra_v1_sync_queue";
  var COLLECTIONS = ["fichas", "hc", "expediente_receta", "estudio_progreso", "agenda_privada", "perfil_medico"];

  function getE2ee(opts) {
    var e = (opts && opts.e2ee) || (root && root.RAE2EE);
    if (!e) throw new Error("Falta nucleo RAE2EE.");
    return e;
  }

  function classifyStorageKey(key) {
    var k = String(key || "");
    if (k.indexOf("ra_v1_receta_agenda") === 0) return "agenda_privada";
    if (k.indexOf("ra_v1_receta_") === 0 || k === "ra_v1_receta_boveda") return "expediente_receta";
    if (k.indexOf("ra_v1_study_") === 0 || k.indexOf("ra_v1_enarm_") === 0 || k.indexOf("ra_v1_usmle_") === 0 || k.indexOf("ra_v1_mir_") === 0) return "estudio_progreso";
    if (k === "ra_v1_rol" || k.indexOf("ra_v1_ritmo_") === 0 || k === "tyo_rol_v60") return "agenda_privada";
    if (k.indexOf("_hc") !== -1 && (k.indexOf("ra_v1_") === 0 || k === "anest_hc" || k.indexOf("tyo_") === 0)) return "hc";
    if (k.indexOf("ra_v1_med_") === 0 || k.indexOf("tyo_medico") === 0 || k === "ra_v1_theme" || k === "ra_v1_hist_ttl") return "perfil_medico";
    if (k.indexOf("ra_v1_") === 0 || k.indexOf("anest_") === 0 || k.indexOf("tyo_") === 0) return "fichas";
    return null;
  }

  function collectLocalSnapshots(storage, e2eeOpt) {
    var e2 = getE2ee({ e2ee: e2eeOpt });
    var filtered = e2.filterSyncableStorage(storage);
    var buckets = {};
    var k, col;
    for (k in filtered) {
      if (!Object.prototype.hasOwnProperty.call(filtered, k)) continue;
      if (e2.isForbiddenSyncKey(k)) continue;
      col = classifyStorageKey(k);
      if (!col) continue;
      if (!buckets[col]) buckets[col] = {};
      buckets[col][k] = filtered[k];
    }
    var out = {};
    for (col in buckets) {
      if (Object.prototype.hasOwnProperty.call(buckets, col)) {
        out[col] = {
          collection: col,
          id: "snapshot_" + col,
          payload: { entries: buckets[col], updatedAtMs: Date.now(), deletedAtMs: null }
        };
      }
    }
    return out;
  }

  function applySnapshotsToStorage(storage, entriesObj, e2eeOpt) {
    var e2 = getE2ee({ e2ee: e2eeOpt });
    var applied = 0;
    var k;
    if (!storage || !entriesObj || typeof entriesObj !== "object") return 0;
    for (k in entriesObj) {
      if (!Object.prototype.hasOwnProperty.call(entriesObj, k)) continue;
      if (e2.isForbiddenSyncKey(k)) continue;
      if (typeof entriesObj[k] === "string") {
        storage.setItem(k, entriesObj[k]);
        applied++;
      }
    }
    return applied;
  }

  function createMemoryStore() {
    var outbox = {};
    var meta = {};
    return {
      getOutboxAll: function () {
        var arr = [];
        var k;
        for (k in outbox) { if (Object.prototype.hasOwnProperty.call(outbox, k)) arr.push(JSON.parse(JSON.stringify(outbox[k]))); }
        return Promise.resolve(arr);
      },
      putOutbox: function (item) {
        outbox[item.collection + ":" + item.id] = JSON.parse(JSON.stringify(item));
        return Promise.resolve();
      },
      deleteOutbox: function (collection, id) {
        delete outbox[collection + ":" + id];
        return Promise.resolve();
      },
      getMeta: function (key) {
        return Promise.resolve(Object.prototype.hasOwnProperty.call(meta, key) ? meta[key] : null);
      },
      setMeta: function (key, val) {
        meta[key] = val;
        return Promise.resolve();
      }
    };
  }

  function createIdbStore(dbName) {
    var name = dbName || DB_NAME;
    function openDb() {
      return new Promise(function (resolve, reject) {
        if (typeof indexedDB === "undefined") {
          reject(new Error("IndexedDB no disponible."));
          return;
        }
        var rq = indexedDB.open(name, 1);
        rq.onupgradeneeded = function () {
          var db = rq.result;
          if (!db.objectStoreNames.contains("outbox")) db.createObjectStore("outbox", { keyPath: "pk" });
          if (!db.objectStoreNames.contains("meta")) db.createObjectStore("meta");
        };
        rq.onsuccess = function () { resolve(rq.result); };
        rq.onerror = function () { reject(rq.error || new Error("IndexedDB error")); };
      });
    }
    function withStore(storeName, mode, fn) {
      return openDb().then(function (db) {
        return new Promise(function (resolve, reject) {
          var tx = db.transaction(storeName, mode);
          var st = tx.objectStore(storeName);
          var req = fn(st);
          tx.oncomplete = function () {
            try { db.close(); } catch (_) {}
            resolve(req ? req.result : undefined);
          };
          tx.onerror = function () {
            try { db.close(); } catch (_) {}
            reject(tx.error || new Error("IndexedDB tx error"));
          };
          tx.onabort = tx.onerror;
        });
      });
    }
    return {
      getOutboxAll: function () { return withStore("outbox", "readonly", function (st) { return st.getAll(); }); },
      putOutbox: function (item) {
        var copy = JSON.parse(JSON.stringify(item));
        copy.pk = item.collection + ":" + item.id;
        return withStore("outbox", "readwrite", function (st) { return st.put(copy); });
      },
      deleteOutbox: function (collection, id) {
        return withStore("outbox", "readwrite", function (st) { return st.delete(collection + ":" + id); });
      },
      getMeta: function (key) { return withStore("meta", "readonly", function (st) { return st.get(key); }); },
      setMeta: function (key, val) { return withStore("meta", "readwrite", function (st) { return st.put(val, key); }); }
    };
  }

  function createEngine(opts) {
    opts = opts || {};
    var e2 = getE2ee(opts);
    var store = opts.store || (typeof indexedDB !== "undefined" ? createIdbStore(opts.dbName) : createMemoryStore());

    function revKey(collection, id) { return "rev:" + collection + ":" + id; }
    function cursorKey(collection) { return "cursor:" + collection; }

    function enqueue(collection, id, payload, dekHandle, eqOpts) {
      eqOpts = eqOpts || {};
      if (COLLECTIONS.indexOf(collection) === -1) return Promise.reject(new Error("Coleccion invalida."));
      return store.getMeta(revKey(collection, id)).then(function (savedRev) {
        var baseRev = eqOpts.expectedRev !== undefined ? Number(eqOpts.expectedRev) : (Number(savedRev) || 0);
        var nextRev = baseRev + 1;
        var nowMs = Number(eqOpts.updatedAtMs) || Date.now();
        return e2.sealRecord(
          dekHandle,
          {
            collection: collection,
            id: id,
            rev: nextRev,
            updatedAtMs: nowMs,
            deletedAtMs: eqOpts.deletedAtMs || null,
            deviceId: eqOpts.deviceId || "web"
          },
          payload
        ).then(function (envelope) {
          return store.putOutbox({
            collection: collection,
            id: id,
            expectedRev: baseRev,
            envelope: envelope
          }).then(function () {
            return envelope;
          });
        });
      });
    }

    function pushItem(client, dekHandle, item, depth) {
      var tries = Number(depth) || 0;
      return client.putRecord(item.collection, item.id, item.envelope, item.expectedRev).then(function (res) {
        return store.setMeta(revKey(item.collection, item.id), res.rev).then(function () {
          return store.deleteOutbox(item.collection, item.id);
        }).then(function () {
          return { pushed: 1, conflictsResolved: tries };
        });
      }, function (err) {
        if (err && err.status === 409 && err.data && err.data.serverEnvelope && tries < 3) {
          var serverEnv = err.data.serverEnvelope;
          return Promise.all([
            e2.openRecord(dekHandle, item.envelope),
            e2.openRecord(dekHandle, serverEnv)
          ]).then(function (pair) {
            var mergedPayload = e2.mergeRecord(pair[0].payload, pair[1].payload);
            var nextBaseRev = Number(err.data.currentRev) || serverEnv.rev;
            return e2.sealRecord(
              dekHandle,
              {
                collection: item.collection,
                id: item.id,
                rev: nextBaseRev + 1,
                updatedAtMs: mergedPayload.updatedAtMs || Date.now(),
                deletedAtMs: mergedPayload.deletedAtMs || null,
                deviceId: item.envelope.deviceId
              },
              mergedPayload
            ).then(function (reSealed) {
              return pushItem(client, dekHandle, {
                collection: item.collection,
                id: item.id,
                expectedRev: nextBaseRev,
                envelope: reSealed
              }, tries + 1);
            });
          });
        }
        throw err;
      });
    }

    function pullCollection(client, dekHandle, collection, onRemoteRecord) {
      return store.getMeta(cursorKey(collection)).then(function (sinceVal) {
        var since = Number(sinceVal) || 0;
        var pulledCount = 0;
        function step(cur) {
          return client.listChanges(collection, cur, 100).then(function (res) {
            var list = (res && Array.isArray(res.items)) ? res.items : [];
            var chain = Promise.resolve();
            list.forEach(function (env) {
              chain = chain.then(function () {
                return e2.openRecord(dekHandle, env).then(function (opened) {
                  return store.setMeta(revKey(collection, env.id), env.rev).then(function () {
                    pulledCount++;
                    if (typeof onRemoteRecord === "function") {
                      return onRemoteRecord(opened, env);
                    }
                  });
                });
              });
            });
            return chain.then(function () {
              var nextC = Number(res && res.nextCursor) || cur;
              return store.setMeta(cursorKey(collection), nextC).then(function () {
                if (res && res.hasMore && nextC > cur) return step(nextC);
                return pulledCount;
              });
            });
          });
        }
        return step(since);
      });
    }

    function syncNow(client, dekHandle, syncOpts) {
      syncOpts = syncOpts || {};
      var pushed = 0;
      var conflicts = 0;
      var pulled = 0;
      return store.getOutboxAll().then(function (items) {
        var chain = Promise.resolve();
        items.forEach(function (it) {
          chain = chain.then(function () {
            return pushItem(client, dekHandle, it, 0).then(function (r) {
              pushed += r.pushed;
              conflicts += r.conflictsResolved;
            });
          });
        });
        return chain;
      }).then(function () {
        var cols = Array.isArray(syncOpts.collections) ? syncOpts.collections : COLLECTIONS;
        var pChain = Promise.resolve();
        cols.forEach(function (col) {
          pChain = pChain.then(function () {
            return pullCollection(client, dekHandle, col, syncOpts.onRemoteRecord).then(function (n) {
              pulled += n;
            });
          });
        });
        return pChain;
      }).then(function () {
        return { ok: true, pushed: pushed, conflictsResolved: conflicts, pulled: pulled };
      });
    }

    return {
      store: store,
      enqueue: enqueue,
      syncNow: syncNow,
      getCursor: function (c) { return store.getMeta(cursorKey(c)); },
      getKnownRev: function (c, id) { return store.getMeta(revKey(c, id)); }
    };
  }

  function selfTest() {
    var checks = [];
    checks.push({ name: "01. version 1.0.0", pass: VERSION === "1.0.0" });
    checks.push({
      name: "02. classifyStorageKey mapea colecciones y rechaza ajenas",
      pass: classifyStorageKey("ra_v1_mg_fichas") === "fichas"
        && classifyStorageKey("ra_v1_urg_hc") === "hc"
        && classifyStorageKey("ra_v1_receta_pacientes") === "expediente_receta"
        && classifyStorageKey("ra_v1_receta_agenda") === "agenda_privada"
        && classifyStorageKey("ra_v1_enarm_srs") === "estudio_progreso"
        && classifyStorageKey("ra_v1_med_nombre") === "perfil_medico"
        && classifyStorageKey("otro") === null
    });
    var fakeLs = { ra_v1_mg_fichas: "[{\"id\":1}]", ra_v1_proxy_token: "NO_SINCRONIZAR" };
    var mem = {
      _d: fakeLs,
      get length() { return Object.keys(this._d).length; },
      key: function (i) { return Object.keys(this._d)[i] || null; },
      getItem: function (k) { return Object.prototype.hasOwnProperty.call(this._d, k) ? this._d[k] : null; },
      setItem: function (k, v) { this._d[k] = String(v); }
    };
    if (root && root.RAE2EE) {
      var snaps = collectLocalSnapshots(mem, root.RAE2EE);
      var hasTok = JSON.stringify(snaps).indexOf("NO_SINCRONIZAR") !== -1;
      var applied = applySnapshotsToStorage(mem, { ra_v1_cx_fichas: "[{\"id\":2}]", ra_v1_apikey: "BAD" }, root.RAE2EE);
      checks.push({ name: "03. collect/apply excluye secretos y tokens", pass: !!snaps.fichas && !hasTok && applied === 1 && !fakeLs.ra_v1_apikey });
    }
    return checks;
  }

  var api = {
    version: VERSION,
    COLLECTIONS: COLLECTIONS,
    classifyStorageKey: classifyStorageKey,
    collectLocalSnapshots: collectLocalSnapshots,
    applySnapshotsToStorage: applySnapshotsToStorage,
    createMemoryStore: createMemoryStore,
    createIdbStore: createIdbStore,
    createEngine: createEngine,
    selfTest: selfTest
  };

  if (root) root.RASync = api;
})(typeof window !== "undefined" ? window : typeof globalThis !== "undefined" ? globalThis : this);
