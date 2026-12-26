# -*- coding: utf-8 -*-
"""Primera visita desde la portada: ya no se anuncia «Nueva versión lista» en las otras 14 apps (25 dic 2026).

El service worker de la portada cubre todo el sitio, así que controla la página de una app que nunca se había abierto. Las apps preguntaban
«¿alguien controla esta página?» para saber si ya había una versión anterior suya, y a quien entraba por primera vez le pedían actualizar algo
recién instalado (en ENARM, USMLE y MIR, con una hoja que tapa la pantalla). Ahora preguntan si ESTA app ya tenía una versión activa.
Recetario v1.69 y TyO v87 ya lo traen. Anest, Geri, Psiq, Ritmo y Study nunca lo tuvieron mal.

Sin cambio de versión, a propósito: la falla solo le pasa a quien nunca ha abierto la app, y esa persona recibe la página de internet. Subir la
versión de 14 apps haría que todos los demás vieran un aviso de actualizar sin nada nuevo. Lo vigila pruebas/e2e_sin_internet.cjs, que también
comprueba que las versiones nuevas de verdad sí se anuncian. Sin cambios clínicos, de datos ni de claves.

Uso:  python herramientas/parches/patch_primera_visita.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

for app in ("mg", "pedi", "gyo", "mi", "cx", "urg", "uci", "orl", "oftalmo", "derma", "radio", "enarm", "usmle", "mir"):
    d = Doc("apps/%s/index.html" % app)
    v = "var" if app == "urg" else "const"
    d.rep(v + " nw = reg.installing;", v + " nw = reg.installing, habia = !!reg.active; /* la primera vez no hay versión anterior, aunque la portada ya controle la página */", 1)
    d.rep('nw.state === "installed" && navigator.serviceWorker.controller', 'nw.state === "installed" && habia', 1)
    d.save()
