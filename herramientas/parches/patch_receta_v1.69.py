# -*- coding: utf-8 -*-
"""Recetario v1.69 · La página principal, segura y más fácil para quien entra por primera vez (25 dic 2026).

Corrige lo que marcó la revisión de la v1.68, publicada ese mismo día (docs/PLAN-PAGINA-PRINCIPAL.md, «Seguridad del paciente»):
- La nota de otro paciente ya no entra a la consulta abierta: exige el mismo expediente y el mismo nombre; si no, eliges de quién es.
- La app de adentro se comprueba por número de expediente, no solo por iniciales, y si tiene otro peso, otra edad o le falta una alergia,
  la tira lo dice en rojo. Las 15 apps solo llenan lo vacío: corregir el dato en el expediente no lo corrige adentro.
- No se registran dos pacientes con el nombre idéntico (11 apps buscan por nombre y compartían peso, alergias y nota).
- Abrir a otro paciente ya no borra una grabación en curso sin preguntar, ni emitir otra nota borra la que estabas escribiendo.
- «Guardar y recetar» pregunta si quedó otra receta sin emitir. Dos notas de apps distintas se suman en vez de reemplazarse.
- Alergias: si además de las marcadas escribiste otra, a la app viajan todas (antes solo la escrita) y con su nombre («Clindamicina»).
- Caso de práctica: el Resumen clínico lo dice, su nota no se exporta en FHIR y el paciente que crea un estudiante al importar queda marcado.
Y lo que pidió el médico para usuarios nuevos: cada herramienta dice para qué sirve, se busca por el problema («trombosis» → Caprini),
«Primeros pasos» en lenguaje de todos los días y «Probar con un paciente ficticio». Quien llega de la portada por primera vez ya no ve
«Nueva versión del Recetario lista».
principal.js y principal.css se editan directo; aquí van index.html, selftest.js y sw.js. Sin cambios de dosis ni de criterios.

Uso:  python herramientas/parches/patch_receta_v1.69.py   (al final recalcula las huellas; con la versión ya puesta, solo las huellas)
"""
import os, sys, hashlib, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, ROOT

