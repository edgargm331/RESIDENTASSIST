# -*- coding: utf-8 -*-
"""Parche Pedi Assist v1.20 -> v1.21: envio de nota al Expediente (76 pruebas)."""
from _nota_expediente import patch_plantilla_a_nota

patch_plantilla_a_nota(
    app="pedi",
    name="Pedi Assist",
    vo="1.20",
    vn="1.21",
    po=74,
    pn=76,
    extra_pairs=[
        ('<span class="pill-pre">PEDI · </span>v1.19</span>', '<span class="pill-pre">PEDI · </span>v1.21</span>'),
    ],
    plan_expr='rxState.items.length ? rxState.items.map((i) => { const fx = formatRxItem(i, getRxCtx()); return fx.title + " — " + fx.line; }).join("; ") : ""',
    edad_expr='(!f || !f.euni || f.euni === "a") ? pos(f && f.edad) : null',
    peso_expr='v("nv-peso") || (f && f.peso ? String(f.peso) : "")',
    talla_expr='v("nv-talla") || (f && f.talla ? String(f.talla) : "")',
)
