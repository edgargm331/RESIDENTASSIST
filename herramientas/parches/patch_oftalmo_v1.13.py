# -*- coding: utf-8 -*-
"""Parche Oftalmo Assist v1.12 -> v1.13: envio de nota al Expediente (81 pruebas)."""
from _nota_expediente import patch_plantilla_a_nota

patch_plantilla_a_nota(
    app="oftalmo",
    name="Oftalmo Assist",
    vo="1.12",
    vn="1.13",
    po=79,
    pn=81,
    extra_pairs=[
        ("Oftalmo Assist v1.12 · Tema", "Oftalmo Assist v1.13 · Tema"),
        ('<span class="spec-pill">v1.12</span>', '<span class="spec-pill">v1.13</span>'),
        ("<strong>Oftalmo Assist v1.12</strong>", "<strong>Oftalmo Assist v1.13</strong>"),
        ("Ajustes · Oftalmo Assist v1.12", "Ajustes · Oftalmo Assist v1.13"),
        ("// Autodiagnóstico determinístico (79 pruebas reales)", "// Autodiagnóstico determinístico (81 pruebas reales)"),
        ("Versión 1.12 y contador de pruebas coherente", "Versión 1.13 y contador de pruebas coherente"),
        ('return APP_META.version === "1.12"', 'return APP_META.version === "1.13"'),
        (
            '.indexOf("v1.12") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.12")',
            '.indexOf("v1.13") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.13")',
        ),
    ],
    plan_expr='rxState.items.length && typeof OFT_DRUGS === "object" ? rxState.items.map((i) => { const d = OFT_DRUGS[i.key]; return d ? (d.gen + " — " + d.pres + ": " + d.dosis) : ""; }).filter(Boolean).join("; ") : ""',
)
