# Parches aplicados (historial)

Cada script tomó una versión publicada y produjo la siguiente con reemplazos verificados (`rep(viejo, nuevo, veces)`).
No hace falta volver a correrlos: `apps/` ya es el resultado. Sirven como ejemplo del método y como registro.

| Script | De → a |
|---|---|
| `patch_familia_v11.py` | MG, Cx, GyO, MI, Pedi v1.0 → v1.1 (datos propios, respaldo 600,000, rol y puente compartidos) |
| `patch_psiq_v11.py`, `patch_psiq_v12.py` | Psiq v1.0 → v1.1 → v1.2 |
| `patch_urg_v11.py` | Urg v1.0 → v1.1 |
| `patch_geri_v11.py` | Geri v1.0 → v1.1 |
| `patch_anest_v11.py` | Anest v1.0 → v1.1 (paleta Base44) |
| `patch_hub_v02.py`, `patch_hub_v03.py` | Hub v0.1 → v0.2 → v0.3 |

Los nuevos se nombran `patch_<id>_vX.Y.py`.
