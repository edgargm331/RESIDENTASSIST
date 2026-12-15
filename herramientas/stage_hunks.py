# -*- coding: utf-8 -*-
"""Prepara para commit SOLO los trozos propios de archivos compartidos (CLAUDE.md, index.html, pruebas/e2e_ra.cjs, docs/…)
cuando otra sesión (p. ej. Astra en Study) también los tiene modificados en la misma copia de trabajo.

Toma `git diff -U0` (índice contra copia de trabajo) de cada archivo y pasa al índice solo los trozos cuyas líneas
agregadas o quitadas coinciden con la expresión regular. La copia de trabajo no se toca.

Uso:  python herramientas/stage_hunks.py "<regex>" CLAUDE.md index.html pruebas/e2e_ra.cjs
      (revisa después con  git diff --cached)
"""
import re
import subprocess
import sys


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    pat = re.compile(sys.argv[1])
    for path in sys.argv[2:]:
        diff = subprocess.run(["git", "diff", "-U0", "--no-color", "--no-ext-diff", "--", path], capture_output=True, check=True).stdout.decode("utf-8")
        if not diff:
            print(path, "· sin cambios")
            continue
        header, hunks, cur = [], [], None
        for l in diff.splitlines(keepends=True):
            if l.startswith("@@"):
                cur = [l]
                hunks.append(cur)
            elif cur is None:
                header.append(l)
            else:
                cur.append(l)
        keep = [h for h in hunks if any(pat.search(x[1:]) for x in h[1:] if x[:1] in "+-")]
        if not keep:
            print(path, "· ningún trozo coincide")
            continue
        patch = "".join(header) + "".join("".join(h) for h in keep)
        subprocess.run(["git", "apply", "--cached", "--unidiff-zero", "-"], input=patch.encode("utf-8"), check=True)
        print(path, "·", len(keep), "de", len(hunks), "trozos al índice")


if __name__ == "__main__":
    main()
