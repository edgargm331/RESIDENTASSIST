# -*- coding: utf-8 -*-
"""Parche GyO Assist v1.18 -> v1.19: envio de nota al Expediente (75 pruebas)."""
from _nota_expediente import patch_plantilla_a_nota

patch_plantilla_a_nota(
    app="gyo",
    name="GyO Assist",
    vo="1.18",
    vn="1.19",
    po=73,
    pn=75,
    extra_pairs=[
        ("GyO · v1.17", "GyO · v1.19"),
        ("// 73 Pruebas Determinísticas Obstétricas / Ginecológicas", "// 75 Pruebas Determinísticas Obstétricas / Ginecológicas"),
    ],
    sexo_expr='"F"',
    expl_expr='v("nv-fcf") ? "FCF: " + v("nv-fcf") : ""',
)
