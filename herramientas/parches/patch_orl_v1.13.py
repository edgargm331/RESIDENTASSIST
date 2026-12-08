# -*- coding: utf-8 -*-
"""Parche ORL Assist v1.12 -> v1.13: envio de nota al Expediente (83 pruebas)."""
from _nota_expediente import patch_plantilla_a_nota

patch_plantilla_a_nota(
    app="orl",
    name="ORL Assist",
    vo="1.12",
    vn="1.13",
    po=81,
    pn=83,
    extra_pairs=[
        ("ORL · v1.12", "ORL · v1.13"),
        ("// 81 Pruebas Determinísticas Reales", "// 83 Pruebas Determinísticas Reales"),
    ],
)
