import io
P = "apps/oftalmo/index.html"
S = "apps/oftalmo/sw.js"
src = io.open(P, encoding="utf-8").read()
sw = io.open(S, encoding="utf-8").read()

def rep(viejo, nuevo, veces, t="h"):
    global src, sw
    cur = src if t == "h" else sw
    n = cur.count(viejo)
    assert n == veces, "conteo %d != %d para: %s" % (n, veces, viejo[:80])
    cur = cur.replace(viejo, nuevo)
    if t == "h": src = cur
    else: sw = cur

CONJ = "Marco nacional: GPC IMSS-035-08 Conjuntivitis en primer nivel (actualización 2015)."
# fuentes (OFT_PROTOS)
rep('fuente: "AAO Conjunctivitis PPP 2023. GPC CENETEC: POR PRECISAR."', 'fuente: "AAO Conjunctivitis PPP 2023. ' + CONJ + '"', 3)
rep('Br J Ophthalmol 2001.",', 'Br J Ophthalmol 2001. Sin GPC mexicana; se sigue Dua 2020.",', 1)
rep('Guidelines 5.ª ed. (2020).",', 'Guidelines 5.ª ed. (2020). Marco nacional: GPC IMSS-163-09 Glaucoma primario de ángulo cerrado (actualización 2016).",', 1)
rep('Retinal Breaks, and Lattice Degeneration» (2019).",', 'Retinal Breaks, and Lattice Degeneration» (2019). Marco nacional (desprendimiento de retina): GPC IMSS-427-10 Desprendimiento de retina regmatógeno no traumático (2010). OACR: sin GPC mexicana; se sigue AHA/ASA 2021.",', 1)
rep('EULAR recommendations (2018).",', 'EULAR recommendations (2018). Sin GPC mexicana; se sigue ACR/VF 2021.",', 1)
rep('edición y año POR PRECISAR.",', 'edición y año POR PRECISAR. Marco nacional (trauma ocular): GPC IMSS-424-10 Contusión ocular y orbitaria (2010) e IMSS-520-11 Trauma de conjuntiva y abrasión corneal (2011); no hay GPC mexicana de globo abierto.",', 1)
# error de cita
rep("(AAO-HNSF/AHA-ASA 2021)", "(AHA/ASA 2021)", 1)
# textos de referencia en pantalla
rep("No existe un PPP específico de ojo rojo; GPC CENETEC aplicable: POR PRECISAR.", "No existe un PPP específico de ojo rojo. " + CONJ, 1)
rep("el criterio es del médico. GPC CENETEC: POR PRECISAR.</div>", "el criterio es del médico. " + CONJ + "</div>", 1)
rep("solo para análisis, no sustituye el registro cualitativo.</div>", "solo para análisis, no sustituye el registro cualitativo. Sin GPC mexicana para adultos; se sigue AAO 2020.</div>", 1)
rep("edición y año exactos POR PRECISAR.</div>", "edición y año exactos POR PRECISAR. Marco nacional: GPC IMSS-424-10 Contusión ocular y orbitaria (2010) e IMSS-520-11 Trauma de conjuntiva y abrasión corneal (2011); no hay GPC mexicana de globo abierto.</div>", 1)
rep("tiempo de espera para repetir el pH: POR PRECISAR.</div>", "tiempo de espera para repetir el pH: POR PRECISAR. Sin GPC mexicana; se sigue Dua 2020.</div>", 1)
rep("La sospecha por casillas es orientativa.</div>", "La sospecha por casillas es orientativa. Marco nacional: GPC IMSS-163-09 Glaucoma primario de ángulo cerrado (actualización 2016).</div>", 1)
rep("pendientes de aprobación.</div>", "pendientes de aprobación. Marco nacional: GPC IMSS-427-10 Desprendimiento de retina regmatógeno no traumático (2010); OACR y arteritis: sin GPC mexicana, se sigue AHA/ASA 2021 y ACR/VF 2021.</div>", 1)
rep("Fuente clínica: ACR/Vasculitis Foundation (2021).</div>", "Fuente clínica: ACR/Vasculitis Foundation (2021). Sin GPC mexicana; se sigue ACR/VF 2021.</div>", 1)
# versión
rep("Oftalmo Assist v1.2", "Oftalmo Assist v1.3", 3)  # comentario, pie, ajustes (+sw aparte)
rep('<span class="spec-pill">v1.2</span>', '<span class="spec-pill">v1.3</span>', 1)
rep('version: "1.2", prefix', 'version: "1.3", prefix', 1)
rep("(65 pruebas)", "(66 pruebas)", 1)
rep("(65 pruebas reales)", "(66 pruebas reales)", 1)
rep("Ejecutar pruebas (65)", "Ejecutar pruebas (66)", 1)
rep("& 65 PRUEBAS", "& 66 PRUEBAS", 1)
rep("CACHE_NAME oftalmo-assist-v1.2 y", "CACHE_NAME oftalmo-assist-v1.3 y", 1)
rep('Versión 1.2 y contador', 'Versión 1.3 y contador', 1)
rep('APP_META.version === "1.2"', 'APP_META.version === "1.3"', 1)
rep('indexOf("v1.2") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.2")', 'indexOf("v1.3") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.3")', 1)
# prueba nueva
NUEVA = '''["v1.3: Marco nacional — citas GPC IMSS presentes; sin «AAO-HNSF», sin «cenetec-difusion» y sin «GPC CENETEC: POR PRECISAR»", () => { const f = (k) => OFT_PROTOS[k].fuente; const todas = Object.keys(OFT_PROTOS).map(f).join(" | "); return ["conj_viral", "conj_bact", "conj_alerg"].every((k) => f(k).indexOf("IMSS-035-08") !== -1) && f("glaucoma").indexOf("IMSS-163-09") !== -1 && f("oacr_dr").indexOf("IMSS-427-10") !== -1 && f("oacr_dr").indexOf("AHA/ASA 2021") !== -1 && f("globo").indexOf("IMSS-424-10") !== -1 && f("globo").indexOf("IMSS-520-11") !== -1 && f("quimica").indexOf("Sin GPC mexicana") !== -1 && f("arteritis").indexOf("Sin GPC mexicana") !== -1 && todas.indexOf("AAO-HNSF") === -1 && todas.indexOf("cenetec-difusion") === -1 && todas.indexOf("GPC CENETEC") === -1 && buildProtocolData("oacr_dr", {}).guide.indexOf("AAO-HNSF") === -1 && buildProtocolData("oacr_dr", {}).guide.indexOf("(AHA/ASA 2021)") !== -1; }],
          '''
rep('["Protocolos: cada uno cita guía con año', NUEVA + '["Protocolos: cada uno cita guía con año', 1)
# sw
rep("Oftalmo Assist v1.2", "Oftalmo Assist v1.3", 1, "s")
rep('"oftalmo-assist-v1.2"', '"oftalmo-assist-v1.3"', 1, "s")
io.open(P, "w", encoding="utf-8", newline="").write(src)
io.open(S, "w", encoding="utf-8", newline="").write(sw)
print("OK")
