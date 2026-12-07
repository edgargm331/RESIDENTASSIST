# TyO v70 fix1: TYO_CONFIG.version seguía en "69" (Ajustes, autodiagnóstico y respaldo mostraban v69). Uso: python patch_tyo_v70_fix1.py <index.html>
import io, sys
p = sys.argv[1]; s = io.open(p, encoding="utf-8", newline="").read()
a = '      version: "69",'; assert s.count(a) == 1, s.count(a)
io.open(p, "w", encoding="utf-8", newline="").write(s.replace(a, '      version: "70",'))
print("ok", p)
