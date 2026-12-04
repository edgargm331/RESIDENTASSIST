# Recetario v1.10: búsqueda única. Al escribir 3+ letras en el buscador del catálogo, arriba aparecen hasta 3 plantillas
# (propias primero) que coinciden con el padecimiento o el fármaco; un toque abre su vista previa. 79 -> 80 pruebas.
import io
base = r"C:\Users\52445\residentassist\apps\receta"
def load(p):
    with io.open(p, encoding="utf-8", newline="") as f: return f.read()
def save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
H = load(base + r"\index.html"); S = load(base + r"\sw.js")
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)
H = rep(H, "/* Recetario v1.9 · Tema Base44", "/* Recetario v1.10 · Tema Base44", 1)
H = rep(H, '<span class="spec-pill">v1.9</span>', '<span class="spec-pill">v1.10</span>', 1)
H = rep(H, 'const VERSION = "1.9";', 'const VERSION = "1.10";', 1)
H = rep(H, "Autodiagnóstico determinístico (79 pruebas)", "Autodiagnóstico determinístico (80 pruebas)", 1)
H = rep(H, "Ejecutar pruebas (79)", "Ejecutar pruebas (80)", 1)
H = rep(H, "/* --------------------------------------------------- 79 Pruebas determinísticas */", "/* --------------------------------------------------- 80 Pruebas determinísticas */", 1)
S = rep(S, "Recetario v1.9", "Recetario v1.10", 1)
S = rep(S, 'const CACHE_NAME = "receta-assist-v1.9";', 'const CACHE_NAME = "receta-assist-v1.10";', 1)
H = rep(H, 'placeholder="Buscar genérico (ej. amoxicilina, losartán)..."', 'placeholder="Buscar fármaco o padecimiento (ej. amoxicilina, faringitis)..."', 1)
H = rep(H, '''        const host = $("rx-cat-results");
        host.innerHTML = hits.length ? "" : '<p class="muted">Sin coincidencias en el catálogo.</p>';
''', '''        const host = $("rx-cat-results");
        const tpls = q.length >= 3 ? catSearchTemplates(q) : []; // v1.10 · búsqueda única (solo con 3+ letras)
        host.innerHTML = hits.length || tpls.length ? "" : '<p class="muted">Sin coincidencias en el catálogo.</p>';
        tpls.forEach(({ t, propia }) => {
          const bt = document.createElement("button");
          bt.type = "button"; bt.className = "cat-row";
          bt.innerHTML = `<div class="cat-top"><span class="cat-name">${esc(t.nombre)}</span><span class="badge gold">${propia ? "Mi plantilla" : "Plantilla"}</span></div>
            <div class="muted">${esc((t.items || []).map(tplGen).join(" · "))}</div>`;
          bt.onclick = () => openTplSheet(t, propia);
          host.appendChild(bt);
        });
''', 1)
H = rep(H, "      function tplMatches(t, q) {", '''      function catSearchTemplates(q, n) {
        const nq = tplNorm(String(q || "").trim());
        if (nq.length < 3) return [];
        const out = [];
        (vaultDek ? statePlantillas.items : []).forEach((t) => { if (tplMatches(t, nq)) out.push({ t, propia: true }); });
        RX_PLANTILLAS.forEach((t) => { if (tplMatches(t, nq)) out.push({ t, propia: false }); });
        return out.slice(0, n || 3);
      }
      function tplMatches(t, q) {''', 1)
T = r'''        t("80. Búsqueda única: con 3+ letras el buscador también sugiere plantillas (propias primero, máx. 3); con menos no (v1.10)", () => {
          const prev = statePlantillas;
          try {
            const far = catSearchTemplates("faringitis").map((x) => x.t.id);
            const amox = catSearchTemplates("amoxicilina");
            const ivu = catSearchTemplates("IVU").map((x) => x.t.id);
            statePlantillas = { items: [{ id: "p_x", nombre: "Lumbalgia mía", items: [{ catId: "naproxeno" }] }] };
            const mia = catSearchTemplates("lumbalgia");
            return far.indexOf("faringo") >= 0 && far.length >= 2 && amox.length === 3 && ivu.indexOf("ivu") >= 0 && ivu.indexOf("ivu_fosfo") >= 0 &&
              catSearchTemplates("am").length === 0 && catSearchTemplates("").length === 0 && catSearchTemplates("zzzzz").length === 0 &&
              (!vaultDek || (mia[0].propia === true && mia[0].t.id === "p_x")) && mia.some((x) => x.t.id === "lumbalgia");
          } finally { statePlantillas = prev; }
        });

        const passCount = res.filter((x) => x.pass).length;'''
H = rep(H, "\n        const passCount = res.filter((x) => x.pass).length;", "\n" + T, 1)
save(base + r"\index.html", H); save(base + r"\sw.js", S)
print("ok v1.10")
