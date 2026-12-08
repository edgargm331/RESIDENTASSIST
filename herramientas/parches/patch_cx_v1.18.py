# -*- coding: utf-8 -*-
"""Parche Cx Assist v1.17 -> v1.18: envio de nota al Expediente (68 pruebas)."""
from _nota_expediente import patch_plantilla_a_nota

patch_plantilla_a_nota(
    app="cx",
    name="Cx Assist",
    vo="1.17",
    vn="1.18",
    po=66,
    pn=68,
    extra_pairs=[
        ("CX · v1.17", "CX · v1.18"),
        ("// 66 Pruebas Determinísticas Quirúrgicas", "// 68 Pruebas Determinísticas Quirúrgicas"),
    ],
    expl_expr='v("nv-diu") ? "Diuresis: " + v("nv-diu") : ""',
)
