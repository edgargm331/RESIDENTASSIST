# -*- coding: utf-8 -*-
"""Parche Derma Assist v1.5 -> v1.6: envio de nota al Expediente (86 pruebas)."""
from _nota_expediente import patch_plantilla_a_nota

patch_plantilla_a_nota(
    app="derma",
    name="Derma Assist",
    vo="1.5",
    vn="1.6",
    po=84,
    pn=86,
    extra_pairs=[
        ("Derma Assist v1.5 · Tema", "Derma Assist v1.6 · Tema"),
        ('<span class="spec-pill">v1.4</span>', '<span class="spec-pill">v1.6</span>'),
        ("<strong>Derma Assist v1.5</strong>", "<strong>Derma Assist v1.6</strong>"),
        ("Ajustes · Derma Assist v1.5", "Ajustes · Derma Assist v1.6"),
        ("// 84 Pruebas Determinísticas Reales", "// 86 Pruebas Determinísticas Reales"),
    ],
)
