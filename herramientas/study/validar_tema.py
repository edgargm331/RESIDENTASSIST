# Valida uno o más temas de Resident Study contra contenido/ESQUEMA.md (v1 y v1.1 retrocompatible).
# Uso: python herramientas/study/validar_tema.py apps/study/contenido/<esp>/<slug>.json [...]
import io, json, re, sys
from collections import deque

SAFE_HREF_RE = re.compile(r"^(?:\.\./|\./)[a-z0-9_/?=&-]+$", re.I)
PII_PATTERNS = [
    ("identificador", re.compile(r"\b(CURP|NSS|RFC|expediente n[uú]m)\b")),
    ("CURP", re.compile(r"\b[A-Z]{4}\d{6}[HM][A-Z]{5}[A-Z0-9]\d\b")),
    ("NSS", re.compile(r"\b\d{2}-\d{2}-\d{2}-\d{4}-\d\b")),
    ("correo", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
]

def _non_empty_str(v):
    return isinstance(v, str) and len(v.strip()) > 0

def errores(p):
    E = []
    try:
        t = json.load(io.open(p, encoding="utf-8"))
    except Exception as ex:
        return ["JSON inválido: %s" % ex]
    if not isinstance(t, dict):
        return ["el tema debe ser un objeto JSON"]
    req = ["esquema", "slug", "titulo", "anio", "minutos", "estado", "aprobado", "guias", "resumen", "novedades", "tarjetas", "preguntas", "caso"]
    for k in req:
        if k not in t: E.append("falta " + k)
    if E: return E
    if t["esquema"] != 1: E.append("esquema != 1")
    if not _non_empty_str(t["slug"]) or not p.replace("\\", "/").endswith("/" + t["slug"] + ".json"):
        E.append("slug no coincide con el archivo")
    if not _non_empty_str(t["titulo"]): E.append("titulo vacío")
    if t["anio"] not in ("R1", "R2", "R3", "R4"): E.append("anio inválido")
    if not isinstance(t["minutos"], (int, float)) or isinstance(t["minutos"], bool) or t["minutos"] <= 0:
        E.append("minutos inválido")
    if t["estado"] != "borrador" or t["aprobado"] is not None: E.append("debe ser borrador con aprobado null")
    if not isinstance(t["guias"], list) or not t["guias"]: E.append("sin guías")
    else:
        for g in t["guias"]:
            if not isinstance(g, dict):
                E.append("guía inválida: %r" % g)
                continue
            a = g.get("anio")
            if not _non_empty_str(g.get("nombre")) or not ((isinstance(a, int) and not isinstance(a, bool) and 1900 <= a <= 2100) or a == "POR PRECISAR"):
                E.append("guía con año inválido: %r" % g)
    r = t["resumen"]
    if not isinstance(r, dict) or not _non_empty_str(r.get("intro")) or not isinstance(r.get("secciones"), list) or not r.get("secciones"):
        E.append("resumen incompleto")
    else:
        for s in r.get("secciones", []):
            if not isinstance(s, dict) or not _non_empty_str(s.get("titulo")) or not isinstance(s.get("puntos"), list) or not s.get("puntos") or any(not _non_empty_str(pt) for pt in s["puntos"]):
                E.append("sección vacía o inválida")
        if "tabla_rapida" in r and r["tabla_rapida"] is not None:
            tr = r["tabla_rapida"]
            if not isinstance(tr, dict):
                E.append("resumen.tabla_rapida debe ser objeto")
            else:
                cols = tr.get("columnas")
                filas = tr.get("filas")
                if not _non_empty_str(tr.get("titulo")):
                    E.append("resumen.tabla_rapida sin título")
                if not isinstance(cols, list) or len(cols) < 2 or any(not _non_empty_str(col) for col in cols):
                    E.append("resumen.tabla_rapida.columnas requiere >= 2 encabezados")
                if not isinstance(filas, list) or len(filas) < 1:
                    E.append("resumen.tabla_rapida.filas requiere >= 1 fila")
                elif isinstance(cols, list):
                    for idx, fila in enumerate(filas):
                        if not isinstance(fila, list) or len(fila) != len(cols) or any(not isinstance(cel, str) for cel in fila):
                            E.append("resumen.tabla_rapida.filas[%d] no coincide con columnas" % idx)
        if "banderas_rojas" in r and r["banderas_rojas"] is not None:
            br = r["banderas_rojas"]
            if not isinstance(br, list) or len(br) < 1 or any(not _non_empty_str(x) for x in br):
                E.append("resumen.banderas_rojas debe ser lista de cadenas no vacías")

    if "enlaces_assist" in t and t["enlaces_assist"] is not None:
        ea = t["enlaces_assist"]
        if not isinstance(ea, list):
            E.append("enlaces_assist debe ser lista")
        else:
            for idx, el in enumerate(ea):
                if not isinstance(el, dict) or not _non_empty_str(el.get("etiqueta")) or not _non_empty_str(el.get("href")) or not SAFE_HREF_RE.match(el["href"]):
                    E.append("enlaces_assist[%d] inválido o ruta no relativa/insegura" % idx)

    if not 12 <= len(t["tarjetas"]) <= 18: E.append("tarjetas: %d (12–18)" % len(t["tarjetas"]))
    if not 8 <= len(t["preguntas"]) <= 12: E.append("preguntas: %d (8–12)" % len(t["preguntas"]))
    ids = [c.get("id") for c in t["tarjetas"]] + [q.get("id") for q in t["preguntas"]]
    if len(ids) != len(set(ids)): E.append("ids repetidos")
    for c in t["tarjetas"]:
        if not re.match(r"^t\d+$", str(c.get("id", ""))) or not _non_empty_str(c.get("f")) or not _non_empty_str(c.get("r")):
            E.append("tarjeta mal formada " + str(c.get("id", "?")))
    for q in t["preguntas"]:
        if not re.match(r"^p\d+$", str(q.get("id", ""))) or not _non_empty_str(q.get("pregunta")):
            E.append("pregunta mal formada " + str(q.get("id", "?")))
        o = q.get("opciones", [])
        if not isinstance(o, list) or len(o) != 4: E.append(str(q.get("id", "?")) + ": no tiene 4 opciones")
        else:
            if sum(1 for x in o if x.get("ok") is True) != 1: E.append(q["id"] + ": no tiene exactamente una correcta")
            if any(not _non_empty_str(x.get("t")) or not _non_empty_str(x.get("e")) or not isinstance(x.get("ok"), bool) for x in o):
                E.append(q["id"] + ": opción sin texto, explicación o ok booleano")

    c = t["caso"]
    n = c.get("nodos", {}) if isinstance(c, dict) else {}
    if not isinstance(c, dict) or not _non_empty_str(c.get("titulo")) or not isinstance(n, dict) or c.get("inicio") not in n:
        E.append("caso sin título o inicio inválido")
    else:
        if not 4 <= len(n) <= 8: E.append("caso: %d nodos (4–8)" % len(n))
        if not any(isinstance(v, dict) and v.get("fin") is True for v in n.values()): E.append("caso sin final")
        por_ok, por_mal = set(), set()
        for k, v in n.items():
            if not isinstance(v, dict) or not _non_empty_str(v.get("texto")):
                E.append("nodo sin texto " + k)
                continue
            if v.get("fin"): continue
            op = v.get("opciones", [])
            if not isinstance(op, list) or not 2 <= len(op) <= 3:
                E.append("nodo %s: %d opciones (2–3)" % (k, len(op) if isinstance(op, list) else 0))
                continue
            for x in op:
                if not isinstance(x, dict):
                    E.append("opción inválida en " + k)
                    continue
                if x.get("ir") not in n: E.append("nodo %s apunta a %r inexistente" % (k, x.get("ir")))
                if not _non_empty_str(x.get("t")) or not _non_empty_str(x.get("fb")) or not isinstance(x.get("ok"), bool):
                    E.append("opción mal formada en " + k)
                if "error_critico" in x and not isinstance(x["error_critico"], bool):
                    E.append("error_critico debe ser booleano en " + k)
                if x.get("ir") != k: (por_ok if x.get("ok") else por_mal).add(x.get("ir"))
        for k, v in n.items():
            if isinstance(v, dict) and not v.get("fin") and k in por_mal and k not in por_ok and k != c.get("inicio") and any(x.get("ok") for x in v.get("opciones", [])):
                E.append("nodo de error %s tiene una opción ok:true (no cuenta como acierto)" % k)
        # Alcanzabilidad BFS desde inicio
        vis = {c["inicio"]}
        q = deque([c["inicio"]])
        while q:
            curr = n.get(q.popleft(), {})
            if isinstance(curr, dict) and not curr.get("fin"):
                for x in curr.get("opciones", []):
                    dest = x.get("ir") if isinstance(x, dict) else None
                    if dest in n and dest not in vis:
                        vis.add(dest)
                        q.append(dest)
        for k in n:
            if k not in vis:
                E.append("nodo inalcanzable desde inicio (BFS): " + k)

    txt = json.dumps(t, ensure_ascii=False)
    for label, pat in PII_PATTERNS:
        if pat.search(txt):
            E.append("posible dato identificador (%s)" % label)
    if re.search(r"cenetec-difusion\.com", txt, re.I):
        E.append("dominio prohibido: cenetec-difusion.com")
    return E

if __name__ == "__main__":
    ok = True
    for p in sys.argv[1:]:
        e = errores(p)
        print(("OK   " if not e else "FALLA ") + p + ("" if not e else "\n  - " + "\n  - ".join(e)))
        ok = ok and not e
    sys.exit(0 if ok else 1)