VIEJA, NUEVA, N0, N1 = "1.68", "1.69", 183, 187
d = Doc("apps/receta/index.html")
if ("v%s</span></h1>" % VIEJA) in d.txt:
    d.rep("v%s</span></h1>" % VIEJA, "v%s</span></h1>" % NUEVA, 1)
    d.rep("Autodiagnóstico determinístico (%d pruebas)" % N0, "Autodiagnóstico determinístico (%d pruebas)" % N1, 1)
    d.rep("Ejecutar pruebas (%d)</button>" % N0, "Ejecutar pruebas (%d)</button>" % N1, 1)
    d.rep("?v=" + VIEJA, "?v=" + NUEVA, 5)
    # Lo que la página principal necesita de más
    d.rep("notaHashPending || readInbox().ok || readNotaInbox().ok),", """notaHashPending || readInbox().ok || readNotaInbox().ok || readHcInbox().ok),
        /* v1.69 · lo que mandó una especialidad y no se recibió sigue a la vista en Inicio, hasta que caduca */
        pendiente: () => readInbox().ok || readNotaInbox().ok || readHcInbox().ok,
        abrirPendiente: () => { if (readNotaInbox().ok) openNotaImportSheet(); else if (readInbox().ok) openImportSheet(); else openHcImportSheet(null, activePxId); },
        /* v1.69 · la receta en curso es una sola: antes de seguir con otro paciente se puede empezar en blanco */
        recetaEnCurso: () => rxDraftItems.length,
        recetaEnBlanco: () => { rxDraftItems = []; rxImportCtx = null; ["rx-diag", "rx-cie10", "rx-ta", "rx-fc", "rx-temp", "rx-indic", "rx-nota-med", "rx-allergy-reason"].forEach((x) => { $(x).value = ""; }); renderRxItems(); renderInboxUi(); },""", 1)
    # Alergias que viajan a la app: las marcadas y la escrita, con su nombre
    d.rep("""      function buildAtenderPayload(px, destino, ahoraMs) {""", """      /* v1.69 · Las apps usan el texto si lo hay y, si no, traducen 10 clases: con una alergia escrita se perdían las marcadas, y las otras 8 llegaban
         con su clave («lincosamida»). En esos casos van todas escritas con su nombre */
      const ATENDER_CLASES = ["betalactamico_penicilina", "betalactamico_cefalosporina", "sulfonamida", "aine", "salicilato", "pirazolona", "opioide", "macrolido", "fluoroquinolona", "tetraciclina"];
      function atenderAlergiasTxt(px) {
        const cl = Array.isArray(px.alergiasClases) ? px.alergiasClases : [], tx = String(px.alergiasTexto || "").trim();
        return (cl.length && tx) || cl.some((c) => !ATENDER_CLASES.includes(c)) ? allergyDisplay(cl, tx).join(", ").slice(0, 300) : tx.slice(0, 300);
      }
      function buildAtenderPayload(px, destino, ahoraMs) {""", 1)
    d.rep("""slice(0, 12), texto: String(px.alergiasTexto || "").slice(0, 300) },""", """slice(0, 12), texto: atenderAlergiasTxt(px) },""", 1)
    d.rep("""t2 = bp && bp.alergias ? String(bp.alergias.texto || "").trim() : "";
""", """t2b = bp && bp.alergias ? String(bp.alergias.texto || "").trim() : "";
        /* v1.69 · si lo escrito que regresa ya está completo en la ficha (marcado o escrito), no es una alergia nueva */
        const ya = foldGen(allergyDisplay(pCls, t1).join(", ")), t2 = t2b && t2b.split(/[,;]/).every((x) => !x.trim() || ya.indexOf(foldGen(x.trim())) >= 0) ? "" : t2b;
""", 1)
    # Caso de práctica: tres huecos
    d.rep("""        const ctx = pdfDocBegin(pseudoRec, "RESUMEN CLÍNICO DEL EXPEDIENTE", membreteId, imgs);
        pdfPatientBlock(ctx);
""", """        const ctx = pdfDocBegin(pseudoRec, "RESUMEN CLÍNICO DEL EXPEDIENTE", membreteId, imgs);
        pdfPatientBlock(ctx);
        if (px.practica) pdfPractica(ctx); /* v1.69 */
""", 1)
    d.rep("""${r.estado !== "anulada" ? '<button type="button" class="btn btn-secondary btn-sm js-h-fhir">FHIR R4 JSON</button>' : ""}""", """${r.estado !== "anulada" && !r.practica ? '<button type="button" class="btn btn-secondary btn-sm js-h-fhir">FHIR R4 JSON</button>' : ""}""", 1)
    d.rep("""        if (!vaultDek) { showToast("Inicia sesión para exportar la nota descifrada."); return; }
""", """        if (!vaultDek) { showToast("Inicia sesión para exportar la nota descifrada."); return; }
        if (nota && nota.practica) { showToast("Es un caso de práctica: no se exporta como documento clínico."); return; } /* v1.69 */
""", 1)
    d.rep("""            sexo: sexo === "F" || sexo === "M" ? sexo : ""
          });
          try {
            const nextList""", """            sexo: sexo === "F" || sexo === "M" ? sexo : "",
            practica: pxPractica("") /* v1.69 · el que crea un estudiante es ficticio */
          });
          try {
            const nextList""", 1)
    d.rep("""        const dec = await RAC.backup.open("a-v2", env, pass);
        if (!dec || dec.app !== "receta" ||""", """        /* v1.69 · con otra contraseña, Safari contestaba en inglés («The operation failed…») */
        const dec = await RAC.backup.open("a-v2", env, pass).catch((e) => { throw e && e.name === "OperationError" ? new Error("Esa contraseña no abre este respaldo. Revísala.") : e; });
        if (!dec || dec.app !== "receta" ||""", 1)
    # Primera visita desde la portada: su service worker ya controla la página y salía «Nueva versión del Recetario lista» a quien apenas entraba
    d.rep("""          if (!navigator.serviceWorker.controller) return; /* primera vez: no hay nada que actualizar */
""", "", 1)
    d.rep("""        const swVigilar = (nw) => {
          if (!nw) return;
""", """        const swVigilar = (nw, habia) => {
          if (!nw || !habia) return; /* v1.69 · la primera vez no hay nada que actualizar, aunque vengas de la portada (que ya controla la página) */
""", 1)
    d.rep("swVigilar(reg.waiting);", "swVigilar(reg.waiting, !!reg.active);", 1)
    d.rep("swVigilar(reg.installing); /*", "swVigilar(reg.installing, !!reg.active); /*", 1)
    d.rep("() => swVigilar(reg.installing));", "() => swVigilar(reg.installing, !!reg.active));", 1)
    d.save()

    s = Doc("apps/receta/selftest.js")
    s.rep("""        const passCount = res.filter((x) => x.pass).length;
        const fails = res.filter""", """        t("184. v1.69 La nota de otro paciente no entra a la consulta: ni sin número de expediente, ni con el de otro, ni con otro nombre", () => {
          const e = window.RAPrincipal.util.esDe, p = { id: "px-ana", nombres: "Ana", apellidos: "Pérez Ruiz" };
          return e({ pacienteId: "px-ana", nombre: "Ana Perez Ruiz" }, p) && e({ pacienteId: "px-ana", nombre: "A.P.R." }, p) && e({ pacienteId: "px-ana", nombre: "" }, p) &&
            !e({ pacienteId: "", nombre: "Ana Pérez Ruiz" }, p) && !e({ pacienteId: "px-beto", nombre: "Ana Pérez Ruiz" }, p) && !e({ pacienteId: "px-ana", nombre: "Beto Soto" }, p) && !e(null, p);
        });
        t("185. v1.69 Si la app de adentro tiene otro peso, otra edad o le falta una alergia, se avisa antes de calcular", () => {
          const dif = (f, b, h) => window.RAPrincipal.util.distinto(Object.assign({ peso: 61, edad: 6, alergias: "Penicilinas", bl: true }, f), Object.assign({ pesoKg: 61, edad: 6, alergias: { clases: ["betalactamico_penicilina"], texto: "" } }, b), h, (c) => (ALLERGY_CLASSES.find((x) => x[0] === c) || [c, c])[1]);
          return !dif().length && /61 kg \\(aquí 16 kg\\)/.test(dif({}, { pesoKg: 16 })[0]) && /edad 6/.test(dif({}, { edad: 9 })[0]) && /no tiene su alergia/.test(dif({ alergias: "", bl: false })[0]) &&
            /no están completas/.test(dif({}, { alergias: { clases: ["betalactamico_penicilina", "aine"], texto: "" } })[0]) && !dif({ alergias: "Clindamicina, AINE", bl: false }, { alergias: { clases: ["lincosamida", "aine"], texto: "" } }).length &&
            /otro paciente con el mismo nombre/.test(dif({}, { pesoKg: null }, true)[0]) && !dif({ peso: 0 }, {}).length;
        });
        t("186. v1.69 A la app viajan todas las alergias: las marcadas y la escrita, con su nombre; y al regresar no se toman por nuevas", () => {
          const a = (c, x) => buildAtenderPayload({ id: "px-1", nombres: "Ana", apellidos: "Pérez", alergiasClases: c, alergiasTexto: x }, "mg").paciente.alergias;
          const ida = a(["aine"], "látex");
          return /AINE/.test(ida.texto) && /látex/.test(ida.texto) && ida.clases.join() === "aine" && a(["aine"], "").texto === "" && a([], "látex").texto === "látex" && /Clindamicina/.test(a(["lincosamida"], "").texto) &&
            !pxUnion({ alergiasClases: ["aine"], alergiasTexto: "látex" }, { alergias: { clases: [], texto: ida.texto } }).diffs.length && pxUnion({ alergiasClases: ["aine"] }, { alergias: { clases: [], texto: "AINEs, yodo" } }).diffs.length === 1;
        });
        t("187. v1.69 Las 90 herramientas dicen para qué sirven, y los casos de práctica no se exportan como documento clínico", () => {
          const ES = window.RAPrincipal.util.ES, L = Object.keys(ES).reduce((a, k) => a.concat(ES[k][2]), []), px = normalizePaciente({ nombres: "Elena", apellidos: "Caso", practica: true });
          return L.length === 90 && L.every((h) => typeof h[2] === "string" && h[2].length >= 4 && h[2].length <= 32) && buildResumenClinicoPdfDoc(px, { hc: null, notas: [], recetas: [], estudios: [], refs: [], consents: [], resultados: [] }, null, "marino", {}).output().includes("SIN VALIDEZ CL");
        });
        const passCount = res.filter((x) => x.pass).length;
        const fails = res.filter""", 1)
    s.save()

    w = Doc("apps/receta/sw.js")
    w.rep("para Recetario v" + VIEJA, "para Recetario v" + NUEVA, 1)
    w.rep('const CACHE_NAME = "receta-assist-v%s";' % VIEJA, 'const CACHE_NAME = "receta-assist-v%s";' % NUEVA, 1)
    w.rep('const V = "?v=%s";' % VIEJA, 'const V = "?v=%s";' % NUEVA, 1)
    w.save()


def huella(f):
    with io.open(os.path.join(ROOT, "apps/receta", f), encoding="utf-8") as a: return hashlib.sha256(a.read().encode("utf-8")).hexdigest()[:12]


w = Doc("apps/receta/sw.js")
vieja = [x for x in w.txt.split("\n") if x.startswith("// catalogo.js ")][0]
nueva = "// " + " · ".join("%s %s" % (f, huella(f)) for f in ("catalogo.js", "plantillas.js", "selftest.js", "principal.js", "principal.css"))
if vieja != nueva:
    w.rep(vieja, nueva, 1)
    w.save()
