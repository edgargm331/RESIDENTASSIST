# -*- coding: utf-8 -*-
"""Parche MI Assist v1.18 -> v1.19: envio de nota al Expediente (76 pruebas)."""
from _nota_expediente import patch_plantilla_a_nota

patch_plantilla_a_nota(
    app="mi",
    name="MI Assist",
    vo="1.18",
    vn="1.19",
    po=74,
    pn=76,
    extra_pairs=[
        ("MI · v1.18", "MI · v1.19"),
        ("// 74 Pruebas Determinísticas de Medicina Interna", "// 76 Pruebas Determinísticas de Medicina Interna"),
    ],
)
