# Uso: python herramientas/tablero_contenido.py
# Genera docs/TABLERO-CONTENIDO.md: qué contenido de estudio falta aprobar, por especialidad y banco.
# Solo lee apps/study/contenido y apps/{enarm,usmle,mir}/data. Rumbo: docs/ROADMAP.md Fase 1-B.
import io, json, glob, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ESTADOS = ["borrador", "en_revision", "aprobado", "live"]


def load(p):
    with io.open(p, encoding="utf-8") as f:
        return json.load(f)


def study():
    filas = {}
    for p in sorted(glob.glob(os.path.join(ROOT, "apps", "study", "contenido", "*", "*.json"))):
        esp = os.path.basename(os.path.dirname(p))
        try:
            d = load(p)
        except Exception:
            continue
        if not isinstance(d, dict) or "estado" not in d:
            continue
        f = filas.setdefault(esp, {e: 0 for e in ESTADOS})
        e = d.get("estado") or "borrador"
        f[e] = f.get(e, 0) + 1
    return filas


def bancos():
    out = []
    for app in ("enarm", "usmle", "mir"):
        for p in sorted(glob.glob(os.path.join(ROOT, "apps", app, "data", "*.json"))):
            if os.path.basename(p) == "manifest-index.json":
                continue
            try:
                d = load(p)
            except Exception:
                continue
            if not isinstance(d, dict):
                continue
            casos = d.get("casos_seriados") or d.get("casos") or []
            reactivos = sum(len(c.get("reactivos") or c.get("preguntas") or []) for c in casos if isinstance(c, dict))
            otros = sum(len(v) for k, v in d.items() if isinstance(v, list) and k not in ("casos_seriados", "casos"))
            out.append((app, os.path.basename(p), d.get("estado", "?"), len(casos), reactivos, otros))
    return out


def main():
    s = study()
    b = bancos()
    hoy = datetime.date.today().isoformat()
    L = ["# Tablero de revisión de contenido", "",
         "> Generado con `python herramientas/tablero_contenido.py` el " + hoy + ". No editar a mano. Rumbo: `docs/ROADMAP.md` Fase 1-B.",
         "> Definición de terminado: `docs/PLAN-MAESTRO.md` b). Solo el médico aprueba.", "",
         "## Resident Study (temas por especialidad)", "",
         "| Especialidad | Borrador | En revisión | Aprobado | Publicado (live) | Total |", "|---|---|---|---|---|---|"]
    tot = {e: 0 for e in ESTADOS}
    for esp in sorted(s, key=lambda k: (-(s[k]["borrador"] + s[k]["en_revision"]), k)):
        f = s[esp]
        n = sum(f.values())
        for e in ESTADOS:
            tot[e] += f.get(e, 0)
        L.append("| %s | %d | %d | %d | %d | %d |" % (esp, f["borrador"], f["en_revision"], f.get("aprobado", 0), f.get("live", 0), n))
    L.append("| **Total** | **%d** | **%d** | **%d** | **%d** | **%d** |" % (tot["borrador"], tot["en_revision"], tot["aprobado"], tot["live"], sum(tot.values())))
    L += ["", "## Bancos de preguntas", "",
          "| App | Archivo | Estado | Casos | Reactivos | Otros (perlas, etc.) |", "|---|---|---|---|---|---|"]
    resumen = {}
    for app, arch, est, c, r, o in b:
        L.append("| %s | `%s` | %s | %d | %d | %d |" % (app, arch, est, c, r, o))
        a = resumen.setdefault(app, [0, 0])
        a[0] += r
        a[1] += r if est in ("aprobado", "live") else 0
    tyo = s.get("tyo", {})
    tyo_aprobados = tyo.get("aprobado", 0) + tyo.get("live", 0)
    tyo_total = sum(tyo.values())
    L += ["", "## Meta de la Fase 1", "",
          "- **ENARM:** un simulacro completo de 280 reactivos aprobado. Hoy: %d reactivos, %d aprobados." % tuple(resumen.get("enarm", [0, 0])),
          "- **Study:** TyO tiene %d/%d temas aprobados; seguir con las troncales (MI, Cx, GyO, Pedi)." % (tyo_aprobados, tyo_total),
          "- **Orden sugerido de revisión:** primero lo que ya está «en revisión», luego troncales con más borradores."]
    hojas = sorted(glob.glob(os.path.join(ROOT, "docs", "revision-*", "LEEME.md")))
    if hojas:
        L += ["", "## Hojas de revisión disponibles", ""]
        for rp in hojas:
            carpeta = os.path.basename(os.path.dirname(rp))
            L.append("- [%s/LEEME.md](%s/LEEME.md)" % (carpeta, carpeta))
    p = os.path.join(ROOT, "docs", "TABLERO-CONTENIDO.md")
    with io.open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L) + "\n")
    print("ok", p)


if __name__ == "__main__":
    main()
