#!/usr/bin/env python3
"""
Construye core/ra-cie10-1.0.js (ES5 puro, 100 % offline) unificando los
catálogos públicos CIE-10 OMS en español en scratch (verasativa/CIE-10,
epestanamx/cie10-mysql y cayasso/cie10) más Cap. XXII OMS y K35 actualizados.
"""

import json
import re
import subprocess
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT_JS = ROOT / "core" / "ra-cie10-1.0.js"
SCRATCH_SOURCES = Path(
    r"C:\Users\52445\.gemini\antigravity\brain\cb854e1a-3720-45bf-9a03-a381336f2c9e\scratch\cie_sources"
)

CHAPTERS = [
    ("I", "A00-B99", "Ciertas enfermedades infecciosas y parasitarias", "A00", "B99"),
    ("II", "C00-D48", "Tumores [neoplasias]", "C00", "D49"),
    ("III", "D50-D89", "Enfermedades de la sangre y órganos hematopoyéticos", "D50", "D89"),
    ("IV", "E00-E90", "Enfermedades endocrinas, nutricionales y metabólicas", "E00", "E90"),
    ("V", "F00-F99", "Trastornos mentales y del comportamiento", "F00", "F99"),
    ("VI", "G00-G99", "Enfermedades del sistema nervioso", "G00", "G99"),
    ("VII", "H00-H59", "Enfermedades del ojo y sus anexos", "H00", "H59"),
    ("VIII", "H60-H95", "Enfermedades del oído y de la apófisis mastoides", "H60", "H95"),
    ("IX", "I00-I99", "Enfermedades del sistema circulatorio", "I00", "I99"),
    ("X", "J00-J99", "Enfermedades del sistema respiratorio", "J00", "J99"),
    ("XI", "K00-K93", "Enfermedades del sistema digestivo", "K00", "K95"),
    ("XII", "L00-L99", "Enfermedades de la piel y del tejido subcutáneo", "L00", "L99"),
    ("XIII", "M00-M99", "Enfermedades del sistema osteomuscular y tejido conjuntivo", "M00", "M99"),
    ("XIV", "N00-N99", "Enfermedades del sistema genitourinario", "N00", "N99"),
    ("XV", "O00-O99", "Embarazo, parto y puerperio", "O00", "O99"),
    ("XVI", "P00-P96", "Afecciones originadas en el período perinatal", "P00", "P96"),
    ("XVII", "Q00-Q99", "Malformaciones congénitas y anomalías cromosómicas", "Q00", "Q99"),
    ("XVIII", "R00-R99", "Síntomas, signos y hallazgos anormales clínicos/lab.", "R00", "R99"),
    ("XIX", "S00-T98", "Traumatismos, envenenamientos y otras causas externas", "S00", "T99"),
    ("XX", "V01-Y98", "Causas externas de morbilidad y de mortalidad", "V00", "Y99"),
    ("XXI", "Z00-Z99", "Factores que influyen en el estado de salud", "Z00", "Z99"),
    ("XXII", "U00-U99", "Códigos para situaciones especiales (COVID-19 / RAM)", "U00", "U99"),
]

OMS_UPDATES = {
    "K35.2": "Apendicitis aguda con peritonitis generalizada",
    "K35.3": "Apendicitis aguda con peritonitis localizada",
    "K35.8": "Apendicitis aguda, otra y la no especificada",
    "U07.1": "COVID-19, virus identificado",
    "U07.2": "COVID-19, virus no identificado",
    "U08.9": "Historia personal de COVID-19, no especificada",
    "U09.9": "Condición de salud posterior a COVID-19, no especificada",
    "U10.9": "Síndrome inflamatorio multisistémico asociado con COVID-19, no especificado",
    "U82.0": "Resistencia a la penicilina",
    "U82.1": "Resistencia a la meticilina",
    "U82.2": "Resistencia a betalactamasas de espectro extendido (BLEE)",
    "U82.8": "Resistencia a otros antibióticos betalactámicos",
    "U82.9": "Resistencia a antibióticos betalactámicos, no especificada",
    "U83.0": "Resistencia a la vancomicina",
    "U83.1": "Resistencia a otros antibióticos glucopéptidos",
    "U83.2": "Resistencia a las quinolonas",
    "U83.7": "Resistencia a múltiples antibióticos",
    "U83.8": "Resistencia a otros antibióticos especificados",
    "U83.9": "Resistencia a antibiótico, no especificada",
    "U84.0": "Resistencia a agentes antiparasitarios",
    "U84.1": "Resistencia a agentes antimicóticos",
    "U84.2": "Resistencia a agentes antivirales",
    "U84.3": "Resistencia a fármacos antituberculosos",
    "U84.7": "Resistencia a múltiples agentes antimicrobianos",
    "U84.8": "Resistencia a otros agentes antimicrobianos especificados",
    "U84.9": "Resistencia a agentes antimicrobianos, no especificada",
    "U85": "Resistencia a fármacos antineoplásicos",
}

