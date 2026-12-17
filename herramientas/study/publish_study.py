"""Publicación selectiva de Resident Study sobre main sin arrastrar cambios de otras apps.

Usa un GIT_INDEX_FILE temporal partiendo de HEAD y añade únicamente:
  - rutas explícitas de Study (apps/study/, herramientas/study/, herramientas/parches/patch_study_*, pruebas/*study*, docs/PLAN-STUDY-TYO-R1.md)
  - únicamente las líneas de Resident Study en index.html, CLAUDE.md y pruebas/e2e_ra.cjs

Uso:
  python herramientas/study/publish_study.py --dry-run --old 1.19 --new 1.20 --msg "Study v1.20: ..."
  python herramientas/study/publish_study.py --push --old 1.19 --new 1.20 --msg "Study v1.20: ..."
"""
from __future__ import annotations

import argparse
import os
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
SHARED = ["index.html", "CLAUDE.md", "pruebas/e2e_ra.cjs"]


def g(*args: str, env=None, stdin: bytes | None = None) -> bytes:
    return subprocess.run(
        ["git", "-c", "http.sslBackend=openssl", *args],
        cwd=ROOT,
        input=stdin,
        stdout=subprocess.PIPE,
        env=env,
        check=True,
    ).stdout


def git(*args: str, **kwargs) -> str:
    return g(*args, **kwargs).decode("utf-8").strip()


def _study_paths() -> list[str]:
    out = g(
        "status", "--porcelain", "--",
        "apps/study",
        "herramientas/study",
        "herramientas/parches/patch_study_v1.20.py",
        "pruebas/study-galeria.test.cjs",
        "pruebas/study-biblioteca.test.cjs",
        "pruebas/study-offline.test.cjs",
        "pruebas/e2e_study_galeria.cjs",
        "pruebas/e2e_study_lectura.cjs",
        "docs/PLAN-STUDY-TYO-R1.md",
    ).decode("utf-8")
    paths = []
    for line in out.splitlines():
        if not line.strip():
            continue
        p = line[3:].strip()
        if " -> " in p:
            p = p.split(" -> ", 1)[1]
        if p.startswith('"') and p.endswith('"'):
            p = p[1:-1]
        paths.append(p)
    return paths


def _merge_shared_file(name: str, before: str, current: str, old: str, new: str) -> str:
    import re
    if name == "index.html":
        pat = re.compile(r'(appName:\s*"Resident Study",\s*\r?\n\s*version:\s*")v' + re.escape(old) + r'(",)')
        if pat.search(before):
            assert len(pat.findall(before)) == 1 and f'version: "v{new}",' in current
            return pat.sub(rf'\g<1>v{new}\2', before, count=1)
        pat_new = re.compile(r'appName:\s*"Resident Study",\s*\r?\n\s*version:\s*"v' + re.escape(new) + r'",')
        assert pat_new.search(before), f"index.html: ni v{old} ni v{new} encontrados en Resident Study"
        return before

    def getkind(line: str) -> str:
        if name == "CLAUDE.md" and line.startswith("| study | Resident Study |"):
            return "study"
        if name == "pruebas/e2e_ra.cjs":
            if "lessons: document.querySelectorAll('#temario-list" in line:
                return "ls"
            if "ok('Study v" in line and "stInfo.topics" in line:
                return "count"
            if "ok('Study v" in line and "cambia a MI" in line:
                return "mi_count"
            if "const stCache =" in line:
                return "cache"
            if "ok('Study: caché study-" in line:
                return "cachetest"
            if "ok('Study v" in line and "deep-link #mod=mi" in line:
                return "deeplink"
        return ""

    options = {getkind(l): l for l in current.splitlines() if getkind(l)}
    before_kinds = {getkind(l) for l in before.splitlines() if getkind(l)}
    assert before_kinds <= set(options.keys()), (name, before_kinds, set(options.keys()))
    after = "\n".join(options[getkind(l)] if getkind(l) else l for l in before.splitlines()) + "\n"
    assert f"v{new}" in after, f"{name}: v{new} no quedó presente"
    return after


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--old", required=True)
    ap.add_argument("--new", required=True)
    ap.add_argument("--msg", required=True)
    ap.add_argument("--push", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    assert git("branch", "--show-current") == "main", "Debe ejecutarse en main"
    base = git("rev-parse", "HEAD")
    remote = git("ls-remote", "origin", "refs/heads/main").split()[0]
    print(f"HEAD local={base[:8]} | origin/main={remote[:8]}")
    assert base == remote, "Local HEAD y origin/main divergen; sincroniza primero"

    paths = _study_paths()
    assert paths, "No hay cambios de Study para publicar"

    with tempfile.TemporaryDirectory() as tmp:
        env = {**os.environ, "GIT_INDEX_FILE": str(pathlib.Path(tmp) / "stage")}
        g("read-tree", base, env=env)
        g("add", "--", *paths, env=env)

        for name in SHARED:
            before = g("show", f"{base}:{name}").decode("utf-8")
            current = (ROOT / name).read_text(encoding="utf-8")
            after = _merge_shared_file(name, before, current, args.old, args.new)
            if before != after:
                h = git("hash-object", "-w", "--stdin", stdin=after.encode("utf-8"))
                mode = git("ls-tree", base, "--", name).split()[0]
                g("update-index", "--add", "--cacheinfo", mode, h, name, env=env)

        stat = git("diff", "--cached", "--stat", env=env)
        print(stat)
        touched = git("diff", "--cached", "--name-only", env=env).splitlines()
        allowed_prefixes = (
            "apps/study/",
            "herramientas/study/",
            "herramientas/parches/patch_study_",
            "pruebas/study-",
            "pruebas/e2e_study",
            "docs/PLAN-STUDY-TYO-R1.md",
        )
        bad = [x for x in touched if not (x in SHARED or x.startswith(allowed_prefixes))]
        assert not bad, f"Archivos fuera de alcance detectados: {bad}"

        tree = git("write-tree", env=env)
        print(f"Tree={tree[:10]} ({len(touched)} archivos)")
        if not args.push or args.dry_run:
            print("DRY-RUN completado (sin commit ni push).")
            return 0

        sha = git("commit-tree", tree, "-p", base, "-m", args.msg)
        g("update-ref", "-m", args.msg, "refs/heads/main", sha, base)
        # Sincronizar el index normal solo para las rutas de Study (no tocar apps/mg, apps/receta, etc.)
        study_only = [x for x in touched if x not in SHARED]
        if study_only:
            g("restore", "--source=" + sha, "--staged", "--", *study_only)
        g("push", "origin", f"{sha}:refs/heads/main")
        assert git("ls-remote", "origin", "refs/heads/main").split()[0] == sha
        print(f"PUBLICADO: {sha}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
