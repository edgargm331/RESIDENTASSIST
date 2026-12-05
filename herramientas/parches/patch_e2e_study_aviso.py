#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""E2E: la prueba de Study cierra sola el aviso «Nueva versión disponible» (Más tarde).
El aviso aparece cuando el service worker termina de actualizar, en cualquier momento del recorrido,
y tapaba el botón de Temario (falla intermitente, 1 de 3 corridas el 5 dic 2026).
Uso: patch_e2e_study_aviso.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
p = root / "pruebas" / "e2e_ra.cjs"
t = p.read_text(encoding="utf-8")


def rep(old, new, count=1):
    global t
    c = t.count(old)
    assert c == count, f"e2e aviso Study: se esperaban {count} y hay {c}: {old[:90]!r}"
    t = t.replace(old, new)


rep("""    const stPage = await page('/apps/study/');
""", """    const stPage = await page('/apps/study/');
    // El aviso «Nueva versión disponible» puede abrirse en cualquier momento (al terminar de actualizar el SW): se cierra con «Más tarde».
    await stPage.addLocatorHandler(stPage.locator('#sheet.open #sheet-actions button', { hasText: 'Más tarde' }), async (b) => { await b.click(); await stPage.waitForTimeout(250); });
""")
p.write_text(t, encoding="utf-8")
print("E2E: aviso de Study manejado")