SPANISH_COMMON_FIXES = {
    "Hipertension": "Hipertensión",
    "hipertension": "hipertensión",
    "Infeccion": "Infección",
    "infeccion": "infección",
    "Cronica": "Crónica",
    "cronica": "crónica",
    "Cronico": "Crónico",
    "cronico": "crónico",
    "Neumonia": "Neumonía",
    "neumonia": "neumonía",
    "Migrana": "Migraña",
    "migrana": "migraña",
    "Colera": "Cólera",
    "colera": "cólera",
    "Diabetes mellitus no insulinodependiente": "Diabetes mellitus tipo 2 (no insulinodependiente)",
}

CODE_RE = re.compile(r"^[A-Z]\d{2}(?:\.[0-9A-Z])?$")


def read_text_auto(path: Path) -> str:
    raw = path.read_bytes()
    if raw.startswith(b"\xff\xfe") or raw.startswith(b"\xfe\xff"):
        return raw.decode("utf-16", errors="replace")
    if raw.startswith(b"\xef\xbb\xbf"):
        return raw.decode("utf-8-sig", errors="replace")
    return raw.decode("utf-8", errors="replace")


def ensure_sources():
    SCRATCH_SOURCES.mkdir(parents=True, exist_ok=True)
    specs = [
        ("epestanamx/cie10-mysql", "cie10-mysql.sql"),
        ("verasativa/CIE-10", "codes.json"),
        ("cayasso/cie10", "cie10-array.json"),
    ]
    for repo, fname in specs:
        p = SCRATCH_SOURCES / fname
        if not p.exists() or p.stat().st_size < 1000:
            raw = subprocess.check_output(
                ["gh", "api", "-H", "Accept: application/vnd.github.raw", f"repos/{repo}/contents/{fname}"]
            )
            p.write_bytes(raw)


def norm_code(raw: str) -> str:
    c = str(raw or "").strip().upper().replace(" ", "")
    c = re.sub(r"[.\-]+$", "", c)
    if re.match(r"^[A-Z]\d{2}[0-9A-Z]$", c):
        c = c[:3] + "." + c[3]
    if not CODE_RE.match(c):
        return ""
    return c


def clean_desc(raw: str) -> str:
    d = str(raw or "")
    d = d.replace("\\'", "'").replace('\\"', '"').replace("\t", " ").replace("\r", " ").replace("\n", " ")
    d = re.sub(r"\s+", " ", d).strip()
    if not d or "\ufffd" in d or "?" * 2 in d:
        return ""
    d = d[0].upper() + d[1:] if len(d) > 1 else d.upper()
    return d


def accent_score(desc: str) -> tuple:
    accents = sum(1 for ch in desc if ch in "áéíóúüñÁÉÍÓÚÜÑ")
    clean_ascii_penalty = 1 if ("?" in desc or "\ufffd" in desc) else 0
    return (-clean_ascii_penalty, accents, -abs(len(desc) - 55), len(desc))


def parse_sql_tuples(sql_text: str):
    out = []
    pat = re.compile(r"\(\d+,'([A-Za-z]\d{2}[A-Za-z0-9]?)','((?:[^'\\]|\\.|'')*)',\d+\)")
    for block_name in ("categoriasCie10", "diagnosticosCie10"):
        for m in re.finditer(rf"INSERT INTO `{block_name}` VALUES ([^\n;]+)", sql_text):
            vals = m.group(1)
            for row in pat.finditer(vals):
                code = norm_code(row.group(1))
                desc = clean_desc(row.group(2).replace("''", "'"))
                if code and desc:
                    out.append((code, desc, 2 if block_name == "categoriasCie10" else 2))
    return out


