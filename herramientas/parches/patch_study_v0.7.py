# -*- coding: utf-8 -*-
"""
Resident Study v0.6 -> v0.7:
Ampliación Troncales Lote 1 (MI, Cx, GyO, Pedi: +4 temas R2 / Unidad 3 c/u -> 12 temas c/u, 120 temas totales).
Cada tema nuevo cumple esquema v1.1 estricto (tabla_rapida, banderas_rojas, enlaces_assist, error_critico).
"""
import importlib.util
import json
import os
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
STUDY_DIR = ROOT / "apps" / "study"
CONT_DIR = STUDY_DIR / "contenido"
PARCHES_DIR = pathlib.Path(__file__).resolve().parent


def rd(p):
    return p.read_text(encoding="utf-8")


def wr(p, s):
    p.write_text(s, encoding="utf-8", newline="\n")


def rep(s, a, b, n=1, label=""):
    c = s.count(a)
    if c != n:
        raise RuntimeError(f"[{label}] Esperaba {n} coincidencia(s), encontré {c} para:\n{a[:100]}")
    return s.replace(a, b)


def load_spec(mod_name, file_name):
    p = PARCHES_DIR / file_name
    spec = importlib.util.spec_from_file_location(mod_name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    packs = [
        ("mi", load_spec("mi_v07", "_study_v07_mi.py")),
        ("cx", load_spec("cx_v07", "_study_v07_cx.py")),
        ("gyo", load_spec("gyo_v07", "_study_v07_gyo.py")),
        ("pedi", load_spec("pedi_v07", "_study_v07_pedi.py")),
    ]

    added_assets = []
    for esp_id, mod in packs:
        esp_dir = CONT_DIR / esp_id
        slugs = []
        for topic in mod.TOPICS:
            slug = topic["slug"]
            slugs.append(slug)
            t_path = esp_dir / f"{slug}.json"
            wr(t_path, json.dumps(topic, ensure_ascii=False, indent=2) + "\n")
            added_assets.append(f'  "./contenido/{esp_id}/{slug}.json"')

        tem_path = esp_dir / "temario.json"
        tem = json.loads(rd(tem_path))
        tem["version"] = "0.3"
        if not any(u.get("id") == mod.UNIT_INFO["id"] for u in tem["unidades"]):
            tem["unidades"].append({
                "id": mod.UNIT_INFO["id"],
                "titulo": mod.UNIT_INFO["titulo"],
                "anios": mod.UNIT_INFO["anios"],
                "temas": slugs,
            })
        wr(tem_path, json.dumps(tem, ensure_ascii=False, indent=2) + "\n")

    # 1. apps/study/sw.js
    sw_path = STUDY_DIR / "sw.js"
    sw = rd(sw_path)
    sw = rep(sw, 'const CACHE_NAME = "study-v0.6";', 'const CACHE_NAME = "study-v0.7";', 1, "sw-ver")
    sw_anchor = '  "./contenido/radio/medios-contraste-seguridad-nefroproteccion.json"\n];'
    sw_repl = (
        '  "./contenido/radio/medios-contraste-seguridad-nefroproteccion.json",\n'
        + ",\n".join(added_assets)
        + "\n];"
    )
    sw = rep(sw, sw_anchor, sw_repl, 1, "sw-assets")
    wr(sw_path, sw)

    # 2. apps/study/index.html
    h_path = STUDY_DIR / "index.html"
    h = rd(h_path)
    h = rep(h, "Resident Study v0.6", "Resident Study v0.7", 2, "title-foot")
    h = rep(h, '<span class="spec-pill" id="ver-pill">v0.6</span>', '<span class="spec-pill" id="ver-pill">v0.7</span>', 1, "ver-pill")
    h = rep(h, '<span id="about-ver">v0.6</span>', '<span id="about-ver">v0.7</span>', 1, "about-ver")
    h = rep(
        h,
        'version: "0.6", cacheName: "study-v0.6", prefix: "ra_v1_study_", tests: 46,',
        'version: "0.7", cacheName: "study-v0.7", prefix: "ra_v1_study_", tests: 47,',
        1,
        "cfg",
    )
    h = rep(h, "Autodiagnóstico (46 pruebas)", "Autodiagnóstico (47 pruebas)", 1, "st-h4")
    h = rep(h, "Ejecutar pruebas (46)", "Ejecutar pruebas (47)", 1, "st-btn")

    ancla = '        await t("38. Contador de pruebas igual en botón, título y configuración"'
    test47 = (
        '        await t("47. Ampliación Troncales Lote 1 (v0.7): MI, Cx, GyO y Pedi con 3 unidades y 12 temas v1.1 válidos (total >= 120 temas)", async () => {\n'
        '          const mods = ["mi", "cx", "gyo", "pedi"];\n'
        '          const reg = await fetch("./contenido/modulos.json", { cache: "no-store" }).then((r) => r.json());\n'
        '          let total = 0;\n'
        '          for (const m of reg.modulos.filter((x) => x.estado === "live")) {\n'
        '            const tm = await fetch("./contenido/" + m.id + "/temario.json", { cache: "no-store" }).then((r) => r.json());\n'
        '            const slugs = (tm.unidades || []).flatMap((u) => u.temas || []);\n'
        '            total += slugs.length;\n'
        '            if (mods.includes(m.id)) {\n'
        '              if ((tm.unidades || []).length < 3 || slugs.length < 12) return false;\n'
        '              const u3 = (tm.unidades || []).find((u) => u.id === "u3");\n'
        '              if (!u3 || u3.anios !== "R2" || u3.temas.length !== 4) return false;\n'
        '              const ts = await Promise.all(u3.temas.map((sl) => fetch("./contenido/" + m.id + "/" + sl + ".json", { cache: "no-store" }).then((r) => r.json())));\n'
        '              if (ts.some((x) => x.estado !== "borrador" || validarTema(x).length > 0 || !x.resumen.tabla_rapida || !(x.resumen.banderas_rojas || []).length)) return false;\n'
        '            }\n'
        '          }\n'
        '          return total >= 120;\n'
        '        });\n'
    )
    h = rep(h, ancla, test47 + ancla, 1, "test47")
    wr(h_path, h)
    print(f"OK Study v0.7: +{len(added_assets)} temas escritos, temarios, sw.js y index.html (47 pruebas) actualizados.")


if __name__ == "__main__":
    main()
