# -*- coding: utf-8 -*-
"""SEO v1: vista previa al compartir (Open Graph / Twitter) y URL canónica.

Sin cambio funcional: solo etiquetas <meta>/<link> en <head>; no toca CSP, scripts ni estilos.
Uso:  python herramientas/parches/patch_seo_v1.py inicio diagnostico     (páginas públicas)
      python herramientas/parches/patch_seo_v1.py hub                    (Hub, index.html)
Cada reemplazo es rep(viejo, nuevo, veces) y falla si el conteo no coincide.
"""
import io
import sys

IMG = "https://residentassist.app/img/og-residentassist.png"
ALT = "Resident Assist: apps de guardia y consultorio para médicos en México que funcionan sin internet"

PAGINAS = {
    "hub": {
        "archivo": "index.html",
        "url": "https://residentassist.app/",
        "titulo": "Resident Assist — apps de guardia y consultorio sin internet",
        "descripcion": "Resident Assist — Plataforma clínica offline-first por especialidades médicas en México. Escalas determinísticas, protocolos, recetas Art. 29-30 RIS y notas NOM-004.",
    },
    "inicio": {
        "archivo": "inicio/index.html",
        "url": "https://residentassist.app/inicio/",
        "titulo": "Resident Assist — Plataforma Clínica por Especialidades",
        "descripcion": "Resident Assist — Plataforma médica 100 % sin conexión en México: 21 módulos gratuitos en tu dispositivo, preparación ENARM, apps de guardia y Consultorio Lite.",
    },
    "diagnostico": {
        "archivo": "diagnostico/index.html",
        "url": "https://residentassist.app/diagnostico/",
        "titulo": "Mini-diagnóstico ENARM (5 preguntas) · Resident Assist",
        "descripcion": "Mini-diagnóstico ENARM gratuito de 5 preguntas clínicas aprobadas sin registro — Resident Assist.",
    },
}


def rep(s, viejo, nuevo, veces):
    n = s.count(viejo)
    if n != veces:
        raise SystemExit(f"Esperaba {veces} coincidencia(s) y hay {n}: {viejo[:80]!r}")
    return s.replace(viejo, nuevo)


def etiquetas(p):
    return "\n".join([
        f'  <link rel="canonical" href="{p["url"]}" />',
        '  <meta property="og:type" content="website" />',
        '  <meta property="og:site_name" content="Resident Assist" />',
        '  <meta property="og:locale" content="es_MX" />',
        f'  <meta property="og:url" content="{p["url"]}" />',
        f'  <meta property="og:title" content="{p["titulo"]}" />',
        f'  <meta property="og:description" content="{p["descripcion"]}" />',
        f'  <meta property="og:image" content="{IMG}" />',
        '  <meta property="og:image:width" content="1200" />',
        '  <meta property="og:image:height" content="630" />',
        f'  <meta property="og:image:alt" content="{ALT}" />',
        '  <meta name="twitter:card" content="summary_large_image" />',
    ])


def main(ids):
    for i in ids:
        p = PAGINAS[i]
        s = io.open(p["archivo"], encoding="utf-8").read()
        if 'property="og:image"' in s:
            raise SystemExit(f"{p['archivo']} ya tiene etiquetas Open Graph")
        desc = f'  <meta name="description" content="{p["descripcion"]}" />\n'
        s = rep(s, desc, desc + etiquetas(p) + "\n", 1)
        io.open(p["archivo"], "w", encoding="utf-8", newline="\n").write(s)
        print(f"{p['archivo']}: vista previa y URL canónica agregadas")


if __name__ == "__main__":
    if len(sys.argv) < 2 or any(a not in PAGINAS for a in sys.argv[1:]):
        print(__doc__)
        sys.exit(2)
    main(sys.argv[1:])