def parse_verasativa(json_text: str):
    out = []
    data = json.loads(json_text)
    for it in data:
        if not isinstance(it, dict):
            continue
        lvl = it.get("level")
        if lvl not in (2, 3):
            continue
        code = norm_code(it.get("code", ""))
        desc = clean_desc(it.get("description", ""))
        if code and desc:
            out.append((code, desc, 3))
    return out


def parse_cayasso(json_text: str):
    out = []
    data = json.loads(json_text)
    for it in data:
        if not isinstance(it, dict):
            continue
        code = norm_code(it.get("c", ""))
        desc = clean_desc(it.get("d", ""))
        if code and desc:
            out.append((code, desc, 1))
    return out


def js_escape(s: str) -> str:
    return (
        s.replace("\\", "\\\\")
        .replace('"', '\\"')
        .replace("\n", "\\n")
        .replace("\r", "")
        .replace("\t", "\\t")
        .replace("</", "<\\/")
    )


def build():
    ensure_sources()
    sql_txt = read_text_auto(SCRATCH_SOURCES / "cie10-mysql.sql")
    vera_txt = read_text_auto(SCRATCH_SOURCES / "codes.json")
    cay_txt = read_text_auto(SCRATCH_SOURCES / "cie10-array.json")

    candidates = {}
    for src_rows in (parse_cayasso(cay_txt), parse_sql_tuples(sql_txt), parse_verasativa(vera_txt)):
        for code, desc, prio in src_rows:
            prev = candidates.get(code)
            score = (prio, accent_score(desc))
            if prev is None or score > prev[0]:
                candidates[code] = (score, desc)

    for code, desc in OMS_UPDATES.items():
        nc = norm_code(code)
        cd = clean_desc(desc)
        if nc and cd:
            candidates[nc] = ((10, accent_score(cd)), cd)

    # Normalizar ortografía frecuente en entradas que solo vinieron sin acentos
    word_fixes = [
        (re.compile(r"\bmencion\b"), "mención"),
        (re.compile(r"\bcomplicacion\b"), "complicación"),
        (re.compile(r"\boftalmicas\b"), "oftálmicas"),
        (re.compile(r"\bdiagnostico\b"), "diagnóstico"),
        (re.compile(r"\bclinico\b"), "clínico"),
    ]
    entries = []
    for code in sorted(candidates.keys()):
        desc = candidates[code][1]
        for k, v in SPANISH_COMMON_FIXES.items():
            if desc.startswith(k):
                desc = v + desc[len(k):]
                break
        for pat, rep_w in word_fixes:
            desc = pat.sub(rep_w, desc)
        entries.append((code, desc))

    assert len(entries) >= 13000, f"Se esperaban >= 13000 códigos, obtenidos {len(entries)}"

    raw_str = "\n".join(f"{c}\t{d}" for c, d in entries)
    chapters_js = ",\n    ".join(
        f'{{ id: "{cid}", range: "{rng}", title: "{js_escape(ttl)}", start: "{st}", end: "{en}" }}'
        for cid, rng, ttl, st, en in CHAPTERS
    )

    js = f'''/* ra-cie10-1.0.js — Biblioteca compartida de diagnósticos CIE-10 OMS en español (ES5 puro, 100 % offline).
   Fuente: unificación de catálogos OMS en español + Capítulo XXII OMS (COVID-19 / RAM) + K35 actualizado.
   Generado por herramientas/cie10/build_cie10.py — total: {len(entries)} códigos. */
(function (root) {{
  "use strict";

  var VERSION = "1.0.0";

  var CHAPTERS = [
    {chapters_js}
  ];

  var SYNONYMS = {{
    "hta": ["I10", "I11.9", "I15.9"],
    "has": ["I10", "I11.9"],
    "hipertension": ["I10", "I11.9", "I12.9", "I13.9"],
    "dm2": ["E11.9", "E11.2", "E11.3", "E11.4", "E11.6", "E11"],
    "diabetes tipo 2": ["E11.9", "E11"],
    "dm1": ["E10.9", "E10.1", "E10"],
    "diabetes tipo 1": ["E10.9", "E10"],
    "dmg": ["O24.4", "O24.9"],
    "diabetes gestacional": ["O24.4"],
    "ivu": ["N39.0", "N30.0", "N10"],
    "itu": ["N39.0", "N30.0", "N10"],
    "cistitis": ["N30.0", "N30.9"],
    "pielonefritis": ["N10", "N11.9", "N12"],
    "epoc": ["J44.9", "J44.0", "J44.1"],
    "nac": ["J18.9", "J15.9", "J18.1"],
    "neumonia": ["J18.9", "J15.9", "J18.1", "J18.0"],
    "gepi": ["A09", "A08.4"],
    "gastroenteritis": ["A09", "A08.4", "K52.9"],
    "faringo": ["J03.9", "J03.0", "J02.9"],
    "faringoamigdalitis": ["J03.9", "J03.0", "J02.9"],
    "faringitis": ["J02.9", "J02.0"],
    "amigdalitis": ["J03.9", "J03.0"],
    "oma": ["H66.9", "H66.0"],
    "otitis media": ["H66.9", "H66.0"],
    "oea": ["H60.9", "H60.5"],
    "otitis externa": ["H60.9", "H60.5"],
    "sinusitis": ["J01.9", "J32.9"],
    "rinosinusitis": ["J01.9", "J32.9"],
    "iam": ["I21.9", "I21.0", "I21.1"],
    "sica": ["I21.9", "I20.0", "I24.9"],
    "infarto": ["I21.9", "I63.9"],
    "evc": ["I64", "I63.9", "I61.9"],
    "acv": ["I64", "I63.9", "I61.9"],
    "ait": ["G45.9"],
    "icc": ["I50.9", "I50.0", "I50.1"],
    "fa": ["I48"],
    "fibrilacion auricular": ["I48"],
    "tep": ["I26.9", "I26.0"],
    "tvp": ["I80.2", "I80.1"],
    "erc": ["N18.9", "N18.5", "N18.3"],
    "irc": ["N18.9", "N18.5"],
    "lra": ["N17.9"],
    "ira": ["N17.9", "J06.9"],
    "cad": ["E10.1", "E11.1"],
    "cetoacidosis": ["E10.1", "E11.1"],
    "ehh": ["E11.0"],
    "covid": ["U07.1", "U07.2", "U09.9"],
    "dengue": ["A90", "A91"],
    "tb": ["A15.0", "A16.9"],
    "tuberculosis": ["A15.0", "A16.9"],
    "vih": ["B24", "B20", "Z21"],
    "erge": ["K21.9", "K21.0"],
    "hda": ["K92.2", "K92.0", "K92.1"],
    "stda": ["K92.2", "K92.0"],
    "sop": ["E28.2"],
    "preeclampsia": ["O14.9", "O14.0", "O14.1"],
    "eclampsia": ["O15.9", "O15.0"],
    "hellp": ["O14.2"],
    "tce": ["S06.9", "S06.0", "S09.9"],
    "lumbalgia": ["M54.5", "M54.4"],
    "migrana": ["G43.9", "G43.0", "G43.1"],
    "cefalea": ["R51", "G44.2"],
    "asma": ["J45.9", "J46"],
    "depresion": ["F32.9", "F32.1", "F32.0", "F33.9"],
    "tdm": ["F32.9", "F32.1", "F33.9"],
    "ansiedad": ["F41.9", "F41.1", "F41.0"],
    "tag": ["F41.1"],
    "apendicitis": ["K35.8", "K35.2", "K35.3", "K35"],
    "colecistitis": ["K81.0", "K80.0", "K81.1"],
    "pancreatitis": ["K85", "K86.1"],
    "anemia": ["D50.9", "D64.9"],
    "dislipidemia": ["E78.5", "E78.0", "E78.2"],
    "hipotiroidismo": ["E03.9", "E03.8"],
    "obesidad": ["E66.9", "E66.0"],
    "celulitis": ["L03.9", "L03.1"],
    "conjuntivitis": ["H10.9", "H10.3", "H10.1"],
    "bronquitis": ["J20.9", "J42"],
    "influenza": ["J11.1", "J10.1"],
    "sepsis": ["A41.9", "A40.9"],
    "gastritis": ["K29.7", "K29.1", "K29.5"]
  }};

  var FOLD_MAP = {{
    "á": "a", "à": "a", "ä": "a", "â": "a",
    "é": "e", "è": "e", "ë": "e", "ê": "e",
    "í": "i", "ì": "i", "ï": "i", "î": "i",
    "ó": "o", "ò": "o", "ö": "o", "ô": "o",
    "ú": "u", "ù": "u", "ü": "u", "û": "u",
    "ñ": "n", "ç": "c"
  }};

  function normText(s) {{
    var str = String(s == null ? "" : s).toLowerCase();
    var out = "";
    var i, ch;
    if (typeof str.normalize === "function") {{
      str = str.normalize("NFD").replace(/[\\u0300-\\u036f]/g, "");
    }} else {{
      for (i = 0; i < str.length; i++) {{
        ch = str.charAt(i);
        out += FOLD_MAP[ch] || ch;
      }}
      str = out;
    }}
    return str.replace(/[^a-z0-9.\\s-]/g, " ").replace(/\\s+/g, " ").replace(/^\\s+|\\s+$/g, "");
  }}

  function normCodeQuery(s) {{
    var str = String(s == null ? "" : s).toUpperCase().replace(/[^A-Z0-9.]/g, "");
    return str.replace(/\\./g, "");
  }}

  var RAW = "{js_escape(raw_str)}";

  var ITEMS = null;
  var BY_CODE = null;

  function ensureIndex() {{
    if (ITEMS) return;
    ITEMS = [];
    BY_CODE = {{}};
    var lines = RAW.split("\\n");
    var i, tab, c, d, cDotless, item;
    for (i = 0; i < lines.length; i++) {{
      if (!lines[i]) continue;
      tab = lines[i].indexOf("\\t");
      if (tab <= 0) continue;
      c = lines[i].slice(0, tab);
      d = lines[i].slice(tab + 1);
      cDotless = c.replace(/\\./g, "");
      item = {{
        c: c,
        d: d,
        cd: cDotless,
        n: normText(d)
      }};
      ITEMS.push(item);
      BY_CODE[cDotless] = item;
    }}
  }}

  function chapterOf(code) {{
    var c = normCodeQuery(code).slice(0, 3);
    var i, ch;
    if (!c) return null;
    for (i = 0; i < CHAPTERS.length; i++) {{
      ch = CHAPTERS[i];
      if (c >= ch.start && c <= ch.end) return ch;
    }}
    return null;
  }}

  function get(code) {{
    ensureIndex();
    var k = normCodeQuery(code);
    if (!k) return null;
    var it = BY_CODE[k];
    return it ? {{ c: it.c, d: it.d, chapter: chapterOf(it.c) }} : null;
  }}

  function count() {{
    ensureIndex();
    return ITEMS.length;
  }}

  function expandTokens(tokens) {{
    var out = [];
    var i;
    for (i = 0; i < tokens.length; i++) {{
      if (tokens[i] === "fx") out.push("fractura");
      else out.push(tokens[i]);
    }}
    return out;
  }}

  function search(query, opts) {{
    ensureIndex();
    opts = opts || {{}};
    var limit = opts.limit && opts.limit > 0 ? opts.limit : 12;
    var chapFilter = opts.chapter ? String(opts.chapter).toUpperCase() : "";
    var rawQ = String(query == null ? "" : query).replace(/^\\s+|\\s+$/g, "");
    var nq = normText(rawQ);
    var cq = normCodeQuery(rawQ);
    var isCodeLike = /^[A-Z]\\d{{1,3}}$/.test(cq);
    var i, k, ch, item, hit, s;

    if (!nq && !chapFilter) return [];

    if (!nq && chapFilter) {{
      var chOut = [];
      for (i = 0; i < ITEMS.length && chOut.length < limit; i++) {{
        ch = chapterOf(ITEMS[i].c);
        if (ch && ch.id === chapFilter) {{
          chOut.push({{ c: ITEMS[i].c, d: ITEMS[i].d, chapter: ch }});
        }}
      }}
      return chOut;
    }}

    var boosted = {{}};
    var boostedList = [];
    if (SYNONYMS[nq]) {{
      boostedList = SYNONYMS[nq];
    }} else if (nq.length >= 3) {{
      for (k in SYNONYMS) {{
        if (Object.prototype.hasOwnProperty.call(SYNONYMS, k) && k.indexOf(nq) === 0) {{
          boostedList = boostedList.concat(SYNONYMS[k]);
        }}
      }}
    }}
    for (i = 0; i < boostedList.length; i++) {{
      var bc = normCodeQuery(boostedList[i]);
      if (boosted[bc] === undefined) boosted[bc] = 960 - i * 8;
    }}

    var rawTokens = nq ? nq.split(" ") : [];
    var tokens = expandTokens(rawTokens);
    var scored = [];

    for (i = 0; i < ITEMS.length; i++) {{
      item = ITEMS[i];
      if (chapFilter) {{
        ch = chapterOf(item.c);
        if (!ch || ch.id !== chapFilter) continue;
      }}
      s = 0;
      if (boosted[item.cd] !== undefined) {{
        s = boosted[item.cd];
      }}
      if (isCodeLike) {{
        if (item.cd === cq) s = Math.max(s, 1100);
        else if (item.cd.indexOf(cq) === 0) s = Math.max(s, 860 - item.cd.length * 10);
      }}
      if (s === 0 && tokens.length > 0) {{
        hit = true;
        for (k = 0; k < tokens.length; k++) {{
          if (item.n.indexOf(tokens[k]) === -1 && item.cd.indexOf(tokens[k].toUpperCase()) === -1) {{
            hit = false;
            break;
          }}
        }}
        if (hit) {{
          s = 400;
          if (item.n === nq) s += 300;
          else if (item.n.indexOf(nq) === 0) s += 200;
          else if (item.n.indexOf(tokens[0]) === 0) s += 90;
          if (item.n.indexOf(" " + nq) >= 0) s += 60;
          if (item.c.length === 3) s += 15;
          s -= Math.min(item.d.length, 100) * 0.2;
        }}
      }}
      if (s > 0) {{
        scored.push({{ s: s, item: item }});
      }}
    }}

    scored.sort(function (a, b) {{
      if (b.s !== a.s) return b.s - a.s;
      return a.item.c < b.item.c ? -1 : a.item.c > b.item.c ? 1 : 0;
    }});

    var res = [];
    for (i = 0; i < scored.length && res.length < limit; i++) {{
      item = scored[i].item;
      res.push({{ c: item.c, d: item.d, chapter: chapterOf(item.c) }});
    }}
    return res;
  }}

  /* ---------- Widget flotante de autocompletado (Base44) ---------- */
  function injectStyle() {{
    if (typeof document === "undefined") return;
    if (document.getElementById("ra-cie10-style")) return;
    var st = document.createElement("style");
    st.id = "ra-cie10-style";
    st.textContent = [
      ".ra-cie10-menu{{position:fixed;z-index:950;display:none;max-height:280px;overflow-y:auto;border-radius:14px;padding:6px;background:var(--card,#141314);border:1px solid var(--gold-line,rgba(214,165,64,.45));box-shadow:var(--shadow,0 18px 40px rgba(0,0,0,.45));color:var(--text,#f3f1ee)}}",
      ".ra-cie10-opt{{display:flex;align-items:flex-start;gap:10px;width:100%;text-align:left;padding:9px 10px;border:none;border-radius:10px;background:transparent;color:inherit;font:inherit;cursor:pointer;line-height:1.3}}",
      ".ra-cie10-opt:hover,.ra-cie10-opt.is-active{{background:var(--card-2,#1b1a1a)}}",
      ".ra-cie10-opt.is-active{{outline:1px solid var(--gold-line,rgba(214,165,64,.55))}}",
      ".ra-cie10-code{{flex:none;font-family:var(--mono,ui-monospace,monospace);font-size:11.5px;font-weight:700;padding:2px 7px;border-radius:999px;background:var(--gold-soft,rgba(214,165,64,.14));color:var(--gold-text,#d6a540);border:1px solid var(--gold-line,rgba(214,165,64,.35));font-variant-numeric:tabular-nums}}",
      ".ra-cie10-desc{{flex:1;min-width:0;font-size:13px;font-weight:600}}",
      ".ra-cie10-chap{{display:block;font-size:11px;font-weight:500;color:var(--muted,#8e8b84);margin-top:2px}}"
    ].join("");
    (document.head || document.documentElement).appendChild(st);
  }}

  function emitChange(el) {{
    if (!el) return;
    try {{
      el.dispatchEvent(new Event("input", {{ bubbles: true }}));
      el.dispatchEvent(new Event("change", {{ bubbles: true }}));
    }} catch (_) {{
      try {{
        var ev1 = document.createEvent("Event");
        ev1.initEvent("input", true, true);
        el.dispatchEvent(ev1);
        var ev2 = document.createEvent("Event");
        ev2.initEvent("change", true, true);
        el.dispatchEvent(ev2);
      }} catch (__) {{}}
    }}
  }}

  function attach(opts) {{
    if (typeof document === "undefined" || typeof window === "undefined") return null;
    opts = opts || {{}};
    var diagInput = opts.diagInput;
    var codeInput = opts.codeInput || null;
    var textInput = opts.textInput || null;
    var mode = opts.mode || "paired";
    var limit = opts.limit || 10;
    if (!diagInput) return null;
    if (diagInput.dataset && diagInput.dataset.cie10Attached === "1") return null;

    injectStyle();
    if (diagInput.dataset) diagInput.dataset.cie10Attached = "1";
    if (codeInput && codeInput.dataset) codeInput.dataset.cie10Attached = "1";

    var menu = document.createElement("div");
    menu.className = "ra-cie10-menu";
    menu.setAttribute("role", "listbox");
    document.body.appendChild(menu);

    var currentHits = [];
    var activeIdx = -1;
    var activeAnchor = diagInput;
    var isOpen = false;
    var blurTimer = null;

    function closeMenu() {{
      isOpen = false;
      activeIdx = -1;
      menu.style.display = "none";
      menu.innerHTML = "";
    }}

    function positionMenu() {{
      if (!isOpen || !activeAnchor || !document.body.contains(activeAnchor)) {{
        closeMenu();
        return;
      }}
      var rect = activeAnchor.getBoundingClientRect();
      if (rect.width === 0 && rect.height === 0) {{
        closeMenu();
        return;
      }}
      var vw = window.innerWidth || document.documentElement.clientWidth || 390;
      var vh = window.innerHeight || document.documentElement.clientHeight || 800;
      var width = Math.min(Math.max(rect.width, 300), vw - 16);
      var left = Math.max(8, Math.min(rect.left, vw - width - 8));
      var spaceBelow = vh - rect.bottom - 8;
      var spaceAbove = rect.top - 8;
      menu.style.width = width + "px";
      menu.style.left = left + "px";
      if (spaceBelow >= 170 || spaceBelow >= spaceAbove) {{
        menu.style.top = (rect.bottom + 4) + "px";
        menu.style.bottom = "auto";
        menu.style.maxHeight = Math.max(140, Math.min(280, spaceBelow)) + "px";
      }} else {{
        menu.style.top = "auto";
        menu.style.bottom = (vh - rect.top + 4) + "px";
        menu.style.maxHeight = Math.max(140, Math.min(280, spaceAbove)) + "px";
      }}
    }}

    function setActive(idx) {{
      var nodes = menu.querySelectorAll(".ra-cie10-opt");
      var i;
      activeIdx = idx;
      for (i = 0; i < nodes.length; i++) {{
        if (i === activeIdx) {{
          nodes[i].classList.add("is-active");
          try {{ nodes[i].scrollIntoView({{ block: "nearest" }}); }} catch (_) {{}}
        }} else {{
          nodes[i].classList.remove("is-active");
        }}
      }}
    }}

    function pickItem(item) {{
      if (!item) return;
      if (mode === "single") {{
        diagInput.value = item.d + " (" + item.c + ")";
        emitChange(diagInput);
      }} else {{
        diagInput.value = item.d;
        emitChange(diagInput);
        if (codeInput) {{
          codeInput.value = item.c;
          emitChange(codeInput);
        }}
        if (textInput) {{
          textInput.value = item.d;
          emitChange(textInput);
        }}
      }}
      closeMenu();
      if (typeof opts.onSelect === "function") {{
        try {{ opts.onSelect(item); }} catch (_) {{}}
      }}
    }}

    function escapeH(s) {{
      return String(s == null ? "" : s)
        .replace(/&/g, "&amp;").replace(/</g, "&lt;")
        .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
    }}

    function openFor(anchor, qStr) {{
      var q = String(qStr == null ? "" : qStr).replace(/^\\s+|\\s+$/g, "");
      if (q.length < 2) {{
        closeMenu();
        return;
      }}
      var hits = search(q, {{ limit: limit }});
      if (!hits.length) {{
        closeMenu();
        return;
      }}
      activeAnchor = anchor;
      currentHits = hits;
      activeIdx = -1;
      var html = "";
      var i, it, chTitle;
      for (i = 0; i < hits.length; i++) {{
        it = hits[i];
        chTitle = it.chapter ? ("Cap. " + it.chapter.id + " · " + it.chapter.title) : "CIE-10";
        html += '<button type="button" role="option" class="ra-cie10-opt" data-idx="' + i + '">' +
          '<span class="ra-cie10-code">' + escapeH(it.c) + '</span>' +
          '<span class="ra-cie10-desc">' + escapeH(it.d) +
          '<span class="ra-cie10-chap">' + escapeH(chTitle) + '</span></span></button>';
      }}
      menu.innerHTML = html;
      isOpen = true;
      menu.style.display = "block";
      positionMenu();
    }}

    menu.addEventListener("mousedown", function (e) {{
      e.preventDefault();
    }});
    menu.addEventListener("click", function (e) {{
      var btn = e.target && e.target.closest ? e.target.closest(".ra-cie10-opt") : null;
      if (!btn) return;
      var idx = Number(btn.getAttribute("data-idx"));
      if (currentHits[idx]) pickItem(currentHits[idx]);
    }});

    function bindInput(el) {{
      if (!el) return;
      el.addEventListener("input", function () {{
        openFor(el, el.value);
      }});
      el.addEventListener("keydown", function (e) {{
        if (e.key === "ArrowDown") {{
          if (!isOpen) {{
            openFor(el, el.value);
            if (isOpen) {{ e.preventDefault(); setActive(0); }}
            return;
          }}
          e.preventDefault();
          setActive((activeIdx + 1) % currentHits.length);
        }} else if (e.key === "ArrowUp" && isOpen) {{
          e.preventDefault();
          setActive(activeIdx <= 0 ? currentHits.length - 1 : activeIdx - 1);
        }} else if (e.key === "Enter" && isOpen && activeIdx >= 0 && currentHits[activeIdx]) {{
          e.preventDefault();
          pickItem(currentHits[activeIdx]);
        }} else if (e.key === "Escape" && isOpen) {{
          e.preventDefault();
          if (e.stopPropagation) e.stopPropagation();
          closeMenu();
        }}
      }});
      el.addEventListener("focus", function () {{
        clearTimeout(blurTimer);
      }});
      el.addEventListener("blur", function () {{
        blurTimer = setTimeout(closeMenu, 180);
      }});
    }}

    bindInput(diagInput);
    if (codeInput) bindInput(codeInput);

    function onViewportChange(e) {{
      if (!isOpen) return;
      if (e && e.target && (e.target === menu || (menu.contains && menu.contains(e.target)))) return;
      positionMenu();
    }}
    window.addEventListener("scroll", onViewportChange, true);
    window.addEventListener("resize", onViewportChange);

    function destroy() {{
      clearTimeout(blurTimer);
      closeMenu();
      window.removeEventListener("scroll", onViewportChange, true);
      window.removeEventListener("resize", onViewportChange);
      if (menu.parentNode) menu.parentNode.removeChild(menu);
      if (diagInput.dataset) delete diagInput.dataset.cie10Attached;
      if (codeInput && codeInput.dataset) delete codeInput.dataset.cie10Attached;
    }}

    return {{
      close: closeMenu,
      destroy: destroy
    }};
  }}

  var api = {{
    version: VERSION,
    chapters: CHAPTERS,
    count: count,
    chapterOf: chapterOf,
    get: get,
    search: search,
    attach: attach
  }};

  root.RACIE10 = api;
  if (typeof module === "object" && module && typeof module.exports === "object") {{
    module.exports = api;
  }}
}})(typeof window !== "undefined" ? window : globalThis);
'''

    OUT_JS.write_text(js, encoding="utf-8", newline="\n")
    size_kb = OUT_JS.stat().st_size / 1024.0
    print(f"OK: {OUT_JS} ({len(entries)} códigos CIE-10, {size_kb:.1f} KB)")


if __name__ == "__main__":
    build()
